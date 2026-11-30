# Stakeholder Analysis: UmoyaTrack

This extends the stakeholder register from Day 1. It records what each stakeholder needs, how they are affected, where their needs may conflict, and how they will be involved.

## 1. Needs, impact and attitude

| Stakeholder | What they need | How the project affects them | Likely attitude | Requirements | Concern to manage |
|---|---|---|---|---|---|
| Thandeka Mthembu (Operations Manager, sponsor) | Fast capture, no duplicate numbers, a morning status view, a controlled project | Sponsor and approver; owns the operation the system will run | Strong supporter | FR-07, FR-08, FR-24, NFR-01, NFR-17 | The 3-minute capture target must be proven in testing |
| Ayesha Patel (Finance Officer) | Fees exactly per tariff to the cent, revenue per customer | Her billing rules are being rebuilt in code; her macro and the legacy module are replaced or corrected | Supporter, careful | FR-11, FR-12, FR-25, NFR-23 | Legacy `fees.py` does not match her tariff; she needs to approve CR-001 results |
| Sipho Ngcobo (Dispatch Supervisor) | Few taps on cheap phones with gloves; two-attempt rule | Nine drivers change how they report (WhatsApp to the app) | Supporter, practical | FR-15, FR-16, FR-18, NFR-04, NFR-05 | Drivers may resist a new tool if it is slower than WhatsApp |
| Lindiwe Zulu (Customer Service Agent) | Public tracking by waybill number without personal details | Fewer calls; she also tests usability | Strong supporter | FR-21 to FR-23 | Customers may want more detail than the page shows |
| Pieter van Wyk (Senior Developer, mentor) | Python, Flask, SQLite, Git; every change through a reviewed pull request | His review time (4 hours a week) is limited | Supporter, strict on quality | NFR-18 to NFR-22 | Review capacity; small, clean pull requests |
| Newman Dube (supervisor and assessor) | Complete, honest evidence that meets the rubric | Signs the logbook and marks the portfolio | Neutral, evaluative | Whole project | Evidence must be complete and traceable |
| Clerks | Quick, simple capture; fewer errors | Daily users of capture and search | Neutral to positive | FR-07, FR-09, FR-13 | Training needed; forms must be quick |
| Drivers (9) | Quick status updates | Daily users on their own phones | Neutral | FR-15, FR-16 | Battery, data cost and small screens |
| Customers (about 40 businesses) and recipients | To know where a parcel is; privacy | Indirect users of the tracking page | Positive | FR-21, FR-22 | Personal data must not leak |

## 2. Influence and interest

| Stakeholder | Influence | Interest | Strategy |
|---|---|---|---|
| Thandeka | High | High | Manage closely: approvals and demo |
| Ayesha | High | High | Manage closely: validate tariff results and CR-001 |
| Pieter | High | High | Manage closely: pull request reviews |
| Newman | High | High | Keep informed: share the folder, ask for sign-off |
| Sipho | Medium | High | Consult on driver screens |
| Lindiwe | Medium | High | Consult on tracking page; usability tester |
| Clerks, drivers | Low | High | Keep informed; user guide |
| Customers, recipients | Low | Medium | Monitor; protect their data |

## 3. Conflicts and trade-offs

| Topic | Stakeholders | Conflict | Resolution |
|---|---|---|---|
| Information on the tracking page | Lindiwe (more detail means fewer calls) and privacy (UP-01) | Customers want details; personal data must be protected | Show status and history only, no personal data (FR-22). Revisit only through a change request |
| Fee accuracy and legacy code | Ayesha (exact to the cent) and the brief (call `fees.py` unchanged) | The unchanged legacy module gives wrong amounts | Call it unchanged in v1.0.0, record the differences as defects, fix through CR-001 (UP-05) |
| Speed and control | Thandeka (under 3 minutes) and validation rules | More checks can slow capture | Validate on the same screen, show errors beside the field, keep fields to the required few |
| Few taps and rule enforcement | Sipho (few taps) and the two-attempt rule | Extra confirmations add taps | Apply the rule automatically in the system; the driver only taps the status (FR-16, FR-18) |
| Review time and delivery speed | Pieter (4 hours a week) and the 12-day timeline | Many pull requests, little review time | Small, focused pull requests; submit early |

## 4. Engagement plan for the analysis phase

| Stakeholder | Day | Activity | Output |
|---|---|---|---|
| Thandeka | 2 | Confirm objectives, scope and priorities | Approved requirements specification |
| Ayesha | 2 | Confirm tariff rules and the expected fee table | Confirmed values in the specification |
| Sipho | 2 and 5 | Confirm the status model and the driver screens | Status model; driver wireframe |
| Lindiwe | 2 and 8 | Confirm tracking page content; usability test | Tracking requirement; test results |
| Pieter | 2 onward | Review requirements, set up the repository | Pull request approvals |
| Newman | Throughout | Progress checks and logbook sign-off | Signed logbook |

## 5. Traceability: stakeholder to requirements

| Stakeholder | Functional requirements | Non-functional requirements |
|---|---|---|
| Thandeka | FR-07, FR-08, FR-13, FR-19, FR-24, FR-28, FR-29 | NFR-01, NFR-03, NFR-14, NFR-17 |
| Ayesha | FR-11, FR-12, FR-25, FR-26 | NFR-23 |
| Sipho | FR-15, FR-16, FR-17, FR-18, FR-20 | NFR-04, NFR-05 |
| Lindiwe | FR-21, FR-22, FR-23 | NFR-06, NFR-07, NFR-13 |
| Pieter | FR-01 to FR-05, FR-27 | NFR-08 to NFR-12, NFR-18 to NFR-22 |
