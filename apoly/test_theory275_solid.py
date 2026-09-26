"""Bounded exact checks, not execution of the native solid category."""

from dataclasses import replace
import unittest

from theory275_solid import (
    LP, Matrix, ONE, ZERO, MINUS_ONE, certificate, complete_unit_certificate,
    check_common_pole, identity, receipt, reconstruct_nonmonic, recurrence, shift_certificate, truncate,
)


class RecurrenceTests(unittest.TestCase):
    def test_monic_polynomial_certificates(self):
        for coefficients in ((ONE,), (ZERO, ONE), (MINUS_ONE, ONE), (LP.monomial(2), LP.monomial(0, 2), ONE)):
            self.assertTrue(all(certificate(coefficients, 9).verify().values()))

    def test_reconstruction_keeps_supplied_common_pole(self):
        coefficients = (LP.monomial(1, 2), ONE)
        data = recurrence(coefficients, (LP.monomial(-3),), (LP.monomial(-3, 2), LP.monomial(-2, 7)))
        self.assertTrue(all(x.pole_order <= 3 for x in data))

    def test_nonmonic_is_rejected(self):
        with self.assertRaises(ValueError):
            certificate((ONE, LP.monomial(0, -2)), 3)

    def test_monic_nonintegral_coefficients_rejected_for_G_kernel(self):
        with self.assertRaises(ValueError):
            certificate((LP.monomial(-1, -1), ONE), 3)

    def test_wrong_recurrence_and_orientation_are_rejected(self):
        sample = certificate((LP.monomial(0, 2), ONE), 4)
        wrong = Matrix(tuple((ZERO,) * sample.right_inverse.ncols for _ in sample.right_inverse.rows), sample.right_inverse.ncols)
        self.assertFalse(replace(sample, right_inverse=wrong).verify()["right_inverse"])
        with self.assertRaises(ValueError):
            sample.right_inverse @ sample.right_inverse

    def test_shift_orientation(self):
        self.assertTrue(all(shift_certificate(13).values()))

    def test_degree_zero_no_spurious_kernel(self):
        sample = certificate((ONE,), 5)
        self.assertEqual(sample.operator, identity(5))
        self.assertEqual(sample.kernel.ncols, 0)
        self.assertTrue(all(sample.verify().values()))

    def test_complete_unit_inverse_at_several_precisions(self):
        for size in (1, 3, 8):
            for precision in (1, 4, 9):
                self.assertTrue(all(complete_unit_certificate(size, precision).values()))

    def test_complete_unit_does_not_accept_negative_poles(self):
        with self.assertRaises(ValueError):
            truncate(Matrix(((LP.monomial(-1),),), 1), 3)

    def test_insufficient_finite_pole_bound_rejected(self):
        example = Matrix(((LP.monomial(-4), LP.monomial(2)),), 2)
        check_common_pole(example, 4)
        with self.assertRaises(ValueError):
            check_common_pole(example, 3)

    def test_nonmonic_telescoping_and_divisibility(self):
        sequence = (5, -7, 11, 3, -2)
        forcing = tuple(sequence[n] - 2 * sequence[n + 1] for n in range(4))
        self.assertEqual(reconstruct_nonmonic(sequence[0], forcing), sequence)
        with self.assertRaises(ValueError):
            reconstruct_nonmonic(0, (1,))

    def test_exact_input_and_dimension_guards(self):
        for bad in (0, -1, 1.5, True):
            with self.assertRaises(ValueError):
                certificate((ONE,), bad)
        with self.assertRaises(TypeError):
            certificate((1.0,), 3)
        with self.assertRaises(ValueError):
            recurrence((ZERO, ONE), (), (ONE,))
        with self.assertRaises(TypeError):
            reconstruct_nonmonic(True, (1,))

    def test_receipt_preserves_authority_boundaries(self):
        result = receipt()
        self.assertEqual(result["identities_checked"], 134)
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(result["mathematical_family_count"], 1)
        for key in ("native_solid_category_evaluator", "formal_series_solver", "infinite_column_support_decider", "finite_checks_prove_infinite_claims", "Lean_verified"):
            self.assertFalse(result[key])


if __name__ == "__main__":
    unittest.main()
