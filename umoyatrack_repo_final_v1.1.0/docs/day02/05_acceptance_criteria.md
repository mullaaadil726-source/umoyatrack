# Acceptance Criteria: UmoyaTrack

Each criterion is written as Given / When / Then so that it can become a test case on Day 8 (test case template, Annexure A). Sample references (S01 to S12) are from the project pack. Expected fees are in section 7 of the specification.

## US-01 Capture a waybill

- **AC-01.1** Given I am logged in as a CLERK, when I fill in every field for sample S01 and press Save, then the waybill is saved and I see its number and fee.
- **AC-01.2** Given a required field is empty, when I press Save, then nothing is saved and the error appears next to that field.
- **AC-01.3** Given the weight is 30.5 kg, when I press Save, then the parcel is refused with the message that parcels over 30 kg are not accepted.
- **AC-01.4** Given a clerk who has used the form before, when timed from opening the form to the saved confirmation, then the median time is under 3 minutes (NFR-01).

## US-02 Unique waybill numbers

- **AC-02.1** Given the waybill form, when I look at it, then there is no field to type a waybill number.
- **AC-02.2** Given 12 waybills are captured one after the other, when I list them, then all 12 numbers are different.
- **AC-02.3** Given two clerks save at almost the same moment, when both saves complete, then each waybill has a different number and no error is shown to either clerk.
- **AC-02.4** Given the database, when an insert tries to reuse an existing number, then the database rejects it.

## US-03 Correct fees

- **AC-03.1** Given sample S01 (1.5 kg, LOCAL, ECONOMY), when the fee is calculated, then it is R74.75.
- **AC-03.2** Given sample S02 (2.0 kg, REGIONAL, EXPRESS), when the fee is calculated, then it is R152.95 (2 kg is in band A, "up to and including").
- **AC-03.3** Given samples S03, S05 and S08 (5, 10 and 20 kg), when the fees are calculated, then they are R218.50, R201.25 and R442.75 (band limits are inclusive).
- **AC-03.4** Given sample S12 (30.0 kg, NATIONAL, EXPRESS), when the fee is calculated, then it is R837.20 and the waybill is accepted.
- **AC-03.5** Given any waybill, when the fee is shown, then VAT is included once (the 3 kg REGIONAL EXPRESS example in the Tariff Policy gives R201.25).
- **AC-03.6** Given all 12 samples, when every fee is compared with the table in the specification, then 12 of 12 match to the cent.

## US-04 Driver status update

- **AC-04.1** Given I am a DRIVER on a 360 px phone, when I open my parcel list, then I see only my parcels and each has a button of at least 48 x 48 px.
- **AC-04.2** Given a parcel in COLLECTED, when I update it to IN_TRANSIT, then it takes no more than three taps and the new status is shown.
- **AC-04.3** Given a parcel assigned to another driver, when I type its address into the browser, then I am refused.

## US-05 Two delivery attempts

- **AC-05.1** Given a parcel in OUT_FOR_DELIVERY, when the driver records FAILED_ATTEMPT the first time, then the status is FAILED_ATTEMPT and it can go to OUT_FOR_DELIVERY again (sample S02, S09).
- **AC-05.2** Given a parcel that has failed once, when the driver records a second FAILED_ATTEMPT, then the status becomes RETURNED_TO_SENDER automatically (sample S04).
- **AC-05.3** Given a parcel in DELIVERED or RETURNED_TO_SENDER, when anyone tries to change the status, then the change is refused.
- **AC-05.4** Given a parcel in OUT_FOR_DELIVERY, when someone tries to set it back to COLLECTED, then the change is refused.

## US-06 Public tracking

- **AC-06.1** Given the public tracking page, when I enter the number of S01, then I see the status DELIVERED and the history with dates and times.
- **AC-06.2** Given any tracking result, when I read the page, then it shows no customer name, recipient name, phone number, address or driver name.
- **AC-06.3** Given a number that does not exist, when I search, then I see a neutral "not found" message.
- **AC-06.4** Given more than 10 failed searches in a minute from one address, when I search again, then I am asked to wait.

## US-07 Morning status summary

- **AC-07.1** Given the 12 sample waybills with the sample updates applied, when the ADMIN opens the status summary, then it shows DELIVERED 5 (S01, S05, S07, S09, S11), RETURNED_TO_SENDER 1 (S04), FAILED_ATTEMPT 1 (S02), OUT_FOR_DELIVERY 1 (S08), IN_TRANSIT 1 (S03), COLLECTED 1 (S06) and REGISTERED 2 (S10, S12), total 12.
- **AC-07.2** Given a CLERK or DRIVER, when they try to open the report, then access is refused.

## US-08 Revenue per customer

- **AC-08.1** Given the 12 samples, when the ADMIN runs the revenue report for the month, then it shows C001 R434.70, C002 R493.35, C003 R821.10, C004 R547.40, C005 R980.95 and a total of R3,277.50.
- **AC-08.2** Given a month with no waybills, when the report is run, then it shows "no waybills" and a total of R0.00.

## US-09 Manage users and roles

- **AC-09.1** Given an ADMIN, when I create a user and choose CLERK, then that user can log in and sees only clerk functions.
- **AC-09.2** Given a deactivated user, when they try to log in, then they are refused.
- **AC-09.3** Given a CLERK, when they try to open the user management page, then access is refused.

## US-10 Secure login

- **AC-10.1** Given a correct username and password, when I log in, then I reach my home page.
- **AC-10.2** Given a wrong password five times, when I try a sixth time, then the account is locked for 15 minutes.
- **AC-10.3** Given the database, when I open the users table, then no password appears in plain text (salted hashes only).
- **AC-10.4** Given 30 minutes of no activity, when I click anything, then I am sent to the login page.

## US-11 Search waybills

- **AC-11.1** Given a CLERK, when they search by a waybill number, then that waybill is shown.
- **AC-11.2** Given a customer filter C002, when I search, then S03, S04 and S10 are listed.
- **AC-11.3** Given a status filter DELIVERED (after the sample updates), when I search, then S01, S05, S07, S09 and S11 are listed.

## US-12 Assign drivers

- **AC-12.1** Given a parcel with no driver, when a CLERK assigns D02, then D02 sees it in their list and no other driver does.
- **AC-12.2** Given a driver who is not D01 to D03, when assigning, then the system does not offer that driver.

## US-13 Backup and integrity

- **AC-13.1** Given the backup routine, when it runs, then a dated copy of the database is created.
- **AC-13.2** Given a backup file, when the integrity check runs, then it returns `ok`.
- **AC-13.3** Given a restored backup, when I open the waybill list, then the data matches the original.

## US-14 Retention

- **AC-14.1** Given a waybill older than five years, when the retention routine runs, then recipient name, phone and address are replaced by "ANONYMISED" and the number, fee and status are kept.
- **AC-14.2** Given a waybill younger than five years, when the routine runs, then nothing changes.

## US-15 Audit log

- **AC-15.1** Given a login or failed login, when it happens, then a log entry with the time and user name is written.
- **AC-15.2** Given a status change, when it happens, then the history shows the time, the user, the old status and the new status.
- **AC-15.3** Given the log file, when I read it, then no password or secret appears.

## US-16 CSV download

- **AC-16.1** Given the revenue report, when I press Download CSV, then I receive a file with the same rows and totals as the screen.
