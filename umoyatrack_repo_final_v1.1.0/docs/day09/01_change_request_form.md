# Change Request Form: CR-001

| Field | Detail |
|---|---|
| Change request number | CR-001 |
| Project | UmoyaTrack |
| Date raised | Thursday 19 November 2026 |
| Date implemented | Friday 20 November 2026 (Day 9) |
| Raised by | Ayesha (Finance) and Thandeka (Operations Manager), recorded by Aadil Mulla (Developer) |
| Policy | UP-05 Change Management |
| Priority | High (fees affect billing) |
| Type | Corrective (defects) and enhancement (chargeable weight) |

## 1. Description of the change

**Corrections (the module must follow the Tariff Policy):**

| Ref | Defect in legacy `fees.py` | Required behaviour |
|---|---|---|
| D1 | Uses `weight < limit`, so 2, 5, 10, 20 kg fall in the next band | Band limits are inclusive (`<=`) |
| D2 | VAT is added twice | VAT 15% is added once, to the base fee plus any surcharge |
| D3 | `round(fee)` rounds to the whole rand | Round half up to the nearest cent |
| D4 | A 30 kg parcel raises `KeyError` | 30 kg is band E; over 30 kg is refused with a clear message |

**Enhancement (C1):** the chargeable weight is no longer the actual weight only. It becomes the **greater of the actual weight and the volumetric weight**, where volumetric weight = length x width x height (cm) / 5000. Dimensions are already captured on every waybill.

> **Assumption to be confirmed:** the brief says only that "Change request CR-001 changes the chargeable-weight rule" and does not give the new rule. The volumetric rule with a divisor of 5000 is the common courier standard and was chosen for this simulation. If Finance approves a different divisor, only the constant `VOLUMETRIC_DIVISOR` in `fees.py` changes; the tests show the new expected values.

## 2. Reason for the change

About 4% of waybills were billed incorrectly (audit finding). Customers were being charged VAT twice and parcels in the wrong band. Large, light parcels currently take up van space but are priced on weight only.

## 3. Impact summary (details in the Impact Assessment)

Files changed: `app/legacy/fees.py`, `app/services/fees_adapter.py`, `app/services/waybills.py`, tests. No database change. Fees on waybills that were already saved are **not** changed automatically.

## 4. Approval

| Role | Name | Decision | Signature | Date |
|---|---|---|---|---|
| Requested by | Ayesha, Finance | Approve | | |
| Approved by | Thandeka, Operations Manager | Approve / Reject | | |
| Technical review | Pieter, IT | Approve / Reject | | |
| Implemented by | Aadil Mulla | Done | | 20/11/2026 |

(In this simulation the approvals are given by the lecturer, who signs as supervisor.)

## 5. Implementation record

| Step | Done |
|---|---|
| Backup taken before the change | Yes: `backup_evidence.txt` |
| Branch `feature/CR-001-fee-module` created | See `DAY09_GITHUB_STEPS.md` |
| Tests written first and run before the fix | Yes: `test_results_before_fix.txt` (32 failing checks) |
| Code changed | Yes: `cr001_code_changes.diff` |
| Tests run after the fix | Yes: `test_results_after_fix.txt` (68 tests, all pass) |
| Recalculation report produced | Yes: `04_fee_recalculation_report.md` |
| Changelog and version updated | Yes: `CHANGELOG.md` |
| Rollback plan | `git revert` of the CR-001 merge, or restore the backup; no database change was made |
