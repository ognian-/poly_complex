"""Exact chart, valuation, carrier and singularity controls for Theory262."""

from fractions import Fraction
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))

from theory262_semistable import (
    FAMILY_ID, PRODUCT_ID, graph_unit_boundary, nodal_ramification_guard,
    octic_collision_packet, semistable_quotient_charts,
)


class ChartTests(unittest.TestCase):
    def test_exact_chart_and_reciprocal_identities(self):
        for c in (-2, 2):
            out = semistable_quotient_charts(c)
            self.assertEqual(len(out["exact_residuals"]), 9)
            self.assertTrue(all(value == [] for value in out["exact_residuals"].values()))
            self.assertEqual(out["family_id"], FAMILY_ID)
            self.assertFalse(out["octic_semistable_model_constructed"])

    def test_two_elliptics_two_nodes_and_genus(self):
        out = semistable_quotient_charts()
        self.assertEqual([x["genus"] for x in out["component_equations"]], [1, 1])
        self.assertEqual([x["ord_r"] for x in out["component_equations"]], [1, 1])
        self.assertEqual([x["W_squared"] for x in out["nodes"]], [-2, -2])
        graph = out["dual_graph"]
        self.assertEqual(graph["edges"] - graph["vertices"] + graph["connected_components"], 1)
        self.assertEqual(out["arithmetic_genus"], 1 + 1 + 1)

    def test_independent_rational_chart_expansion(self):
        # Off-equation values still obey the strict-transform identities.
        for r, w, V, t in [(1, 2, 3, 4), (Fraction(2, 3), -2, 0, 2), (-1, 0, 2, -2)]:
            z, v = r * w, r * r * V
            original = v*v-z**8+t*z**4+r**4
            transformed = V*V-r**4*w**8+t*w**4+1
            self.assertEqual(original, r**4 * transformed)
        for z, s, W, t in [(2, 3, 5, 7), (Fraction(1, 3), -2, 1, -2)]:
            r, v = z*s, z*z*W
            self.assertEqual(v*v-z**8+t*z**4+r**4, z**4*(W*W-z**4+t+s**4))

    def test_source_target_sign_not_same_t(self):
        # At a generic off-equation tuple, the i-square and t reversal are both needed.
        V, r, w, t = 3, 1, 2, 2
        tail = V*V-r**4*w**8+t*w**4+1
        correct = -V*V-1-t*w**4+r**4*w**8
        wrong_t = -V*V-1+t*w**4+r**4*w**8
        self.assertEqual(correct, -tail)
        self.assertNotEqual(wrong_t, -tail)

    def test_reject_foreign_carrier_and_noncollision(self):
        for c in (0, 1, True, 2.0, "2"):
            with self.subTest(c=c), self.assertRaises(ValueError):
                semistable_quotient_charts(c)
        with self.assertRaises(ValueError):
            semistable_quotient_charts(family_id="generic octic")


class BoundaryTests(unittest.TestCase):
    def test_uniformizer_boundary_actual_four_signed_graphs(self):
        out = graph_unit_boundary()
        self.assertEqual(out["carrier_id"], PRODUCT_ID)
        self.assertEqual([x["coefficient"] for x in out["boundary_cycle"]], ["1/2", "-1/2"]*2)
        self.assertEqual([x["central_surface"] for x in out["boundary_cycle"]], ["M x T'", "M x T'", "T x M'", "T x M'"])
        self.assertTrue(out["boundary_nonzero"])
        self.assertFalse(out["central_components_are_direct_sum_in_Chow"])
        self.assertFalse(out["full_singular_regulator_constructed"])

    def test_constant_unit_and_inverse(self):
        constant = graph_unit_boundary(0, 0, 2)
        self.assertFalse(constant["boundary_nonzero"])
        self.assertTrue(all(x["coefficient"] == "0" for x in constant["boundary_cycle"]))
        inverse = graph_unit_boundary(-1)
        self.assertEqual([x["coefficient"] for x in inverse["boundary_cycle"]], ["-1/2", "1/2"]*2)

    def test_ramified_old_parameter_not_uniformizer(self):
        for c in (-2, 2):
            out = graph_unit_boundary(0, 1, central_t=c)
            self.assertEqual(out["unit"]["valuation"], 4)
            self.assertEqual([x["coefficient"] for x in out["boundary_cycle"]], ["2", "-2"]*2)
            self.assertEqual([x["ord_r_on_graph_component"] for x in out["boundary_cycle"]], [1]*4)

    def test_divisor_additivity_and_cancellation(self):
        for m in range(-3, 4):
            for a in range(-2, 3):
                out = graph_unit_boundary(m, a, "-2/3")
                self.assertEqual(out["unit"]["valuation"], m+4*a)
        cancelled = graph_unit_boundary(4, -1)
        self.assertFalse(cancelled["boundary_nonzero"])

    def test_unprojected_and_grading(self):
        out = graph_unit_boundary(2, odd=False)
        self.assertEqual(len(out["boundary_cycle"]), 2)
        self.assertEqual([x["coefficient"] for x in out["boundary_cycle"]], ["2", "2"])
        self.assertEqual(out["source_higher_chow"], {"total_dimension": 3, "codimension": 2, "higher_degree": 1, "homological_index": 1})
        self.assertFalse(out["octic_join_adapter_constructed"])

    def test_product_is_singular_graph_is_regular(self):
        out = graph_unit_boundary()
        self.assertEqual(out["product_total_singular_points"], 4)
        self.assertEqual(out["graph_passes_through_singular_points"], 2)
        self.assertFalse(out["product_total_is_regular"])
        self.assertTrue(out["graph_total_is_regular"])

    def test_strict_inputs(self):
        for kwargs in ({"unit_r_power": True}, {"unit_collision_power": 1.0}, {"constant": 0},
                       {"constant": 1.0}, {"constant": "1/0"}, {"constant": "1.5"},
                       {"carrier_id": "Theory248-octic"}, {"odd": 1}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                graph_unit_boundary(**kwargs)


class OcticAndRamificationTests(unittest.TestCase):
    def test_16_lines_128_distinct_points_both_collisions(self):
        for c in (-2, 2):
            out = octic_collision_packet(c)
            self.assertEqual(out["fibre_singular_line_count"], 16)
            self.assertEqual(out["unramified_total_singular_point_count"], 128)
            points = out["unramified_total_singular_points"]
            keys = {tuple(x["coordinates_mu16_exponents"]) for x in points}
            self.assertEqual(len(keys), 128)
            self.assertTrue(all(x["coordinates_mu16_exponents"][1] is not None for x in points))
            self.assertTrue(all(x["coordinates_mu16_exponents"][4] == 0 for x in points))
            self.assertFalse(out["endpoints_satisfy_extra_gradient"])

    def test_independent_exact_gradient_via_cyclotomic_vectors(self):
        def reduced(terms):
            v = [0]*8
            for coefficient, exponent in terms:
                n = exponent % 16
                v[n % 8] += coefficient * (1 if n < 8 else -1)
            return v
        for c in (-2, 2):
            for row in octic_collision_packet(c)["unramified_total_singular_points"]:
                a, b, _, d, e, _ = row["coordinates_mu16_exponents"]
                gradients = [
                    [(8, 7*a), (4*c, 3*a+4*b)],
                    [(8, 7*b), (4*c, 4*a+3*b)],
                    [(8, 7*d), (-4*c, 3*d+4*e)],
                    [(8, 7*e), (-4*c, 4*d+3*e)],
                    [(1, 4*a+4*b), (-1, 4*d+4*e)],
                ]
                self.assertTrue(all(reduced(g) == [0]*8 for g in gradients))

    def test_ramification_worsens_unresolved_total(self):
        out = octic_collision_packet()
        self.assertEqual(out["ord_r_t_minus_central_t"], 4)
        self.assertEqual(out["ramified_total_singular_locus"], "all 16 central singular lines")
        self.assertFalse(out["strict_semistable_total"])
        self.assertFalse(out["resolution_constructed"])

    def test_nodal_basechange_does_not_preserve_regular_total(self):
        self.assertTrue(nodal_ramification_guard(1)["strict_semistable_at_origin"])
        for e in (2, 4, 8):
            out = nodal_ramification_guard(e)
            self.assertEqual(out["gradient_at_origin"], [0, 0, 0])
            self.assertFalse(out["regular_total_at_origin"])
            self.assertFalse(out["resolution_constructed"])
        for e in (0, -1, True, 1.0):
            with self.subTest(e=e), self.assertRaises(ValueError):
                nodal_ramification_guard(e)

    def test_return_values_are_detached(self):
        out = graph_unit_boundary()
        out["boundary_cycle"][0]["coefficient"] = "999"
        self.assertEqual(graph_unit_boundary()["boundary_cycle"][0]["coefficient"], "1/2")


if __name__ == "__main__":
    unittest.main()
