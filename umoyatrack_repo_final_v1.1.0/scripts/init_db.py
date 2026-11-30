"""Create the UmoyaTrack SQLite database from schema.sql and seed.sql.

Usage:
    python scripts/init_db.py data/umoyatrack.db
    python scripts/init_db.py data/umoyatrack.db --force  # replace a file

The database file is never committed to Git (see .gitignore).
"""
import argparse
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "db" / "schema.sql"
SEED = ROOT / "db" / "seed.sql"


def build_database(db_path: Path, force: bool = False) -> None:
    """Create db_path using the schema and seed files."""
    if db_path.exists():
        if not force:
            sys.exit(f"{db_path} already exists. Use --force to replace it.")
        db_path.unlink()
    db_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(db_path)
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(SCHEMA.read_text(encoding="utf-8"))
        connection.executescript(SEED.read_text(encoding="utf-8"))
        connection.commit()
    finally:
        connection.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path,
                        help="path of the database file")
    parser.add_argument("--force", action="store_true",
                        help="replace the file if it already exists")
    args = parser.parse_args()
    build_database(args.database, args.force)
    print(f"Created {args.database}")


if __name__ == "__main__":
    main()
