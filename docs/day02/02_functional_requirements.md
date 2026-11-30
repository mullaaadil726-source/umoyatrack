# Functional Requirements: UmoyaTrack

Priority: M = Must, S = Should, C = Could. Roles: ADMIN, CLERK, DRIVER, and PUBLIC (not logged in).

## Users and security

| ID | Requirement | Pri | Role | Source |
|---|---|---|---|---|
| FR-01 | The system shall require login with a username and password before any non-public page is shown | M | All | UP-01, UP-03 |
| FR-02 | The system shall give each user exactly one role (ADMIN, CLERK or DRIVER) and allow only the actions permitted for that role (need-to-know) | M | All | UP-01 |
| FR-03 | An ADMIN shall be able to create users, assign a role, deactivate a user and reset a password | M | ADMIN | UP-01 |
| FR-04 | The system shall lock an account for 15 minutes after 5 failed login attempts | S | All | UP-03 |
| FR-05 | The system shall provide logout and end an idle session after 30 minutes | S | All | UP-03 |

## Customers

| ID | Requirement | Pri | Role | Source |
|---|---|---|---|---|
| FR-06 | The system shall hold the customer list (ID, company, contact person, phone, town). An ADMIN can add and edit customers; a CLERK can select a customer when capturing a waybill | M | ADMIN, CLERK | Reference data |

## Waybill capture and fees

| ID | Requirement | Pri | Role | Source |
|---|---|---|---|---|
| FR-07 | A CLERK shall be able to capture a waybill with: customer, recipient name, recipient phone, recipient address, destination town, zone, service, actual weight in kg, and length, width and height in cm | M | CLERK, ADMIN | Interview (Thandeka) |
| FR-08 | The system shall generate a unique waybill number for every waybill. The clerk cannot enter or edit it | M | System | BR-01 |
| FR-09 | The system shall validate input: required fields present; weight greater than 0; dimensions greater than 0; zone one of LOCAL, REGIONAL, NATIONAL; service one of ECONOMY, EXPRESS; and show a clear message for each error | M | CLERK | NFR-07 |
| FR-10 | The system shall refuse a parcel over 30 kg and tell the clerk why | M | CLERK | BR-03 |
| FR-11 | The system shall calculate the fee using Finance's `fees.py`, called unchanged in v1.0.0. The result shall equal the Tariff Policy amount (BR-02 to BR-06). Any difference is logged as a defect and corrected only through an approved change request | M | System | BR-15, Interview (Ayesha) |
| FR-12 | The system shall store the fee, the band and the date with the waybill and show the fee to the clerk before the waybill is saved | M | CLERK | Interview (Ayesha) |
| FR-13 | A CLERK or ADMIN shall be able to find waybills by number, customer, status or date, and view the details | M | CLERK, ADMIN | Operations |
| FR-14 | The system shall show a printable waybill confirmation with the number, customer, recipient town, service and fee | S | CLERK | Operations |

## Tracking and delivery

| ID | Requirement | Pri | Role | Source |
|---|---|---|---|---|
| FR-15 | A DRIVER shall see only the parcels assigned to that driver | M | DRIVER | UP-01 |
| FR-16 | A DRIVER shall be able to update the status of an assigned parcel in no more than three taps from the parcel list | M | DRIVER | Interview (Sipho) |
| FR-17 | The system shall accept only forward status changes (see status model in the specification) and reject others with a message | M | System | BR-07 |
| FR-18 | After the second FAILED_ATTEMPT on a parcel the system shall set the status to RETURNED_TO_SENDER automatically. The first failed attempt shall allow a second OUT_FOR_DELIVERY | M | System | BR-07 |
| FR-19 | The system shall record every status change with date and time, the user and the previous and new status, and keep this history | M | System | Auditability |
| FR-20 | A CLERK or ADMIN shall be able to assign a parcel to one of the drivers (D01 to D03 at start) | M | CLERK, ADMIN | Operations |
| FR-21 | A PUBLIC visitor shall be able to enter a waybill number and see the current status and the status history | M | PUBLIC | Interview (Lindiwe) |
| FR-22 | The public tracking page shall not show any customer, recipient or driver personal information (names, phone numbers, addresses) | M | PUBLIC | BR-11 |
| FR-23 | For an unknown waybill number the page shall show a neutral "not found" message and limit repeated attempts from the same address | S | PUBLIC | UP-03 |

## Reports

| ID | Requirement | Pri | Role | Source |
|---|---|---|---|---|
| FR-24 | The system shall show a status summary report: the number of parcels in each status, for today or a chosen date | M | ADMIN | Interview (Thandeka) |
| FR-25 | The system shall show a revenue report: total fees per customer for a chosen month, and the grand total | M | ADMIN | Interview (Ayesha) |
| FR-26 | The reports shall be downloadable as CSV | C | ADMIN | Operations |

## Data management and logging

| ID | Requirement | Pri | Role | Source |
|---|---|---|---|---|
| FR-27 | The system shall provide a backup routine (daily) and an integrity check for the SQLite database | M | ADMIN | UP-01 |
| FR-28 | The system shall provide a routine that anonymises personal details on waybills older than five years | S | ADMIN | UP-01 |
| FR-29 | The service layer shall write a log of logins, failed logins, waybill creation, status changes and errors, without writing passwords or other secrets | M | System | UP-03 |

## Count

29 functional requirements: 23 Must, 5 Should (FR-04, FR-05, FR-14, FR-23, FR-28), 1 Could (FR-26). Counted from the tables above.
