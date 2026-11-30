from flask import Blueprint, g, redirect, render_template, request, url_for

from app import repositories as repo
from app.db import get_db
from app.security import roles_required
from app.services import status as service
from app.services.errors import RuleError

bp = Blueprint("driver", __name__, url_prefix="/driver")

LABELS = {"DELIVERED": "Delivered", "FAILED_ATTEMPT": "Delivery failed",
          "COLLECTED": "Collected", "IN_TRANSIT": "In transit",
          "OUT_FOR_DELIVERY": "Out for delivery"}


@bp.route("/")
@roles_required("DRIVER")
def parcels():
    rows = repo.driver_waybills(get_db(), g.user["driver_id"])
    return render_template("driver_list.html", rows=rows)


@bp.route("/<number>", methods=["GET", "POST"])
@roles_required("DRIVER")
def parcel(number):
    conn = get_db()
    message = None
    waybill = repo.get_waybill(conn, number)
    if waybill is None or waybill["driver_id"] != g.user["driver_id"]:
        return render_template("message.html", title="Not allowed",
                               text="This parcel is not assigned to you."
                               ), 403
    if request.method == "POST":
        try:
            result = service.change_status(
                conn, g.user, number, request.form.get("status", ""))
            message = ("ok", "Saved: %s." % result)
            if result == "RETURNED_TO_SENDER":
                message = ("info", "Second failed attempt: the parcel is "
                           "now returned to the sender.")
        except RuleError as exc:
            message = ("error", str(exc))
        waybill = repo.get_waybill(conn, number)
    actions = [(s, LABELS[s]) for s in
               service.allowed_next(waybill["current_status"])]
    return render_template("driver_parcel.html", w=waybill,
                           actions=actions, message=message)
