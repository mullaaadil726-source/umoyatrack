# Reflection Report

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Saturday 21 November 2026 (Day 10) |

> **Draft prepared with AI help. Read it, change anything that is not true for you, and add your own words and examples before you submit. A reflection is only worth marks if it is honestly yours.**

## 1. What I did

I took UmoyaTrack from the first project charter to a working release: requirements, a SQLite database, process and architecture designs, a mobile-first interface, a Flask application with login, roles, waybill capture, driver updates, public tracking and reports, a test suite of 68 automated tests, a security review, change request CR-001 and the deployment and POPIA documents.

## 2. What went well

- Writing the requirements and acceptance criteria first made later work easier: the tests could be written straight from them.
- Keeping all business rules in a service layer meant the pages stayed simple and the tests were fast.
- Writing the tariff tests from the policy text before changing `fees.py` found all four defects and gave clear "before" and "after" evidence.

## 3. What was difficult

- The legacy fee module had to be called unchanged in v1.0.0 although it gave wrong amounts. It was uncomfortable to build a feature on code I knew was wrong, but isolating it behind one adapter made the change request small.
- The brief does not state the new chargeable-weight rule for CR-001, so I had to make and record an assumption (volumetric weight, divisor 5000) instead of guessing silently.
- A bug in the waybill sequence name (`waybill` against `WAYBILL`) stopped capture on the first run. The tests found it quickly, which showed their value.

## 4. What I learned

| Area | Learning |
|---|---|
| Technical | Flask blueprints, parameterised SQL, transactions for unique numbers, salted password hashes, CSRF tokens, Decimal arithmetic for money |
| Process | Change control (UP-05): backup, test before and after, impact assessment, rollback plan |
| Quality | Accessibility checks (contrast, touch targets, labels) and automated tests |
| Professional | POPIA thinking: keep less data, separate it, retain it for a limited time, anonymise it |

## 5. What I would do differently

- Ask Finance for the exact CR-001 rule at the start of the project.
- Test with real users earlier than Day 8.
- Add recipient data correction and a privacy notice, which are gaps in the POPIA review.

## 6. Use of AI

I used an AI assistant to help produce documents, code and tests. I ran and checked the results, did the Git commits, collected the signatures and I can explain the design. The risk of relying on AI is accepting something without understanding it, so I checked the numbers against the brief (for example the sample fees and the revenue total) and ran the tests myself.

## 7. Next steps

Confirm CR-001 with Finance, deploy behind HTTPS, run a security scan and a screen-reader test, and collect real user feedback.
