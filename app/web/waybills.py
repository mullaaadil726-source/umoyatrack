from flask import (Blueprint, flash, redirect, render_template, request,
                   url_for)

from app import repositories as repo
from app.db import get_db
from app.security import roles_required
from app.services import waybills as service
from app.services.errors import RuleError, ValidationError
from app.services.status import allowed_next

bp = Blueprint("waybills", __name__, url_prefix="/waybills")
STAFF = ("CLERK", "ADMIN")


@bp.route("/new", methods=["GET", "POST"])
@roles_required(*STAFF)
def capture():
    from flask import g
    conn = get_db()
    form = request.form if request.method == "POST" else {}
    errors, fee = {}, None
    if request.method == "POST":
        try:
            if request.form.get("action") == "save":
                number = service.create_waybill(conn, g.user, form)
                return redirect(url_for("waybills.saved", number=number))
            clean = service.validate(conn, form)
            fee = service.preview_fee(clean)
            fee = (fee[0], fee[1], clean)
        except ValidationError as exc:
            errors = exc.errors
        except service.fees_adapter.FeeError as exc:
            errors = {"kg": str(exc)}
    return render_template(
        "capture.html", form=form, errors=errors, fee=fee,
        customers=repo.list_customers(conn))


@bp.route("/<number>/saved")
@roles_required(*STAFF)
def saved(number):
    waybill = repo.get_waybill(get_db(), number)
    if waybill is None:
        return render_template("message.html", title="Not found",
                               text="Waybill not found."), 404
    return render_template("saved.html", w=waybill)


@bp.route("/<number>/print")
@roles_required(*STAFF)
def print_confirmation(number):
    waybill = repo.get_waybill(get_db(), number)
    if waybill is None:
        return render_template("message.html", title="Not found",
                               text="Waybill not found."), 404
    return render_template("print.html", w=waybill)


@bp.route("/")
@roles_required(*STAFF)
def listing():
    conn = get_db()
    args = {k: request.args.get(k, "").strip()
            for k in ("number", "customer", "status", "month")}
    rows = repo.search_waybills(conn, **args)
    return render_template(
        "waybills.html", rows=rows, args=args,
        customers=repo.list_customers(conn),
        statuses=repo.list_statuses(conn))


@bp.route("/<number>", methods=["GET", "POST"])
@roles_required(*STAFF)
def detail(number):
    from flask import g
    conn = get_db()
    message = None
    if request.method == "POST":
        try:
            service.assign_driver(conn, g.user, number,
                                  request.form.get("driver_id", ""))
            message = ("ok", "Driver assigned.")
        except RuleError as exc:
            message = ("error", str(exc))
    waybill = repo.get_waybill(conn, number)
    if waybill is None:
        return render_template("message.html", title="Not found",
                               text="Waybill not found."), 404
    return render_template(
        "detail.html", w=waybill, history=repo.history_for(
            conn, waybill["waybill_id"]),
        drivers=repo.list_drivers(conn), message=message,
        final=not allowed_next(waybill["current_status"]))
