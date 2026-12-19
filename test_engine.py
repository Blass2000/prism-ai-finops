import unittest
from decimal import Decimal
from engine import estimate

class Tests(unittest.TestCase):
    def test_cost(self):
        r = estimate(1000000, 1000000, "2", "8", 10, 30, "25")
        self.assertEqual(r["cost_usd"], Decimal("10"))
        self.assertEqual(r["forecast_usd"], Decimal("30"))
        self.assertTrue(r["over_budget"])
    def test_zero(self):
        self.assertFalse(estimate(0, 0, "2", "8", 1, 30, "0")["over_budget"])
    def test_invalid(self):
        with self.assertRaises(ValueError): estimate(-1, 0, "2", "8", 1, 30, "0")
    def test_period(self):
        with self.assertRaises(ValueError): estimate(1, 0, "2", "8", 0, 30, "0")
