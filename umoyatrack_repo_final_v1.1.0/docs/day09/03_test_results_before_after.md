# Test Results Before and After CR-001

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Friday 20 November 2026 (Day 9) |

## Before the fix (legacy `fees.py`, file `test_results_before_fix.txt`)

`tests/test_fees.py` was run against the v1.0.0 module: **12 tests ran, 32 checks failed or errored** (16 failures and 16 errors counting each sample separately).

| Test group | Result before | Why |
|---|---|---|
| Worked example (3 kg Regional Express, R201.25) | Fail | VAT twice and rounding to the rand |
| Band limits inclusive | Fail | `<` instead of `<=` |
| VAT once | Fail | R86.25 instead of R74.75 |
| Round to the cent | Fail | Rounded to whole rand |
| All bands, zones and services | Fail | Same defects |
| Samples S01 to S11 on actual weight | Fail | Same defects |
| Sample S12 (30 kg) | Error | `KeyError` |
| Over 30 kg refused | Pass | An exception is raised (`KeyError`, not a clear message) |
| Chargeable weight tests (4 of 5) | Error | The functions did not exist |
| Over 30 kg by volume refused | Pass (by accident) | The old function raised `TypeError` because it takes no dimensions |

The other 52 tests of the application passed on v1.0.0 (`docs/day08/test_results_v1.0.0.txt`).

## After the fix (file `test_results_after_fix.txt`)

**68 tests ran, all passed**, including the 12 fee tests, the 52 earlier tests and the 4 retention tests added on Day 10.

| Check | Before | After |
|---|---|---|
| Sample S01 (1.5 kg Local Economy) | R86.25 | R74.75 |
| Sample S08 (20 kg National Economy, 60 x 50 x 40 cm) | R687.70 | R598.00 (chargeable weight 24 kg) |
| Sample S12 (30 kg National Express) | KeyError | R837.20 |
| Fee test methods passing | 2 of 12 (both only because an exception was raised) | 12 of 12 |

Full sample table: `04_fee_recalculation_report.md`.
