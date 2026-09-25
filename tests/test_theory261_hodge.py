"""Finite arithmetic controls, distinct from the geometric proof authority."""

from fractions import Fraction
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))

from theory261_hodge import (
    even_hyperelliptic_canonical_divisor,
    localization_orders,
    punctured_p1_unit,
    split_cover_central_branches,
    split_cube_ext2_kernel,
    unit_cycle_grading,
)


class UnitBoundaryTests(unittest.TestCase):
    def test_gm_generator_and_constant(self):
        out = punctured_p1_unit(1, [0], [1])
        self.assertEqual(out["divisor"], [{"point": "0", "order": 1},
                                         {"point": "infinity", "order": -1}])
        self.assertEqual(out["realization_target"], {"BM_degree": 1, "weight_grade": 0, "rank": 1})
        constant = punctured_p1_unit(2, [0], [0])
        self.assertFalse(constant["boundary_nonzero"])
        self.assertFalse(constant["full_Deligne_regulator_claim"])

    def test_open_boundary_product_and_poles(self):
        out = punctured_p1_unit("-7/3", [0, 1, "3/2"], [2, -3, 4])
        self.assertEqual([r["order"] for r in out["divisor"]], [2, -3, 4, -3])
        self.assertEqual(out["divisor_degree"], 0)
        self.assertEqual(out["realization_target"]["rank"], 3)

    def test_divisor_is_additive(self):
        for n in range(-4, 5):
            for m in range(-4, 5):
                a = punctured_p1_unit(2, [0], [n])
                b = punctured_p1_unit(3, [0], [m])
                ab = punctured_p1_unit(6, [0], [n + m])
                self.assertEqual([x["order"] + y["order"] for x, y in zip(a["divisor"], b["divisor"])],
                                 [x["order"] for x in ab["divisor"]])

    def test_strict_exact_input_rejections(self):
        bad = [(0, [0], [1]), (True, [0], [1]), (1.0, [0], [1]),
               (1, [0, "0/2"], [1, 2]), (1, [0], [True]),
               (1, [0], [1.0]), (1, [0], []), ("1/0", [0], [1]),
               (1, [0.1], [1]), ("1.5", [0], [1])]
        for args in bad:
            with self.subTest(args=args), self.assertRaises(ValueError):
                punctured_p1_unit(*args)

    def test_affine_line_no_boundary_h1(self):
        out = punctured_p1_unit(Fraction(3, 2), [], [])
        self.assertEqual(out["realization_target"]["rank"], 0)
        self.assertFalse(out["boundary_nonzero"])

    def test_octic_total_family_grading(self):
        out = unit_cycle_grading(5, 2)
        self.assertEqual(out["source"], {"codimension": 3, "higher_degree": 1, "homological_index": 2})
        self.assertEqual(out["boundary"], {"dimension": 4, "codimension": 2,
                                           "higher_degree": 0, "homological_index": 2})
        self.assertEqual((out["BM_source_degree"], out["BM_boundary_degree"], out["weight_grade"]),
                         (5, 4, -4))
        self.assertFalse(out["geometric_hypotheses_verified"])

    def test_codimension_guard_and_no_boolean_dimensions(self):
        for args in [(0, 0), (4, 4), (True, 0), (5, -1), (5, 2.0)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                unit_cycle_grading(*args)

    def test_central_branch_multiplicity_not_cover_degree(self):
        out = split_cover_central_branches()
        self.assertEqual(len(out["branches"]), 4)
        self.assertEqual(out["all_central_multiplicities"], [1, 1, 1, 1])
        self.assertEqual(localization_orders(out["all_central_multiplicities"], 1), [1, 1, 1, 1])
        self.assertEqual(localization_orders(out["all_central_multiplicities"], 0), [0, 0, 0, 0])
        self.assertFalse(out["cycle_classes_identified_across_branches"])

    def test_ramified_hostile_and_inverse_unit(self):
        self.assertEqual(localization_orders([8], 1), [8])
        self.assertEqual(localization_orders([1, 2], -3), [-3, -6])
        for args in [([], 1), ([0], 1), ([True], 1), ([1], 1.0)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                localization_orders(*args)


class SemiregularityAndCurveTests(unittest.TestCase):
    def test_split_cube_trace_kernel(self):
        out = split_cube_ext2_kernel()
        self.assertEqual(out["sectors"], {"diagonal": 216, "even_to_odd_edge": 36,
                                          "odd_to_even_edge": 24, "distance_two": 24,
                                          "distance_three": 0})
        self.assertEqual(out["Ext2_dimension"], 300)
        self.assertEqual(out["semiregularity_kernel_lower_bound"], 84)
        self.assertFalse(out["semiregular"])
        self.assertFalse(out["extends_to_E11"])

    def test_finite_block_trace_hostile(self):
        # Independent scalar-envelope check; the geometric proof uses trace
        # cyclicity and split Atiyah naturality, not these scalar samples.
        for diagonal in [(1, 2, 3), (-2, 0, 7)]:
            for i in range(3):
                for j in range(3):
                    if i == j:
                        continue
                    u = [[int(a == i and b == j) for b in range(3)] for a in range(3)]
                    for q in range(5):
                        self.assertEqual(sum(diagonal[a] ** q * u[a][a] for a in range(3)), 0)

    def test_native_genus_three_marking(self):
        out = even_hyperelliptic_canonical_divisor(3)
        self.assertEqual(out["infinity_orders_dX_over_Y"], [2, 2])
        self.assertEqual(out["normal_function_divisor_coefficients"], [0, 0])
        self.assertTrue(out["pullback_normal_function_zero"])
        self.assertFalse(out["ambient_rank_theorem_pulled_back_as_rank_claim"])

    def test_genus_family_and_guards(self):
        for g in range(2, 10):
            out = even_hyperelliptic_canonical_divisor(g)
            self.assertEqual(out["canonical_degree"], 2 * g - 2)
            self.assertTrue(out["pullback_normal_function_zero"])
        for g in [1, -1, True, 3.0]:
            with self.subTest(g=g), self.assertRaises(ValueError):
                even_hyperelliptic_canonical_divisor(g)


if __name__ == "__main__":
    unittest.main()
