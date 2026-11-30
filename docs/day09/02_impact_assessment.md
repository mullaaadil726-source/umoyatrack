# Impact Assessment: CR-001

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Friday 20 November 2026 (Day 9) |

## 1. Components affected

| Component | Impact | Change |
|---|---|---|
| `app/legacy/fees.py` | Direct | Rewritten functions; new `chargeable_weight` and `band_for` |
| `app/services/fees_adapter.py` | Direct | Passes the dimensions; stores the band |
| `app/services/waybills.py` | Small | Passes length, width and height to the adapter |
| Templates, routes, database | None | The fee screen shows the new fee without changes |
| `tests/` | Direct | New `test_fees.py`; two adapter tests updated |
| Requirements | BR-01, BR-04, BR-15, FR-11, FR-12 | Now met |

## 2. Business impact

| Item | Effect |
|---|---|
| Customers | Fees follow the published tariff. Large light parcels cost more; the 12 samples change by R450.80 in total (see the recalculation report) |
| Finance | One calculation, one set of rules; no more manual correction of about 4% of waybills |
| Operations | Clerks must record the dimensions correctly because they now affect the price |
| Revenue report | New waybills use the new fees; old waybills keep their saved fee |

## 3. Decision on saved waybills

Waybills already saved are **not** repriced automatically, because customers may already have been invoiced. The recalculation report lists the difference so Finance can decide on credit notes or invoices. Only a decision by Finance should change saved fees.

## 4. Risks

| Risk | Likelihood | Impact | Response |
|---|---|---|---|
| The chargeable-weight rule or divisor is different from what Finance wants | Medium | Medium | Divisor is one constant; tests make the effect visible |
| Wrong dimensions entered by clerks | Medium | Medium | Required fields, numeric checks; clerk sees the fee before saving |
| A parcel over 30 kg by volume is refused | Low | Low | Clear message to the clerk |
| Regression in other features | Low | High | All 68 automated tests run; the 52 tests that existed at v1.0.0 still pass |

## 5. Test strategy

1. Write tariff tests from the policy text (`tests/test_fees.py`) and run them on the old module to show the defects.
2. Change the module.
3. Run the new tests and the whole suite again.
4. Compare the 12 samples in the recalculation report with the independent reference calculation in the tests.

## 6. Rollback

`git revert` the merge of `feature/CR-001-fee-module` (or restore the backup taken before the change). No data was altered, so the rollback is only code.

## 7. Backup before the change

`backup_evidence.txt` shows a backup of the database with an integrity check result of `ok`. The dated file name shows the day it was created.
