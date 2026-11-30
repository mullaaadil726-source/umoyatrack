# Database Administration Evidence: UmoyaTrack

All output below is from real runs of the scripts in `scripts/`. Backup file names carry the date and time the backup was run.

## 1. Database created

```
$ python scripts/init_db.py data/umoyatrack.db
Created data/umoyatrack.db

$ objects in data/umoyatrack.db
type     name                           rows
table    audit_log                      0
table    customers                      5
table    drivers                        3
table    recipients                     12
table    services                       2
table    status_history                 48
table    statuses                       7
table    users                          5
table    waybill_sequence               1
table    waybills                       12
table    zones                          3
view     v_public_tracking              48
view     v_revenue_by_customer_month    5
trigger  trg_history_updates_status     
index    idx_audit_time                 
index    idx_history_waybill            
index    idx_waybills_created           
index    idx_waybills_customer          
index    idx_waybills_driver            
index    idx_waybills_status
```

Image: `evidence_01_database_objects.png`.

## 2. Integrity and consistency check

```
$ python scripts/check_db.py data/umoyatrack.db
[PASS] integrity_check: ok
[PASS] foreign_key_check: no violations
[PASS] duplicate waybill numbers: none
[PASS] current status matches last history row: all match
[PASS] sequence not behind highest number: sequence=12, highest=12
```

`PRAGMA integrity_check` returns `ok`; there are no foreign key violations or duplicate waybill numbers; every waybill's current status equals its latest history row; and the number sequence is not behind the highest number used.

## 3. Backup

```
$ python scripts/backup_db.py data/umoyatrack.db backups
Backup created: backups/umoyatrack_2026-11-25_121655.db (131072 bytes)
Integrity check of backup: ok
Old backups removed: 0

$ ls -l backups
131072 umoyatrack_2026-11-25_121655.db
```

The backup uses SQLite's online backup so it is safe while the application runs, then checks the copy with `integrity_check`. Old backups are removed beyond the number to keep (30 by default). On the Ubuntu server it would run daily from cron, for example `0 2 * * * python /opt/umoyatrack/scripts/backup_db.py /opt/umoyatrack/data/umoyatrack.db /opt/umoyatrack/backups` (UP-01). Image: `evidence_05_integrity_and_backup.png`.

## 4. Restore test

```
$ cp backups/umoyatrack_2026-11-25_121655.db restored.db   (restore test)
Table                  live  restored
audit_log                 0         0
customers                 5         5
drivers                   3         3
recipients               12        12
services                  2         2
status_history           48        48
statuses                  7         7
users                     5         5
waybill_sequence          1         1
waybills                 12        12
zones                     3         3
Row counts identical: True
Waybill numbers, fees and statuses identical: True

$ python scripts/check_db.py restored.db
[PASS] integrity_check: ok
[PASS] foreign_key_check: no violations
[PASS] duplicate waybill numbers: none
[PASS] current status matches last history row: all match
[PASS] sequence not behind highest number: sequence=12, highest=12
```

The backup was copied to a new file and compared with the live database: identical row counts, identical waybill numbers, fees and statuses, and the same checks pass (AC-13.3). Image: `evidence_06_restore_test.png`.

## 5. Constraint tests: invalid data is rejected

```
$ python scripts/demo_constraints.py data/umoyatrack.db
[REJECTED] T1 duplicate waybill number: UNIQUE constraint failed: waybills.waybill_number
[REJECTED] T2 parcel over 30 kg: CHECK constraint failed: actual_kg > 0 AND actual_kg <= 30
[REJECTED] T3 unknown customer: FOREIGN KEY constraint failed
[REJECTED] T4 invalid user role: CHECK constraint failed: role IN ('ADMIN', 'CLERK', 'DRIVER')
[REJECTED] T5 driver user without a driver record: CHECK constraint failed: (role = 'DRIVER' AND driver_id IS NOT NULL) OR (role <> 'DRIVER' AND driver_id IS NULL)
[REJECTED] T6 unknown status in history: FOREIGN KEY constraint failed
[REJECTED] T7 zero weight: CHECK constraint failed: actual_kg > 0 AND actual_kg <= 30
Waybills before: 12, after: 12
```

Each statement was run inside a transaction that was rolled back, so the data is unchanged (12 waybills before and after). This shows the database itself enforces unique waybill numbers (AC-02.4), the 30 kg limit (FR-10), valid customers and statuses, valid roles, and that a DRIVER user must have a driver record. Image: `evidence_07_constraint_tests.png`.

## 6. Restore procedure (for the runbook)

1. Stop the application.
2. Copy the current database aside (never overwrite it).
3. Copy the chosen backup file to `data/umoyatrack.db`.
4. Run `python scripts/check_db.py data/umoyatrack.db` and confirm every check shows PASS.
5. Start the application and check a few waybills.
