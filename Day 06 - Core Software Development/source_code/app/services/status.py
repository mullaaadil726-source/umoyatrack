"""Status rules and the two-attempt return rule (FR-15 to FR-19, BR-07)."""
from app import repositories as repo
from app.db import transaction
from app.services import audit, clock
from app.services.errors import RuleError

NEXT = {
    "REGISTERED": ["COLLECTED"],
    "COLLECTED": ["IN_TRANSIT"],
    "IN_TRANSIT": ["OUT_FOR_DELIVERY"],
    "OUT_FOR_DELIVERY": ["DELIVERED", "FAILED_ATTEMPT"],
    "FAILED_ATTEMPT": ["OUT_FOR_DELIVERY"],
    "DELIVERED": [],
    "RETURNED_TO_SENDER": [],
}
MAX_ATTEMPTS = 2


def allowed_next(status):
    """Statuses a driver may choose from the current status."""
    return list(NEXT.get(status, []))


def change_status(conn, user, number, new_status):
    """Move a parcel forward. Only its own driver may do this."""
    waybill = repo.get_waybill(conn, number)
    if waybill is None or user["role"] != "DRIVER" or \
            waybill["driver_id"] != user["driver_id"]:
        raise RuleError("You cannot update this parcel.")
    old = waybill["current_status"]
    if new_status not in allowed_next(old):
        raise RuleError("A parcel cannot move from %s to %s."
                        % (old, new_status))
    when = clock.now()
    with transaction(conn):
        repo.insert_history(conn, waybill["waybill_id"], old, new_status,
                            user["user_id"], when)
        audit.record(conn, user["user_id"], "STATUS_CHANGED",
                     "%s %s -> %s" % (number, old, new_status))
        if new_status == "FAILED_ATTEMPT":
            failed = repo.count_status_rows(
                conn, waybill["waybill_id"], "FAILED_ATTEMPT")
            if failed >= MAX_ATTEMPTS:
                repo.insert_history(
                    conn, waybill["waybill_id"], "FAILED_ATTEMPT",
                    "RETURNED_TO_SENDER", None, when,
                    "Automatic after two failed attempts")
                audit.record(conn, None, "STATUS_CHANGED",
                             "%s FAILED_ATTEMPT -> RETURNED_TO_SENDER "
                             "(automatic)" % number)
                return "RETURNED_TO_SENDER"
    return new_status
