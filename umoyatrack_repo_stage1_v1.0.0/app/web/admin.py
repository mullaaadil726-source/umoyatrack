from flask import (Blueprint, g, redirect, render_template, request,
                   url_for)

from app import repositories as repo
from app.db import get_db
from app.security import roles_required
from app.services import customers as customer_service
from app.services import users as service
from app.services.errors import RuleError, ValidationError

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/users", methods=["GET", "POST"])
@roles_required("ADMIN")
def users():
    conn = get_db()
    message, errors, form = None, {}, {}
    if request.method == "POST":
        action = request.form.get("action")
        try:
            if action == "create":
                form = request.form
                service.create_user(conn, g.user, form)
                message, form = ("ok", "User created."), {}
            elif action == "reset":
                service.reset_password(
                    conn, g.user, int(request.form["user_id"]),
                    request.form.get("password"))
                message = ("ok", "Password changed.")
            elif action in ("deactivate", "activate"):
                service.set_active(conn, g.user,
                                   int(request.form["user_id"]),
                                   action == "activate")
                message = ("ok", "User updated.")
        except ValidationError as exc:
            errors = exc.errors
        except RuleError as exc:
            message = ("error", str(exc))
    return render_template("users.html", users=repo.list_users(conn),
                           drivers=repo.list_drivers(conn), message=message,
                           errors=errors, form=form)


@bp.route("/customers", methods=["GET", "POST"])
@roles_required("ADMIN")
def customers():
    conn = get_db()
    message, errors, form = None, {}, {}
    if request.method == "POST":
        form = request.form
        try:
            if form.get("action") == "edit":
                customer_service.edit_customer(
                    conn, g.user, form.get("customer_id", ""), form)
                message, form = ("ok", "Customer updated."), {}
            else:
                new_id = customer_service.add_customer(conn, g.user, form)
                message, form = ("ok", "Customer %s added." % new_id), {}
        except ValidationError as exc:
            errors = exc.errors
        except RuleError as exc:
            message = ("error", str(exc))
    return render_template("customers.html",
                           customers=repo.list_customers(conn),
                           message=message, errors=errors, form=form)
