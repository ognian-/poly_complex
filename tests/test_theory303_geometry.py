import json
import unittest

import sympy as s

from apoly.theory302_hodge import containment_residual, joined_equations
from apoly.theory303_geometry import (
    isotropic_rows, orthogonal_profile, receipt, two_block_projective_cycle,
)


class Theory303GeometryTests(unittest.TestCase):
    def test_native_complete_intersection_equations_both_components_and_charts(self):
        for kinds in (("surface4", "surface4"), ("surface4", "six6"), ("six6", "six6")):
            for component in ("plus", "minus"):
                for chart in ("finite", "reciprocal"):
                    for parameter in (0, 1, -1, s.Rational(3, 2)):
                        p = two_block_projective_cycle(kinds, chart, parameter, component)
                        self.assertEqual(containment_residual(p), 0)
                        self.assertTrue(p["all_fibers_saturated_flat_CI"])

    def test_full_parameter_ideal_transform_invertible_on_each_chart(self):
        t = s.Symbol("t")
        p1, p2, h1, h2 = s.symbols("p1 p2 h1 h2")
        for f, g in (((p1+t*h2, p2-t*h1), (h1, h2)),
                     ((t*p1+h2, t*p2-h1), (p2, -p1))):
            matrix = s.Matrix(f+g).jacobian((p1, p2, h1, h2))
            self.assertEqual(matrix.det()**2, 1)
            self.assertEqual(s.expand(sum(a*b for a, b in zip(f, g)) - p1*h1-p2*h2), 0)

    def test_isotropic_rank_two_and_reciprocal_chart_overlap(self):
        t = s.Symbol("t", nonzero=True)
        pairing = s.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
                            [1, 0, 0, 0], [0, 1, 0, 0]])
        for chart in ("finite", "reciprocal"):
            rows = isotropic_rows(chart, t)
            self.assertEqual(rows*pairing*rows.T, s.zeros(2))
            self.assertEqual(rows.rank(), 2)
            self.assertEqual(isotropic_rows(chart, 0).rank(), 2)
        self.assertEqual(isotropic_rows("reciprocal", 1/t), isotropic_rows("finite", t)/t)

    def test_boundary_is_actual_cofactor_ideal_not_zero_equations(self):
        kinds = ("surface4", "surface4")
        _, f, g = joined_equations(kinds)
        plus = two_block_projective_cycle(kinds, "reciprocal", 0)
        minus = two_block_projective_cycle(kinds, "reciprocal", 0, "minus")
        for actual, expected in zip(plus["f"], (f[0], g[3], f[2], -g[1])):
            self.assertEqual(s.expand(actual-expected), 0)
        for actual, expected in zip(minus["f"], (f[0], g[3], f[2], -f[1])):
            self.assertEqual(s.expand(actual-expected), 0)
        self.assertTrue(plus["is_boundary_of_finite_chart"])
        self.assertFalse(plus["all_fibers_smooth"])
        self.assertFalse(plus["all_fibers_integral"])

    def test_profiles_and_opposite_chow_degree_control(self):
        for k in range(1, 9):
            p = orthogonal_profile((2, 4)*k)
            self.assertEqual(p["component_count"], 2)
            self.assertEqual(p["component_dimension"], k*(k-1)//2)
            self.assertEqual(8*p["opposite_sum_hyperplane_coefficient"], 2*p["cycle_degree"])
        self.assertEqual(orthogonal_profile((1, 1))["component_count"], 1)
        self.assertIsNone(orthogonal_profile((1, 1))["opposite_sum_hyperplane_coefficient"])
        self.assertEqual(orthogonal_profile((2, 4, 2, 4))["each_component"], "P1")
        self.assertEqual(orthogonal_profile((2, 4)*3)["each_component"], "P3")

    def test_wrong_boundary_cofactors_rejected_by_exact_identity(self):
        p = two_block_projective_cycle(("surface4", "surface4"), "reciprocal", 0)
        _, _, old_g = joined_equations(("surface4", "surface4"))
        self.assertNotEqual(containment_residual(dict(p, g=old_g)), 0)

    def test_coefficient_and_input_guards(self):
        good = (("surface4", "surface4"), "finite", 0)
        for parameter in (True, 0.5, s.Float("0.5"), "1", s.Symbol("t"), s.oo, s.zoo, s.I):
            with self.assertRaises(ValueError):
                two_block_projective_cycle(good[0], good[1], parameter)
        for kinds in ((), ("point2", "surface4"), ("surface4",)*3, ["surface4", "surface4"]):
            with self.assertRaises(ValueError):
                two_block_projective_cycle(kinds, "finite", 0)
        for chart in ("infinity", True, None):
            with self.assertRaises(ValueError):
                two_block_projective_cycle(good[0], chart, 0)
        with self.assertRaises(ValueError):
            two_block_projective_cycle(*good, component="third")
        for degrees in ((), (5,), (True,), [2, 4]):
            with self.assertRaises(ValueError):
                orthogonal_profile(degrees)
        p = two_block_projective_cycle(*good)
        self.assertFalse(p["defined_over_Q"])
        self.assertFalse(p["coefficient_descent_supplied"])
        self.assertIn("a^4=2", p["coefficient_field"])

    def test_receipt_is_scoped(self):
        r = json.loads(json.dumps(receipt()))
        self.assertEqual(len(r["examples"]), 24)
        self.assertEqual(r["automatic_promotions"], 0)
        self.assertIn("all Hilbert components of X classified", r["not_claimed"])
        self.assertEqual(sum(row["boundary"] for row in r["examples"]), 6)


if __name__ == "__main__":
    unittest.main()
