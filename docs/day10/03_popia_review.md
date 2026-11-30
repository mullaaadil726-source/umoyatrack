# POPIA Review: UmoyaTrack

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Saturday 21 November 2026 (Day 10) |
| Note | This is a student review, not legal advice. |

## 1. Personal information held

| Data | Whose | Where | Purpose | Retention |
|---|---|---|---|---|
| Recipient name, phone, address | Parcel recipients | `recipients` | Delivery and queries | 5 years, then `ANONYMISED` |
| Customer contact person and phone | Business customers | `customers` | Billing and contact | While active plus 5 years (assumed) |
| User name, username, password hash | Staff and drivers | `users` | Access and audit | While employed (assumed) |
| Audit log entries (user id, actions) | Staff | `audit_log` | Security and accountability | 12 months (assumed) |

## 2. The eight POPIA conditions

| Condition | How UmoyaTrack meets it | Gap or action |
|---|---|---|
| 1 Accountability | Roles and an audit trail; the Operations Manager owns the rules | Name an Information Officer |
| 2 Processing limitation | Only data needed for delivery and billing; used only for those purposes | None |
| 3 Purpose specification | Purposes in the table above; retention enforced by the routine | Publish a short privacy notice |
| 4 Further processing limitation | Reports use customer and status data, not recipient details | None |
| 5 Information quality | Validation on input; clerks can see and correct data through the customer pages (recipient correction is a future feature) | Add recipient correction |
| 6 Openness | Customer communication explains the tracking page and the data held | Add a privacy notice link |
| 7 Security safeguards | Salted hashes, role checks, CSRF, parameterised SQL, escaped output, HTTPS in production, backup protection | HTTPS and encrypted off-server copy still to be deployed |
| 8 Data subject participation | Requests handled by the admin through the database scripts | Document a request procedure |

## 3. Technical measures (evidence)

- Public tracking uses the view `v_public_tracking`: no personal data (tests `test_look_up_has_no_personal_data`).
- Drivers see only their own parcels (`test_driver_sees_only_own_parcels`).
- Passwords are salted hashes; no plain text anywhere.
- Retention routine anonymises recipients after five years and keeps the waybill for SARS (`test_old_recipient_is_anonymised_and_waybill_kept`).
- Backups expire after 12 months (backup plan), so anonymised data does not live on forever.
- Logs never contain passwords or recipient details; they contain waybill numbers, user ids and statuses.

## 4. Breach response (outline)

1. Contain: lock affected users, reset passwords, stop the service if needed.
2. Assess what data and whose.
3. Notify the Information Regulator and the affected people as POPIA requires, as soon as reasonably possible.
4. Fix the cause and record it in the change log.

## 5. Risks

| Risk | Rating | Response |
|---|---|---|
| Driver phones are lost | Medium | Session timeout, strong passwords, deactivate the user at once |
| Backups copied without protection | Medium | Encrypt and restrict access |
| Staff copy data into spreadsheets again | Medium | Training and the customer-facing tracking page reduce the need |
