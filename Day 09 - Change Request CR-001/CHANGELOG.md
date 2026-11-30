# Changelog

All notable changes to UmoyaTrack. Dates are the scheduled project days.

## [1.1.0] - 2026-11-21 (release)

### Changed (CR-001, approved change request)
- `fees.py`: band limits are now inclusive (D1), VAT is added once (D2), the fee is rounded half up to the cent (D3), 30 kg parcels are priced and parcels over 30 kg are refused with a clear message (D4).
- `fees.py`: the chargeable weight is the greater of the actual weight and the volumetric weight, length x width x height / 5000 (C1).
- `fees_adapter.py` passes the dimensions to the module and stores the band on the waybill.

### Added
- `tests/test_fees.py`: tariff tests written from the Tariff Policy (12 tests).
- Retention routine (`scripts/retention.py`, FR-28) with tests.
- Customer maintenance page (FR-06), printable confirmation (FR-14), status report date and CSV (FR-24, FR-26).

## [1.0.0] - 2026-11-19

### Added
- Login with salted password hashes, roles (ADMIN, CLERK, DRIVER), lock-out, session timeout, CSRF protection.
- User administration, waybill capture with generated numbers, fee preview, search, driver assignment.
- Driver screens, status rules, automatic return to sender after two failed attempts, public tracking without personal data.
- Status summary and revenue reports, audit log and service-layer log.
- Database schema, seed data, backup and integrity scripts.
- Finance module `fees.py` called **unchanged**, with its four known defects (D1 to D4), as required for v1.0.0.

## [0.5.0] - 2026-11-16
- UI wireframes, clickable prototype and accessibility checklist.

## [0.4.0] - 2026-11-15
- Process models, solution architecture, CRUD matrix, backup and retention plan.

## [0.3.0] - 2026-11-14
- Database design, schema, seed data and administration scripts.

## [0.2.0] - 2026-11-13
- Requirements: specification, functional and non-functional requirements, user stories, acceptance criteria.

## [0.1.0] - 2026-11-12
- Project initiation pack.
