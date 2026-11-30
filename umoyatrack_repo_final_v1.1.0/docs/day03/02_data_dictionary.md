# Data Dictionary: UmoyaTrack database

Generated from the real SQLite database (`db/schema.sql`). Amounts are in cents. Dates are text in ISO format (YYYY-MM-DD HH:MM:SS).

## Tables

| Table | Purpose |
|---|---|
| `customers` | Business customers who send parcels |
| `drivers` | Delivery drivers and their vehicles |
| `users` | People who log in, with roles |
| `recipients` | Recipient personal details, kept apart so they can be protected and anonymised |
| `zones` | Lookup: tariff zones |
| `services` | Lookup: service levels |
| `statuses` | Lookup: parcel statuses and their order |
| `waybill_sequence` | Holds the last waybill number so numbers are never repeated |
| `waybills` | One row per parcel: route, size, fee and current status |
| `status_history` | Every status change of every parcel |
| `audit_log` | Log of logins and system events |

Views: `v_public_tracking` (status information for the public tracking page, no personal details) and `v_revenue_by_customer_month` (revenue per customer per month).

Trigger: `trg_history_updates_status` copies the newest `status_history.new_status` into `waybills.current_status`.

## customers

Business customers who send parcels.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `customer_id` | TEXT | PK | No | Customer ID, e.g. C001 | Primary key |
| `company_name` | TEXT |  | No | Business customer name | Required |
| `contact_person` | TEXT |  | No | Contact at the customer | Required |
| `phone` | TEXT |  | No | Contact phone number | Required |
| `town` | TEXT |  | No | Customer's town | Required |

## drivers

Delivery drivers and their vehicles.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `driver_id` | TEXT | PK | No | Driver ID, e.g. D01 | Primary key |
| `driver_name` | TEXT |  | No | Driver's full name | Required |
| `vehicle_reg` | TEXT | UK | No | Vehicle registration | Required, unique |
| `is_active` | INTEGER |  | No | 1 if the driver is in service | 0 or 1, default 1 |

## users

People who log in, with roles.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `user_id` | INTEGER | PK | No | System user number | Primary key, auto-generated |
| `username` | TEXT | UK | No | Login name | Required, unique |
| `password_hash` | TEXT |  | No | Salted password hash. Never a plain password. '!NOT_SET' means the user cannot log in yet | Required |
| `full_name` | TEXT |  | No | User's full name | Required |
| `role` | TEXT |  | No | Access role | ADMIN, CLERK or DRIVER |
| `driver_id` | TEXT | FK UK | Yes | Driver record for a DRIVER user | Foreign key to drivers; unique; required for DRIVER, empty for others |
| `is_active` | INTEGER |  | No | 1 if the account may log in | 0 or 1, default 1 |
| `failed_logins` | INTEGER |  | No | Consecutive failed logins (lock-out rule FR-04) | 0 or more, default 0 |
| `locked_until` | TEXT |  | Yes | Date and time the lock ends, empty when not locked | Optional, ISO date-time |
| `created_at` | TEXT |  | No | When the account was created | Required, ISO date-time |

## recipients

Recipient personal details, kept apart so they can be protected and anonymised.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `recipient_id` | INTEGER | PK | No | Recipient record number | Primary key, auto-generated |
| `full_name` | TEXT |  | No | Recipient's name (personal information) | Required |
| `phone` | TEXT |  | No | Recipient's phone (personal information) | Required |
| `address` | TEXT |  | No | Delivery address (personal information) | Required |
| `anonymised_at` | TEXT |  | Yes | When personal details were removed under the retention rule | Optional, ISO date-time |

## zones

Lookup: tariff zones.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `zone_code` | TEXT | PK | No | Zone code: LOCAL, REGIONAL or NATIONAL | Primary key |
| `description` | TEXT |  | No | What the zone covers | Required |

## services

Lookup: service levels.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `service_code` | TEXT | PK | No | Service code: ECONOMY or EXPRESS | Primary key |
| `description` | TEXT |  | No | What the service means | Required |

## statuses

Lookup: parcel statuses and their order.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `status_code` | TEXT | PK | No | Parcel status code | Primary key |
| `description` | TEXT |  | No | Meaning of the status | Required |
| `sort_order` | INTEGER | UK | No | Order of statuses on screens and reports | Required, unique |
| `is_final` | INTEGER |  | No | 1 when no further change is allowed (DELIVERED, RETURNED_TO_SENDER) | 0 or 1 |

## waybill_sequence

Holds the last waybill number so numbers are never repeated.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `seq_name` | TEXT | PK | No | Name of the number sequence, 'WAYBILL' | Primary key |
| `last_value` | INTEGER |  | No | Last waybill number used | 0 or more |

## waybills

One row per parcel: route, size, fee and current status.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `waybill_id` | INTEGER | PK | No | Internal waybill key | Primary key, auto-generated |
| `waybill_number` | TEXT | UK | No | Number shown to staff and customers, e.g. UMY-000001 | Required, unique, generated by the system |
| `customer_id` | TEXT | FK | No | Customer who sends the parcel | Foreign key to customers |
| `recipient_id` | INTEGER | FK | No | Recipient of the parcel | Foreign key to recipients |
| `driver_id` | TEXT | FK | Yes | Driver the parcel is assigned to | Foreign key to drivers; empty until assigned |
| `destination_town` | TEXT |  | No | Destination town | Required |
| `zone_code` | TEXT | FK | No | Tariff zone | Foreign key to zones |
| `service_code` | TEXT | FK | No | Service level | Foreign key to services |
| `actual_kg` | REAL |  | No | Actual weight in kg | More than 0 and at most 30 |
| `length_cm` | REAL |  | No | Length in cm | More than 0 |
| `width_cm` | REAL |  | No | Width in cm | More than 0 |
| `height_cm` | REAL |  | No | Height in cm | More than 0 |
| `band_code` | TEXT |  | Yes | Weight band A to E used for the fee, stored as a record of what was charged | A, B, C, D or E; optional |
| `fee_cents` | INTEGER |  | No | Fee including VAT in cents (R74.75 is stored as 7475) | 0 or more |
| `current_status` | TEXT | FK | No | Latest status, kept in step with status_history by a trigger | Foreign key to statuses, default REGISTERED |
| `created_by` | INTEGER | FK | No | User who captured the waybill | Foreign key to users |
| `created_at` | TEXT |  | No | When the waybill was captured | Required, ISO date-time |

## status_history

Every status change of every parcel.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `history_id` | INTEGER | PK | No | History row number | Primary key, auto-generated |
| `waybill_id` | INTEGER | FK | No | Waybill the change belongs to | Foreign key to waybills |
| `old_status` | TEXT | FK | Yes | Status before the change; empty for the first row | Foreign key to statuses |
| `new_status` | TEXT | FK | No | Status after the change | Foreign key to statuses |
| `changed_by` | INTEGER | FK | Yes | User who made the change; empty when the system did | Foreign key to users |
| `changed_at` | TEXT |  | No | When the change was made | Required, ISO date-time |
| `note` | TEXT |  | Yes | Optional comment, e.g. reason for return | Optional |

## audit_log

Log of logins and system events.

| Column | Type | Key | Null | Description | Rules |
|---|---|---|---|---|---|
| `log_id` | INTEGER | PK | No | Log row number | Primary key, auto-generated |
| `event_time` | TEXT |  | No | When the event happened | Required, ISO date-time |
| `user_id` | INTEGER | FK | Yes | User involved, if any | Foreign key to users; optional |
| `event_type` | TEXT |  | No | LOGIN, LOGIN_FAILED, WAYBILL_CREATED, STATUS_CHANGED or ERROR | Required |
| `details` | TEXT |  | Yes | Short description; never passwords or secrets | Optional |

## Normalisation (third normal form)

- **1NF:** every column holds one value; there are no repeating groups. Dimensions are separate columns, and each status change is its own row in `status_history`.
- **2NF:** every table has a single-column key, so no column depends on part of a key.
- **3NF:** non-key columns depend only on the key. Customer details live in `customers`, driver details in `drivers`, recipient details in `recipients`, and zone, service and status names in lookup tables, so none of these is repeated on `waybills`.
- **Deliberate, controlled copies:** `waybills.current_status` (latest history row, kept correct by a trigger and checked by `scripts/check_db.py`), `waybills.band_code` and `waybills.fee_cents` (the fee that was charged, which must not change if tariffs change later).
- **Why the tariff is not in the database:** Finance's `fees.py` is the single place that holds the tariff in v1.0.0 and must be called unchanged (UP-05). A second copy in a table could disagree with it.

## Keys and constraints summary

- Unique: `waybills.waybill_number` (no duplicate numbers, FR-08), `users.username`, `drivers.vehicle_reg`, `statuses.sort_order`.
- Foreign keys are enforced when `PRAGMA foreign_keys = ON` is set for each connection (the application must do this on every connection; it is built in on Day 6).
- Checks: weight 0 to 30 kg, dimensions above 0, fee not negative, role in (ADMIN, CLERK, DRIVER), DRIVER users must have a driver record, flags are 0 or 1.
- Passwords are never stored in plain text; the seed data sets `'!NOT_SET'` and passwords are created by the administration script (UP-03).
