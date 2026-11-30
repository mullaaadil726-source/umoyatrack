"""Check the health and consistency of the UmoyaTrack database.

Usage:
    python scripts/check_db.py data/umoyatrack.db

Exit code 0 means every check passed; 1 means at least one check failed.
"""
import argparse
import sqlite3
import sys
from pathlib import Path

DUPLICATES_SQL = (
    "SELECT waybill_number, COUNT(*) FROM waybills "
    "GROUP BY waybill_number HAVING COUNT(*) > 1"
)
STATUS_MISMATCH_SQL = (
    "SELECT w.waybill_number FROM waybills w "
    "WHERE w.current_status <> ("
    "  SELECT h.new_status FROM status_history h "
    "  WHERE h.waybill_id = w.waybill_id "
    "  ORDER BY h.history_id DESC LIMIT 1)"
)
SEQUENCE_SQL = (
    "SELECT last_value FROM waybill_sequence WHERE seq_name = 'WAYBILL'"
)
HIGHEST_SQL = (
    "SELECT COALESCE(MAX(CAST(substr(waybill_number, 5) AS INTEGER)), 0) "
    "FROM waybills"
)


def run_checks(db_path: Path) -> list:
    """Return a list of (check name, passed, detail) tuples."""
    connection = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    results = []
    try:
        row = connection.execute("PRAGMA integrity_check").fetchone()
        results.append(("integrity_check", row[0] == "ok", row[0]))

        broken = connection.execute("PRAGMA foreign_key_check").fetchall()
        detail = "no violations" if not broken else f"{len(broken)} found"
        results.append(("foreign_key_check", not broken, detail))

        duplicates = connection.execute(DUPLICATES_SQL).fetchall()
        detail = "none" if not duplicates else str(duplicates)
        results.append(("duplicate waybill numbers", not duplicates, detail))

        mismatched = connection.execute(STATUS_MISMATCH_SQL).fetchall()
        detail = "all match" if not mismatched else str(mismatched)
        results.append(("current status matches last history row",
                        not mismatched, detail))

        sequence = connection.execute(SEQUENCE_SQL).fetchone()
        highest = connection.execute(HIGHEST_SQL).fetchone()[0]
        last = sequence[0] if sequence else None
        in_step = last is not None and last >= highest
        results.append(("sequence not behind highest number", in_step,
                        f"sequence={last}, highest={highest}"))
    finally:
        connection.close()
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    args = parser.parse_args()
    all_passed = True
    for name, passed, detail in run_checks(args.database):
        print(f"[{'PASS' if passed else 'FAIL'}] {name}: {detail}")
        all_passed = all_passed and passed
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
