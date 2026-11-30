# UmoyaTrack Release Notes: v1.1.0

Release date: 21 November 2026 (project day 10). Previous release: v1.0.0.

## What UmoyaTrack does

- Clerks capture waybills; the system numbers them (UMY-000001 upwards) and shows the fee before saving.
- Drivers see only their own parcels on their phones and update the status with large buttons. The second failed attempt returns the parcel to the sender automatically.
- Customers track a parcel with the waybill number; no login and no personal data on the page.
- Managers see a status summary (for a chosen date) and revenue per customer per month, with CSV download.
- Admins manage users and customers. Every login and change is logged.

## What changed since v1.0.0 (CR-001)

- Fees now follow the Tariff Policy: inclusive band limits, VAT once, rounded to the cent, 30 kg accepted.
- The chargeable weight is the greater of actual and volumetric weight (L x W x H / 5000). **This rule is an assumption** to be confirmed by Finance; the divisor is one constant in `app/legacy/fees.py`.
- New: retention routine, customer maintenance, printable confirmation, dated status report.

## Known issues and limits

- Waybills saved before CR-001 keep their saved fees; Finance decides on any correction (see `docs/day09/04_fee_recalculation_report.md`).
- HTTPS, the reverse proxy and the off-server backup copy are deployment tasks (see the installation guide).
- No real screen-reader or device-lab tests yet.
- Usability testing with real users must be recorded in `docs/day08/05_usability_testing.md`.

## Quality

68 automated tests pass. Security review: no high-severity findings.

## Upgrade steps from v1.0.0

1. Take a backup (`python scripts/backup_db.py data/umoyatrack.db backups`).
2. Pull the tag `v1.1.0`.
3. Restart the application. There are no database changes.
