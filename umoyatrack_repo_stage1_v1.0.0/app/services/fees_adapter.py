"""The only place that calls the Finance module fees.py (BR-15).

fees.py is called as it is. This adapter turns its answer into whole cents
using round half up, and reports a failure in the module as a FeeError.
"""
from decimal import ROUND_HALF_UP, Decimal

from app.legacy import fees


class FeeError(Exception):
    """The fee module could not price the parcel."""


def quote(weight_kg, zone, service):
    """Return (fee_cents, band_code or None) for a parcel."""
    try:
        amount = fees.calculate_fee(weight_kg, zone, service)
    except (KeyError, TypeError, ValueError) as exc:
        raise FeeError(
            "The fee module could not price this parcel (%s). "
            "See change request CR-001." % type(exc).__name__) from exc
    cents = (Decimal(str(amount)) * 100).quantize(
        Decimal("1"), rounding=ROUND_HALF_UP)
    band_for = getattr(fees, "band_for", None)
    band = band_for(weight_kg) if band_for else None
    return int(cents), band
