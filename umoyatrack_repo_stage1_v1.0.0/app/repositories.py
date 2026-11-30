"""Data access layer: every SQL statement lives here and is parameterised."""

WAYBILL_SELECT = """
SELECT w.*, c.company_name, r.full_name AS recipient_name,
       r.phone AS recipient_phone, r.address AS recipient_address,
       d.driver_name
  FROM waybills w
  JOIN customers c ON c.customer_id = w.customer_id
  JOIN recipients r ON r.recipient_id = w.recipient_id
  LEFT JOIN drivers d ON d.driver_id = w.driver_id
"""


# ---- users ----------------------------------------------------------
def get_user_by_username(conn, username):
    return conn.execute(
        "SELECT * FROM users WHERE username = ?", (username,)).fetchone()


def get_user(conn, user_id):
    return conn.execute(
        "SELECT * FROM users WHERE user_id = ?", (user_id,)).fetchone()


def list_users(conn):
    return conn.execute(
        "SELECT * FROM users ORDER BY user_id").fetchall()


def set_login_state(conn, user_id, failed, locked_until):
    conn.execute(
        "UPDATE users SET failed_logins = ?, locked_until = ? "
        "WHERE user_id = ?", (failed, locked_until, user_id))


def insert_user(conn, username, password_hash, full_name, role,
                driver_id, created_at):
    cur = conn.execute(
        "INSERT INTO users (username, password_hash, full_name, role, "
        "driver_id, created_at) VALUES (?, ?, ?, ?, ?, ?)",
        (username, password_hash, full_name, role, driver_id, created_at))
    return cur.lastrowid


def set_password_hash(conn, user_id, password_hash):
    conn.execute(
        "UPDATE users SET password_hash = ?, failed_logins = 0, "
        "locked_until = NULL WHERE user_id = ?", (password_hash, user_id))


def set_user_active(conn, user_id, active):
    conn.execute("UPDATE users SET is_active = ? WHERE user_id = ?",
                 (1 if active else 0, user_id))


# ---- reference data -------------------------------------------------
def list_customers(conn):
    return conn.execute(
        "SELECT * FROM customers ORDER BY customer_id").fetchall()


def get_customer(conn, customer_id):
    return conn.execute("SELECT * FROM customers WHERE customer_id = ?",
                        (customer_id,)).fetchone()


def list_drivers(conn):
    return conn.execute(
        "SELECT * FROM drivers WHERE is_active = 1 "
        "ORDER BY driver_id").fetchall()


def list_statuses(conn):
    return conn.execute(
        "SELECT * FROM statuses ORDER BY sort_order").fetchall()


# ---- waybills -------------------------------------------------------
def next_sequence(conn, name="WAYBILL"):
    conn.execute(
        "UPDATE waybill_sequence SET last_value = last_value + 1 "
        "WHERE seq_name = ?", (name,))
    row = conn.execute(
        "SELECT last_value FROM waybill_sequence WHERE seq_name = ?",
        (name,)).fetchone()
    return row["last_value"]


def insert_recipient(conn, name, phone, address):
    cur = conn.execute(
        "INSERT INTO recipients (full_name, phone, address) "
        "VALUES (?, ?, ?)", (name, phone, address))
    return cur.lastrowid


def insert_waybill(conn, values):
    cur = conn.execute(
        "INSERT INTO waybills (waybill_number, customer_id, recipient_id, "
        "destination_town, zone_code, service_code, actual_kg, length_cm, "
        "width_cm, height_cm, band_code, fee_cents, created_by, created_at)"
        " VALUES (:number, :customer_id, :recipient_id, :town, :zone, "
        ":service, :kg, :length, :width, :height, :band, :fee_cents, "
        ":created_by, :created_at)", values)
    return cur.lastrowid


def insert_history(conn, waybill_id, old, new, user_id, when, note=None):
    conn.execute(
        "INSERT INTO status_history (waybill_id, old_status, new_status, "
        "changed_by, changed_at, note) VALUES (?, ?, ?, ?, ?, ?)",
        (waybill_id, old, new, user_id, when, note))


def get_waybill(conn, number):
    return conn.execute(WAYBILL_SELECT + " WHERE w.waybill_number = ?",
                        (number,)).fetchone()


def search_waybills(conn, number="", customer="", status="", month=""):
    sql = WAYBILL_SELECT + " WHERE 1 = 1"
    args = []
    if number:
        sql += " AND w.waybill_number LIKE ?"
        args.append("%" + number + "%")
    if customer:
        sql += " AND w.customer_id = ?"
        args.append(customer)
    if status:
        sql += " AND w.current_status = ?"
        args.append(status)
    if month:
        sql += " AND substr(w.created_at, 1, 7) = ?"
        args.append(month)
    return conn.execute(sql + " ORDER BY w.waybill_id", args).fetchall()


def driver_waybills(conn, driver_id):
    return conn.execute(
        WAYBILL_SELECT + " WHERE w.driver_id = ? ORDER BY w.waybill_id",
        (driver_id,)).fetchall()


def set_waybill_driver(conn, waybill_id, driver_id):
    conn.execute("UPDATE waybills SET driver_id = ? WHERE waybill_id = ?",
                 (driver_id, waybill_id))


def history_for(conn, waybill_id):
    return conn.execute(
        "SELECT h.*, COALESCE(u.username, 'system') AS who "
        "FROM status_history h LEFT JOIN users u ON u.user_id = h.changed_by"
        " WHERE h.waybill_id = ? ORDER BY h.history_id",
        (waybill_id,)).fetchall()


def count_status_rows(conn, waybill_id, status):
    return conn.execute(
        "SELECT COUNT(*) FROM status_history WHERE waybill_id = ? "
        "AND new_status = ?", (waybill_id, status)).fetchone()[0]


# ---- tracking and reports -------------------------------------------
def tracking_rows(conn, number):
    return conn.execute(
        "SELECT status, history_status, changed_at FROM v_public_tracking "
        "WHERE waybill_number = ? ORDER BY changed_at, history_status",
        (number,)).fetchall()


def status_counts(conn):
    return conn.execute(
        "SELECT s.status_code, COUNT(w.waybill_id) AS n FROM statuses s "
        "LEFT JOIN waybills w ON w.current_status = s.status_code "
        "GROUP BY s.status_code, s.sort_order ORDER BY s.sort_order"
    ).fetchall()


def status_counts_as_of(conn, cutoff):
    """Parcels per status as they stood at the cutoff date-time."""
    return conn.execute(
        "SELECT s.status_code, COUNT(x.waybill_id) AS n FROM statuses s "
        "LEFT JOIN (SELECT h.waybill_id, h.new_status FROM status_history h"
        " WHERE h.history_id = (SELECT MAX(h2.history_id) FROM "
        "status_history h2 WHERE h2.waybill_id = h.waybill_id "
        "AND h2.changed_at <= ?)) x ON x.new_status = s.status_code "
        "GROUP BY s.status_code, s.sort_order ORDER BY s.sort_order",
        (cutoff,)).fetchall()


def next_customer_id(conn):
    row = conn.execute("SELECT MAX(customer_id) FROM customers").fetchone()
    return "C%03d" % (int(row[0][1:]) + 1 if row[0] else 1)


def insert_customer(conn, customer_id, company, contact, phone, town):
    conn.execute(
        "INSERT INTO customers (customer_id, company_name, contact_person,"
        " phone, town) VALUES (?, ?, ?, ?, ?)",
        (customer_id, company, contact, phone, town))


def update_customer(conn, customer_id, company, contact, phone, town):
    conn.execute(
        "UPDATE customers SET company_name = ?, contact_person = ?, "
        "phone = ?, town = ? WHERE customer_id = ?",
        (company, contact, phone, town, customer_id))


def revenue_by_customer(conn, month):
    return conn.execute(
        "SELECT customer_id, company_name, waybill_count, "
        "CAST(ROUND(revenue_rand * 100) AS INTEGER) AS revenue_cents "
        "FROM v_revenue_by_customer_month WHERE month = ? "
        "ORDER BY customer_id", (month,)).fetchall()


# ---- audit ----------------------------------------------------------
def insert_audit(conn, when, user_id, event_type, details):
    conn.execute(
        "INSERT INTO audit_log (event_time, user_id, event_type, details) "
        "VALUES (?, ?, ?, ?)", (when, user_id, event_type, details))
