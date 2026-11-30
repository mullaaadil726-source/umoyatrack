from flask import Blueprint, current_app, render_template, request

from app.db import get_db
from app.services import tracking as service

bp = Blueprint("tracking", __name__)


@bp.route("/track", methods=["GET", "POST"])
def track():
    result, searched, limited = None, False, False
    number = (request.values.get("wn") or "").strip()
    if number:
        searched = True
        limit = current_app.config["TRACKING_LIMIT_PER_MINUTE"]
        if service.too_many_requests(request.remote_addr or "?", limit):
            limited = True
        else:
            result = service.look_up(get_db(), number)
    return render_template("track.html", result=result, number=number,
                           searched=searched, limited=limited)
