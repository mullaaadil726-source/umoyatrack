"""Settings. Secrets come from the environment, never from the code."""
import os
import secrets
from datetime import timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Config:
    DATABASE = os.environ.get(
        "UMOYATRACK_DB", str(ROOT / "data" / "umoyatrack.db"))
    # A random key is made at start-up when none is set (sessions then end
    # when the server restarts). Production sets UMOYATRACK_SECRET.
    SECRET_KEY = os.environ.get("UMOYATRACK_SECRET") or secrets.token_hex(32)
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("UMOYATRACK_HTTPS") == "1"
    LOG_FILE = os.environ.get(
        "UMOYATRACK_LOG", str(ROOT / "logs" / "umoyatrack.log"))
    MAX_FAILED_LOGINS = 5
    LOCK_MINUTES = 15
    TRACKING_LIMIT_PER_MINUTE = 20
