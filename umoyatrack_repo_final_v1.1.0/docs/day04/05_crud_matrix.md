# CRUD Matrix: UmoyaTrack

C = create, R = read, U = update, D = delete, blank = no access. `*` = only the parcels assigned to that driver. The entities are the tables and views in `db/schema.sql` (checked against the real database when this document was generated).

## 1. Role by entity

| Entity | ADMIN | CLERK | DRIVER | PUBLIC | SYSTEM |
|---|---|---|---|---|---|
| `customers` | CRU | R |  |  | R |
| `drivers` | CRU | R | R* |  | R |
| `users` | CRU |  |  |  | RU |
| `recipients` | R | CRU | R* |  | RU |
| `waybills` | CRU | CRU | R* |  | RU |
| `status_history` | R | R | CR* |  | CR |
| `audit_log` | R |  |  |  | CRD |
| `waybill_sequence` |  |  |  |  | RU |
| `zones` | R | R |  |  | R |
| `services` | R | R |  |  | R |
| `statuses` | R | R | R |  | R |
| `v_public_tracking` |  |  |  | R | R |
| `v_revenue_by_customer_month` | R |  |  |  | R |

### Rules behind the matrix

- **Need-to-know (UP-01, FR-02):** a role only gets the access it needs. DRIVER sees only the parcels assigned to the driver and the recipient details needed to deliver them (FR-15). CLERK cannot see users or the audit log. Only ADMIN manages users and customers (FR-03, FR-06).
- **No deletes:** waybills, recipients, status history, customers, drivers and users are never deleted. Users are deactivated (`is_active = 0`), and personal details are anonymised after five years, so history stays correct (FR-19, UP-01). The only delete is the system removing audit-log rows older than 12 months (see the retention plan).
- **Status is changed only by adding history:** a driver creates a `status_history` row; the database trigger updates `waybills.current_status`, so the driver has no direct update right on waybills. The system adds the automatic RETURNED_TO_SENDER row (FR-18).
- **Waybill numbers:** only the system reads and updates `waybill_sequence`; no user can create or change a waybill number (FR-08).
- **What U on waybills means:** CLERK and ADMIN can assign a driver and correct details before the parcel is collected. The waybill number and the fee cannot be edited.
- **Fees:** a waybill's fee is written once, when it is created, using the fee module. Clerks cannot edit it afterwards; a correction goes through the change process (BR-15).
- **Public access:** the public tracking page reads only the view `v_public_tracking`, which has no names, phones or addresses (FR-22, BR-11).
- **Reference data** (`zones`, `services`, `statuses`) is changed only by a developer through an approved change request, not through the application.

## 2. Function by entity

Each application function and the data operations it performs.

| Function | Who | Operations |
|---|---|---|
| 1 Log in | All users | `users` RU; `audit_log` C |
| 2 Manage users and roles | ADMIN | `users` CRU; `drivers` R; `audit_log` C |
| 3 Maintain customers | ADMIN | `customers` CRU |
| 4 Capture a waybill | CLERK, ADMIN | `customers` R; `zones` R; `services` R; `waybill_sequence` RU; `recipients` C; `waybills` C; `status_history` C; `audit_log` C |
| 5 Search and view waybills | CLERK, ADMIN | `waybills` R; `customers` R; `recipients` R; `status_history` R; `drivers` R |
| 6 Assign a driver | CLERK, ADMIN | `waybills` RU; `drivers` R; `audit_log` C |
| 7 View my parcels | DRIVER (own parcels) | `waybills` R; `recipients` R; `status_history` R |
| 8 Update parcel status | DRIVER (own parcels) | `waybills` R; `statuses` R; `status_history` CR; `audit_log` C |
| 9 Return to sender after 2nd failure | SYSTEM | `status_history` CR; `waybills` R; `audit_log` C |
| 10 Public tracking | PUBLIC | `v_public_tracking` R |
| 11 Status summary report | ADMIN | `waybills` R; `statuses` R |
| 12 Revenue report | ADMIN | `v_revenue_by_customer_month` R |
| 13 Backup and integrity check | SYSTEM (cron) | `zones` R; `services` R; `statuses` R; `customers` R; `drivers` R; `users` R; `recipients` R; `waybill_sequence` R; `waybills` R; `status_history` R; `audit_log` R |
| 14 Retention routine | SYSTEM (cron) | `waybills` R; `recipients` RU; `audit_log` C |
| 15 Purge old audit log rows | SYSTEM (cron) | `audit_log` D |

## 3. Check against the requirements

| Requirement | Shown in the matrix |
|---|---|
| FR-02 each role has only its own actions | Role by entity table |
| FR-03 ADMIN creates users, assigns roles, deactivates | `users` CRU for ADMIN |
| FR-06 ADMIN edits customers; CLERK selects them | `customers` CRU for ADMIN, R for CLERK |
| FR-07, FR-20 CLERK and ADMIN capture and assign | `waybills` CRU for both |
| FR-15 DRIVER sees only own parcels | `*` marks on DRIVER |
| FR-19 history of every change | `status_history` is created for every change and never deleted |
| FR-22 no personal data on the public page | PUBLIC has access only to `v_public_tracking` |
| FR-29 logs without secrets | `audit_log` C by the system; R only for ADMIN |
