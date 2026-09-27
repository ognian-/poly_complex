from fractions import Fraction as F

import unittest

from theory285_solid import (
    Quad, cochain_matrix_checks, degree_guard, graded_matrix_checks,
    series_checks, unit_root,
)


class SolidTests(unittest.TestCase):
    def test_quadratic_arithmetic(self):
        omega = Quad(0, 1)
        assert omega * omega - omega + 4 == Quad()
        assert (1 - omega) * omega == Quad(4)
        assert omega.inverse() == (1 - omega) / 4
        for a in range(-8, 9):
            for b in range(-8, 9):
                q = Quad(a, b)
                if a or b:
                    assert q * q.inverse() == Quad(1)
                assert q.conjugate().conjugate() == q


    def test_selected_root(self):
        for n in range(3, 65):
            r = unit_root(n)
            assert r % 2 == 1
            assert (1 - r) % 4 == 0
            assert (r * r - r + 4) % (2 ** n) == 0


    def test_series_and_inverse(self):
        assert series_checks()["coefficients"] == 13


    def test_actual_primitive_matrix_identities(self):
        assert cochain_matrix_checks()["native_primitive_matrix_companions"] == 13


    def test_separability_hostiles_and_graded_identity(self):
        receipt = graded_matrix_checks()
        assert receipt["averaging_an_invertible_matrix_to_zero"]
        assert receipt["noncommuting_averaged_control_pairs"] > 0


    def test_degree_guard(self):
        for bad in [True, False, -1, 13, 1.0, "3", None, [], {}, F(1)]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                degree_guard(bad)


    def test_precision_guard(self):
        for bad in [True, 2, 513, 32.0]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                unit_root(bad)


    def test_zero_inverse_rejected(self):
        with self.assertRaises(ZeroDivisionError):
            Quad().inverse()


if __name__ == "__main__":
    unittest.main()
