"""Tests for the Finance fee module against the Tariff Policy.

The same tests are run before CR-001 (to show the defects) and after it
(to show the fix). Small dimensions are used where only the actual weight
should matter, so the volumetric weight cannot change the band.
"""
import unittest
from decimal import ROUND_HALF_UP, Decimal

from app.legacy import fees

SMALL = (10, 10, 10)          # 0.2 kg volumetric: never the bigger weight
TARIFF = {
    "A": (65, 95, 145), "B": (85, 125, 190), "C": (120, 175, 260),
    "D": (180, 260, 385), "E": (250, 360, 520)}
ZONES = ("LOCAL", "REGIONAL", "NATIONAL")


def reference(chargeable, zone, service):
    """Independent calculation straight from the Tariff Policy text."""
    for limit, band in ((2, "A"), (5, "B"), (10, "C"), (20, "D"), (30, "E")):
        if Decimal(str(chargeable)) <= limit:
            break
    base = Decimal(TARIFF[band][ZONES.index(zone)])
    if service == "EXPRESS":
        base *= Decimal("1.40")
    return (base * Decimal("1.15")).quantize(Decimal("0.01"), ROUND_HALF_UP)


def fee(kg, zone, service, dims=None):
    if dims is None:
        return Decimal(str(fees.calculate_fee(kg, zone, service)))
    return Decimal(str(fees.calculate_fee(kg, zone, service, *dims)))


class PolicyTests(unittest.TestCase):
    """Rules 2 to 5 of the Tariff Policy using the actual weight."""

    def test_worked_example_from_policy(self):
        self.assertEqual(fee(3, "REGIONAL", "EXPRESS"), Decimal("201.25"))

    def test_band_limits_are_inclusive(self):
        for kg, band in ((2.0, "A"), (5.0, "B"), (10.0, "C"),
                         (20.0, "D"), (30.0, "E")):
            self.assertEqual(fee(kg, "LOCAL", "ECONOMY"),
                             reference(kg, "LOCAL", "ECONOMY"),
                             "%s kg should be band %s" % (kg, band))

    def test_vat_added_once(self):
        self.assertEqual(fee(1.0, "LOCAL", "ECONOMY"), Decimal("74.75"))

    def test_rounds_to_the_cent(self):
        self.assertEqual(fee(0.8, "LOCAL", "EXPRESS"), Decimal("104.65"))

    def test_all_bands_zones_services(self):
        for kg in (1.0, 3.0, 8.0, 15.0, 25.0):
            for zone in ZONES:
                for service in ("ECONOMY", "EXPRESS"):
                    self.assertEqual(fee(kg, zone, service),
                                     reference(kg, zone, service),
                                     (kg, zone, service))

    def test_over_30kg_is_refused(self):
        with self.assertRaises(Exception):
            fees.calculate_fee(30.5, "LOCAL", "ECONOMY")


SAMPLES = [  # ref, kg, zone, service, L, W, H
    ("S01", 1.5, "LOCAL", "ECONOMY", 30, 20, 10),
    ("S02", 2.0, "REGIONAL", "EXPRESS", 40, 30, 20),
    ("S03", 5.0, "NATIONAL", "ECONOMY", 40, 40, 30),
    ("S04", 7.2, "LOCAL", "ECONOMY", 50, 40, 30),
    ("S05", 10.0, "REGIONAL", "ECONOMY", 60, 40, 40),
    ("S06", 12.5, "NATIONAL", "EXPRESS", 50, 50, 40),
    ("S07", 0.8, "LOCAL", "EXPRESS", 20, 15, 10),
    ("S08", 20.0, "NATIONAL", "ECONOMY", 60, 50, 40),
    ("S09", 3.4, "REGIONAL", "ECONOMY", 30, 30, 20),
    ("S10", 4.0, "LOCAL", "EXPRESS", 35, 25, 15),
    ("S11", 18.0, "LOCAL", "ECONOMY", 40, 40, 40),
    ("S12", 30.0, "NATIONAL", "EXPRESS", 60, 50, 45),
]


class SampleActualWeightTests(unittest.TestCase):
    """The 12 supplied samples priced on actual weight (Tariff Policy)."""

    def test_samples(self):
        for ref, kg, zone, service, *_dims in SAMPLES:
            with self.subTest(ref):
                self.assertEqual(fee(kg, zone, service),
                                 reference(kg, zone, service))


class ChargeableWeightTests(unittest.TestCase):
    """CR-001: chargeable weight is the greater of actual and volumetric."""

    def test_volumetric_weight(self):
        self.assertEqual(fees.chargeable_weight(20.0, 60, 50, 40),
                         Decimal("24"))

    def test_actual_weight_wins_when_larger(self):
        self.assertEqual(fees.chargeable_weight(10.0, 10, 10, 10),
                         Decimal("10.0"))

    def test_samples_with_dimensions(self):
        for ref, kg, zone, service, *dims in SAMPLES:
            with self.subTest(ref):
                charge = max(Decimal(str(kg)),
                             Decimal(dims[0] * dims[1] * dims[2]) / 5000)
                self.assertEqual(fee(kg, zone, service, tuple(dims)),
                                 reference(charge, zone, service))

    def test_big_light_parcel_moves_up_a_band(self):
        # 1 kg but 60 x 50 x 40 cm = 24 kg volumetric: band E, not band A
        self.assertEqual(fee(1.0, "LOCAL", "ECONOMY", (60, 50, 40)),
                         Decimal("287.50"))

    def test_over_30_chargeable_is_refused(self):
        with self.assertRaises(Exception):
            fees.calculate_fee(5.0, "LOCAL", "ECONOMY", 100, 100, 100)


if __name__ == "__main__":
    unittest.main()
