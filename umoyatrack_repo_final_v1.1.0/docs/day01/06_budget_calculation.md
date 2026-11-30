# Budget Calculation: UmoyaTrack

All rates are simulated internal cost rates (rand per hour) chosen for this exercise. They are assumptions, not real Umoya salaries. Amounts exclude VAT because this is an internal project cost.

## 1. People costs

| Resource | Role in the project | Hours | Rate (R/h) | Cost (R) |
|---|---|---|---|---|
| Aadil Mulla | Junior Developer: plan, analyse, design, build, test, document | 100 | 200 | 20,000 |
| Pieter van Wyk | Senior Developer: mentoring and pull request reviews (4 h a week for about 2 weeks) | 8 | 450 | 3,600 |
| Thandeka Mthembu | Operations Manager: charter approval, CR-001 approval, demo | 3 | 500 | 1,500 |
| Ayesha Patel | Finance Officer: tariff validation, revenue report review | 3 | 350 | 1,050 |
| Sipho Ngcobo | Dispatch Supervisor: interview, driver screen review | 2 | 300 | 600 |
| Lindiwe Zulu | Customer Service Agent: interview, usability testing | 3 | 250 | 750 |
| | **People subtotal** | **119** | | **27,500** |

## 2. Technology and infrastructure costs

| Item | Detail | Cost (R) |
|---|---|---|
| Python 3.10+, Flask 3, SQLite 3 | Open source | 0 |
| Git and VS Code | Free | 0 |
| GitHub repository | Free plan, public repository | 0 |
| Server | Existing Ubuntu Server 24.04 LTS, no extra hardware | 0 |
| Test devices | Existing office PCs and one entry-level Android phone | 0 |
| | **Technology subtotal** | **0** |

## 3. Total

| Line | Amount (R) |
|---|---|
| People costs | 27,500 |
| Technology and infrastructure | 0 |
| **Subtotal** | **27,500** |
| Contingency (10% of subtotal, for rework and delays) | 2,750 |
| **Total project budget** | **30,250** |

## 4. Calculation check

- Junior Developer: 100 × 200 = 20,000
- Senior Developer: 8 × 450 = 3,600
- Operations Manager: 3 × 500 = 1,500
- Finance Officer: 3 × 350 = 1,050
- Dispatch Supervisor: 2 × 300 = 600
- Customer Service Agent: 3 × 250 = 750
- Subtotal: 20,000 + 3,600 + 1,500 + 1,050 + 600 + 750 = 27,500
- Contingency: 27,500 × 0.10 = 2,750
- Total: 27,500 + 2,750 = 30,250

## 5. Cost-effectiveness note

The project removes the cause of the roughly 96 incorrectly billed waybills each month (4% of 2,400), reduces tracking calls to the call centre, and removes the compliance risk of personal data in shared spreadsheets. The main running cost after delivery is support and maintenance time, which is not part of this budget.
