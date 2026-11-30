# Database Implementation: UmoyaTrack

## Files

| File | Purpose |
|---|---|
| `db/schema.sql` | Creates all tables, indexes, the trigger and the two views |
| `db/seed.sql` | Loads zones, services, statuses, 5 customers, 3 drivers, 5 users, 12 recipients, the 12 sample waybills (S01 to S12) and their 48 status history rows |
| `db/queries.sql` | Ten example queries (results in `04_sample_queries_and_results.md`) |
| `scripts/init_db.py` | Builds a database file from the schema and seed |
| `scripts/check_db.py` | Integrity and consistency checks |
| `scripts/backup_db.py` | Backup with integrity check and clean-up of old backups |
| `scripts/demo_constraints.py` | Shows that invalid data is rejected |

The database file itself is never committed to Git (UP-04); `.gitignore` blocks `*.db` and the `backups/` folder.

## How to build and check it

```
python scripts/init_db.py data/umoyatrack.db
python scripts/check_db.py data/umoyatrack.db
python scripts/backup_db.py data/umoyatrack.db backups
```

Requires Python 3.10 or later; SQLite is part of Python, so no extra install is needed.

## What the seed data contains

| Data | Rows | Source |
|---|---|---|
| zones | 3 | LOCAL, REGIONAL, NATIONAL (Tariff Policy) |
| services | 2 | ECONOMY, EXPRESS |
| statuses | 7 | Five driver statuses plus REGISTERED and RETURNED_TO_SENDER |
| customers | 5 | C001 to C005 (company pack) |
| drivers | 3 | D01 to D03 (company pack) |
| users | 5 | `admin`, `clerk01` and one login per driver |
| recipients | 12 | Names from the sample table; phone numbers and addresses are invented |
| waybills | 12 | S01 to S12 as UMY-000001 to UMY-000012 |
| status_history | 48 | The sample status updates, applied in order |

Fees in the seed are the Tariff Policy amounts from the specification (for example S01 is stored as 7475 cents, R74.75). The statuses follow the sample updates, including the automatic return to sender for S04 after its second failed attempt, and S07 going straight from REGISTERED to DELIVERED.

## Security notes

- Users are seeded with `password_hash = '!NOT_SET'`. That is not a valid hash, so nobody can log in until the administration script sets a salted hash on Day 6. No passwords appear in the repository (UP-03).
- All SQL in the scripts and queries is fixed text or parameterised (UP-03).
- `PRAGMA foreign_keys` is off by default in SQLite for each new connection. The schema, seed and scripts switch it on, and the application will do the same on every connection.

## Design checks against the requirements

| Requirement | How the database supports it |
|---|---|
| FR-08, NFR-17 | UNIQUE `waybill_number`, `waybill_sequence`, foreign keys |
| FR-10 | CHECK `actual_kg` greater than 0 and at most 30 |
| FR-15, FR-20 | `waybills.driver_id` and `users.driver_id` |
| FR-19 | `status_history` with user, time, old and new status |
| FR-22 | `v_public_tracking` exposes no names, phones or addresses |
| FR-24, FR-25 | Queries Q3 and Q4 and the view `v_revenue_by_customer_month` |
| FR-27, NFR-15, NFR-16 | `backup_db.py` and `check_db.py` |
| FR-28, NFR-14 | `recipients.anonymised_at`; query Q10 finds waybills older than five years |
| FR-29 | `audit_log` table (no secrets stored) |
