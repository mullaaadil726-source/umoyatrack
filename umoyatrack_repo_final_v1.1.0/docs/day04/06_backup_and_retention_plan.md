# Backup and Retention Plan: UmoyaTrack

| Field | Detail |
|---|---|
| Project | UmoyaTrack |
| Author | Aadil Mulla |
| Date | Sunday 15 November 2026 (Day 4) |
| Policy basis | UP-01 Data Protection and Privacy: daily backup; waybill records kept five years (SARS), then personal details anonymised; POPIA |

Items marked **Assumed** are not in the brief and must be agreed with Pieter and Thandeka.

## 1. What is protected

| Data | Where | Contains personal data | Importance |
|---|---|---|---|
| Waybills, fees, status history | SQLite database | Recipients (in `recipients`) | Critical: billing and tracking |
| Customers, drivers, users | SQLite database | Yes: contact details, password hashes | High |
| Audit log | `audit_log` table and log files | User names | Medium |
| Application code and documents | GitHub | No | High (recoverable from Git) |
| Backups | Backups folder and off-server copy | Yes, same as the database | Critical |

## 2. Backup plan

| Item | Plan |
|---|---|
| Method | SQLite online backup (`scripts/backup_db.py`), safe while the application is running |
| Frequency | Every day at 02:00 by cron (UP-01) |
| Verification | Each backup is checked with `PRAGMA integrity_check`; the script stops with an error if the result is not `ok` |
| Naming | `umoyatrack_YYYY-MM-DD_HHMMSS.db` |
| Retention of backups | Latest 30 daily backups are kept (the script's default). **Assumed:** also keep 12 weekly and 12 monthly copies by copying one file a week and a month into separate folders, so the oldest backup is 12 months old |
| Location | A backups folder on the server, plus a copy to another location **(assumed:** another server or encrypted cloud storage, agreed with IT) |
| Protection | Backups hold personal data, so access is limited to ADMIN and IT; files are not world-readable; the off-server copy is encrypted |
| Cron entry | `0 2 * * * python /opt/umoyatrack/scripts/backup_db.py /opt/umoyatrack/data/umoyatrack.db /opt/umoyatrack/backups` |
| Database file in Git | Never committed (UP-04); `.gitignore` blocks `*.db` and `backups/` |

## 3. Recovery objectives (assumed)

| Objective | Target | Reason |
|---|---|---|
| Recovery point (most data we can lose) | 24 hours | Daily backup |
| Recovery time (how long to restore) | 4 hours | The restore procedure is five short steps |

## 4. Restore procedure

1. Stop the application.
2. Copy the current database aside; never overwrite it.
3. Copy the chosen backup to `data/umoyatrack.db`.
4. Run `python scripts/check_db.py data/umoyatrack.db`; every check must show PASS.
5. Start the application and check a few waybills.

A restore was tested on Day 3: the restored copy had identical row counts, identical waybill numbers, fees and statuses, and passed all checks. **Plan:** repeat a restore test once a month and record the date and the result.

## 5. Retention plan

| Data | Keep for | Then | Basis |
|---|---|---|---|
| Waybills, fees, status history | 5 years from the waybill date | Anonymise the recipient's personal details; keep the waybill, fee and status for statistics | UP-01 (SARS five years) |
| Recipients (`recipients`) | 5 years from the related waybill | Replace name, phone and address with `ANONYMISED`; set `anonymised_at` | UP-01, POPIA |
| Customers (`customers`) | While the customer is active, and 5 years after the last waybill | Anonymise the contact person and phone; keep the company name for the financial records | UP-01 (**assumed** for customers) |
| Users | While the person works at Umoya | Deactivate (never delete, because history rows refer to them); anonymise the full name 5 years after leaving | UP-01 (**assumed**) |
| Audit log | 12 months **(assumed)** | Delete older rows | Security review needs; keeps personal data to a minimum |
| Backups | 30 daily, 12 weekly, 12 monthly **(assumed)** | Delete the oldest | Backups older than 12 months expire, so anonymised data does not live on in old copies |
| Public tracking page | No personal data held | Not applicable | FR-22, BR-11 |

## 6. Retention routine

- **What it does:** finds recipients linked only to waybills older than five years whose `anonymised_at` is empty (query Q10 in `db/queries.sql`), replaces name, phone and address with `ANONYMISED`, and sets `anonymised_at`.
- **When:** run monthly from cron by the service layer (FR-28, built on Day 10).
- **Safety:** it takes a backup first, changes only personal details, never deletes waybills, and writes a line to the audit log with the number of rows changed.
- **Test:** unit test with a waybill dated more than five years ago and one dated less than five years ago (AC-14.1 and AC-14.2).

## 7. Responsibilities

| Who | Duty |
|---|---|
| ADMIN / IT (Pieter) | Keep the cron jobs running; check the backup result each day; test a restore each month |
| Operations Manager (Thandeka) | Owns the retention rules; approves any change to them |
| Developer (Aadil) | Writes and tests the scripts and routines; documents the procedure |

## 8. POPIA and policy check

- Personal information is kept only as long as needed for delivery, billing and legal retention (UP-01).
- Access to backups is limited to people who need it.
- No passwords are stored in plain text, so backups hold salted hashes only (UP-03).
- A data subject's details are removed from active data after five years and from backups when the old backups expire.
