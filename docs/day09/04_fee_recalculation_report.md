# Fee Recalculation Report: CR-001

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Friday 20 November 2026 (Day 9) |
| Data | The 12 supplied sample waybills S01 to S12 |

Three fee columns are shown for each sample:

1. **Legacy fee**: what the unchanged v1.0.0 `fees.py` returns.
2. **Policy fee, actual weight**: the Tariff Policy applied to the actual weight (the Day 2 expected fees). This is what the defect fixes alone give.
3. **CR-001 fee**: after the chargeable-weight change (greater of actual and volumetric weight).

All amounts include VAT. The figures were produced by running both versions of `fees.py` and checked against an independent calculation in `tests/test_fees.py`.

| Ref | Customer | kg | L x W x H | Zone / service | Legacy fee (v1.0.0) | Policy fee, actual weight | CR-001 chargeable kg | CR-001 fee | Change vs policy |
|---|---|---|---|---|---|---|---|---|---|
| S01 | C001 | 1.5 | 30 x 20 x 10 | Local Economy | R86.25 | R74.75 | 1.5 | R74.75 | none |
| S02 | C001 | 2.0 | 40 x 30 x 20 | Regional Express | R231.15 | R152.95 | 4.8 | R201.25 | R+48.30 |
| S03 | C002 | 5.0 | 40 x 40 x 30 | National Economy | R343.85 | R218.50 | 9.6 | R299.00 | R+80.50 |
| S04 | C002 | 7.2 | 50 x 40 x 30 | Local Economy | R158.70 | R138.00 | 12 | R207.00 | R+69.00 |
| S05 | C003 | 10.0 | 60 x 40 x 40 | Regional Economy | R343.85 | R201.25 | 19.2 | R299.00 | R+97.75 |
| S06 | C003 | 12.5 | 50 x 50 x 40 | National Express | R713.00 | R619.85 | 20 | R619.85 | none |
| S07 | C004 | 0.8 | 20 x 15 x 10 | Local Express | R120.75 | R104.65 | 0.8 | R104.65 | none |
| S08 | C004 | 20.0 | 60 x 50 x 40 | National Economy | R687.70 | R442.75 | 24 | R598.00 | R+155.25 |
| S09 | C005 | 3.4 | 30 x 30 x 20 | Regional Economy | R165.60 | R143.75 | 3.6 | R143.75 | none |
| S10 | C002 | 4.0 | 35 x 25 x 15 | Local Express | R157.55 | R136.85 | 4 | R136.85 | none |
| S11 | C001 | 18.0 | 40 x 40 x 40 | Local Economy | R238.05 | R207.00 | 18 | R207.00 | none |
| S12 | C005 | 30.0 | 60 x 50 x 45 | National Express | error (KeyError) | R837.20 | 30 | R837.20 | none |
| **Total** | | | | | R3,246.45 (11 priced; S12 errors) | **R3,277.50** | | **R3,728.30** | **R+450.80** |

## Findings

- **Legacy module:** 11 samples are priced, every one too high (VAT twice, rounded to the rand), and S12 (30 kg) fails with an error.
- **Defect fixes only:** the 12 samples total **R3,277.50**, equal to the revenue the Day 2 requirements expect.
- **CR-001:** 5 of 12 samples (S02, S03, S04, S05 and S08) move up a band because their volumetric weight is larger than the actual weight; the total rises by **R450.80** to **R3,728.30**. The other seven (S01, S06, S07, S09, S10, S11, S12) do not change.
- **Revenue per customer after CR-001** (the 12 samples): C001 R483.00, C002 R642.85, C003 R918.85, C004 R702.65, C005 R980.95.

## Saved waybills

Waybills saved before CR-001 keep their saved fee. For the sample data the saved fees are the policy fees (column 2). Finance should decide whether to invoice the extra R450.80 for the parcels affected by the volumetric rule. Waybill UMY-000013, created during the Day 6 demonstration with the legacy module (R687.70), should be recorded as a test waybill and not billed.
