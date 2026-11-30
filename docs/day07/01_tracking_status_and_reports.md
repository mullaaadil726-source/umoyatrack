# Parcel Tracking, Status Updates and Reports

| Field | Detail |
|---|---|
| Project | UmoyaTrack v1.0.0 |
| Author | Aadil Mulla |
| Date | Wednesday 18 November 2026 (Day 7) |
| Source | `app/services/status.py`, `tracking.py`, `reports.py`, `app/web/driver.py`, `tracking.py`, `reports.py` |

## 1. Status rules (FR-15 to FR-19, BR-05 to BR-08)

| From | Allowed next (driver) |
|---|---|
| REGISTERED | COLLECTED |
| COLLECTED | IN_TRANSIT |
| IN_TRANSIT | OUT_FOR_DELIVERY |
| OUT_FOR_DELIVERY | DELIVERED, FAILED_ATTEMPT |
| FAILED_ATTEMPT | OUT_FOR_DELIVERY (second attempt) |
| DELIVERED, RETURNED_TO_SENDER | none (final) |

- Only the driver the parcel is assigned to may change its status; clerks cannot.
- The **second** `FAILED_ATTEMPT` makes the system add `RETURNED_TO_SENDER` by itself (history row with no user, note "Automatic after two failed attempts"), all in one transaction.
- Every change writes a `status_history` row and an audit/log line. The trigger from Day 3 keeps `current_status` equal to the last history row.

## 2. Public tracking (FR-21 to FR-23, BR-11)

- Anyone can open `/track` and enter a waybill number; no login.
- The page reads only the view `v_public_tracking` (status and times). A test checks that no recipient name, phone or address appears.
- The number format is checked first (`UMY-` and six digits); an unknown number gives a neutral "Not found" message.
- More than 20 searches a minute from one address are refused (`test_rate_limit`).

## 3. Reports (FR-24, FR-25)

- **Status summary:** parcels per status with a bar and a table of the same figures. For the 12 sample parcels: REGISTERED 2, COLLECTED 1, IN_TRANSIT 1, OUT_FOR_DELIVERY 1, FAILED_ATTEMPT 1, DELIVERED 5, RETURNED_TO_SENDER 1 (total 12), the values the Day 2 acceptance criteria expect (`test_status_summary`).
- **Revenue per customer (month):** waybill count and revenue; November 2026 total of the sample data is R3,277.50 (`test_revenue_total_matches_seed`). A CSV download is provided.
- Both reports are ADMIN only.

## 4. Sample data

The supplied customers, drivers and waybills S01 to S12 with their status updates were loaded on Day 3 through `db/seed.sql` (generated from the brief) and are used by the automated tests as a known starting point. The status rules above are exercised live by the tests and by the demonstration below.

## 5. Demonstration run (real application)

A driver (Zanele, D03) opened parcel UMY-000008, marked **Delivery failed**, then **Out for delivery**, then **Delivery failed** again. The system returned the parcel to the sender automatically; the log lines are in `service_layer_log.txt` (`STATUS_CHANGED ... (automatic)`).

| Screenshot (in `screens/`) | Shows |
|---|---|
| `01_driver_list_mobile.png` | Driver's parcels (own parcels only) |
| `02_driver_parcel_mobile.png` | Large buttons, only allowed actions |
| `03_first_failed_mobile.png` | First failed attempt |
| `04_returned_to_sender_mobile.png` | Automatic return after the second failure |
| `05_other_driver_refused_mobile.png` | Another driver's parcel refused (403) |
| `06_tracking_result.png`, `07_tracking_not_found.png` | Public tracking |
| `08_status_summary.png`, `09_revenue_report.png` | Reports |
| `10_users.png` | User administration |
| `11_clerk_refused_reports.png` | Clerk refused the admin reports (403) |

The revenue report screenshot (13 waybills, R3,965.20) includes waybill UMY-000013, captured on Day 6 with the legacy (wrong) fee of R687.70 on top of the R3,277.50 sample total; the fee is corrected in CR-001.

## 6. Service layer log

`service_layer_log.txt` is the application log: logins (success and failure), waybill creation, driver assignment and each status change. Passwords are never written to it (NFR-09, FR-29).
