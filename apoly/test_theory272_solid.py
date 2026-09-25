"""Finite exact controls only; see theory272-solid.md for infinite proofs."""

import unittest
from fractions import Fraction

from theory272_solid import (
    check_truncated_roos, finite_nilpotent_roos_inverse, koszul_square,
    linear_growth_hostile, multiply, polynomial_power, prime_valuation,
    receipt, superlinear_witness, truncated_roos_solution,
)


class Theory272SolidTests(unittest.TestCase):
    def test_actual_koszul_bonds_commute(self):
        for n in range(17):
            for precision in range(20):
                self.assertTrue(koszul_square(n, precision))

    def test_identity_first_bond_hostile(self):
        self.assertNotEqual(multiply((0, 1), (1,), 4), (0, 0, 1, 0))

    def test_finite_precision_roos_solutions(self):
        for p in [2, 3, 5, 7]:
            for stage in range(7):
                for precision in range(11):
                    self.assertTrue(check_truncated_roos(p, stage, precision))

    def test_roos_denominators_grow_with_precision(self):
        self.assertEqual(truncated_roos_solution(2, 0, 10)[-1], Fraction(1, 512))

    def test_polynomial_power(self):
        self.assertEqual(polynomial_power((2, -1), 3, 5), (8, -12, 6, -1, 0))
        self.assertEqual(polynomial_power((2, -1), 0, 0), ())

    def test_sparse_linear_growth_hostile(self):
        for p in [2, 3, 5, 7]:
            for exponent in range(21):
                r = linear_growth_hostile(p, exponent)
                self.assertTrue(r["formula_exact"])
                self.assertTrue(r["nonintegral"])
                self.assertGreater(r["positive_numerator"], 0)
                self.assertGreaterEqual(r["witness_degree"], exponent)

    def test_superlinear_universal_gap(self):
        for a in range(100):
            self.assertEqual(superlinear_witness(a)["strict_gap"], 1)

    def test_finite_roos_geometric_inverse(self):
        values = [(1, 2, 3), (7, 0, -1), (5, 8, 2), (1, 0, 6)]
        self.assertTrue(finite_nilpotent_roos_inverse(values, [(0, 0, 0), (1, 0, 0), (0, 1, 0)]))

    def test_empty_and_zero_action_controls(self):
        self.assertTrue(finite_nilpotent_roos_inverse([], [(0,)]))
        self.assertTrue(finite_nilpotent_roos_inverse([(3,), (7,)], [(0,)]))

    def test_exact_valuation(self):
        self.assertEqual(prime_valuation(-72, 2), 3)
        self.assertEqual(prime_valuation(25, 3), 0)

    def test_input_guards(self):
        for p in [False, 1, 4, -2, 2.0]:
            with self.assertRaises(ValueError):
                linear_growth_hostile(p, 1)
        for e in [True, -1, 1.0]:
            with self.assertRaises(ValueError):
                linear_growth_hostile(2, e)
        with self.assertRaises(ValueError):
            prime_valuation(0, 2)
        with self.assertRaises(ValueError):
            finite_nilpotent_roos_inverse([(1,)], [(1, 2)])
        with self.assertRaises(ValueError):
            finite_nilpotent_roos_inverse([(1,), (2,)], [(1,)])

    def test_authority_boundary(self):
        r = receipt()
        self.assertEqual(r["automatic_promotions"], 0)
        self.assertFalse(r["native_solid_category_evaluator"])
        self.assertFalse(r["finite_checks_prove_infinite_claims"])
        self.assertEqual(r["koszul_bonds"], "(t,1), not (1,1)")


if __name__ == "__main__":
    unittest.main()
