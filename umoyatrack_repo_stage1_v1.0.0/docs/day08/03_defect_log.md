# Defect Log: UmoyaTrack

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Thursday 19 November 2026 (Day 8) |
| Severity | High = wrong money, data or security; Medium = rule broken; Low = cosmetic or test only |

| ID | Found by | Description | Severity | Status | Fix |
|---|---|---|---|---|---|
| DEF-01 | Review of `fees.py` (Day 1), automated tests | Band limits use `<` instead of `<=`, so exactly 2, 5, 10, 20 kg are charged in the next band | High | Fixed in CR-001 | `weight <= limit` |
| DEF-02 | Tests (`test_vat_added_once`) | VAT is added twice (R74.75 expected, R86.25 returned for a 1.5 kg local parcel) | High | Fixed in CR-001 | VAT applied once |
| DEF-03 | Tests (`test_rounds_to_the_cent`) | The fee is rounded to the whole rand, not the cent | High | Fixed in CR-001 | Decimal, round half up to 2 places |
| DEF-04 | Tests (`test_samples` S12) | A 30 kg parcel raises `KeyError` (no band found) | High | Fixed in CR-001 | `band_for()` accepts 30 kg; over 30 kg gives a clear error |
| DEF-05 | First test run (Day 6) | `next_sequence()` looked up the sequence name `waybill`, but the seed uses `WAYBILL`, so capture failed with a `NoneType` error | High | Fixed on Day 6 | Name corrected in `repositories.py`; tests added |
| DEF-06 | Accessibility check (Day 5) | Status summary page 1 px wider than a 360 px phone | Low | Fixed on Day 5 | CSS for narrow screens |
| DEF-07 | Test run (Day 6) | Test helper sent no CSRF token after login, giving false 400 errors | Low (test only) | Fixed | Helper fetches a token first |
| DEF-08 | Requirements review (Day 8) | FR-06 (customer maintenance), FR-14 (printable confirmation), the date choice in FR-24 and CSV for the status report (FR-26) were missing | Medium | Fixed on Day 8 | Customers page, print page, date field and CSV added with tests |
| DEF-09 | Review (Day 8) | Business rule: legacy tariff gives wrong fees on the first build (R687.70 instead of R442.75, sample S08) | High | Known, by design in v1.0.0 | Corrected by CR-001 |

## Summary

9 defects logged: 7 fixed before release, 1 test-only, 1 (the legacy fee module) deliberately left until the approved change request. There are no open defects after CR-001.

## Lessons

Writing the tariff tests from the policy text before touching `fees.py` found all four fee defects at once and gave the "before" evidence required by CR-001.
