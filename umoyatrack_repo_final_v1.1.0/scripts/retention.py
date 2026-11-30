"""Monthly retention routine: back up first, then anonymise (FR-28).

Usage:
    python scripts/retention.py data/umoyatrack.db backups
"""
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.db import connect  # noqa: E402
from app.services.retention import anonymise_old_recipients  # noqa: E402


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    db_path, backup_dir = sys.argv[1], sys.argv[2]
    subprocess.run([sys.executable, str(ROOT / "scripts" / "backup_db.py"),
                    db_path, backup_dir], check=True)
    conn = connect(db_path)
    try:
        count = anonymise_old_recipients(conn)
    finally:
        conn.close()
    print("Recipients anonymised: %d" % count)


if __name__ == "__main__":
    main()
