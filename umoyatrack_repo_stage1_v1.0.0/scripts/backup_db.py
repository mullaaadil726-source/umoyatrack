"""Back up the UmoyaTrack database and verify the copy (UP-01: daily backup).

Usage:
    python scripts/backup_db.py data/umoyatrack.db backups
    python scripts/backup_db.py data/umoyatrack.db backups --keep 30

Uses the SQLite online backup, so it is safe while the app is running.
Run it every day (for example from cron on the Ubuntu server).
"""
import argparse
import sqlite3
import sys
from datetime import datetime
from pathlib import Path


def backup(db_path: Path, backup_dir: Path) -> Path:
    """Copy db_path into backup_dir with a time-stamped name; return it."""
    backup_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    target = backup_dir / f"umoyatrack_{stamp}.db"
    source = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    destination = sqlite3.connect(target)
    try:
        source.backup(destination)
    finally:
        destination.close()
        source.close()
    return target


def verify(path: Path) -> str:
    """Return the result of PRAGMA integrity_check for the file at path."""
    connection = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        return connection.execute("PRAGMA integrity_check").fetchone()[0]
    finally:
        connection.close()


def prune(backup_dir: Path, keep: int) -> list:
    """Delete the oldest backups so that at most `keep` remain."""
    files = sorted(backup_dir.glob("umoyatrack_*.db"))
    removed = files[:-keep] if keep > 0 else []
    for old in removed:
        old.unlink()
    return removed


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("backup_dir", type=Path)
    parser.add_argument("--keep", type=int, default=30,
                        help="number of backups to keep (default 30)")
    args = parser.parse_args()

    target = backup(args.database, args.backup_dir)
    result = verify(target)
    size = target.stat().st_size
    print(f"Backup created: {target} ({size} bytes)")
    print(f"Integrity check of backup: {result}")
    if result != "ok":
        sys.exit(1)
    removed = prune(args.backup_dir, args.keep)
    print(f"Old backups removed: {len(removed)}")


if __name__ == "__main__":
    main()
