# Scope Statement: UmoyaTrack

## 1. Project purpose

Replace the Excel workbooks, WhatsApp updates and spreadsheet macro used by Umoya Express Couriers with one web-based system that captures waybills, calculates fees, tracks parcels and reports to management.

## 2. In scope

| Area | What is included |
|---|---|
| Users and security | Login for ADMIN, CLERK and DRIVER roles; salted password hashes; role-based access (UP-01, UP-03) |
| Waybill capture | Select a customer, enter recipient details, zone, service, weight and dimensions; the system generates a unique waybill number |
| Fee calculation | Fee calculated by Finance's `fees.py` (called unchanged in v1.0.0) following the Tariff Policy |
| Driver updates | Mobile-friendly status updates: COLLECTED, IN_TRANSIT, OUT_FOR_DELIVERY, DELIVERED, FAILED_ATTEMPT |
| Delivery rules | Two delivery attempts; after the second failed attempt the parcel is returned to sender |
| Customer tracking | A public page where the waybill number alone shows parcel status, with no personal details |
| Reports | Daily parcels-per-status summary; monthly revenue per customer |
| Data | SQLite database with schema and seed data (5 customers, 3 drivers, 12 sample waybills); daily backup and integrity check |
| Change management | Change request CR-001 (the chargeable-weight rule) handled under UP-05 |
| Quality | Manual and automated tests (at least one unit test per service-layer function), security review, usability test |
| Documentation | Markdown documents in the `docs` folder (UP-02), README, release notes, user guide, POPIA review |
| Delivery | Git repository with reviewed pull requests, tagged v1.0.0; demonstration video |

## 3. Out of scope

- Online payments or electronic invoicing
- Live GPS tracking and route optimisation
- SMS or email notifications to customers
- Native mobile apps (the system is a responsive website)
- Customer self-service accounts or customer login
- Import of historical Excel data beyond the supplied seed data
- Changes to the Finance Python module other than through CR-001
- Production deployment and server hardening (documented only)

## 4. Key deliverables and acceptance

| Deliverable | Accepted when |
|---|---|
| Requirements specification | Reviewed against the interview notes and signed off |
| Database | schema.sql and seed.sql run cleanly and the integrity check passes |
| Application v1.0.0 | All sample waybills S01 to S12 can be captured and tracked; reports match hand calculations |
| Tests | All automated tests pass; defects logged and resolved or accepted |
| CR-001 | Approved by the Operations Manager, tested before and after, fees recalculated |
| Documentation and demo | Complete, and the demonstration covers every item listed in Activity 12 |

## 5. Constraints

- Time: 12 working days (100 hours), 12 to 23 November 2026
- Technology: Python 3.10+, Flask 3, SQLite 3, Git (set by IT)
- Policies: UP-01 to UP-05 and the Tariff Policy
- Devices: drivers' phones are entry-level Android with Chrome (about 360 px wide), used with gloves, so controls must be large and few taps are allowed
- Review: all code goes through a pull request reviewed by Pieter

## 6. Assumptions

- The Tariff Policy and sample data supplied are correct and complete.
- Stakeholders are available for short interviews, testing and approvals.
- About 2,400 waybills per month and 9 drivers is the expected scale, so SQLite is sufficient.
- Fictional data may be invented for recipient phone numbers and addresses.

## 7. Scope change control

Any change to this scope follows UP-05: change request form, impact assessment by the developer, approval by the Operations Manager, change made on a branch, tested, reviewed, released.
