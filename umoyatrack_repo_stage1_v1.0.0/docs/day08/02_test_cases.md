# Test Cases and Results: UmoyaTrack

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Thursday 19 November 2026 (Day 8) |
| Template | Brief Annexure A (ID, requirement, steps, expected, actual, result) |

**Type:** A = automated test (result from the run in `test_results_final.txt`: 68 tests, all passed at release; 52 at v1.0.0 in `test_results_v1.0.0.txt`), M = manual walkthrough with a screenshot. Results are those of the run on the date the evidence was produced (see section 3).

## 1. Test cases

| ID | Requirement / AC | Type | Test steps | Expected result | Actual result | Result |
|---|---|---|---|---|---|---|
| TC-01 | FR-01 | A | Log in as clerk01 with the right password | Logged in, role CLERK | As expected (`test_login_success_and_failure`) | Pass |
| TC-02 | FR-01, NFR-08 | A | Log in with a wrong password / unknown user | Same generic error | As expected (`test_login_bad_password_message_is_generic`) | Pass |
| TC-03 | FR-04 | A | Five wrong passwords, then the right one | Account locked | Locked (`test_lock_after_five_failures`) | Pass |
| TC-04 | FR-04 | A | After the lock time passes, log in | Login works | As expected (`test_lock_expires`) | Pass |
| TC-05 | FR-05 | A | Hash the same password twice | Two different hashes (salt) | Different (`test_hash_password_is_salted`) | Pass |
| TC-06 | NFR-08 | A | User with `!NOT_SET` hash logs in | Refused | Refused | Pass |
| TC-07 | FR-02, NFR-11 | A | Open each staff page without logging in | Redirect to login | 302 to /login for all 5 pages | Pass |
| TC-08 | FR-02 | A | Clerk opens reports, users, driver pages | 403 | 403 (`test_wrong_role_refused`) | Pass |
| TC-09 | FR-02 | A, M | Driver opens staff pages | 403 | 403; screenshot `11_clerk_refused_reports.png` for the clerk case | Pass |
| TC-10 | NFR-12 | A | POST a form without the CSRF token | 400 | 400 (`test_csrf_required`) | Pass |
| TC-11 | FR-07, FR-08 | A | Capture two waybills | UMY-000013 then UMY-000014 | Sequential and unique | Pass |
| TC-12 | FR-09 | A, M | Missing town, weight 31.5 | Errors beside the fields, nothing saved | Errors shown (`04_capture_errors.png`) | Pass |
| TC-13 | FR-10, BR-03 | A | Weight 30.1 kg | Refused | Refused (`test_validate_refuses_over_30kg`) | Pass |
| TC-14 | FR-08 | A | Save fails after the number is taken | Sequence not increased | Rolled back | Pass |
| TC-15 | FR-12 | A, M | Press Calculate fee | Fee shown before saving | Shown (`05_capture_fee_preview.png`) | Pass |
| TC-16 | FR-11 | A | Tariff worked example: 3 kg Regional Express | R201.25 | R201.25 after CR-001 (failed before) | Pass (after CR-001) |
| TC-17 | FR-11, BR-01 | A | Band limits 2, 5, 10, 20, 30 kg inclusive | Correct band | Correct after CR-001 (failed before) | Pass (after CR-001) |
| TC-18 | FR-11, BR-04 | A | VAT once; round half up to the cent | e.g. R74.75, R104.65 | Correct after CR-001 (failed before) | Pass (after CR-001) |
| TC-19 | FR-11 | A | 30 kg parcel | R837.20 (S12) | Correct after CR-001; KeyError before | Pass (after CR-001) |
| TC-20 | FR-20 | A | Assign a driver; assign on a final parcel | Saved; refused | As expected | Pass |
| TC-21 | FR-15 | A | Driver lists parcels | Own parcels only; other driver's parcel 403 | As expected (`test_driver_sees_only_own_parcels`) | Pass |
| TC-22 | FR-17 | A | Forward move; backward or skip; change after final | Allowed; refused; refused | As expected | Pass |
| TC-23 | FR-17 | A | Clerk tries to change a status | Refused | Refused | Pass |
| TC-24 | FR-18, BR-07 | A, M | Two failed attempts | RETURNED_TO_SENDER added by system | Added (`04_returned_to_sender_mobile.png`) | Pass |
| TC-25 | FR-19 | A | Read history after changes | Each change has user, time, old and new status | As expected | Pass |
| TC-26 | FR-21, FR-22 | A, M | Track UMY-000004 without login | Status and times only | No name, phone or address in the page | Pass |
| TC-27 | FR-23 | A, M | Track UMY-999999 and a malformed number | "Not found" message | As expected (`07_tracking_not_found.png`) | Pass |
| TC-28 | FR-23 | A | 21 requests in a minute | Refused | Refused (`test_rate_limit`) | Pass |
| TC-29 | FR-24 | A | Status summary | 2/1/1/1/1/5/1, total 12 | As expected | Pass |
| TC-30 | FR-25 | A | Revenue for 2026-11 | R3,277.50 on the sample data, 12 waybills | As expected; CSV download works | Pass |
| TC-31 | FR-25 | A | Revenue with month "Nov 2026" | Validation error | As expected | Pass |
| TC-32 | FR-03 | A | Create user; duplicate; driver without driver record | Created; refused; refused | As expected | Pass |
| TC-33 | FR-03 | A | Reset password; deactivate; deactivate self | Works; refused for self | As expected | Pass |
| TC-34 | NFR-09 | A | Search text `'; DROP TABLE users;--` | No error, tables intact | Page loads, users intact | Pass |
| TC-35 | NFR-09 | A | Recipient name `<script>alert(1)</script>` | Shown escaped | Escaped (`test_html_is_escaped`) | Pass |
| TC-36 | FR-28, AC-14.1 | A | Waybill from 2019 | Recipient anonymised, waybill kept | As expected | Pass (added Day 10) |
| TC-37 | FR-28, AC-14.2 | A | Recent waybill | Not changed | As expected | Pass (added Day 10) |
| TC-38 | FR-29 | M | Read the log after the walkthrough | Logins, creation, status changes, no passwords | `service_layer_log.txt` | Pass |
| TC-39 | NFR-04 | M | Open capture and driver pages at 360 px | No sideways scrolling | `09_capture_mobile.png` and Day 5 checks | Pass |
| TC-40 | NFR-15 | M | Daily backup with integrity check | "ok" | `docs/day09/backup_evidence.txt` | Pass |

## 2. Coverage

The automated tests cover the functional requirements that are built in v1.0.0 (FR-01 to FR-25, FR-28, FR-29); FR-26 and FR-27 (backup) are covered by the Day 3 and Day 9 backup evidence. Requirements that are not tested by code are listed in the test plan under out of scope (HTTPS, screen reader, real device).

## 3. Note on dates

The tests were run when the evidence was produced (30 November 2026). The date in the logbook for Day 8 is the scheduled day of the project timeline.
