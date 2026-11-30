"""User administration (admin only)."""
from app import repositories as repo
from app.services import audit, clock
from app.services import auth
from app.services.errors import RuleError, ValidationError


def create_user(conn, admin, form):
    errors = {}
    username = (form.get("username") or "").strip().lower()
    full_name = (form.get("full_name") or "").strip()
    role = form.get("role") or ""
    driver_id = form.get("driver_id") or None
    if not username:
        errors["username"] = "Enter a username."
    elif repo.get_user_by_username(conn, username):
        errors["username"] = "That username is already used."
    if not full_name:
        errors["full_name"] = "Enter the full name."
    if role not in auth.ROLES:
        errors["role"] = "Choose a role."
    elif role == "DRIVER" and not driver_id:
        errors["driver_id"] = "Choose the driver record for this user."
    if role != "DRIVER":
        driver_id = None
    try:
        auth.check_new_password(form.get("password"))
    except ValidationError as exc:
        errors.update(exc.errors)
    if errors:
        raise ValidationError(errors)
    user_id = repo.insert_user(
        conn, username, auth.hash_password(form["password"]), full_name,
        role, driver_id, clock.now())
    audit.record(conn, admin["user_id"], "USER_CREATED",
                 "%s role=%s" % (username, role))
    return user_id


def reset_password(conn, admin, user_id, password):
    auth.check_new_password(password)
    if repo.get_user(conn, user_id) is None:
        raise RuleError("User not found.")
    repo.set_password_hash(conn, user_id, auth.hash_password(password))
    audit.record(conn, admin["user_id"], "PASSWORD_RESET", str(user_id))


def set_active(conn, admin, user_id, active):
    if user_id == admin["user_id"] and not active:
        raise RuleError("You cannot deactivate your own account.")
    repo.set_user_active(conn, user_id, active)
    audit.record(conn, admin["user_id"], "USER_ACTIVE",
                 "%s active=%s" % (user_id, active))
