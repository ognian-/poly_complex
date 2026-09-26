"""Finite hostile checks of the Theory278 arithmetic companion."""

import unittest
import sympy as sp

from theory278_solid import (
    z, binomial_action, binomial_certificate, companion, integer_quotient,
    matrix_polynomial, mixed_factor_certificate, mixed_lattice_certificate,
    mixed_recover, mixed_root, mixed_telescoping, pure_data, receipt,
    resolution_certificate, sylvester_certificate, unit_witness,
)


class NativeAlgebraicCompanionTests(unittest.TestCase):
    def test_pure_class_nonbinomial_and_signed_leading_terms(self):
        for p in ((5, 6, 6), (-5, 2, -2), (1, 0, 0, 0, -12)):
            for r in (1, 2, 3):
                v, k = unit_witness(p, r)
                poly = sum(c*z**j for j, c in enumerate(p))
                self.assertEqual(sp.expand(1-abs(p[-1])*v-k*poly**r), 0)

    def test_mixed_primitive_polynomial_is_rejected(self):
        for p in ((2, -1, 2), (1, 1, 2), (3, 2, 6)):
            with self.assertRaises(ValueError):
                pure_data(p)

    def test_nonprimitive_polynomial_is_rejected(self):
        with self.assertRaises(ValueError):
            pure_data((2, 0, -4))

    def test_degree_and_nonzero_family_guards(self):
        for p in ((1,), (0, 0), (3, -1)):
            with self.assertRaises(ValueError):
                pure_data(p)

    def test_exact_integer_and_multiplicity_guards(self):
        for p in ((1.0, 0, -2), (True, 0, -2)):
            with self.assertRaises(TypeError):
                pure_data(p)
        for r in (0, -1):
            with self.assertRaises(ValueError):
                pure_data((1, 0, -2), r)
        with self.assertRaises(TypeError):
            pure_data((1, 0, -2), True)

    def test_integral_division_does_not_silently_rationalize(self):
        for numerator, denominator in ((1, 2), (z, z+1)):
            with self.assertRaises(ValueError):
                integer_quotient(numerator, denominator, z)

    def test_both_chain_maps_and_both_homotopy_degrees(self):
        for p, r in (((1, 0, -2), 2), ((5, 6, 6), 1), ((-5, 2, -2), 2)):
            n = (len(p)-1)*r
            checks = resolution_certificate(p, r, (3, -1)+(0,)*(n-1)+(1,),
                                            tuple((j, 1) for j in range(n)))
            self.assertTrue(all(checks.values()), checks)

    def test_resolution_vector_dimension_guard(self):
        with self.assertRaises(ValueError):
            resolution_certificate((1, 0, -2), 2, (1,), ((1,),))

    def test_binomial_dual_orientation_and_exact_index(self):
        for d in (1, 2, 3):
            for r in (1, 2, 4):
                self.assertTrue(all(binomial_certificate(-5, 6, d, r).values()))

    def test_binomial_rejects_non_coprime_and_monic(self):
        for a, b in ((2, 4), (0, 2), (3, 1)):
            with self.assertRaises(ValueError):
                binomial_action(a, b, 2, 1)

    def test_irreducible_pilot_has_algebraic_not_rational_scalar_action(self):
        action = companion((1, 0, -2))
        self.assertEqual(action, sp.Matrix([[0, 1], [sp.Rational(1, 2), 0]]))
        self.assertEqual(action**2, sp.eye(2)/2)
        for numerator in range(-5, 6):
            for denominator in range(1, 6):
                self.assertNotEqual((action-sp.Rational(numerator, denominator)*sp.eye(2)).det(), 0)

    def test_repeated_companion_minimal_relation(self):
        action = companion((1, 0, -2), 3)
        nilpotent = matrix_polynomial((1, 0, -2), action)
        self.assertEqual(nilpotent**3, sp.zeros(6))
        self.assertNotEqual(nilpotent**2, sp.zeros(6))

    def test_sylvester_rank_is_gcd_degree_not_min_raw_dimensions(self):
        same = sylvester_certificate((1, 0, -2), 2, (1, 0, -2), 3)
        self.assertEqual(same["kernel_dimension"], 4)
        self.assertTrue(same["rank_matches_gcd"])
        distinct = sylvester_certificate((1, 0, -2), 2, (3, -2), 4)
        self.assertEqual(distinct["kernel_dimension"], 0)
        self.assertTrue(distinct["rank_matches_gcd"])

    def test_compatible_root_factor_and_actual_polynomial_inverse(self):
        for n in range(1, 18):
            self.assertTrue(all(mixed_factor_certificate(n).values()))

    def test_root_precision_guard(self):
        for n in (0, -1):
            with self.assertRaises(ValueError):
                mixed_root(n)
        with self.assertRaises(TypeError):
            mixed_root(4.0)

    def test_mixed_all_finite_telescoping_boundaries(self):
        for n in range(1, 20):
            self.assertTrue(mixed_telescoping(tuple((-1)**j*(j**3+7)
                                                  for j in range(n+2)), 24))

    def test_integral_recovery_and_divisibility_hostile(self):
        sequence = tuple((-1)**j*(j*j+3) for j in range(15))
        forcing = tuple(2*sequence[j]-sequence[j+1]+2*sequence[j+2] for j in range(13))
        self.assertEqual(mixed_recover(forcing, sequence[0], sequence[1]), sequence)
        with self.assertRaises(ValueError):
            mixed_recover((1,), 0, 0)

    def test_prufer_finite_lattices_have_exact_cyclic_orders(self):
        for n in range(1, 20):
            row = mixed_lattice_certificate(n)
            self.assertEqual(row["order"], 2**n)
            self.assertTrue(row["cyclic_order_2n"])

    def test_receipt_does_not_claim_native_execution(self):
        result = receipt()
        self.assertTrue(result["all_pass"])
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(result["mathematical_family_count"], 1)
        for key in ("native_solid_category_evaluator", "formal_series_solver",
                    "finite_checks_prove_infinite_claims", "Lean_verified"):
            self.assertFalse(result[key])


if __name__ == "__main__":
    unittest.main()
