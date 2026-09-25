"""Exact finite guards, not a native-category proof or evaluator."""

import unittest

from theory273_solid import (
    LaurentPolynomial as LP,
    ZERO,
    ONE,
    common_pole_order,
    coordinate_relation,
    diagonal_hostile,
    receipt,
)


class LaurentGuardTests(unittest.TestCase):
    def test_normalization_and_cancellation(self):
        self.assertEqual(LP.from_terms(((2, 1), (-1, 3), (2, -1))), LP(((-1, 3),)))
        self.assertEqual(LP.from_terms(((0, 1), (0, -1))), ZERO)

    def test_reject_noncanonical_or_inexact(self):
        for terms in (((0, 1), (0, 2)), ((1, 1), (0, 1)), ((0, 0),)):
            with self.assertRaises(ValueError):
                LP(terms)
        with self.assertRaises(TypeError):
            LP.from_terms(((0, 1.0),))

    def test_laurent_shift_and_exact_product(self):
        self.assertEqual(LP.monomial(13) * LP.monomial(-13), ONE)
        x = LP.from_terms(((-3, 2), (2, -1)))
        self.assertEqual(x.shift(3), LP.from_terms(((0, 2), (5, -1))))
        self.assertEqual((x * LP.monomial(-2)).pole_order, 5)

    def test_uniform_finite_bound_is_minimal(self):
        entries = (LP.monomial(-3), LP.monomial(5), LP.monomial(-11))
        bound = common_pole_order(entries)
        self.assertEqual(bound, 11)
        self.assertEqual(common_pole_order(x.shift(bound) for x in entries), 0)
        self.assertGreater(common_pole_order(x.shift(bound - 1) for x in entries), 0)
        self.assertEqual(common_pole_order(()), 0)

    def test_all_sampled_bounds_have_a_challenging_coordinate(self):
        for bound in (0, 1, 2, 100, 10**6):
            self.assertEqual(diagonal_hostile(bound), LP.monomial(-1))
        for invalid in (-1, 0.5):
            with self.assertRaises(ValueError):
                diagonal_hostile(invalid)

    def test_coordinate_projections_recover_exact_coefficients(self):
        coefficients = (LP.monomial(-2, -7), ZERO, LP(((0, 1), (4, 2))))
        self.assertEqual(coordinate_relation(coefficients), coefficients)
        self.assertEqual(coordinate_relation(()), ())

    def test_receipt_retains_authority_boundaries(self):
        result = receipt()
        self.assertFalse(result["native_solid_category_evaluator"])
        self.assertFalse(result["finite_checks_prove_infinite_claims"])
        self.assertEqual(result["smallest_pole_bound_for_prefix"], [0, 1, 3, 8])
        self.assertEqual(result["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()

