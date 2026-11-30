# Non-Functional Requirements: UmoyaTrack

Each requirement is measurable so that it can be tested on Day 8. Priority: M = Must, S = Should.

## Performance and capacity

| ID | Requirement | Measure | Pri | Source |
|---|---|---|---|---|
| NFR-01 | A clerk shall be able to capture a waybill quickly | Median capture time under 3 minutes in the usability test (start of form to saved waybill) | M | Thandeka |
| NFR-02 | Pages shall respond quickly | 95% of requests answered within 2 seconds on the office network and within 3 seconds on a mobile connection, with 10 users | S | Assumption |
| NFR-03 | The system shall handle the expected volume | 2,400 waybills a month, and five years of records (about 144,000) without slow searches | M | Brief, UP-01 |

## Usability and accessibility

| ID | Requirement | Measure | Pri | Source |
|---|---|---|---|---|
| NFR-04 | Screens shall work on small phones | Layout works at 360 px width with no sideways scrolling; also works on Windows 11 desktop browsers | M | Sipho, IT environment |
| NFR-05 | Driver screens shall suit gloved hands | Touch targets at least 48 x 48 px; a status update takes no more than 3 taps from the parcel list | M | Sipho |
| NFR-06 | The interface shall be accessible | Text contrast at least 4.5:1; every input has a label; usable with a keyboard; follows WCAG 2.1 level AA checklist | M | Brief (accessible, responsive) |
| NFR-07 | Error messages shall be clear | Each validation error says what is wrong and how to fix it, next to the field | M | Usability |

## Security and privacy

| ID | Requirement | Measure | Pri | Source |
|---|---|---|---|---|
| NFR-08 | Passwords shall be stored as salted hashes | Database contains no plain-text passwords; verified in the security review | M | UP-03 |
| NFR-09 | All SQL shall be parameterised | No SQL built by joining strings with user input; code review and search | M | UP-03 |
| NFR-10 | No secrets or passwords in the code | Secret key and settings read from environment or an ignored config file; none in Git history | M | UP-03 |
| NFR-11 | Authorisation shall be checked on the server for every request | A CLERK or DRIVER cannot open ADMIN pages or other drivers' parcels by typing the address | M | UP-01 |
| NFR-12 | Sessions and forms shall be protected | Session cookies HttpOnly; CSRF token on every form that changes data; HTTPS when deployed | M | UP-03 |
| NFR-13 | Personal information shall be minimised | Personal data is used only for delivery and billing; the public page and reports show none of it unless needed | M | UP-01, POPIA |
| NFR-14 | Records shall follow the retention rule | Waybill records kept five years, then personal details anonymised (FR-28) | M | UP-01, SARS |

## Reliability and data integrity

| ID | Requirement | Measure | Pri | Source |
|---|---|---|---|---|
| NFR-15 | The database shall be backed up daily | A dated backup file exists each day; restore tested once | M | UP-01 |
| NFR-16 | The database shall be checked for corruption | `PRAGMA integrity_check` returns `ok` after backup and after seed | M | Brief |
| NFR-17 | Data integrity shall be enforced by the database | UNIQUE constraint on waybill number; foreign keys switched on; tables in third normal form | M | Thandeka |
| NFR-24 | The system shall be available when staff work | Assumed target 99% availability during working hours (06:00 to 20:00) | S | Assumption |

## Maintainability and process

| ID | Requirement | Measure | Pri | Source |
|---|---|---|---|---|
| NFR-18 | Code shall follow PEP 8 | Checked with a linter with no errors | M | UP-03 |
| NFR-19 | Every service-layer function shall have at least one unit test | Test list covers 100% of service-layer functions; tests pass | M | UP-03 |
| NFR-20 | Technical documents shall be Markdown in the `docs` folder | Files present in the repository | M | UP-02 |
| NFR-21 | Version control shall follow UP-04 | Branch names, commit format and pull requests checked in the Git log; no database or virtual environment committed | M | UP-04 |

## Compatibility and accuracy

| ID | Requirement | Measure | Pri | Source |
|---|---|---|---|---|
| NFR-22 | The system shall run in the Umoya environment | Python 3.10 or later, Flask 3, SQLite 3 on Ubuntu Server 24.04 LTS; works in Chrome on Android and a Windows 11 browser | M | Pieter, IT environment |
| NFR-23 | Fees shall be correct to the cent | All 12 sample fees equal the expected values in the specification (after CR-001); money handled with exact decimal arithmetic and rounded half up | M | Ayesha |

## Count

24 non-functional requirements: 22 Must and 2 Should (NFR-02 and NFR-24). NFR-24 sits in the reliability group but keeps the last number because it was added during review.
