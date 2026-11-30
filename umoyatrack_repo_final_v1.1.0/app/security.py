"""Sessions, roles and CSRF protection (FR-02, NFR-11, NFR-12)."""
import functools
import hmac
import secrets

from flask import abort, g, redirect, request, session, url_for

from app import repositories as repo
from app.db import get_db


def load_user():
    """Put the logged-in user (if any) on g before each request."""
    g.user = None
    user_id = session.get("user_id")
    if user_id:
        user = repo.get_user(get_db(), user_id)
        if user is not None and user["is_active"]:
            g.user = user
        else:
            session.clear()


def csrf_token():
    if "csrf" not in session:
        session["csrf"] = secrets.token_hex(16)
    return session["csrf"]


def check_csrf():
    if request.method == "POST":
        sent = request.form.get("csrf_token", "")
        if not hmac.compare_digest(sent, session.get("csrf", "-")):
            abort(400)


def roles_required(*roles):
    """Allow only the listed roles; others are sent to login or refused."""
    def wrap(view):
        @functools.wraps(view)
        def inner(*args, **kwargs):
            if g.user is None:
                return redirect(url_for("auth.login"))
            if g.user["role"] not in roles:
                abort(403)
            return view(*args, **kwargs)
        return inner
    return wrap


def home_for(user):
    if user["role"] == "DRIVER":
        return url_for("driver.parcels")
    if user["role"] == "ADMIN":
        return url_for("waybills.listing")
    return url_for("waybills.capture")
