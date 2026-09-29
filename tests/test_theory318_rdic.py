"""Independent exact controls for the weighted native module cochain receiver."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory318_rdic as r


class RDICModuleTests(unittest.TestCase):
    def test_actual_square_zero_and_contraction(self):
        j, s, p0, p1, k, b = r.constant_complex()
        self.assertEqual(r.multiply(s, j), [[0, 0, 0]])
        self.assertEqual(r.multiply(k, j), r.subtract(r.identity(3), p0))
        self.assertEqual(r.add(r.multiply(j, k), r.multiply(b, s)), r.subtract(r.identity(4), p1))
        self.assertEqual(r.multiply(s, b), [[1]])
        self.assertEqual(r.multiply(p1, r.RESIDUAL), [[F(12, 19)], [F(8, 19)], [F(16, 19)], [F(12, 19)]])

    def test_default_diffuse_module(self):
        out = r.receive_packet(r.example_packet())
        self.assertEqual(out["cochain_trace_dimensions"], ["3/2", "2", "1/2"])
        self.assertEqual(out["reduced_cohomology_trace_dimensions"], ["1/2", "1/2", "0"])
        self.assertTrue(out["test_cycle_reduced_zero"])
        self.assertFalse(out["test_cycle_L2_primitive_exists"])
        self.assertFalse(out["image_closed"])
        self.assertFalse(out["all_closed_cycles_fill"])
        self.assertFalse(out["nonlinear_module_polynomial_lift_constructed"])

    def test_three_filling_regimes(self):
        expected = [("0", True, True, True), ("1/4", True, False, False),
                    ("1/2", False, False, False), ("1", False, False, False)]
        for exponent, l2, bounded, uniform in expected:
            p = r.example_packet()
            p["weight_exponent"] = exponent
            out = r.receive_packet(p)
            self.assertEqual(out["test_cycle_L2_primitive_exists"], l2)
            self.assertEqual(out["test_cycle_bounded_primitive_exists"], bounded)
            self.assertEqual(out["test_cycle_in_bounded_image_norm_closure"], bounded)
            self.assertEqual(out["uniform_minimal_filling_bound"], uniform)
            self.assertEqual(out["reduced_cohomology_trace_dimensions"], ["1/2", "1/2", "0"])

    def test_nondiagonal_actual_projection(self):
        p = r.example_packet()
        p["projection"] = [["1/2", "1/2"], ["1/2", "1/2"]]
        out = r.receive_packet(p)
        self.assertEqual(out["projection_rank"], 1)
        self.assertEqual(out["native_obstruction_pairing"], [["2", "2"], ["2", "2"]])

    def test_normalization_is_not_matrix_entry_count(self):
        p = r.example_packet()
        p["projection"] = [["1", "0", "0"], ["0", "1", "0"], ["0", "0", "0"]]
        out = r.receive_packet(p)
        self.assertEqual(out["fibre_projection_trace"], "2/3")
        self.assertEqual(out["cochain_trace_dimensions"], ["2", "8/3", "2/3"])

    def test_chart_and_connection_checks(self):
        out = r.receive_packet(r.example_packet())["chart_transport"]
        self.assertEqual(out["cochain_cocycle_checks"], 81)
        self.assertEqual(out["chain_intertwining_checks"], 18)
        self.assertEqual(out["connection_transformation_checks"], 27)
        self.assertTrue(out["plain_spatial_derivative_has_overlap_defect"])
        self.assertTrue(out["gauge_trivial_bundle"])
        self.assertFalse(out["spatial_differential_total_complex_constructed"])

    def test_constant_gauge_specialization(self):
        p = r.example_packet()
        p["chart_gauges"] = [["0", "0"] for _ in range(3)]
        p["supplied_transition_01"] = [r.encode(r.identity(n)) for n in [3, 4, 1]]
        out = r.receive_packet(p)
        self.assertFalse(out["chart_transport"]["plain_spatial_derivative_has_overlap_defect"])

    def test_new_fibre_and_measure(self):
        p = r.example_packet()
        t, u = F(2, 3), F(1, 3)
        p["support_measure"], p["fibre"] = str(t), str(u)
        ps = [[r.rational(x) for x in row] for row in p["chart_gauges"]]
        p["supplied_transition_01"] = [r.encode(r.multiply(r.rotation(n, ps[1][d] if d < 2 else 0, u),
            r.transpose(r.rotation(n, ps[0][d] if d < 2 else 0, u)))) for d, n in enumerate([3, 4, 1])]
        out = r.receive_packet(p)
        self.assertEqual(out["module_trace_dimension"], "1/3")
        self.assertEqual(out["chart_transport"]["chart_coordinates"], ["1/3", "1/6", "1/4"])

    def test_nonzero_square_rejects(self):
        p = r.example_packet()
        p["d1"][0][0] = "0"
        with self.assertRaisesRegex(ValueError, "nonzero square"):
            r.receive_packet(p)

    def test_square_zero_but_wrong_native_complex_rejects(self):
        p = r.example_packet()
        p["d0"] = [["0"] * 3 for _ in range(4)]
        with self.assertRaisesRegex(ValueError, "actual Theory306"):
            r.receive_packet(p)

    def test_equal_ranks_are_not_chain_intertwiners(self):
        p = r.example_packet()
        p["supplied_transition_01"] = [r.encode(r.identity(n)) for n in [3, 4, 1]]
        with self.assertRaisesRegex(ValueError, "intertwining"):
            r.receive_packet(p)

    def test_wrong_module_data_reject(self):
        for key, value in [("handedness", "left"), ("coefficient", "R"),
                           ("projection", [["1", "1"], ["0", "0"]]),
                           ("projection", [["0", "0"], ["0", "0"]])]:
            p = r.example_packet()
            p[key] = value
            with self.assertRaises(ValueError):
                r.receive_packet(p)

    def test_literal_rational_guards(self):
        for value in [True, 1, 0.5, "1/0", "1/2+1/2", "1e2", "01", "2/2", "-0", "9" * 65]:
            p = r.example_packet()
            p["weight_exponent"] = value
            with self.assertRaises(ValueError, msg=repr(value)):
                r.receive_packet(p)

    def test_domain_guards(self):
        for key, value in [("weight_exponent", "-1"), ("support_measure", "0"),
                           ("support_measure", "2"), ("weight_amplitude", "0"),
                           ("fibre", "1/4"), ("fibre", "3/4")]:
            p = r.example_packet()
            p[key] = value
            with self.assertRaises(ValueError):
                r.receive_packet(p)

    def test_extra_claims_and_tuple_aliases_reject(self):
        p = r.example_packet()
        p["reduced_cohomology_vanishes"] = True
        with self.assertRaises(ValueError):
            r.receive_packet(p)
        p = r.example_packet()
        p["chart_gauges"] = tuple(p["chart_gauges"])
        with self.assertRaises(ValueError):
            r.receive_packet(p)

    def test_no_cache_or_input_aliasing(self):
        p = r.example_packet()
        original = deepcopy(p)
        out = r.receive_packet(p)
        self.assertEqual(p, original)
        out["input"]["projection"][0][0] = "0"
        self.assertEqual(r.receive_packet(p)["input"], original)


if __name__ == "__main__":
    unittest.main()
