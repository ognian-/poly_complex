import unittest
from apoly.theory293_solid import (conjugate, evidence, pi, receiver_audit,
                                  reduce_quadratic, skew_multiply, theta)


class NativeQuadraticSkewSeriesTests(unittest.TestCase):
    def test_receiver_orders(self):
        for order in range(1, 5):
            self.assertTrue(receiver_audit(order)["all_leading_entries_checked"])

    def test_native_quadratic_relation(self):
        self.assertEqual(reduce_quadratic(theta ** 2), theta - pi)
        self.assertEqual(conjugate(theta), 1 - theta)
        self.assertEqual(skew_multiply([0, 1], [theta], 2), [0, 1 - theta])
        self.assertNotEqual(skew_multiply([0, 1], [theta], 2), [0, theta])

    def test_scope_not_old_c_algebra_or_solid_cast(self):
        result = evidence()
        self.assertEqual(result["rank_over_center"], 4)
        self.assertTrue(result["old_c_L_coefficient_left_module_separated"])
        self.assertFalse(result["contains_old_F_c_series_claimed"])
        self.assertFalse(result["whole_native_algebra_separated"])
        self.assertFalse(result["solid_or_analytic_upgrade"])

    def test_invalid_orders(self):
        for order in [0, -1, 1.5, True]:
            with self.assertRaises(ValueError):
                receiver_audit(order)
        with self.assertRaises(ValueError):
            skew_multiply([1], [1], 0)


if __name__ == "__main__":
    unittest.main()
