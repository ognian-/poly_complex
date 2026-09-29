"""Exact native checks, moment regime separators, and changed-receiver hostiles."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory319_rdic as r


def case(kind="power", a="1", b="0"):
    p = r.fixture()
    p.update(weight_kind=kind, weight_exponent=a, zero_length=b)
    return p


class StratifiedRDICTests(unittest.TestCase):
    def test_exact_connection_and_strata(self):
        out = r.receive_packet(r.fixture())
        self.assertTrue(out["square_zero"])
        self.assertEqual(out["reduced_cohomology_trace_dimensions"], ["3/4", "3/4", "0"])
        self.assertEqual(out["closed_image_support_trace_dimension"], "3/4")
        self.assertEqual(out["parallelism"]["normalized_d0_parallel_defect"], [["0"]*3 for _ in range(4)])
        self.assertTrue(out["parallelism"]["rank_jump_obstructs_any_global_smooth_parallel_connection"])
        self.assertFalse(out["parallelism"]["global_smooth_totalization_constructed"])

    def test_three_independent_observers(self):
        outputs = [r.receive_packet(case(*args)) for args in
                   [("power", "0"), ("power", "1/4"), ("power", "1/2"),
                    ("flat", "1/2"), ("flat", "1")]]
        self.assertEqual({tuple(o["reduced_cohomology_trace_dimensions"]) for o in outputs},
                         {("1/2", "1/2", "0")})
        self.assertEqual([o["image_closed"] for o in outputs], [True, False, False, False, False])
        self.assertEqual([o["support_test_cycle_L2_primitive_exists"] for o in outputs],
                         [True, True, False, False, False])
        self.assertEqual([o["degree1_determinant_class"] for o in outputs],
                         [True, True, True, True, False])

    def test_zero_support_is_not_small_positive_weight(self):
        out = r.receive_packet(case("power", "0", "1/4"))
        self.assertTrue(out["image_closed"])
        self.assertTrue(out["support_test_cycle_L2_primitive_exists"])
        self.assertFalse(out["constant_test_cycle_reduced_zero"])
        self.assertFalse(out["constant_test_cycle_L2_primitive_exists"])
        self.assertEqual(out["constant_test_cycle_harmonic_norm_squared"], "7/8")

    def test_identically_zero_differential_has_no_positive_weight_branches(self):
        out = r.receive_packet(case("flat", "1", "1"))
        self.assertEqual(out["reduced_cohomology_trace_dimensions"], ["3/2", "3/2", "0"])
        self.assertTrue(out["image_closed"])
        self.assertTrue(out["degree1_determinant_class"])
        self.assertEqual(out["degree1_positive_gap"], "2")
        self.assertEqual(out["support_test_cycle_minimal_primitive_norm_squared"], "0")
        self.assertTrue(out["parallelism"]["global_smooth_totalization_constructed"])

    def test_nonzero_module_and_measure_are_real_inputs(self):
        p = case("power", "1/4", "1/6")
        p["base_length"] = "2/3"
        p["projection"] = [["1/2", "1/2"], ["1/2", "1/2"]]
        out = r.receive_packet(p)
        self.assertEqual(out["reduced_cohomology_trace_dimensions"], ["1/2", "1/2", "0"])
        self.assertEqual(out["closed_image_support_trace_dimension"], "1/2")

    def test_constant_versus_nonmetric_smooth_parallelism(self):
        constant = r.receive_packet(case("power", "0"))["parallelism"]
        variable = r.receive_packet(case("power", "1"))["parallelism"]
        self.assertTrue(constant["fixed_metric_global_parallel_connection_exists"])
        self.assertFalse(variable["fixed_metric_global_parallel_connection_exists"])
        self.assertTrue(variable["global_smooth_totalization_constructed"])
        self.assertTrue(variable["closed_L2_total_operator_constructed"])
        self.assertFalse(variable["total_operator_right_A_linear"])
        self.assertFalse(variable["total_cohomology_or_spectral_gap_computed"])

    def test_independent_totalization_sign(self):
        j, s, p0, _, _, _ = r.constant_complex()
        q0 = r.subtract(r.identity(3), p0)
        f = [[F(2)], [F(3)], [F(-1)]]
        df = [[F(1)], [F(-2)], [F(4)]]
        u, a = F(1, 2), F(1)
        d0 = r.scale(j, u)
        cov_f = r.add(df, r.scale(r.multiply(q0, f), a/u))
        derivative_d0f = r.add(r.multiply(j, f), r.multiply(d0, df))
        self.assertEqual(r.multiply(d0, cov_f), derivative_d0f)
        self.assertNotEqual(r.add(r.multiply(d0, cov_f), derivative_d0f), r.zeros(4, 1))

    def test_reflection_action_defect_and_smooth_repair(self):
        j, _, p0, _, _, _ = r.constant_complex()
        q0 = r.subtract(r.identity(3), p0)
        u, reflected = F(1, 4), F(3, 4)
        r0 = r.add(p0, r.scale(q0, reflected/u))
        inverse = r.add(p0, r.scale(q0, u/reflected))
        self.assertEqual(r.multiply(r0, inverse), r.identity(3))
        self.assertEqual(r.multiply(r.scale(j, u), r0), r.scale(j, reflected))
        self.assertNotEqual(r.multiply(r.transpose(r0), r0), r.identity(3))
        self.assertNotEqual(r.scale(j, u), r.scale(j, reflected))

    def test_zero_connection_cannot_parallelize_variable_weight(self):
        p = case()
        p["connection_numerators"][0] = r.encode(r.zeros(3, 3))
        with self.assertRaisesRegex(ValueError, "d0 parallelism"):
            r.receive_packet(p)

    def test_d1_connection_must_also_intertwine(self):
        p = case()
        p["connection_numerators"][2] = [["1"]]
        with self.assertRaisesRegex(ValueError, "d1 parallelism"):
            r.receive_packet(p)

    def test_literal_and_domain_guards(self):
        for key, value in [("zero_length", "2"), ("zero_length", "-1"),
                           ("base_length", "0"), ("weight_amplitude", "0"),
                           ("weight_exponent", "-1"), ("weight_kind", "arbitrary"),
                           ("metric", "weight-renormalized"), ("coefficient", "solid"),
                           ("handedness", "left"), ("weight_exponent", True),
                           ("weight_exponent", 1), ("weight_exponent", "2/2"),
                           ("weight_exponent", "1+1"), ("weight_exponent", "1e2")]:
            p = case()
            p[key] = value
            with self.assertRaises(ValueError, msg=(key, value)):
                r.receive_packet(p)
        with self.assertRaises(ValueError):
            r.receive_packet(case("flat", "0"))

    def test_wrong_complex_and_false_projection_reject(self):
        for key, value in [("d0", [["0"]*3 for _ in range(4)]),
                           ("d1", [["0", "0", "0", "1"]]),
                           ("projection", [["0"]]),
                           ("projection", [["1", "1"], ["0", "0"]])]:
            p = case()
            p[key] = value
            with self.assertRaises(ValueError):
                r.receive_packet(p)

    def test_claim_injection_and_aliasing_reject(self):
        p = case()
        p["closed_L2_total_operator_constructed"] = True
        with self.assertRaises(ValueError):
            r.receive_packet(p)
        p = case()
        p["connection_numerators"] = tuple(p["connection_numerators"])
        with self.assertRaises(ValueError):
            r.receive_packet(p)
        p = case()
        original = deepcopy(p)
        out = r.receive_packet(p)
        out["input"]["projection"][0][0] = "0"
        self.assertEqual(p, original)
        self.assertEqual(r.receive_packet(p)["input"], original)


if __name__ == "__main__":
    unittest.main()
