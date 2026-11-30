"""Audit trail and service-layer log. Passwords are never logged."""
import logging

from app import repositories as repo
from app.services import clock

log = logging.getLogger("umoyatrack")


def record(conn, user_id, event_type, details=""):
    """Write one audit row and one log line."""
    repo.insert_audit(conn, clock.now(), user_id, event_type, details)
    log.info("%s user=%s %s", event_type, user_id, details)
