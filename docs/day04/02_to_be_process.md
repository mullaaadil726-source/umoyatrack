# To-Be Process: UmoyaTrack

| Field | Detail |
|---|---|
| Project | UmoyaTrack |
| Author | Aadil Mulla |
| Date | Sunday 15 November 2026 (Day 4) |
| Based on | Requirements specification (Day 2), database design (Day 3), policies UP-01 to UP-05 |

## 1. To-be process diagram

![To-be process](to_be_process.png)

Green boxes are steps that UmoyaTrack automates or improves. The swimlane version, which shows who does each step, is in `03_swimlane_diagram.md`.

## 2. Process steps

The numbers match the swimlane diagram.

| # | Step | Who | What UmoyaTrack does | Requirements |
|---|---|---|---|---|
| 1 | Customer asks for a collection | Customer | Outside the system (phone or email, as today) | none |
| 2 | Clerk logs in and enters the waybill details | Clerk | Shows one capture form; only logged-in users with the CLERK or ADMIN role can use it | FR-01, FR-02, FR-07 |
| 3 | System validates the input, generates the number and calculates the fee | System | Checks required fields and the 30 kg limit, creates a unique waybill number, calls the fee module | FR-08, FR-09, FR-10, FR-11 |
| 4 | Clerk checks the fee, saves and gives the number to the customer | Clerk | Shows the fee before saving; stores fee and band; prints a confirmation | FR-12, FR-14 |
| 5 | Dispatch assigns a driver | Dispatch Supervisor | Lets a CLERK or ADMIN user pick a driver; the driver now sees the parcel | FR-20, FR-15 |
| 6 | Driver collects the parcel and updates the status | Driver | Large buttons on the phone: COLLECTED, IN_TRANSIT, OUT_FOR_DELIVERY, in no more than three taps | FR-16, NFR-04, NFR-05 |
| 7 | Delivered? | Driver | If yes, go to step 9; if no, step 8 | FR-17 |
| 8 | Failed attempt is recorded | System | Saves FAILED_ATTEMPT with time and user | FR-19 |
| 9 | Parcel is delivered | Driver | DELIVERED is final; no further change allowed | FR-17 |
| 10 | Second failed attempt? | System | Counts the failed attempts for the parcel | FR-18, BR-07 |
| 11 | Second delivery attempt | Driver | The parcel goes out for delivery again | FR-17 |
| 12 | Parcel is returned to sender | System | After the second FAILED_ATTEMPT the system sets RETURNED_TO_SENDER automatically; final | FR-18 |
| 13 | Status history is updated | System | Every change is saved with the user, time, old and new status, and feeds tracking and reports | FR-19, FR-29 |
| 14 | Customer tracks the parcel | Customer, recipient | Public page: enter the waybill number, see the status and history, no personal details | FR-21, FR-22, FR-23 |
| 15 | Management and Finance read the reports | Operations Manager, Finance | Morning status summary and monthly revenue per customer | FR-24, FR-25 |

## 3. Exceptions and how they are handled

| Situation | Handling |
|---|---|
| A required field is empty or a value is invalid | The form shows what to fix next to the field; nothing is saved (FR-09, NFR-07) |
| Parcel is over 30 kg | The system refuses it and says why (FR-10, BR-03) |
| Two clerks save at the same moment | The number comes from the sequence table inside a transaction, so each gets a different number (FR-08) |
| Someone tries a status change that goes backwards or after a final status | The change is refused with a message (FR-17) |
| Driver opens another driver's parcel | Access is refused (FR-15, NFR-11) |
| Customer enters an unknown waybill number | A neutral "not found" message; repeated attempts are limited (FR-23) |
| Five wrong passwords | The account is locked for 15 minutes (FR-04) |
| Fee differs from the Tariff Policy | Recorded as a defect; corrected only through change request CR-001 (BR-15, UP-05) |

## 4. How the to-be process fixes the audit findings

| Audit finding | Fix |
|---|---|
| About 4% of waybills billed incorrectly | The fee is calculated inside the capture step by one routine and shown to the clerk before saving (steps 3 and 4) |
| Duplicate waybill numbers | The system generates the number; clerks cannot type one; the database refuses duplicates (step 3) |
| Customers phone for tracking | Self-service tracking page (step 14) |
| Personal data in shared spreadsheets | Role-based access, recipient details kept in a separate table, no personal data on the public page, retention rule (steps 2, 5, 14) |

## 5. Change for each role

| Role | Before | After |
|---|---|---|
| Clerk | Types into Excel, invents a number | One form, automatic number and fee |
| Dispatch Supervisor | Reads WhatsApp to know where parcels are | Assigns drivers in the system and sees every status |
| Driver | Sends WhatsApp messages | Taps a button on the phone |
| Customer service | Searches workbooks and messages | Sends customers to the tracking page, or enters the number |
| Operations Manager | No morning view | Status summary each morning |
| Finance | Macro and manual checks | Fee calculated by a single routine; revenue report per customer |

## 6. Measures of success

These are the same targets as in the project charter: 0% mis-billed waybills on the 12 samples (after CR-001), 0 duplicate numbers, capture in under 3 minutes, tracking with no personal data shown, and both management reports correct. They are tested on Day 8.
