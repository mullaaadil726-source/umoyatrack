# fees.py - Finance fee module, ported from the Finance spreadsheet macro
# (2019). Corrected by change request CR-001 (see docs/day09/).
#
# CR-001 changes:
#   D1  band limits are inclusive (weight <= limit), as in the Tariff Policy
#   D2  VAT is added once, not twice
#   D3  the final amount is rounded to the cent (half up), not to the rand
#   D4  weights over 30 kg are refused with a clear error, not a KeyError
#   C1  the chargeable weight is the greater of the actual weight and the
#       volumetric weight (length x width x height / 5000)
from decimal import ROUND_HALF_UP, Decimal

TARIFF = {
    "A": {"LOCAL": 65, "REGIONAL": 95, "NATIONAL": 145},
    "B": {"LOCAL": 85, "REGIONAL": 125, "NATIONAL": 190},
    "C": {"LOCAL": 120, "REGIONAL": 175, "NATIONAL": 260},
    "D": {"LOCAL": 180, "REGIONAL": 260, "NATIONAL": 385},
    "E": {"LOCAL": 250, "REGIONAL": 360, "NATIONAL": 520},
}
BANDS = [(2, "A"), (5, "B"), (10, "C"), (20, "D"), (30, "E")]
VOLUMETRIC_DIVISOR = 5000   # cm3 per kg (CR-001, assumed industry standard)
EXPRESS_FACTOR = Decimal("1.40")
VAT_FACTOR = Decimal("1.15")


def chargeable_weight(weight_kg, length_cm=None, width_cm=None,
                      height_cm=None):
    """Greater of the actual and the volumetric weight, in kg."""
    actual = Decimal(str(weight_kg))
    if None in (length_cm, width_cm, height_cm):
        return actual
    volume = (Decimal(str(length_cm)) * Decimal(str(width_cm))
              * Decimal(str(height_cm)))
    return max(actual, volume / VOLUMETRIC_DIVISOR)


def band_for(weight_kg):
    """Band code for a chargeable weight; limits are inclusive."""
    weight = Decimal(str(weight_kg))
    if weight <= 0:
        raise ValueError("Weight must be more than 0 kg")
    for limit, code in BANDS:
        if weight <= limit:
            return code
    raise ValueError("Parcels over 30 kg are not accepted")


def calculate_fee(weight_kg, zone, service, length_cm=None, width_cm=None,
                  height_cm=None):
    """Fee in rand including VAT, as a Decimal rounded to the cent."""
    if zone not in ("LOCAL", "REGIONAL", "NATIONAL"):
        raise ValueError("Unknown zone: %s" % zone)
    if service not in ("ECONOMY", "EXPRESS"):
        raise ValueError("Unknown service: %s" % service)
    band = band_for(chargeable_weight(weight_kg, length_cm, width_cm,
                                      height_cm))
    fee = Decimal(TARIFF[band][zone])
    if service == "EXPRESS":
        fee = fee * EXPRESS_FACTOR
    fee = fee * VAT_FACTOR            # VAT once, on base plus surcharge
    return fee.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
