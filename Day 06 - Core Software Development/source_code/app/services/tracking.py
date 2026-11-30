"""Public tracking: status and times only, no personal data (FR-21..23)."""
import re
import time

from app import repositories as repo

NUMBER_RE = re.compile(r"^UMY-\d{6}$")
_hits = {}


def too_many_requests(client, limit, now=None):
    """True when this client asked more than limit times in a minute."""
    now = time.time() if now is None else now
    recent = [t for t in _hits.get(client, []) if now - t < 60]
    recent.append(now)
    _hits[client] = recent
    return len(recent) > limit


def look_up(conn, number):
    """Return {'status', 'history'} or None when the number is unknown."""
    number = (number or "").strip().upper()
    if not NUMBER_RE.match(number):
        return None
    rows = repo.tracking_rows(conn, number)
    if not rows:
        return None
    return {"number": number, "status": rows[0]["status"],
            "history": [{"status": r["history_status"],
                         "when": r["changed_at"][:16]} for r in rows]}
