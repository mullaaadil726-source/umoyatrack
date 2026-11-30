"""Retention routine (FR-28, UP-01): anonymise old recipient details.

Recipients linked only to waybills older than five years have their name,
phone and address replaced by ANONYMISED. Waybills are never deleted.
"""
from datetime import date

from app.db import transaction
from app.services import audit, clock

YEARS = 5
OLD_RECIPIENTS_SQL = """
SELECT r.recipient_id FROM recipients r
 WHERE r.anonymised_at IS NULL
   AND NOT EXISTS (SELECT 1 FROM waybills w
                    WHERE w.recipient_id = r.recipient_id
                      AND w.created_at >= ?)
"""


def cutoff(today=None, years=YEARS):
    """Waybills created before this date-time are older than the limit."""
    today = today or date.fromisoformat(clock.now()[:10])
    try:
        limit = today.replace(year=today.year - years)
    except ValueError:                      # 29 February
        limit = today.replace(year=today.year - years, day=28)
    return limit.isoformat() + " 00:00:00"


def anonymise_old_recipients(conn, today=None, years=YEARS):
    """Anonymise eligible recipients and return how many were changed."""
    limit = cutoff(today, years)
    when = clock.now()
    with transaction(conn):
        ids = [r[0] for r in conn.execute(OLD_RECIPIENTS_SQL, (limit,))]
        for recipient_id in ids:
            conn.execute(
                "UPDATE recipients SET full_name = 'ANONYMISED', "
                "phone = 'ANONYMISED', address = 'ANONYMISED', "
                "anonymised_at = ? WHERE recipient_id = ?",
                (when, recipient_id))
        audit.record(conn, None, "RETENTION_RUN",
                     "anonymised=%d cutoff=%s" % (len(ids), limit))
    return len(ids)
