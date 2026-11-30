# UmoyaTrack

Web-based parcel tracking and billing system for Umoya Express Couriers (Pty) Ltd. Capstone project, Work Module 4 (251201-005-00-WM-04). Version 1.1.0.

**Public repository:** https://github.com/mullaaadil726-source/umoyatrack *(check that this matches the repository you created)*

## Features

Login with roles (ADMIN, CLERK, DRIVER); waybill capture with generated numbers and fee preview; driver status updates with the two-attempt return rule; public tracking with no personal data; status summary and revenue reports with CSV; user and customer administration; audit and service logs; backup, integrity check and retention scripts.

## Stack

Python 3.10+, Flask 3, SQLite 3, Git.

## Quick start (Windows or Linux)

```
python -m venv .venv
.venv\Scripts\activate          (Linux: source .venv/bin/activate)
pip install -r requirements.txt
python scripts/init_db.py data/umoyatrack.db
python scripts/set_password.py data/umoyatrack.db admin     (also clerk01, driver_d01, driver_d02, driver_d03)
set UMOYATRACK_SECRET=<long random text>                    (Linux: export ...)
python run.py
```

Open http://127.0.0.1:5000. Staff log in at `/login`; customers use `/track`.

## Tests

```
python -m unittest discover -s tests -t .
```

68 tests, all passing at v1.1.0.

## Project layout

```
app/                 application (web, services, repositories, legacy fees.py, templates, static)
db/                  schema.sql, seed.sql, queries.sql
scripts/             init_db, set_password, backup_db, check_db, retention, demo_constraints
tests/               unit and web tests
docs/day01 ... day12 project documents by day (policy UP-02)
CHANGELOG.md  RELEASE_NOTES.md
```

## Documents

`docs/day01` initiation, `day02` requirements, `day03` database, `day04` process and architecture, `day05` UI design, `day06` development notes, `day07` tracking and reports, `day08` testing and security, `day09` change request CR-001, `day10` deployment and professional practice, `day11` portfolio index, `day12` demo and final declaration.

## Branches (policy UP-04)

`main` (releases only), `develop`, `feature/<id>-<name>`, `hotfix/<id>-<name>`. Commit messages use `type(scope): summary`. Every merge is a reviewed pull request. Releases are tagged (`v1.0.0`, `v1.1.0`).

## Security notes

No passwords or keys are stored in the code. The secret key comes from `UMOYATRACK_SECRET`. The database file and backups are never committed.

## Author

Aadil Mulla (student no. 20251318). Simulated assessment project; all company data and people are fictional.
