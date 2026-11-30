"""Waybill capture, search and driver assignment (FR-07 to FR-14, FR-20)."""
from app import repositories as repo
from app.db import transaction
from app.services import audit, clock
from app.services import fees_adapter
from app.services.errors import RuleError, ValidationError

ZONES = ("LOCAL", "REGIONAL", "NATIONAL")
SERVICES = ("ECONOMY", "EXPRESS")
MAX_KG = 30.0


def _number(form, key, label, errors, maximum=None):
    raw = (form.get(key) or "").strip().replace(",", ".")
    try:
        value = float(raw)
    except ValueError:
        errors[key] = "Enter %s as a number." % label
        return None
    if value <= 0:
        errors[key] = "%s must be more than 0." % label.capitalize()
        return None
    if maximum is not None and value > maximum:
        errors[key] = ("Parcels over 30 kg are not accepted. "
                       "Enter a weight of 30 kg or less.")
        return None
    return value


def validate(conn, form):
    """Return a clean dict or raise ValidationError."""
    errors = {}
    clean = {}
    for key, label in (("recipient_name", "the recipient name"),
                       ("recipient_phone", "the recipient's phone number"),
                       ("recipient_address", "the delivery address"),
                       ("town", "the destination town")):
        clean[key] = (form.get(key) or "").strip()
        if not clean[key]:
            errors[key] = "Enter %s." % label
    clean["customer_id"] = form.get("customer_id") or ""
    if repo.get_customer(conn, clean["customer_id"]) is None:
        errors["customer_id"] = "Choose a customer."
    clean["zone"] = form.get("zone") or ""
    if clean["zone"] not in ZONES:
        errors["zone"] = "Choose a zone."
    clean["service"] = form.get("service") or ""
    if clean["service"] not in SERVICES:
        errors["service"] = "Choose a service."
    clean["kg"] = _number(form, "kg", "the weight", errors, MAX_KG)
    for key, label in (("length", "the length"), ("width", "the width"),
                       ("height", "the height")):
        clean[key] = _number(form, key, label, errors)
    if errors:
        raise ValidationError(errors)
    return clean


def preview_fee(clean):
    """Fee in cents and band for validated input."""
    return fees_adapter.quote(
        clean["kg"], clean["zone"], clean["service"],
        (clean["length"], clean["width"], clean["height"]))


def create_waybill(conn, user, form):
    """Validate, number, price and save a waybill in one transaction."""
    clean = validate(conn, form)
    try:
        fee_cents, band = preview_fee(clean)
    except fees_adapter.FeeError as exc:
        raise ValidationError({"kg": str(exc)}) from exc
    when = clock.now()
    with transaction(conn):
        seq = repo.next_sequence(conn)
        number = "UMY-%06d" % seq
        recipient_id = repo.insert_recipient(
            conn, clean["recipient_name"], clean["recipient_phone"],
            clean["recipient_address"])
        waybill_id = repo.insert_waybill(conn, {
            "number": number, "customer_id": clean["customer_id"],
            "recipient_id": recipient_id, "town": clean["town"],
            "zone": clean["zone"], "service": clean["service"],
            "kg": clean["kg"], "length": clean["length"],
            "width": clean["width"], "height": clean["height"],
            "band": band, "fee_cents": fee_cents,
            "created_by": user["user_id"], "created_at": when})
        repo.insert_history(conn, waybill_id, None, "REGISTERED",
                            user["user_id"], when)
        audit.record(conn, user["user_id"], "WAYBILL_CREATED",
                     "%s fee_cents=%d" % (number, fee_cents))
    return number


def assign_driver(conn, user, number, driver_id):
    waybill = repo.get_waybill(conn, number)
    if waybill is None:
        raise RuleError("Waybill not found.")
    if waybill["current_status"] in ("DELIVERED", "RETURNED_TO_SENDER"):
        raise RuleError("This parcel is final and cannot be changed.")
    if driver_id not in [d["driver_id"] for d in repo.list_drivers(conn)]:
        raise RuleError("Choose an active driver.")
    repo.set_waybill_driver(conn, waybill["waybill_id"], driver_id)
    audit.record(conn, user["user_id"], "DRIVER_ASSIGNED",
                 "%s -> %s" % (number, driver_id))
