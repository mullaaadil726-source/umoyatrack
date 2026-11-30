# fees.py - legacy fee module, ported from the Finance spreadsheet macro (2019)
TARIFF = {
    "A": {"LOCAL": 65, "REGIONAL": 95, "NATIONAL": 145},
    "B": {"LOCAL": 85, "REGIONAL": 125, "NATIONAL": 190},
    "C": {"LOCAL": 120, "REGIONAL": 175, "NATIONAL": 260},
    "D": {"LOCAL": 180, "REGIONAL": 260, "NATIONAL": 385},
    "E": {"LOCAL": 250, "REGIONAL": 360, "NATIONAL": 520},
}
BANDS = [(2, "A"), (5, "B"), (10, "C"), (20, "D"), (30, "E")]


def calculate_fee(weight_kg, zone, service):
    band = None
    for limit, code in BANDS:
        if weight_kg < limit:
            band = code
            break
    fee = TARIFF[band][zone]
    if service == "EXPRESS":
        fee = fee * 1.4
    fee = fee * 1.15          # add VAT
    fee = round(fee)
    return fee * 1.15
