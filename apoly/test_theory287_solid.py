from fractions import Fraction as F
import unittest

from theory287_solid import (
    matrix, mm, native_identity_controls, nilpotent_quadratic_hostile,
    power_guard, quadratic_controls, rank, reduce_polynomial,
    separator_controls, tensor_identity,
)


class NativeRegularityControls(unittest.TestCase):
    def test_native_right_and_left_identities(self):
        receipt = native_identity_controls()
        self.assertEqual(receipt["unlicensed_commutation_hostiles"], 2)

    def test_quadratic_expansions_are_not_native_separators(self):
        receipt = quadratic_controls()
        self.assertEqual(receipt["reduced_word_counts"]["3"], 11)
        self.assertTrue(receipt["word_nonzero_is_not_native_nonvanishing"])

    def test_cubic_nilpotence_hostile(self):
        receipt = nilpotent_quadratic_hostile()
        self.assertTrue(receipt["c_squared_nonzero"])
        self.assertTrue(receipt["c_cubed_zero"])
        self.assertFalse(receipt["native_normal_tensor_package_asserted"])

    def test_tensor_separator_controls(self):
        receipt = separator_controls()
        self.assertEqual(receipt["exact_tensor_injectivity_cases"], 255)

    def test_exact_rank(self):
        a = matrix([[1, 2, 3], [2, 4, 6], [0, 1, 0]])
        self.assertEqual(rank(a), 2)
        self.assertEqual(rank(tensor_identity(a, 3)), 6)

    def test_power_guard(self):
        for bad in [True, False, -1, 0, 9, 1.0, "3", None, [], {}, F(1)]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                power_guard(bad)

    def test_word_guards(self):
        for word in ["Y", "X" * 25]:
            with self.subTest(word=word), self.assertRaises(ValueError):
                reduce_polynomial({word: F(1)}, (), "X")

    def test_matrix_dimension_guards(self):
        with self.assertRaises(ValueError):
            matrix([])
        with self.assertRaises(ValueError):
            matrix([[1], [1, 2]])
        with self.assertRaises(ValueError):
            mm(matrix([[1, 2]]), matrix([[1, 2]]))


if __name__ == "__main__":
    unittest.main()
