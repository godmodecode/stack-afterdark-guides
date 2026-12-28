import unittest
from fractions import Fraction

from fee_exact_risk_sizer import size_spot


class RiskSizerTest(unittest.TestCase):
    def test_both_fees_fit_one_percent(self):
        result = size_spot(200, 200, 100, 98, lot=".001")
        self.assertEqual(result.quantity, Fraction(".909"))
        self.assertEqual(result.stop_loss, result.quantity * Fraction("2.198"))
        self.assertLessEqual(result.stop_loss, result.risk_budget)
        self.assertGreater((result.quantity + Fraction(".001")) * Fraction("2.198"), 2)

    def test_cash_cap_includes_entry_fee(self):
        result = size_spot(1000, 10000, 100, "99.99", lot=".001")
        self.assertEqual(result.quantity, Fraction("9.990"))
        self.assertLessEqual(result.entry_cost, 1000)
        self.assertGreater(result.entry_cost + Fraction(".1001"), 1000)

    def test_sell_stop_rounds_down_on_active_tick(self):
        result = size_spot(200, 200, 100, "98.09", tick=".10", fee=0, lot=".01")
        self.assertEqual((result.aligned_stop, result.quantity, result.stop_loss), (98, 1, 2))

    def test_insufficient_balance_or_lot(self):
        for cash, equity, lot in [(0, 200, 1), (200, 0, 1), (200, 200, 10)]:
            self.assertEqual(size_spot(cash, equity, 100, 98, lot=lot).quantity, 0)

    def test_invalid_inputs(self):
        defaults = dict(cash=100, equity=100, entry=100, stop=99)
        for extra in [dict(fee=-1), dict(fee=1), dict(risk=0), dict(risk=2),
                      dict(stop=100), dict(stop=".001"), dict(entry="100.001"),
                      dict(lot=0), dict(tick=0), dict(equity=-1), dict(cash="NaN")]:
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                size_spot(**(defaults | extra))


if __name__ == "__main__":
    unittest.main()
