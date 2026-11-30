"""Login, lock-out and password rules (FR-01 to FR-05, NFR-08)."""
from datetime import datetime, timedelta

from werkzeug.security import check_password_hash, generate_password_hash

from app import repositories as repo
from app.services import audit, clock
from app.services.errors import RuleError, ValidationError

MIN_PASSWORD = 8
ROLES = ("ADMIN", "CLERK", "DRIVER")


def hash_password(password):
    """Salted hash (werkzeug generates a random salt each time)."""
    return generate_password_hash(password)


def check_new_password(password):
    if len(password or "") < MIN_PASSWORD:
        raise ValidationError(
            {"password": "Use at least %d characters." % MIN_PASSWORD})


def login(conn, username, password, max_failed=5, lock_minutes=15):
    """Return the user row, or raise RuleError with a safe message."""
    user = repo.get_user_by_username(conn, (username or "").strip())
    generic = RuleError("Wrong username or password.")
    if user is None or not user["is_active"]:
        audit.record(conn, None, "LOGIN_FAILED", "unknown or inactive user")
        raise generic
    now = clock.now()
    if user["locked_until"] and user["locked_until"] > now:
        audit.record(conn, user["user_id"], "LOGIN_FAILED", "account locked")
        raise RuleError("This account is locked. Try again in a while.")
    hashed = user["password_hash"]
    if hashed.startswith("!") or not check_password_hash(
            hashed, password or ""):
        failed = user["failed_logins"] + 1
        locked = None
        if failed >= max_failed:
            when = datetime.fromisoformat(now) + timedelta(
                minutes=lock_minutes)
            locked = when.isoformat(sep=" ")
            failed = 0
        repo.set_login_state(conn, user["user_id"], failed, locked)
        audit.record(conn, user["user_id"], "LOGIN_FAILED", "bad password")
        raise generic
    repo.set_login_state(conn, user["user_id"], 0, None)
    audit.record(conn, user["user_id"], "LOGIN", "ok")
    return user
