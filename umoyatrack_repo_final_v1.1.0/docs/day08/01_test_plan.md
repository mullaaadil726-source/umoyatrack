# Test Plan: UmoyaTrack

| Field | Detail |
|---|---|
| Project | UmoyaTrack v1.0.0 |
| Author | Aadil Mulla |
| Date | Thursday 19 November 2026 (Day 8) |
| Basis | Requirements (Day 2: FR, NFR, BR, 50 acceptance criteria), brief Annexure A test case template |

## 1. Objectives

Show that UmoyaTrack meets the business rules and requirements, that the code is of good quality, that it is secure, and that users can use it. Testing covers four kinds, as the brief requires: manual, automated, security and usability.

## 2. Scope

| In scope | Out of scope |
|---|---|
| Login, roles, user administration | Production deployment (Nginx, HTTPS) and load testing |
| Waybill capture, numbering, fee call | Printing hardware |
| Status rules, two-attempt rule, tracking | Real SMS or email notices (not in scope of the brief) |
| Reports, retention routine, audit log | Real screen-reader and device-lab tests (listed as future work) |
| Database constraints and backup | |

## 3. Approach

| Level | How | Tool | Where |
|---|---|---|---|
| Unit | One or more tests per service-layer function (UP-03) | Python `unittest` | `tests/test_services.py`; `test_fees.py` (Day 9) and `test_retention.py` (Day 10) were added later |
| Integration / system | Pages used through the Flask test client: access control, CSRF, flows | `unittest` + Flask test client | `tests/test_web.py` |
| Manual (scripted walkthrough) | The running application driven through a browser with screenshots | Chromium (Playwright) | `docs/day06/screens`, `docs/day07/screens` |
| Database | Constraint demonstration and integrity checks | `scripts/demo_constraints.py`, `check_db.py` | Day 3 |
| Security | Checklist review plus automated tests | see `04_security_review.md` | |
| Usability | Task-based test with real users | see `05_usability_testing.md` | |

## 4. Test data

A fresh database is built for every automated test from `db/schema.sql` and `db/seed.sql` (12 sample waybills). Test passwords are test-only values in `tests/helpers.py`; real passwords are never stored in the code.

## 5. Entry and exit criteria

- **Entry:** the code compiles, the database builds, all pages open.
- **Exit:** every automated test passes; every high-priority acceptance criterion has a passing test or a recorded manual result; no open defect of high severity; all defects in the defect log are fixed or accepted.

## 6. Environment

Python 3.10+ with Flask 3.1, SQLite 3, Chromium for the walkthrough, Linux container. Desktop width 1280 px and phone width 360 px.

## 7. Roles

Aadil Mulla designs and runs the tests and logs defects. The Operations Manager (Thandeka) would accept the results (simulated).

## 8. Risks to testing

| Risk | Response |
|---|---|
| Legacy `fees.py` gives wrong fees | Tests for the tariff are written first and fail before CR-001 (shows the defects) and pass after it |
| No real users in the simulation | Usability results sheet is completed by real colleagues; scripted task counts are given separately and labelled as such |
| Tests could depend on today's date | A clock function is used so time can be controlled |
