# Risk Register: UmoyaTrack

Probability (P) and Impact (I) are scored 1 (low) to 5 (high). Score = P × I. Rating: 1 to 5 Low, 6 to 12 Medium, 15 to 25 High.

| ID | Risk | Cause | P | I | Score | Rating | Mitigation (before) | Contingency (if it happens) | Owner |
|---|---|---|---|---|---|---|---|---|---|
| R01 | Legacy `fees.py` produces wrong fees | Reading the module shows it differs from the Tariff Policy: it uses `<` instead of "up to and including" for band limits, adds VAT twice, and rounds to whole rands. UmoyaTrack v1.0.0 must call it unchanged | 5 | 4 | 20 | High | Write unit tests from the Tariff Policy with hand-calculated expected values; record the differences in the defect log; do not edit the file | Raise change request CR-001 under UP-05 and fix on a branch after approval | Aadil / Ayesha |
| R02 | Duplicate waybill numbers | Two clerks capture at the same time | 3 | 4 | 12 | Medium | Generate the number in the service layer inside a database transaction; UNIQUE constraint on the waybill number | Reject the insert, retry with the next number, log the event | Aadil |
| R03 | Personal data exposed | Weak access control; personal details shown on the tracking page | 3 | 5 | 15 | High | Roles ADMIN, CLERK, DRIVER; need-to-know access; public tracking shows status only; POPIA review (UP-01) | Remove access, review logs, report to Operations Manager | Aadil |
| R04 | Time overrun | Only 12 days (100 hours) for a full life cycle | 4 | 4 | 16 | High | WBS with hours per day; keep to must-have features; check progress daily in the log | Cut optional items (extra reports, extra evidence); agree reduced evidence with the supervisor | Aadil |
| R05 | Scope creep | Stakeholders ask for extras (SMS, GPS, payments) | 3 | 3 | 9 | Medium | Written out-of-scope list; all changes through UP-05 | Log as a change request and decide with the sponsor | Aadil / Thandeka |
| R06 | Slow pull request reviews | Mentor available 4 hours a week | 3 | 3 | 9 | Medium | Small, focused pull requests; clear descriptions; submit early in the day | Batch reviews; ask Thandeka to approve urgent items | Aadil / Pieter |
| R07 | Data loss | No backup; database file corrupted | 2 | 5 | 10 | Medium | Daily backup (UP-01); integrity check; database not committed to Git | Restore the latest backup and re-run seed.sql | Aadil |
| R08 | Poor usability on drivers' phones | Small 360 px screens, gloved hands | 3 | 3 | 9 | Medium | Mobile-first design; large buttons; few taps; test at 360 px | Redesign driver screens and retest | Aadil / Sipho |
| R09 | Policy breach in code or Git | Secrets in code, SQL built from strings, database or virtual environment committed, vague commit messages | 3 | 3 | 9 | Medium | `.gitignore`; parameterised SQL only; commit format `type(scope): summary`; checklist before each pull request | Rewrite the commit or remove the file; reviewer rejects the pull request | Aadil / Pieter |
| R10 | Environment or tool problems | Wrong Python version; package problems | 2 | 3 | 6 | Medium | Pin versions in `requirements.txt`; document installation steps | Use a clean virtual environment; fall back to the documented versions | Aadil |
| R11 | Invalid or misapplied delivery rules | Parcels get two attempts, then go back to sender | 3 | 4 | 12 | Medium | Model status transitions explicitly; automated tests for S02, S04 and S09 | Fix the transition rules and re-run the tests | Aadil / Sipho |

## Risk summary

- High: R01, R03, R04
- Medium: R02, R05, R06, R07, R08, R09, R10, R11
- Reviewed daily during the project and updated when the status of any risk changes.
