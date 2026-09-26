"""Finite algebra companions only; this does not instantiate native objects."""

from fractions import Fraction
import unittest

from apoly import theory281_solid as author


class Theory281SolidTests(unittest.TestCase):
    def test_integral_associate(self):
        for exponent in range(5):
            for length in range(1, 11):
                for seed in range(1, 4):
                    row = author.associate_packet(exponent, length, seed)
                    for key in ("coefficient_identity", "unit_constant", "integral_unit_coefficients",
                                "digit_bounds", "prefix_compatible"):
                        self.assertTrue(row[key], (exponent, length, seed, key))

    def test_nonintegral_and_zero_constant_rejected(self):
        for bad in ((), (0,), (0, 1), (Fraction(1, 2), 1), (2, Fraction(1, 4))):
            with self.assertRaises(ValueError):
                author.integral_associate(bad)

    def test_finite_2_primary_quotients(self):
        for exponent in range(5):
            for length in range(1, 9):
                row = author.quotient_packet(exponent, length)
                self.assertEqual(row["determinant"], row["expected_determinant"])
                for key in ("injective", "adjugate_annihilator", "only_2_primary", "v0_zero_cokernel"):
                    self.assertTrue(row[key], (exponent, length, key))

    def test_completion_coherence(self):
        for exponent in range(1, 9):
            row = author.completion_packet(exponent)
            for key in ("nilpotent_tower_inverse", "missing_2_factor_rejected",
                        "t_equals_2_evaluation_descends", "evaluation_surjective",
                        "t_equals_2_quotient_order", "t_equals_2_cyclic"):
                self.assertTrue(row[key], (exponent, key))

    def test_scalar_jet_units_and_centralizers(self):
        for length in range(1, 7):
            row = author.jet_packet(length)
            self.assertEqual(row["centralizer_dimension"], length)
            for key in ("two_sided_native_scalar_companion_inverse", "commutes_with_jet",
                        "zero_constant_is_nilpotent", "object_identity_nonzero_companion",
                        "non_toeplitz_hostile_rejected"):
                self.assertTrue(row[key], (length, key))

    def test_growth_separator_prefixes(self):
        for length in range(1, 13):
            row = author.growth_packet(length)
            self.assertTrue(row["missing_old_inverse_identity"])
            self.assertEqual(row["old_inverse_valuations"], [-j for j in range(length)])
            self.assertEqual(row["superlinear_separator_valuations"], [-j*j for j in range(length)])

    def test_literal_integer_guards(self):
        for value in (True, False, 1.0, "1", None):
            with self.assertRaises(TypeError):
                author.positive(value)
            with self.assertRaises(TypeError):
                author.nonnegative(value)
        for value in (-2, -1, 0):
            with self.assertRaises(ValueError):
                author.positive(value)
        with self.assertRaises(ValueError):
            author.nonnegative(-1)
        self.assertEqual(author.nonnegative(0), 0)

    def test_valuation_and_seed_example(self):
        self.assertIsNone(author.v2(0))
        self.assertEqual(author.v2(Fraction(12, 5)), 2)
        self.assertEqual(author.v2(Fraction(3, 32)), -5)
        c, q = author.integral_associate((Fraction(6, 5), Fraction(1, 3), Fraction(5, 7)))
        self.assertEqual(c[0], 2)
        self.assertEqual(q[0], Fraction(5, 3))
        self.assertEqual(author.convolution((Fraction(6, 5), Fraction(1, 3), Fraction(5, 7)), q, 3), c)


if __name__ == "__main__":
    unittest.main()
