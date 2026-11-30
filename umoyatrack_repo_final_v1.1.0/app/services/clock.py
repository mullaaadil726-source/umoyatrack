"""Time source (replaced in tests)."""
from datetime import datetime


def now():
    """Current local time as an ISO string without microseconds."""
    return datetime.now().replace(microsecond=0).isoformat(sep=" ")
