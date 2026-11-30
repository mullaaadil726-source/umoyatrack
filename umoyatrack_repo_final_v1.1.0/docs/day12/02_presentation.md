---
title: "UmoyaTrack: Parcel Tracking and Billing"
author: "Aadil Mulla (20251318), WM-04 Capstone"
---

# The problem

- Umoya Express Couriers: about 2,400 waybills a month, nine drivers
- Audit findings: about 4% of waybills billed wrongly, duplicate waybill numbers, customers phoning for tracking, personal data in shared spreadsheets

# The solution

- Flask and SQLite web application for clerks, drivers, customers and managers
- Automatic waybill numbers, fee shown before saving, driver status buttons, public tracking, management reports

# How it was built (12 days)

- Days 1 to 5: initiation, requirements, database, process and architecture, UI design
- Days 6 to 7: login, capture, status rules, tracking, reports
- Day 8: 68 automated tests, security review, defect log
- Day 9: change request CR-001
- Days 10 to 12: release, POPIA, documentation, demo

# Architecture

- Browser, then Flask pages, then security, then service layer (all rules), then data access, then SQLite
- Legacy `fees.py` called through one adapter

# Key business rules

- Bands A to E up to 30 kg, Express +40%, VAT once, round to the cent
- Two delivery attempts, then automatic return to sender
- Statuses only move forward; Delivered and Returned are final

# Change request CR-001

- Fixed 4 defects: band limits, double VAT, rounding, 30 kg error
- Chargeable weight: greater of actual and volumetric weight (assumption to confirm)
- Before: 32 failing checks. After: 68 tests pass
- 12 samples: R3,277.50 on policy fees, R3,728.30 with CR-001

# Quality and security

- Salted hashes, roles, CSRF, parameterised SQL, escaped output, audit log
- WCAG 2.1 AA checks, 360 px mobile layout
- POPIA: recipient data separated, public page shows none, 5-year retention

# Lessons and next steps

- Tests written from the policy found every fee defect
- Confirm CR-001 with Finance, deploy with HTTPS, test with real users
- Thank you
