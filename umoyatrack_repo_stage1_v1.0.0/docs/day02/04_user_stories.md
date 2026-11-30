# User Stories: UmoyaTrack

Format: As a (role), I want (goal), so that (benefit). Priority is MoSCoW. Size is in story points (1 small, 2 medium, 3 large, 5 very large), estimated for planning only. Acceptance criteria for each story are in `05_acceptance_criteria.md`.

| ID | Story | Priority | Size | Requirements | Stakeholder | Day built |
|---|---|---|---|---|---|---|
| US-01 | As a **clerk**, I want to capture a waybill on one screen, so that I can finish it in under three minutes | Must | 5 | FR-06, FR-07, FR-09, FR-10, FR-12, NFR-01 | Thandeka | 6 |
| US-02 | As a **clerk**, I want the system to generate the waybill number, so that duplicate numbers can never be issued | Must | 3 | FR-08, NFR-17 | Thandeka | 6 |
| US-03 | As a **finance officer**, I want every fee calculated exactly as the Tariff Policy says, including 15% VAT to the cent, so that customers are not billed incorrectly | Must | 5 | FR-11, FR-12, NFR-23 | Ayesha | 6, 9 |
| US-04 | As a **driver**, I want to update a parcel's status in a few taps on my phone, so that I can do it quickly with gloves on | Must | 3 | FR-15, FR-16, NFR-04, NFR-05 | Sipho | 7 |
| US-05 | As a **dispatch supervisor**, I want a parcel to go back to the sender automatically after the second failed delivery attempt, so that the rule is applied the same way every time | Must | 3 | FR-17, FR-18 | Sipho | 7 |
| US-06 | As a **customer service agent**, I want customers to track a parcel with only the waybill number, so that they stop phoning the call centre and nobody's personal details are shown | Must | 3 | FR-21, FR-22, FR-23 | Lindiwe | 7 |
| US-07 | As the **operations manager**, I want a morning summary of how many parcels are in each status, so that I can see the state of operations at a glance | Must | 2 | FR-24 | Thandeka | 7 |
| US-08 | As a **finance officer**, I want revenue per customer for a month, so that I can complete month-end billing | Must | 3 | FR-25 | Ayesha | 7 |
| US-09 | As an **administrator**, I want to create users and give each one a role, so that people only see the information they need | Must | 3 | FR-02, FR-03 | Pieter, Thandeka | 6 |
| US-10 | As a **user**, I want to log in securely, so that only authorised staff can use the system | Must | 3 | FR-01, FR-04, FR-05, NFR-08, NFR-12 | Pieter | 6 |
| US-11 | As a **clerk**, I want to search for a waybill by number, customer, status or date, so that I can answer questions quickly | Must | 2 | FR-13, FR-14 | Thandeka | 7 |
| US-12 | As a **dispatch supervisor**, I want to assign parcels to drivers, so that each driver sees only their own work | Must | 2 | FR-15, FR-20 | Sipho | 7 |
| US-13 | As an **administrator**, I want a daily backup and an integrity check of the database, so that data is never lost | Must | 2 | FR-27, NFR-15, NFR-16 | Pieter | 3, 10 |
| US-14 | As the **operations manager**, I want old personal details anonymised after five years, so that Umoya follows its data policy and POPIA | Should | 2 | FR-28, NFR-14 | Thandeka | 10 |
| US-15 | As the **operations manager**, I want every login, waybill and status change recorded, so that I can see who did what and when | Must | 2 | FR-19, FR-29 | Thandeka, Pieter | 6, 7 |
| US-16 | As a **finance officer**, I want to download the reports as CSV, so that I can open them in a spreadsheet | Could | 1 | FR-26 | Ayesha | 7 (if time) |

## Summary

- 16 stories: 14 Must, 1 Should, 1 Could. Total size 44 points.
- Every functional requirement (FR-01 to FR-29) appears in at least one story.
- Stories are delivered in order of dependency: security and capture first (Day 6), tracking and reports second (Day 7), change and hardening after testing (Days 8 to 10).
