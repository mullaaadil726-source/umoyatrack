from flask import (Blueprint, current_app, flash, g, redirect,
                   render_template, request, session, url_for)

from app.db import get_db
from app.security import home_for
from app.services import auth as auth_service
from app.services.errors import RuleError

bp = Blueprint("auth", __name__)


@bp.route("/")
def index():
    if g.user:
        return redirect(home_for(g.user))
    return redirect(url_for("tracking.track"))


@bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        cfg = current_app.config
        try:
            user = auth_service.login(
                get_db(), request.form.get("username"),
                request.form.get("password"),
                cfg["MAX_FAILED_LOGINS"], cfg["LOCK_MINUTES"])
        except RuleError as exc:
            error = str(exc)
        else:
            session.clear()
            session.permanent = True
            session["user_id"] = user["user_id"]
            return redirect(home_for(user))
    return render_template("login.html", error=error)


@bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
