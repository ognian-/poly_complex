from fractions import Fraction as F
import unittest

from theory286_solid import (
    PI, Quartic, coefficient_checks, degree_guard, native_word_identity_checks,
    reduce_word, selected_roots,
)


class SolidTests(unittest.TestCase):
    def test_quartic_relation_and_inverse(self):
        theta = Quartic(0, 1)
        self.assertEqual(theta * theta - theta + Quartic(PI), Quartic())
        for a in range(-4, 5):
            for b in range(-4, 5):
                q = Quartic(a, b)
                self.assertEqual(q.conjugate().conjugate(), q)
                if a or b:
                    self.assertEqual(q * q.inverse(), Quartic(1))

    def test_selected_roots(self):
        for bits in range(4, 65):
            omega, theta = selected_roots(bits)
            self.assertEqual(omega % 2, 1)
            self.assertEqual(theta % 2, 1)
            self.assertEqual((theta * theta - theta + 1 - omega) % 2**bits, 0)
            self.assertEqual((1 - theta) % 4, 0)

    def test_coefficient_trace_norm_relation(self):
        receipt = coefficient_checks()
        self.assertEqual(receipt["coefficient_count"], 13)
        self.assertEqual(receipt["discriminant_norm"], 61)

    def test_exact_native_word_identity(self):
        receipt = native_word_identity_checks()
        self.assertEqual(receipt["finite_separator_controls"], 289)

    def test_unlicensed_commutations_rejected(self):
        self.assertNotEqual(reduce_word("Ns"), reduce_word("sN"))
        self.assertNotEqual(reduce_word("sX"), reduce_word("Xs"))

    def test_literal_degree_guard(self):
        for bad in [True, False, -1, 13, 1.0, "3", None, [], {}, F(1)]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                degree_guard(bad)

    def test_precision_guard(self):
        for bad in [True, 3, 513, 64.0]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                selected_roots(bad)

    def test_word_guards(self):
        for bad in ["Y", "X" * 13]:
            with self.assertRaises(ValueError):
                reduce_word(bad)

    def test_zero_inverse_rejected(self):
        with self.assertRaises(ZeroDivisionError):
            Quartic().inverse()


if __name__ == "__main__":
    unittest.main()
