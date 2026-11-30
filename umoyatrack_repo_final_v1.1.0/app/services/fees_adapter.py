"""The only place that calls the Finance module fees.py (BR-15).

The adapter turns the module's answer into whole cents (round half up) and
reports a failure in the module as a FeeError.
"""
from decimal import ROUND_HALF_UP, Decimal

from app.legacy import fees


class FeeError(Exception):
    """The fee module could not price the parcel."""


def quote(weight_kg, zone, service, dims=None):
    """Return (fee_cents, band_code) for a parcel.

    dims is (length_cm, width_cm, height_cm); the module uses it to find the
    chargeable weight (CR-001).
    """
    dims = tuple(dims) if dims else (None, None, None)
    try:
        amount = fees.calculate_fee(weight_kg, zone, service, *dims)
        band = fees.band_for(fees.chargeable_weight(weight_kg, *dims))
    except (KeyError, TypeError, ValueError) as exc:
        raise FeeError("The fee module could not price this parcel: %s."
                       % exc) from exc
    cents = (Decimal(str(amount)) * 100).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP)
    return int(cents), band
