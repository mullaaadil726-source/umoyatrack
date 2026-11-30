# Installation and Deployment Guide: UmoyaTrack v1.1.0

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Saturday 21 November 2026 (Day 10) |
| Note | Deployment is described and checked on a development machine; no production roll-out is part of this simulation. |

## 1. Requirements

| Item | Needed |
|---|---|
| Server | Ubuntu Server 24.04 LTS (2 CPU cores, 2 GB RAM and 10 GB disk are plenty for about 2,400 waybills a month) |
| Software | Python 3.10 or newer, pip, Git; Nginx and Gunicorn for production |
| Clients | Any current browser (Chrome on Windows 11 PCs and Android phones) |

## 2. Install (development or test)

```
git clone https://github.com/mullaaadil726-source/umoyatrack.git
cd umoyatrack
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/init_db.py data/umoyatrack.db
python scripts/check_db.py data/umoyatrack.db            # every line must show PASS
python scripts/set_password.py data/umoyatrack.db admin  # repeat for each user
export UMOYATRACK_SECRET="$(python -c 'import secrets;print(secrets.token_hex(32))')"
python run.py
```

## 3. Production set-up (proposed; confirm with Pieter in IT)

1. Create a user `umoyatrack` and clone the release tag: `git clone --branch v1.1.0 <repo> /opt/umoyatrack`.
2. Install Gunicorn in the virtual environment and run it as a service:
   `gunicorn --workers 1 --bind 127.0.0.1:8000 "app:create_app()"` (one worker, because SQLite allows one writer and the tracking limit is kept in memory).
3. Put Nginx in front with an HTTPS certificate; pass requests to port 8000.
4. Set the environment: `UMOYATRACK_SECRET` (long random text), `UMOYATRACK_HTTPS=1`, `UMOYATRACK_DB=/opt/umoyatrack/data/umoyatrack.db`.
5. Make the data and backups folders readable only by the service user (`chmod 700`).
6. Add the cron jobs:

```
0 2 * * *  /opt/umoyatrack/.venv/bin/python /opt/umoyatrack/scripts/backup_db.py /opt/umoyatrack/data/umoyatrack.db /opt/umoyatrack/backups
0 3 1 * *  /opt/umoyatrack/.venv/bin/python /opt/umoyatrack/scripts/retention.py /opt/umoyatrack/data/umoyatrack.db /opt/umoyatrack/backups
```

7. Copy the backups to another location (encrypted), as in the backup plan.

## 4. Check the installation

| Check | Expected |
|---|---|
| `python -m unittest discover -s tests -t .` | 68 tests OK |
| Open `/track` | Tracking page |
| Log in as admin, open Status summary | 12 parcels on the sample data |
| `python scripts/backup_db.py ...` | "Integrity check of backup: ok" |

## 5. Upgrade and rollback

Upgrade: backup, `git fetch --tags`, `git checkout vX.Y.Z`, restart. Rollback: check out the previous tag and restart; restore the backup only if data was damaged (restore steps in the Day 4 backup plan).

## 6. Environment settings

| Setting | Purpose | Default |
|---|---|---|
| `UMOYATRACK_SECRET` | Session signing key | Random per start (sessions end on restart) |
| `UMOYATRACK_DB` | Database file | `data/umoyatrack.db` |
| `UMOYATRACK_LOG` | Log file | `logs/umoyatrack.log` |
| `UMOYATRACK_HTTPS` | Set to 1 to mark cookies Secure | off |
