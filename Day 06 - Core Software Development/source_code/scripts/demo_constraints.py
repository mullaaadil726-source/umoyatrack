"""Show that the database rejects invalid data (design evidence).

Usage:
    python scripts/demo_constraints.py data/umoyatrack.db

Every statement below is expected to FAIL. Each one runs inside a
transaction that is rolled back, so the database is not changed.
"""
import argparse
import sqlite3
from pathlib import Path

WAYBILL_COLUMNS = (
    "waybill_number, customer_id, recipient_id, destination_town, "
    "zone_code, service_code, actual_kg, length_cm, width_cm, height_cm, "
    "fee_cents, created_by, created_at"
)
WAYBILL_INSERT = f"INSERT INTO waybills ({WAYBILL_COLUMNS}) VALUES "
USER_INSERT = (
    "INSERT INTO users (username, password_hash, full_name, role, "
    "created_at) VALUES "
)
WHEN = "'2026-11-03 09:00:00'"

TESTS = [
    ("T1 duplicate waybill number",
     WAYBILL_INSERT + "('UMY-000001', 'C001', 1, 'Durban', 'LOCAL', "
     f"'ECONOMY', 1.0, 10, 10, 10, 7475, 2, {WHEN})"),
    ("T2 parcel over 30 kg",
     WAYBILL_INSERT + "('UMY-000099', 'C001', 1, 'Durban', 'LOCAL', "
     f"'ECONOMY', 31.0, 10, 10, 10, 7475, 2, {WHEN})"),
    ("T3 unknown customer",
     WAYBILL_INSERT + "('UMY-000098', 'C999', 1, 'Durban', 'LOCAL', "
     f"'ECONOMY', 1.0, 10, 10, 10, 7475, 2, {WHEN})"),
    ("T4 invalid user role",
     USER_INSERT + f"('boss', '!NOT_SET', 'Boss', 'MANAGER', {WHEN})"),
    ("T5 driver user without a driver record",
     USER_INSERT + f"('driver_x', '!NOT_SET', 'Driver X', 'DRIVER', {WHEN})"),
    ("T6 unknown status in history",
     "INSERT INTO status_history (waybill_id, old_status, new_status, "
     f"changed_at) VALUES (1, 'DELIVERED', 'LOST', {WHEN})"),
    ("T7 zero weight",
     WAYBILL_INSERT + "('UMY-000097', 'C001', 1, 'Durban', 'LOCAL', "
     f"'ECONOMY', 0, 10, 10, 10, 7475, 2, {WHEN})"),
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    args = parser.parse_args()

    connection = sqlite3.connect(args.database, isolation_level=None)
    connection.execute("PRAGMA foreign_keys = ON")
    count_sql = "SELECT COUNT(*) FROM waybills"
    before = connection.execute(count_sql).fetchone()[0]
    for name, statement in TESTS:
        connection.execute("BEGIN")
        try:
            connection.execute(statement)
            print(f"[NOT REJECTED] {name}")
        except sqlite3.Error as error:
            reason = " ".join(str(error).split())
            print(f"[REJECTED] {name}: {reason}")
        finally:
            connection.execute("ROLLBACK")
    after = connection.execute(count_sql).fetchone()[0]
    print(f"Waybills before: {before}, after: {after}")
    connection.close()


if __name__ == "__main__":
    main()
