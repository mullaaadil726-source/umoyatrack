# Solution Architecture: UmoyaTrack

| Field | Detail |
|---|---|
| Project | UmoyaTrack |
| Author | Aadil Mulla |
| Date | Sunday 15 November 2026 (Day 4) |
| Constraints | Python 3.10+, Flask 3, SQLite 3, Git, Ubuntu Server 24.04 LTS, Windows 11 PCs, Android phones with Chrome at about 360 px |

## 1. Architecture diagram

![Solution architecture](solution_architecture.png)

The diagram source is `solution_architecture.svg`.

## 2. Style and reasons

UmoyaTrack is a **layered, three-tier web application** running on one server:

1. **Presentation tier:** the browser, plus Flask routes and Jinja templates that build the pages.
2. **Application tier:** a security layer and a service layer that holds all business rules.
3. **Data tier:** a data access layer and the SQLite database.

Why this design:

| Reason | Explanation |
|---|---|
| Fits the brief and the environment | Browser-only access works on Windows PCs and Android phones with nothing to install; Flask and SQLite are the technologies set by IT |
| Scale is small | About 2,400 waybills a month and nine drivers: one SQLite file and one server are enough (NFR-03) |
| Rules live in one place | The service layer enforces numbering, status rules, fees and permissions, so every page and report follows the same rules |
| Testable | The UP-03 rule of one unit test per service-layer function is easy to meet when business rules are separate from web pages and SQL |
| Safe | All SQL is in one layer and parameterised; the web layer never talks to the database directly |
| Easy to change | The fee change in CR-001 touches the Finance module and its tests, not the pages |

## 3. Components

| Component | Responsibility | Requirements |
|---|---|---|
| Browser clients | Clerk and dispatch PCs, driver phones, customers, management | NFR-04, NFR-05, NFR-22 |
| Reverse proxy (Nginx, proposed) | Terminates HTTPS, passes requests to the application | NFR-12 |
| Presentation layer | Flask routes (blueprints) and Jinja templates for login, waybills, driver, tracking, reports and administration; responsive CSS | FR-07, FR-13, FR-16, FR-21 |
| Security | Login, password check against salted hashes, roles, CSRF tokens, session timeout, account lock | FR-01 to FR-05, NFR-08, NFR-11, NFR-12 |
| Service layer | Waybill number generation, validation, status rules and the two-attempt rule, tracking, reports, retention routine, audit logging | FR-08 to FR-12, FR-17 to FR-20, FR-24, FR-25, FR-28, FR-29 |
| Finance module `fees.py` | Fee calculation, called unchanged in v1.0.0 | FR-11, BR-15 |
| Data access layer | Parameterised SQL, one place for all queries, foreign keys switched on per connection | NFR-09, NFR-17 |
| SQLite database | Data in `data/umoyatrack.db` (design on Day 3) | FR-08, FR-19 |
| Log files and `audit_log` | Logins, waybill creation, status changes, errors; never passwords | FR-29 |
| Backups folder and cron jobs | Daily backup, integrity check, retention routine | FR-27, FR-28, NFR-15, NFR-16 |
| GitHub | Source code, pull requests, the tagged release that is deployed | NFR-21 |

## 4. Main data flows

**Capture a waybill (FR-07 to FR-12)**
1. A clerk submits the form. The security layer checks the session, the role and the CSRF token.
2. The service layer validates the input and refuses weights over 30 kg.
3. In one database transaction it increases `waybill_sequence`, creates the waybill number, calls `fees.py` for the fee, and inserts the recipient, the waybill and the first status-history row.
4. The page shows the number and the fee.

**Driver updates a parcel (FR-15 to FR-19)**
1. The driver taps a status button. Security checks that the parcel is assigned to this driver.
2. The service layer checks that the change goes forward and that the parcel is not already final.
3. It inserts a `status_history` row (the database trigger updates the current status). If it is the second FAILED_ATTEMPT, it also inserts the automatic RETURNED_TO_SENDER row.
4. The action is written to the audit log.

**Public tracking (FR-21 to FR-23)**
1. A visitor enters a waybill number. No login is needed.
2. The service layer reads only the view `v_public_tracking`, which holds status and times and no personal data.
3. An unknown number gives a neutral message, and repeated attempts are limited.

## 5. Security architecture

| Control | Where | Requirement |
|---|---|---|
| Salted password hashes | Security and database (`users.password_hash`) | NFR-08 |
| Role-based access checked on the server for every request | Security | NFR-11, FR-02 |
| CSRF tokens, HttpOnly session cookies, HTTPS | Security and proxy | NFR-12 |
| Parameterised SQL only | Data access layer | NFR-09 |
| No secrets in code (secret key from the environment) | Configuration | NFR-10 |
| Personal data separated in the `recipients` table | Database | NFR-13, BR-09 |
| Public tracking limited to a view with no personal data | Database, service layer | FR-22 |
| Audit log of logins and changes | Service layer | FR-29 |
| Input validation on the server (not only in the browser) | Service layer | FR-09 |

## 6. Proposed repository structure (built from Day 6)

```
umoyatrack/
  app/
    __init__.py            create the Flask app, switch foreign keys on
    config.py              settings from the environment
    auth/                  login, logout, role checks (blueprint)
    waybills/              capture, search, assign driver (blueprint)
    driver/                driver parcel list and status buttons (blueprint)
    tracking/              public tracking page (blueprint)
    reports/               status summary and revenue report (blueprint)
    admin/                 user management (blueprint)
    services/              business rules: auth, waybills, status, tracking, reports, retention
    repositories/          parameterised SQL
    legacy/fees.py         Finance module, unchanged
    templates/  static/    pages and responsive CSS
  tests/                   unit tests, one or more per service function
  db/  scripts/  docs/     database files, scripts, documents (already in the repository)
  requirements.txt  README.md
```

## 7. Deployment view

One Ubuntu Server 24.04 LTS runs Nginx (HTTPS) in front of Gunicorn, which runs the Flask application. The SQLite file and backups sit on the same server, and a copy of the backups goes off the server. A tagged release (v1.0.0) is pulled from GitHub. Deployment is documented and demonstrated on Day 10; a production roll-out is outside the scope of this project.

## 8. Quality attributes

| Attribute | How the architecture supports it |
|---|---|
| Performance | Indexes on the common searches; small data volume; fees are calculated in memory (NFR-02, NFR-03) |
| Security | Layered controls above; need-to-know data access |
| Maintainability | Separate layers, PEP 8, unit tests, small modules (NFR-18, NFR-19) |
| Reliability | Database constraints, transactions, daily verified backups (NFR-15 to NFR-17) |
| Usability | Responsive pages, large driver buttons, clear error messages (NFR-04 to NFR-07) |

## 9. Risks and decisions

| Item | Decision or risk |
|---|---|
| SQLite allows one writer at a time | Acceptable at this volume; each write is short and runs in a transaction. If volume grew a lot, the data access layer would make a move to another database possible |
| Nginx and Gunicorn are not in the brief | Proposed as the usual way to run Flask in production; to be confirmed with Pieter on Day 10 |
| Off-server backup location | Assumed; the location and encryption method must be agreed with IT |
| The legacy fee module is wrong against the Tariff Policy | Isolated behind one function in the service layer, so CR-001 changes one place (risk R01) |
