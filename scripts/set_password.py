"""Set a user's password (stores a salted hash only).

Usage:
    python scripts/set_password.py data/umoyatrack.db admin
The password is typed at a hidden prompt, so it never appears in the shell
history or in the code (policy UP-03).
"""
import getpass
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.services.auth import check_new_password, hash_password  # noqa: E402


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    db_path, username = sys.argv[1], sys.argv[2]
    password = getpass.getpass("New password for %s: " % username)
    check_new_password(password)
    conn = sqlite3.connect(db_path)
    cur = conn.execute(
        "UPDATE users SET password_hash = ?, failed_logins = 0, "
        "locked_until = NULL WHERE username = ?",
        (hash_password(password), username))
    conn.commit()
    conn.close()
    if cur.rowcount != 1:
        sys.exit("No such user: %s" % username)
    print("Password set for %s." % username)


if __name__ == "__main__":
    main()
