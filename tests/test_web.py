"""Tests through the web layer: access control, CSRF and pages."""
from tests.helpers import GOOD_FORM, AppTestCase, TEST_PASSWORD


class AccessTests(AppTestCase):
    def test_login_required(self):
        for url in ("/waybills/", "/waybills/new", "/reports/status",
                    "/admin/users", "/driver/"):
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 302, url)
            self.assertIn("/login", resp.headers["Location"])

    def test_wrong_role_refused(self):
        self.login("clerk01")
        self.assertEqual(self.client.get("/reports/status").status_code, 403)
        self.assertEqual(self.client.get("/admin/users").status_code, 403)
        self.assertEqual(self.client.get("/driver/").status_code, 403)

    def test_driver_cannot_use_staff_pages(self):
        self.login("driver_d03")
        self.assertEqual(self.client.get("/waybills/new").status_code, 403)
        self.assertEqual(self.client.get("/waybills/").status_code, 403)

    def test_driver_sees_only_own_parcels(self):
        self.login("driver_d03")
        page = self.client.get("/driver/").get_data(as_text=True)
        for number in ("UMY-000003", "UMY-000006", "UMY-000008"):
            self.assertIn(number, page)
        self.assertNotIn("UMY-000001", page)
        self.assertEqual(self.client.get("/driver/UMY-000001").status_code,
                         403)

    def test_tracking_is_public(self):
        self.assertEqual(self.client.get("/track").status_code, 200)

    def test_csrf_required(self):
        self.login("clerk01")
        resp = self.client.post("/waybills/new", data=GOOD_FORM)
        self.assertEqual(resp.status_code, 400)

    def test_login_bad_password_message_is_generic(self):
        resp = self.login("clerk01", "bad")
        self.assertIn("Wrong username or password",
                      resp.get_data(as_text=True))

    def test_logout(self):
        self.login("clerk01")
        self.post("/logout", {})
        self.assertEqual(self.client.get("/waybills/").status_code, 302)


class FlowTests(AppTestCase):
    def test_capture_flow(self):
        self.login("clerk01")
        resp = self.post("/waybills/new", dict(GOOD_FORM, action="calculate"))
        self.assertIn("Save waybill", resp.get_data(as_text=True))
        resp = self.post("/waybills/new", dict(GOOD_FORM, action="save"))
        self.assertEqual(resp.status_code, 302)
        self.assertIn("UMY-000013", resp.headers["Location"])

    def test_capture_shows_errors(self):
        self.login("clerk01")
        resp = self.post("/waybills/new", dict(GOOD_FORM, action="save",
                                                kg="31.5", town=""))
        page = resp.get_data(as_text=True)
        self.assertIn("Parcels over 30 kg are not accepted", page)
        self.assertIn("Enter the destination town", page)

    def test_assign_and_driver_delivers(self):
        self.login("clerk01")
        self.post("/waybills/new", dict(GOOD_FORM, action="save"))
        self.post("/waybills/UMY-000013", {"driver_id": "D01"})
        driver = self.app.test_client()
        self.login("driver_d01", client=driver)
        self.assertIn("UMY-000013",
                      driver.get("/driver/").get_data(as_text=True))
        resp = self.post("/driver/UMY-000013", {"status": "DELIVERED"},
                         client=driver)
        self.assertIn("cannot move", resp.get_data(as_text=True))

    def test_public_tracking_hides_personal_data(self):
        page = self.client.get("/track?wn=UMY-000004").get_data(as_text=True)
        self.assertIn("RETURNED_TO_SENDER", page)
        conn = self.conn()
        for row in conn.execute("SELECT full_name, phone, address "
                                "FROM recipients"):
            for value in row:
                self.assertNotIn(value, page)

    def test_tracking_unknown(self):
        page = self.client.get("/track?wn=UMY-999999").get_data(as_text=True)
        self.assertIn("Not found", page)

    def test_admin_reports(self):
        self.login("admin")
        page = self.client.get("/reports/revenue?month=2026-11")
        self.assertIn("R3,277.50", page.get_data(as_text=True))
        csv = self.client.get("/reports/revenue?month=2026-11&csv=1")
        self.assertEqual(csv.mimetype, "text/csv")
        page = self.client.get("/reports/status").get_data(as_text=True)
        self.assertIn("<strong>12</strong>", page)

    def test_sql_injection_text_is_harmless(self):
        self.login("clerk01")
        resp = self.client.get(
            "/waybills/?number=%27%3B+DROP+TABLE+users%3B--")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(self.client.get("/waybills/").status_code, 200)

    def test_html_is_escaped(self):
        self.login("clerk01")
        form = dict(GOOD_FORM, action="save",
                    recipient_name="<script>alert(1)</script>")
        self.post("/waybills/new", form)
        page = self.client.get("/waybills/UMY-000013").get_data(as_text=True)
        self.assertNotIn("<script>alert(1)</script>", page)
        self.assertIn("&lt;script&gt;", page)


class ExtraPageTests(AppTestCase):
    def test_print_confirmation_and_customers_page(self):
        self.login("admin")
        page = self.client.get("/waybills/UMY-000008/print")
        self.assertIn("Waybill confirmation", page.get_data(as_text=True))
        self.assertEqual(self.client.get("/admin/customers").status_code, 200)
        resp = self.post("/admin/customers", {
            "action": "add", "company": "Web Co", "contact": "X",
            "phone": "1", "town": "Y"})
        self.assertIn("C006", resp.get_data(as_text=True))

    def test_clerk_cannot_open_customers(self):
        self.login("clerk01")
        self.assertEqual(self.client.get("/admin/customers").status_code,
                         403)

    def test_status_csv_and_bad_date(self):
        self.login("admin")
        csv = self.client.get("/reports/status?csv=1&day=2030-01-01")
        self.assertEqual(csv.mimetype, "text/csv")
        page = self.client.get("/reports/status?day=bad").get_data(
            as_text=True)
        self.assertIn("YYYY-MM-DD", page)
