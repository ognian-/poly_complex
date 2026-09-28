"""Independent source-recursion audit, not a reassertion of source authority."""
import sys
from pathlib import Path
import unittest
from fractions import Fraction as Q
from itertools import product
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory314_transfer as t


class CorrectedTransferTests(unittest.TestCase):
    def test_full_receipt(self):
        r = t.receipt()
        self.assertEqual(r["full_interval_coderivation_checks_arities1to5"], 363)
        self.assertEqual(r["full_shifted_shuffle_checks_arities2to5"], 1278)
        self.assertEqual(r["source_operation_reconstruction_checks_arities3to5"], 351)

    def test_printed_bernoulli_identity_is_actually_false(self):
        self.assertEqual(t.integral(t.source_b_poly(2)), Q(-1, 12))
        self.assertEqual(-t.bernoulli(3)/2, 0)
        self.assertNotEqual(t.integral(t.source_b_poly(2)), -t.bernoulli(3)/2)
        self.assertEqual(t.bernoulli(4)/6, Q(-1, 180))
        self.assertNotEqual(t.bernoulli(4)/6, t.integral(t.source_b_poly(2)))

    def test_corrected_index_both_polynomial_and_integral(self):
        from math import factorial
        for k in range(2, 12):
            self.assertEqual(t.source_b_poly(k), t.bernoulli_b_poly(k))
            self.assertEqual(t.integral(t.source_b_poly(k)),
                             Q((-1)**(k+1), factorial(k))*t.bernoulli(k))

    def test_independent_match_to_existing_native_interval_after_sign_conversion(self):
        # Changed dependency: the source's corrected signs must reach the
        # already-established interval receiver, not merely share a denominator.
        from theory292_coherence import basis_b
        for n in range(1, 6):
            for word in product(range(3), repeat=n):
                old = basis_b(1, word)
                if old.degree == 0:
                    old_vector = old.values+(Q(0),)
                elif old.degree == 1:
                    old_vector = (Q(0), Q(0))+old.values
                else:
                    old_vector = (Q(0),)*3
                self.assertEqual(t.b(word), old_vector)

    def test_wrong_source_coefficient_breaks_actual_coderivation_identity(self):
        original = t.b
        def wrong(word):
            value = original(word)
            return tuple(q/15 for q in value) if len(word) == 3 else value
        with patch.object(t, "b", wrong):
            self.assertNotEqual(t.coderivation_residual((0, 0, 2)), (Q(0),)*3)

    def test_arity_five_sign_is_not_extrapolated_from_arity_three(self):
        word = (0, 2, 2, 2, 2)
        self.assertEqual(t.project(t.source_vertex(word))[2], Q(1, 720))
        self.assertEqual(t.sign_conversion(word), -1)
        self.assertEqual(t.b(word)[2], Q(-1, 720))

    def test_invalid_coefficients_and_basis_guards(self):
        for bad in (True, 0.0, 1.5):
            with self.assertRaises(ValueError):
                t.Form(0, (bad,))
        for word in ((True,), (3,), (), (0,)*6):
            with self.assertRaises(ValueError):
                t.b(word)
        with self.assertRaises(ValueError):
            t.Form(2, (Q(1),))
        with self.assertRaises(ValueError):
            t.lift_vector((Q(1), Q(0), Q(1)), 0)


if __name__ == "__main__":
    unittest.main()
