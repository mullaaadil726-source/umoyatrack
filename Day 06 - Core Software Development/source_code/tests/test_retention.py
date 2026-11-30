"""AC-14.1 and AC-14.2: the retention routine."""
from datetime import date

from app import repositories as repo
from app.services import retention
from tests.helpers import AppTestCase


class RetentionTests(AppTestCase):
    def test_cutoff(self):
        self.assertEqual(retention.cutoff(date(2031, 11, 30)),
                         "2026-11-30 00:00:00")
        self.assertEqual(retention.cutoff(date(2028, 2, 29)),
                         "2023-02-28 00:00:00")

    def test_old_recipient_is_anonymised_and_waybill_kept(self):
        conn = self.conn()
        conn.execute("UPDATE waybills SET created_at = '2019-01-05 09:00:00'"
                     " WHERE waybill_number = 'UMY-000001'")
        count = retention.anonymise_old_recipients(conn, date(2026, 11, 30))
        self.assertEqual(count, 1)
        row = repo.get_waybill(conn, "UMY-000001")
        self.assertEqual(row["recipient_name"], "ANONYMISED")
        self.assertEqual(row["recipient_address"], "ANONYMISED")
        self.assertEqual(row["fee_cents"], 7475)       # waybill is kept

    def test_recent_recipient_is_untouched(self):
        conn = self.conn()
        self.assertEqual(
            retention.anonymise_old_recipients(conn, date(2026, 11, 30)), 0)
        self.assertNotEqual(
            repo.get_waybill(conn, "UMY-000001")["recipient_name"],
            "ANONYMISED")

    def test_second_run_changes_nothing_and_is_logged(self):
        conn = self.conn()
        conn.execute("UPDATE waybills SET created_at = '2019-01-05 09:00:00'"
                     " WHERE waybill_number = 'UMY-000001'")
        retention.anonymise_old_recipients(conn, date(2026, 11, 30))
        self.assertEqual(
            retention.anonymise_old_recipients(conn, date(2026, 11, 30)), 0)
        runs = conn.execute("SELECT COUNT(*) FROM audit_log WHERE "
                            "event_type = 'RETENTION_RUN'").fetchone()[0]
        self.assertEqual(runs, 2)
