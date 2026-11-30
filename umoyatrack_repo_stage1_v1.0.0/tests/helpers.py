"""Shared test set-up: a fresh database from schema.sql and seed.sql."""
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from app import create_app  # noqa: E402
from app.services.auth import hash_password  # noqa: E402
from init_db import build_database  # noqa: E402

TEST_PASSWORD = "Test-pass-123"  # test data only, not a real credential


class AppTestCase(unittest.TestCase):
    """Each test gets its own database and a Flask test client."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp.name) / "test.db"
        build_database(self.db_path)
        conn = sqlite3.connect(self.db_path)
        conn.execute("UPDATE users SET password_hash = ?",
                     (hash_password(TEST_PASSWORD),))
        conn.commit()
        conn.close()
        self.app = create_app({"DATABASE": str(self.db_path),
                               "TESTING": True, "LOG_FILE": None})
        self.client = self.app.test_client()

    def tearDown(self):
        self.tmp.cleanup()

    def conn(self):
        from app.db import connect
        return connect(str(self.db_path))

    def user(self, username):
        conn = self.conn()
        row = conn.execute("SELECT * FROM users WHERE username = ?",
                           (username,)).fetchone()
        conn.close()
        return row

    def token(self, client=None):
        client = client or self.client
        client.get("/login")
        with client.session_transaction() as sess:
            return sess["csrf"]

    def login(self, username, password=TEST_PASSWORD, client=None):
        client = client or self.client
        return client.post("/login", data={
            "username": username, "password": password,
            "csrf_token": self.token(client)})

    def post(self, url, data, client=None):
        client = client or self.client
        with client.session_transaction() as sess:
            token = sess.get("csrf", "")
        if not token:
            token = self.token(client)
        data = dict(data, csrf_token=token)
        return client.post(url, data=data)


GOOD_FORM = {
    "customer_id": "C004", "recipient_name": "Test Person",
    "recipient_phone": "031 555 0100", "recipient_address": "1 Test Road",
    "town": "Durban", "zone": "LOCAL", "service": "ECONOMY",
    "kg": "3.5", "length": "30", "width": "20", "height": "10",
}
