from datetime import date

from flask import Blueprint, Response, render_template, request

from app.db import get_db
from app.security import roles_required
from app.services import reports as service
from app.services.errors import ValidationError

bp = Blueprint("reports", __name__, url_prefix="/reports")


@bp.route("/status")
@roles_required("ADMIN")
def status():
    day = request.args.get("day") or None
    try:
        data, error = service.status_summary(get_db(), day), None
    except ValidationError as exc:
        data, error = service.status_summary(get_db()), exc.errors["day"]
    if request.args.get("csv"):
        return Response(service.status_csv(data), mimetype="text/csv",
                        headers={"Content-Disposition":
                                 "attachment; filename=status_%s.csv"
                                 % data["day"]})
    return render_template("report_status.html", data=data, error=error)


@bp.route("/revenue")
@roles_required("ADMIN")
def revenue():
    month = request.args.get("month") or date.today().strftime("%Y-%m")
    try:
        data = service.revenue(get_db(), month)
        error = None
    except ValidationError as exc:
        data, error = None, exc.errors["month"]
    if data is not None and request.args.get("csv"):
        return Response(service.revenue_csv(data), mimetype="text/csv",
                        headers={"Content-Disposition":
                                 "attachment; filename=revenue_%s.csv"
                                 % month})
    return render_template("report_revenue.html", data=data, month=month,
                           error=error)
