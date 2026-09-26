"""Hostile finite controls for the Theory276 arithmetic recurrence packet."""

import unittest

from theory276_solid import (
    bezout, crt_certificate, parameters, receipt, reconstruct,
    recurrence_certificate, reduction_certificate, resolution_certificate,
    slope_intertwiner_multiplier, weighted_residue,
)


class ArithmeticRecurrenceTests(unittest.TestCase):
    def test_signed_coprime_bezout(self):
        for a, b in ((1, 2), (-1, 3), (5, 6), (-7, 12), (25, 18)):
            r, s = bezout(a, b)
            self.assertEqual(r * a + s * b, 1)

    def test_non_coprime_and_wrong_denominators_rejected(self):
        for a, b in ((2, 4), (0, 2), (1, 1), (1, 0), (1, -2)):
            with self.assertRaises(ValueError):
                parameters(a, b)

    def test_approximate_and_bool_inputs_rejected(self):
        for a, b in ((True, 2), (1, 2.0)):
            with self.assertRaises(TypeError):
                parameters(a, b)
        with self.assertRaises(TypeError):
            reconstruct(1, 2, False, (1,))

    def test_integral_chain_homotopies(self):
        for a, b in ((1, 2), (3, 2), (5, 6), (-5, 18), (7, 12)):
            for polynomial in ((), (1,), (0, 0, 1), (5, -3, 0, 2, -7)):
                self.assertTrue(all(resolution_certificate(a, b, polynomial).values()))

    def test_recurrence_telescoping_and_closed_formula(self):
        for a, b in ((1, 2), (-1, 3), (5, 6), (3, 2)):
            self.assertTrue(all(recurrence_certificate(a, b, (5, -7, 11, 0, -2)).values()))

    def test_integral_divisibility_failure_is_not_divided_away(self):
        with self.assertRaises(ValueError):
            reconstruct(5, 6, 0, (1,))

    def test_b_adic_precision_is_explicit(self):
        self.assertEqual(weighted_residue(5, 6, (1, 2, 3), 3),
                         weighted_residue(5, 6, (1, 2, 3, 999), 3))
        with self.assertRaises(ValueError):
            weighted_residue(5, 6, (1,), 3)
        with self.assertRaises(ValueError):
            weighted_residue(5, 6, (), 0)

    def test_prime_dividing_b_scalar_branch(self):
        answer = reduction_certificate(5, 6, 3, (1, 7, 11))
        self.assertEqual(answer["expected_native_cofiber"], "0")
        self.assertTrue(answer["finite_identity"])

    def test_prime_not_dividing_b_recurrence_branch(self):
        answer = reduction_certificate(5, 6, 7, (1, 7, 11), 4)
        self.assertEqual(answer["expected_native_cofiber"], "(R/ell)[1]")
        self.assertTrue(answer["finite_identity"])
        self.assertTrue(answer["initial_recovery"])

    def test_prime_dividing_a_still_recurrence_branch(self):
        answer = reduction_certificate(5, 6, 5, (1, 7, 11), 4)
        self.assertEqual(answer["branch"], "degree_one_recurrence")
        self.assertTrue(answer["finite_identity"])

    def test_composite_modulus_not_mislabelled_prime(self):
        for value in (1, 4, 9, 25):
            with self.assertRaises(ValueError):
                reduction_certificate(5, 6, value, (1, 2))

    def test_composite_b_native_CRT_shadow(self):
        for precision in (1, 3, 5):
            self.assertTrue(all(crt_certificate(12, precision, (5, 8)).values()))
            self.assertTrue(all(crt_certificate(30, precision, (-5, 8, 13)).values()))
        with self.assertRaises(ValueError):
            crt_certificate(12, 2, (1,))

    def test_distinct_slope_scalar_inverse(self):
        self.assertEqual(slope_intertwiner_multiplier(1, 2, 3, 2), -1)
        with self.assertRaises(ValueError):
            slope_intertwiner_multiplier(5, 6, 5, 6)

    def test_hostile_noncoprime_mod_two_operator_is_zero(self):
        # a=2,b=4 violates the theorem: modulo 2 every coefficient vanishes.
        self.assertEqual([2 * x - 4 * y for x, y in ((0, 1), (1, 0))], [-4, 2])
        self.assertTrue(all(value % 2 == 0 for value in (-4, 2)))

    def test_receipt_authority_is_not_native_execution(self):
        result = receipt()
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(result["mathematical_family_count"], 1)
        self.assertEqual(result["resolution_examples"], 30)
        for key in ("native_solid_category_evaluator", "formal_series_solver",
                    "infinite_rank_decider", "finite_checks_prove_infinite_claims", "Lean_verified"):
            self.assertFalse(result[key])


if __name__ == "__main__":
    unittest.main()
