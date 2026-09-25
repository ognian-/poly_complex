"""Chart, branch, valuation and dimension-drop controls for Theory263."""

from fractions import Fraction
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
from theory263_hodge_bridge import (
    quadratic_node_charts, refined_graph_boundary, pulled_old_unit_boundary,
)
from theory262_semistable import _v


class QuadraticCharts(unittest.TestCase):
    def test_symbolic_chart_maps_both_collisions(self):
        for c in (-2, 2):
            p = quadratic_node_charts(c)
            self.assertTrue(all(x == [] for x in p["exact_residuals"].values()))
            self.assertEqual(p["node_labels"]["W_squared"], -c)
            self.assertEqual(p["component_genera"], [1, 1, 0, 0])
            self.assertEqual(p["arithmetic_genus"], 3)

    def test_independent_chart_overlap(self):
        for z, a in [(2, 3), (Fraction(2, 3), Fraction(-3, 5)), (-2, -1)]:
            R, s, b = z*a, z*a*a, Fraction(1)/a
            self.assertEqual(z*s, R*R)
            self.assertEqual(s*b, R)
            self.assertEqual(s*b*b, z)
            self.assertEqual((-z)*(-a), R)

    def test_bridge_maps_commute_and_need_inverse(self):
        for a in (Fraction(2), Fraction(-3, 5)):
            self.assertEqual(1/(-a), -(1/a))
            self.assertNotEqual(a*a, 1)
            self.assertEqual(a*(1/a), 1)

    def test_reject_unconstructed_receivers(self):
        for e in (1, 3, True, 2.0):
            with self.assertRaises(ValueError):
                quadratic_node_charts(ramification=e)
        for c in (0, True, "2"):
            with self.assertRaises(ValueError):
                quadratic_node_charts(c)
        with self.assertRaises(ValueError):
            quadratic_node_charts(family_id="octic")


class BoundaryControls(unittest.TestCase):
    def test_all_bridges_before_dimension_drop(self):
        p = refined_graph_boundary()
        self.assertEqual(len(p["boundary_cycle"]), 8)
        self.assertEqual(len(p["proper_pushforward_cycle"]), 4)
        self.assertEqual([r["ord_R"] for r in p["boundary_cycle"]], [1]*8)
        self.assertEqual([r["proper_image_dimension"] for r in p["boundary_cycle"]], [1]*4+[0]*4)

    def test_old_pullback_has_ramification_two(self):
        for central in (-2, 2):
            for m in range(-2, 3):
                for a in range(-2, 3):
                    p = pulled_old_unit_boundary(m, a, central_t=central)
                    self.assertEqual(p["unit"]["valuation"], 2*(m+4*a))
                    self.assertEqual([r["coefficient"] for r in p["proper_pushforward_cycle"]],
                                     [str(m+4*a), str(-m-4*a)]*2)

    def test_constant_inverse_and_cancellation(self):
        self.assertFalse(refined_graph_boundary(0, c=2)["boundary_nonzero_by_inherited_detector"])
        self.assertFalse(refined_graph_boundary(8, -1)["boundary_nonzero_by_inherited_detector"])
        self.assertEqual(refined_graph_boundary(-1)["boundary_cycle"][0]["coefficient"], "-1/2")

    def test_unprojected_keeps_bridge_cycles(self):
        p = refined_graph_boundary(odd=False)
        self.assertEqual(len(p["boundary_cycle"]), 4)
        self.assertIsNone(p["odd_bridge_rational_equivalence"])
        self.assertEqual(len(p["proper_pushforward_cycle"]), 2)

    def test_explicit_homogeneous_bridge_divisor(self):
        # Both sections have bidegree (1,1), have no common curve, and
        # vanish respectively along ab=+1 and ab=-1 on the dense torus.
        for a in (Fraction(2), Fraction(-3, 5)):
            self.assertEqual(a*(1/a)-1, 0)
            self.assertNotEqual(a*(1/a)+1, 0)
            self.assertEqual(a*(-1/a)+1, 0)
            self.assertNotEqual(a*(-1/a)-1, 0)

    def test_wrong_carrier_and_inexact_units_rejected(self):
        for kwargs in ({"carrier_id": "octic"}, {"m": True}, {"a": 1.0},
                       {"c": 0}, {"c": 0.5}, {"odd": 1}):
            with self.assertRaises(ValueError):
                refined_graph_boundary(**kwargs)

    def test_detached_outputs_and_nonclaims(self):
        p = refined_graph_boundary()
        p["boundary_cycle"][0]["coefficient"] = "99"
        q = refined_graph_boundary()
        self.assertEqual(q["boundary_cycle"][0]["coefficient"], "1/2")
        for key in ("reduced_central_flat_pullback_claimed", "full_plane_quotient_diagram_constructed",
                    "octic_join_adapter_constructed", "singular_regulator_constructed"):
            self.assertFalse(q[key])


class IndependentSourceControl(unittest.TestCase):
    def test_projective_braid_scalar_factorization_falsifier(self):
        # Standard reduced Burau B3 matrices, computed independently of
        # the source's asserted one-variable factorization.
        t = _v("t")
        one, zero = t**0, 0*t
        s1 = [[-t, one], [zero, one]]
        s2 = [[one, zero], [t, -t]]
        identity = [[one, zero], [zero, one]]
        def mm(a, b):
            return [[sum((a[i][k]*b[k][j] for k in range(2)), zero)
                     for j in range(2)] for i in range(2)]
        delta = mm(mm(s1, s2), s1)
        for i in range(2):
            for j in range(2):
                self.assertEqual((mm(delta, delta)[i][j]-t**3*identity[i][j]).residual(), [])
                self.assertEqual((mm(mm(s1, s2), s1)[i][j]-mm(mm(s2, s1), s2)[i][j]).residual(), [])
        u = mm(s1, delta)
        square = mm(u, u)
        m = [[identity[i][j]-_v("t", -3)*square[i][j] for j in range(2)] for i in range(2)]
        determinant = m[0][0]*m[1][1]-m[0][1]*m[1][0]
        self.assertEqual((determinant-(one+t+t**2)).residual(), [])
        # f(t^(3/2))*f(-t^(3/2)) can have exponents only in 3Z.
        self.assertEqual([r["exponents"][3] for r in determinant.residual()], [0, 1, 2])


if __name__ == "__main__":
    unittest.main()
