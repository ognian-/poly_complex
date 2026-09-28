"""Exact companions; native authority also requires the written source bridge."""
import unittest

import sympy as sp

from apoly import theory300_native as native


class Theory300NativeTests(unittest.TestCase):
    def test_boundary_correction_and_actual_faces(self):
        result = native.boundary_correction()
        self.assertEqual(result["dD"], [-1, 1, 1])
        self.assertEqual(result["corrected_boundary"], result["dC"])
        self.assertFalse(result["homotopy_supplied"])

    def test_all_staircase_patterns_and_unique_correction_failure(self):
        result = native.staircase_audit()
        self.assertEqual(result["counts"], [16, 65, 55, 14, 1])
        self.assertEqual(result["patterns"], 151)
        self.assertEqual(len(result["failures"]), 1)
        self.assertEqual(result["failures"][0]["labels"], [2, 0, 2, 1])
        self.assertTrue(native.staircase_audit("C", "Cprime")["admissible"])

    def test_all_words_through_length_three(self):
        result = native.native_word_checks(3, 2)
        self.assertEqual([row["words_checked"] for row in result["levels"]], [3, 9, 27])

    def test_length_four_word_and_concatenation(self):
        shifts = sp.symbols("lambda1:5", nonzero=True)
        receiver = native.alternating_receiver(shifts)
        first, second = (1, 0), (0, 2)
        left = native.word_matrix(receiver, first)*native.word_matrix(receiver, second)
        right = native.word_matrix(receiver, first+second)
        self.assertEqual(left, right)
        expected = sp.prod(shifts)*receiver["b_even"][1]*receiver["b_even"][4]**2
        self.assertEqual(sp.cancel(right[0, 8]-expected), 0)

    def test_independent_shifts_detect_old_receiver_blind_spot(self):
        l1, l2 = sp.symbols("lambda1 lambda2", nonzero=True)
        receiver = native.alternating_receiver((l1, l2))
        e, bmatrix = receiver["e"], receiver["B"]
        defect = sp.factor((e**2*bmatrix-bmatrix*e**2)[0, 4])
        self.assertEqual(sp.cancel(defect-l1*l2*(l2-l1)/receiver["u"]), 0)
        self.assertEqual(defect.subs(l2, l1), 0)
        self.assertNotEqual(defect.subs({l1: 1, l2: 2}), 0)

    def test_right_coefficient_parity_and_noncentral_action(self):
        for n in range(1, 6):
            action = native.right_action_symbols(n)
            u = sp.symbols("u", nonzero=True)
            self.assertEqual(action["theta"], (1-(-1)**n*u)/2)
        action = native.right_action_symbols(3)
        b, u, sv = sp.symbols("b u sv", nonzero=True)
        y1, y2, _ = action["variables"]
        self.assertEqual(action["s"], sv+b*u-u*y1+u*y2)

    def test_exact_input_guards(self):
        for shifts in ([], [0], [True], [1.0], ["lambda"], [sp.Float("1.0")],
                       [sp.oo], [-sp.oo], [sp.zoo], [sp.nan], [sp.Symbol("unknown")]):
            with self.assertRaises(ValueError):
                native.alternating_receiver(shifts)
        receiver = native.alternating_receiver([1])
        for indices in ([], [-1], [True], [1, 2]):
            with self.assertRaises(ValueError):
                native.word_matrix(receiver, indices)
        with self.assertRaises(ValueError):
            native.graph_polynomial("unreviewed", 0, 1)


if __name__ == "__main__":
    unittest.main()
