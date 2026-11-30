"""Customer list maintenance (FR-06, admin only)."""
from app import repositories as repo
from app.services import audit
from app.services.errors import RuleError, ValidationError

FIELDS = (("company", "the company name"), ("contact", "the contact person"),
          ("phone", "the phone number"), ("town", "the town"))


def _clean(form):
    errors, clean = {}, {}
    for key, label in FIELDS:
        clean[key] = (form.get(key) or "").strip()
        if not clean[key]:
            errors[key] = "Enter %s." % label
    if errors:
        raise ValidationError(errors)
    return clean


def add_customer(conn, admin, form):
    c = _clean(form)
    customer_id = repo.next_customer_id(conn)
    repo.insert_customer(conn, customer_id, c["company"], c["contact"],
                         c["phone"], c["town"])
    audit.record(conn, admin["user_id"], "CUSTOMER_ADDED", customer_id)
    return customer_id


def edit_customer(conn, admin, customer_id, form):
    if repo.get_customer(conn, customer_id) is None:
        raise RuleError("Customer not found.")
    c = _clean(form)
    repo.update_customer(conn, customer_id, c["company"], c["contact"],
                         c["phone"], c["town"])
    audit.record(conn, admin["user_id"], "CUSTOMER_EDITED", customer_id)
