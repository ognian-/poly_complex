"""Hostile exact checks; not a proof of native solid-category claims."""

import unittest
from fractions import Fraction

from theory277_solid import (
    content, crt_certificate, integral_divide, inverse_denominator, jet_certificate,
    jordan, matrix_power, prime_recurrence, receipt, resolution_certificate,
    sylvester_certificate,
)


class NativeJetFiniteTests(unittest.TestCase):
    def test_integral_chain_maps_and_both_homotopies(self):
        for a, b in ((1, 2), (-5, 18), (5, 6)):
            for r in (1, 2, 4):
                checks = resolution_certificate(a, b, r, (5, -3, 0, 1), tuple((j, 2, -1) for j in range(r)))
                self.assertTrue(all(checks.values()), checks)

    def test_nilpotent_inverse_is_integral(self):
        self.assertEqual(inverse_denominator(1, 2, 2), (0, 2, -2))

    def test_non_coprime_coefficients_rejected(self):
        for a, b in ((2, 4), (0, 2), (6, 9)):
            with self.assertRaises(ValueError):
                inverse_denominator(a, b, 2)

    def test_unit_denominator_not_admitted_as_nonzero_jet(self):
        with self.assertRaises(ValueError):
            inverse_denominator(3, 1, 2)

    def test_multiplicity_guard(self):
        for r in (0, -1):
            with self.assertRaises(ValueError):
                inverse_denominator(1, 2, r)
        with self.assertRaises(TypeError):
            inverse_denominator(1, 2, True)

    def test_no_approximate_arithmetic(self):
        with self.assertRaises(TypeError):
            inverse_denominator(1.0, 2, 2)
        with self.assertRaises(TypeError):
            integral_divide((1.0, 1), (1,))

    def test_failed_integral_division_not_silently_rationalized(self):
        with self.assertRaises(ValueError):
            integral_divide((1,), (2,))
        with self.assertRaises(ValueError):
            integral_divide((0, 1), (1, 1))

    def test_dual_jordan_orientation_and_exact_nilpotence(self):
        for r in range(1, 8):
            self.assertTrue(all(jet_certificate(5, 6, r).values()))
            self.assertEqual(matrix_power(jordan(r), r - 1)[0][-1], 1)

    def test_equal_slope_kernel_and_cokernel_minimum(self):
        for r, s in ((1, 1), (1, 5), (2, 4), (4, 2), (4, 4)):
            self.assertTrue(all(sylvester_certificate(5, 6, r, 5, 6, s).values()))

    def test_distinct_slope_finite_inverse(self):
        for r, s in ((1, 1), (2, 4), (4, 2)):
            self.assertTrue(all(sylvester_certificate(1, 2, r, 4, 3, s).values()))

    def test_primitive_constant_rational_zero_branch(self):
        for p in ((1,), (-1,)):
            self.assertEqual(content(p), 1)
            answer = prime_recurrence(p, 5, (1, 2, 3), ())
            self.assertEqual(answer["degree"], 0)
            self.assertEqual(answer["expected_W_reduction"], "0")
            self.assertTrue(answer["finite_identity"])

    def test_noncoprime_prime_zero_operator(self):
        self.assertEqual(content((4, -16, 16)), 4)
        self.assertEqual(prime_recurrence((4, -16, 16), 2, (1, 2), ())["branch"], "zero_operator")

    def test_mod_prime_degree_drop_retained(self):
        answer = prime_recurrence((3, 2, 6), 3, (5, -1, 7), (4,))
        self.assertEqual(answer["degree"], 1)
        self.assertTrue(answer["finite_identity"])
        with self.assertRaises(ValueError):
            prime_recurrence((3, 2, 6), 3, (5,), (4, 8))

    def test_prime_label_and_zero_polynomial_guards(self):
        with self.assertRaises(ValueError):
            prime_recurrence((1, -2), 9, (1,), (0,))
        with self.assertRaises(ValueError):
            content((0, 0))

    def test_rational_repeated_factor_CRT(self):
        self.assertTrue(all(crt_certificate(((1, 2, 2), (4, 3, 3))).values()))

    def test_repeated_slope_not_mislabelled_comaximal(self):
        with self.assertRaises(ValueError):
            crt_certificate(((1, 2, 2), (1, 2, 3)))

    def test_integral_CRT_collision_mod_five(self):
        self.assertEqual((1 - 2 * 3) % 5, 0)
        self.assertEqual((4 - 3 * 3) % 5, 0)
        self.assertNotEqual(Fraction(1, 2), Fraction(4, 3))
        # An actual finite kernel prefix exhibits the nonzero nilpotent shift.
        sequence = tuple(pow(3, n, 5) * n % 5 for n in range(8))
        first = tuple((sequence[n + 1] - 3 * sequence[n]) % 5 for n in range(7))
        self.assertNotEqual(first[0], 0)
        self.assertTrue(all((first[n + 1] - 3 * first[n]) % 5 == 0 for n in range(6)))

    def test_finite_prefix_does_not_force_extension(self):
        # Matching first three recurrence coordinates does not determine the fourth.
        x, y = (1, 2, 4, 8), (1, 2, 4, 9)
        self.assertEqual(x[:3], y[:3])
        self.assertEqual(x[3] - 2 * x[2], 0)
        self.assertNotEqual(y[3] - 2 * y[2], 0)

    def test_receipt_authority_is_bounded(self):
        result = receipt()
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(result["mathematical_family_count"], 1)
        for key in ("native_solid_category_evaluator", "formal_series_solver",
                    "finite_checks_prove_infinite_claims", "Lean_verified"):
            self.assertFalse(result[key])


if __name__ == "__main__":
    unittest.main()
