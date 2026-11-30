# Project Charter: UmoyaTrack

| Field | Detail |
|---|---|
| Project name | UmoyaTrack: web-based parcel tracking and billing system |
| Organisation | Umoya Express Couriers (Pty) Ltd, Pinetown, KwaZulu-Natal |
| Project sponsor | Thandeka Mthembu, Operations Manager |
| Project manager / lead developer | Aadil Mulla (Junior Developer, student no. 20251318) |
| Mentor / code reviewer | Pieter van Wyk, Senior Developer |
| Start date | Thursday 12 November 2026 (Day 1) |
| Planned end date | Monday 23 November 2026 (Day 12) |
| Effort | 100 notional hours over 12 working days |
| Document status | Draft v1.0, for sponsor approval (UP-02) |

> Note: the Umoya project charter template (UP-02) was not supplied with the pack, so the standard charter headings below are used.

## 1. Background and business case

Umoya collects parcels from about 40 business customers and delivers locally (eThekwini), regionally (KwaZulu-Natal) and nationally. About 2,400 waybills are processed each month. Today clerks capture waybills in Excel, drivers report status over WhatsApp, and Finance bills with a spreadsheet macro.

An internal audit found four problems:

1. About 4% of waybills (roughly 96 a month) are billed incorrectly.
2. Duplicate waybill numbers are issued in busy periods.
3. Customers phone the call centre to ask where their parcel is.
4. Customer and recipient personal information sits in shared spreadsheets with weak access control (a POPIA risk).

The Operations Manager has approved UmoyaTrack to remove these problems. Replacing the spreadsheets with a controlled web system improves billing accuracy, removes duplicates, reduces call volume and protects personal information.

## 2. Project objectives (SMART)

| # | Objective | Measure | Target | Deadline |
|---|---|---|---|---|
| O1 | The system generates every waybill number automatically and refuses duplicates | Duplicate waybill numbers in the test data and in an automated uniqueness test | 0 duplicates (database UNIQUE constraint plus unit test) | Day 6 (17 Nov) |
| O2 | Fees follow the Tariff Policy exactly, including 15% VAT, rounded to the cent | The 12 sample waybills (S01 to S12) compared with hand-calculated fees | 12 of 12 correct; 0% mis-billed (down from 4%) | Day 9 (20 Nov), after CR-001 |
| O3 | A clerk can capture a waybill quickly | Timed capture during usability testing with Lindiwe (Customer Service) | Under 3 minutes per waybill | Day 8 (19 Nov) |
| O4 | Customers can track a parcel using only the waybill number, with no personal details shown | Tracking page test: no name, phone or address of any party displayed | 100% of tests pass | Day 7 (18 Nov) |
| O5 | Personal data is protected by role-based access (ADMIN, CLERK, DRIVER) with salted password hashes | Security review checklist against UP-01 and UP-03 | All checklist items pass | Day 8 (19 Nov) |
| O6 | Management reports are available: parcels per status (daily) and revenue per customer (monthly) | Reports produced from the 12 sample waybills and checked by hand | Both reports correct | Day 7 (18 Nov) |
| O7 | The project is delivered with documentation and an approved change history | Evidence for Activities 1 to 12 complete; CR-001 approved under UP-05 | 100% of required evidence | Day 12 (23 Nov) |

## 3. Scope summary

The full scope is in `02_scope_statement.md`. In short: a Flask and SQLite web application with login and roles, waybill capture, fee calculation using Finance's `fees.py`, driver status updates, public tracking by waybill number, a status summary report and a revenue report.

## 4. Deliverables

1. Project initiation pack, requirements specification and database design (Days 1 to 3).
2. Process and architecture design, and UI prototype (Days 4 and 5).
3. Working application in a Git repository, version v1.0.0 (Days 6 and 7).
4. Test plan, automated tests and test results (Day 8).
5. Change request CR-001 implemented and verified (Day 9).
6. Release notes, README, POPIA review, user guide and demonstration video (Days 10 to 12).

## 5. Approach and methodology

An iterative and incremental approach is used, following the software development life cycle: plan, analyse, design, build, test, deploy. Work is delivered in small increments, each on a feature branch.

Version control follows UP-04: branches `main` (releases only), `develop`, `feature/<id>-<name>` and `hotfix/<id>-<name>`. Commit messages use `type(scope): summary`. Every merge goes through a pull request reviewed by Pieter. Releases are tagged (v1.0.0).

## 6. Resources

| Resource | Detail |
|---|---|
| People | Junior Developer (100 h), Senior Developer as mentor (4 h a week), stakeholder time for interviews, testing and approval |
| Technology | Python 3.10+, Flask 3, SQLite 3, Git with a GitHub remote, VS Code |
| Environment | Windows 11 office PCs, Ubuntu Server 24.04 LTS, Android phones with Chrome (about 360 px screens) |
| Budget | See `06_budget_calculation.md` (total R30,250 including 10% contingency) |

## 7. Key milestones

| Milestone | Date | Day |
|---|---|---|
| Project initiated and charter approved | Thu 12 Nov | 1 |
| Requirements and database design signed off | Sat 14 Nov | 3 |
| Design and prototype complete | Mon 16 Nov | 5 |
| Version 1.0.0 feature-complete | Wed 18 Nov | 7 |
| Testing complete | Thu 19 Nov | 8 |
| CR-001 approved and released | Fri 20 Nov | 9 |
| Demonstration to stakeholders and final submission | Mon 23 Nov | 12 |

## 8. Assumptions, constraints and dependencies

- Umoya policies UP-01 to UP-05 and the Tariff Policy apply to everything built.
- `fees.py` must be called unchanged in v1.0.0; any change to it needs an approved change request (UP-05).
- The mentor's review capacity (4 hours a week) limits how many pull requests can be merged.
- No production deployment is performed in this simulation; deployment is documented and demonstrated.
- All names, phone numbers and addresses used in testing are fictional.

## 9. Risks

The main risks are in `07_risk_register.md`.

## 10. Approval

| Role | Name | Signature | Date |
|---|---|---|---|
| Project sponsor | Thandeka Mthembu | | |
| Mentor / reviewer | Pieter van Wyk | | |
| Project lead | Aadil Mulla | | |
