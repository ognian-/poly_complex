import unittest
import mpmath as mp
from theory299_conditioning import (MUS, exact_anchor, exact_validity,
                                   elimination_coefficients, numerical_probe, receipt)


class BoundedConditioning(unittest.TestCase):
    def test_exact_anchor(self):
        row = exact_anchor()
        self.assertEqual(row["family_coefficients_P_Q_S"], ["-1/2", "1/16", "sqrt(5)/8"])
        self.assertEqual(row["signed_scale"], "1")

    def test_exact_realization_guards_all_five(self):
        for mu in MUS:
            self.assertTrue(exact_validity(mu)["strict_positive_R_squared_W_squared_and_0_lt_D_lt_2"])

    def test_polynomial_was_not_fitted(self):
        _, coefficients = elimination_coefficients()
        self.assertEqual([coefficients[i] for i in (0, 3, 5)], [0, 0, 0])

    def test_actual_circle_placements_and_signed_scale(self):
        for mu in MUS:
            row = numerical_probe(mu, 80)
            self.assertLess(row["maximum_scale_and_geometric_residual"], mp.mpf("1e-60"))
            self.assertGreater(row["singular_values"][1], 0)

    def test_precision_repeat_and_no_global_optimization(self):
        data = receipt()
        self.assertEqual(len(data["rows"]), 5)
        self.assertEqual(data["automatic_promotions"], 0)
        self.assertIn("global optimum", data["not_claimed"])
        for row in data["rows"]:
            self.assertLess(mp.mpf(row["relative_or_unit_scaled_change_at_120_digits"]), mp.mpf("1e-60"))

    def test_domain_rejections(self):
        for value in (0, -1, 1.0, True):
            with self.assertRaises(ValueError):
                exact_validity(value)
        with self.assertRaises(ValueError):
            numerical_probe(1, 30)


if __name__ == "__main__":
    unittest.main()
