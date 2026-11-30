"""Unit tests for the service layer (UP-03: one test per function)."""
import unittest
from unittest import mock

from app import repositories as repo
from app.services import (auth, fees_adapter, reports, status, tracking,
                          users, waybills)
from app.services.errors import RuleError, ValidationError
from tests.helpers import GOOD_FORM, AppTestCase, TEST_PASSWORD


class AuthServiceTests(AppTestCase):
    def test_hash_password_is_salted(self):
        self.assertNotEqual(auth.hash_password("abcdefgh"),
                            auth.hash_password("abcdefgh"))

    def test_check_new_password_rejects_short(self):
        with self.assertRaises(ValidationError):
            auth.check_new_password("short")
        auth.check_new_password("long-enough-1")

    def test_login_success_and_failure(self):
        conn = self.conn()
        user = auth.login(conn, "clerk01", TEST_PASSWORD)
        self.assertEqual(user["role"], "CLERK")
        with self.assertRaises(RuleError):
            auth.login(conn, "clerk01", "wrong")
        with self.assertRaises(RuleError):
            auth.login(conn, "nobody", "x")

    def test_unset_password_cannot_log_in(self):
        conn = self.conn()
        conn.execute("UPDATE users SET password_hash = '!NOT_SET' "
                     "WHERE username = 'clerk01'")
        with self.assertRaises(RuleError):
            auth.login(conn, "clerk01", "!NOT_SET")

    def test_lock_after_five_failures(self):
        conn = self.conn()
        for _ in range(5):
            with self.assertRaises(RuleError):
                auth.login(conn, "clerk01", "bad")
        with self.assertRaises(RuleError) as ctx:
            auth.login(conn, "clerk01", TEST_PASSWORD)
        self.assertIn("locked", str(ctx.exception))

    def test_lock_expires(self):
        conn = self.conn()
        for _ in range(5):
            with self.assertRaises(RuleError):
                auth.login(conn, "clerk01", "bad")
        with mock.patch("app.services.clock.now",
                        return_value="2999-01-01 00:00:00"):
            self.assertEqual(
                auth.login(conn, "clerk01", TEST_PASSWORD)["username"],
                "clerk01")


class FeeAdapterTests(unittest.TestCase):
    def test_quote_returns_cents(self):
        cents, band = fees_adapter.quote(3.0, "REGIONAL", "EXPRESS",
                                         (10, 10, 10))
        self.assertEqual((cents, band), (20125, "B"))

    def test_quote_reports_module_failure(self):
        with self.assertRaises(fees_adapter.FeeError):
            fees_adapter.quote(31.0, "LOCAL", "ECONOMY")


class WaybillServiceTests(AppTestCase):
    def test_validate_accepts_good_form(self):
        self.assertEqual(waybills.validate(self.conn(), GOOD_FORM)["kg"], 3.5)

    def test_validate_collects_errors(self):
        bad = dict(GOOD_FORM, kg="31", town="", zone="MOON")
        with self.assertRaises(ValidationError) as ctx:
            waybills.validate(self.conn(), bad)
        self.assertEqual(set(ctx.exception.errors), {"kg", "town", "zone"})

    def test_validate_refuses_over_30kg(self):
        with self.assertRaises(ValidationError):
            waybills.validate(self.conn(), dict(GOOD_FORM, kg="30.1"))

    def test_preview_fee(self):
        clean = waybills.validate(self.conn(), GOOD_FORM)
        self.assertGreater(waybills.preview_fee(clean)[0], 0)

    def test_create_waybill_numbers_are_unique_and_sequential(self):
        conn = self.conn()
        user = self.user("clerk01")
        first = waybills.create_waybill(conn, user, GOOD_FORM)
        second = waybills.create_waybill(conn, user, GOOD_FORM)
        self.assertEqual((first, second), ("UMY-000013", "UMY-000014"))
        row = repo.get_waybill(conn, first)
        self.assertEqual(row["current_status"], "REGISTERED")
        self.assertEqual(len(repo.history_for(conn, row["waybill_id"])), 1)

    def test_create_waybill_rolls_back_on_error(self):
        conn = self.conn()
        with self.assertRaises(ValidationError):
            waybills.create_waybill(conn, self.user("clerk01"),
                                    dict(GOOD_FORM, kg="0"))
        self.assertEqual(repo.next_sequence(conn), 13)

    def test_assign_driver(self):
        conn = self.conn()
        number = waybills.create_waybill(conn, self.user("clerk01"),
                                         GOOD_FORM)
        waybills.assign_driver(conn, self.user("clerk01"), number, "D02")
        self.assertEqual(repo.get_waybill(conn, number)["driver_id"], "D02")
        with self.assertRaises(RuleError):
            waybills.assign_driver(conn, self.user("clerk01"),
                                   "UMY-000001", "D02")


class StatusServiceTests(AppTestCase):
    def setUp(self):
        super().setUp()
        self.conn_ = self.conn()
        self.driver = self.user("driver_d03")
        # UMY-000008 is OUT_FOR_DELIVERY and belongs to D03.

    def test_allowed_next(self):
        self.assertEqual(status.allowed_next("OUT_FOR_DELIVERY"),
                         ["DELIVERED", "FAILED_ATTEMPT"])
        self.assertEqual(status.allowed_next("DELIVERED"), [])

    def test_forward_change_and_final(self):
        status.change_status(self.conn_, self.driver, "UMY-000008",
                             "DELIVERED")
        self.assertEqual(
            repo.get_waybill(self.conn_, "UMY-000008")["current_status"],
            "DELIVERED")
        with self.assertRaises(RuleError):
            status.change_status(self.conn_, self.driver, "UMY-000008",
                                 "FAILED_ATTEMPT")

    def test_backwards_and_skipping_refused(self):
        with self.assertRaises(RuleError):
            status.change_status(self.conn_, self.driver, "UMY-000008",
                                 "COLLECTED")
        with self.assertRaises(RuleError):
            status.change_status(self.conn_, self.driver, "UMY-000006",
                                 "DELIVERED")

    def test_other_drivers_parcel_refused(self):
        with self.assertRaises(RuleError):
            status.change_status(self.conn_, self.user("driver_d01"),
                                 "UMY-000008", "DELIVERED")

    def test_clerk_cannot_change_status(self):
        with self.assertRaises(RuleError):
            status.change_status(self.conn_, self.user("clerk01"),
                                 "UMY-000008", "DELIVERED")

    def test_two_failed_attempts_return_to_sender(self):
        c, d = self.conn_, self.driver
        self.assertEqual(
            status.change_status(c, d, "UMY-000008", "FAILED_ATTEMPT"),
            "FAILED_ATTEMPT")
        status.change_status(c, d, "UMY-000008", "OUT_FOR_DELIVERY")
        self.assertEqual(
            status.change_status(c, d, "UMY-000008", "FAILED_ATTEMPT"),
            "RETURNED_TO_SENDER")
        row = repo.get_waybill(c, "UMY-000008")
        self.assertEqual(row["current_status"], "RETURNED_TO_SENDER")
        last = repo.history_for(c, row["waybill_id"])[-1]
        self.assertEqual(last["who"], "system")


class TrackingServiceTests(AppTestCase):
    def test_look_up_known_and_unknown(self):
        conn = self.conn()
        found = tracking.look_up(conn, "umy-000004")
        self.assertEqual(found["status"], "RETURNED_TO_SENDER")
        self.assertIsNone(tracking.look_up(conn, "UMY-999999"))
        self.assertIsNone(tracking.look_up(conn, "1; DROP TABLE users"))

    def test_look_up_has_no_personal_data(self):
        found = tracking.look_up(self.conn(), "UMY-000004")
        text = str(found)
        for row in self.conn().execute("SELECT full_name FROM recipients"):
            self.assertNotIn(row[0], text)

    def test_rate_limit(self):
        for i in range(3):
            self.assertFalse(tracking.too_many_requests("x", 3, now=100 + i))
        self.assertTrue(tracking.too_many_requests("x", 3, now=104))
        self.assertFalse(tracking.too_many_requests("x", 3, now=500))


class ReportServiceTests(AppTestCase):
    def test_status_summary(self):
        data = reports.status_summary(self.conn())
        self.assertEqual(data["total"], 12)
        self.assertEqual(dict(data["rows"])["DELIVERED"], 5)

    def test_revenue_total_matches_seed(self):
        data = reports.revenue(self.conn(), "2026-11")
        self.assertEqual(data["total_cents"], 327750)
        self.assertEqual(data["count"], 12)

    def test_revenue_rejects_bad_month(self):
        with self.assertRaises(ValidationError):
            reports.revenue(self.conn(), "Nov 2026")

    def test_revenue_csv(self):
        text = reports.revenue_csv(reports.revenue(self.conn(), "2026-11"))
        self.assertIn("TOTAL,,12,3277.50", text.replace("\r", ""))


class UserServiceTests(AppTestCase):
    def test_create_user_and_duplicate(self):
        conn, admin = self.conn(), self.user("admin")
        form = {"username": "Newclerk", "full_name": "New Clerk",
                "role": "CLERK", "password": "long-enough-1"}
        users.create_user(conn, admin, form)
        self.assertIsNotNone(repo.get_user_by_username(conn, "newclerk"))
        with self.assertRaises(ValidationError):
            users.create_user(conn, admin, form)

    def test_driver_needs_driver_record(self):
        with self.assertRaises(ValidationError):
            users.create_user(self.conn(), self.user("admin"), {
                "username": "x1", "full_name": "X", "role": "DRIVER",
                "password": "long-enough-1"})

    def test_reset_password_and_deactivate(self):
        conn, admin = self.conn(), self.user("admin")
        clerk = self.user("clerk01")
        users.reset_password(conn, admin, clerk["user_id"], "another-pass-9")
        auth.login(conn, "clerk01", "another-pass-9")
        users.set_active(conn, admin, clerk["user_id"], False)
        with self.assertRaises(RuleError):
            auth.login(conn, "clerk01", "another-pass-9")
        with self.assertRaises(RuleError):
            users.set_active(conn, admin, admin["user_id"], False)


if __name__ == "__main__":
    unittest.main()


class CustomerAndReportDateTests(AppTestCase):
    def test_add_and_edit_customer(self):
        from app.services import customers
        conn, admin = self.conn(), self.user("admin")
        new_id = customers.add_customer(conn, admin, {
            "company": "New Co", "contact": "A B", "phone": "031 555 0199",
            "town": "Durban"})
        self.assertEqual(new_id, "C006")
        customers.edit_customer(conn, admin, "C006", {
            "company": "New Co Ltd", "contact": "A B",
            "phone": "031 555 0199", "town": "Durban"})
        self.assertEqual(repo.get_customer(conn, "C006")["company_name"],
                         "New Co Ltd")
        with self.assertRaises(ValidationError):
            customers.add_customer(conn, admin, {"company": ""})
        with self.assertRaises(RuleError):
            customers.edit_customer(conn, admin, "C099", GOOD_FORM)

    def test_status_summary_as_of_date(self):
        conn = self.conn()
        today = reports.status_summary(conn, "2030-01-01")
        self.assertEqual(today["total"], 12)
        self.assertEqual(reports.status_summary(conn, "2000-01-01")["total"],
                         0)
        with self.assertRaises(ValidationError):
            reports.status_summary(conn, "yesterday")
        self.assertIn("TOTAL,12", reports.status_csv(today).replace("\r", ""))
