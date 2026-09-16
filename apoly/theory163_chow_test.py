#!/usr/bin/env python3
"""Independent exact tests for the Theory 163 Chow--Wasserstein client."""
from __future__ import annotations

from fractions import Fraction as Q
import unittest

from theory163_chow import (
    MetricClientPoint,
    SOURCE,
    ZeroCycle,
    compute,
    curvature_coefficients,
    curvature_normalization_census,
    factor_log_value,
    moment,
    quadratic_endpoint_fixture,
    quartic_branch_addresses,
    reconstruct_fixed_degree,
    route_pair,
    w2_line_squared,
    weighted_mixture,
)


class ZeroCycleTests(unittest.TestCase):
    def test_fixed_degree_reconstruction(self):
        cycle = ZeroCycle.from_dict({"a": 3, "b": 2})
        self.assertEqual(reconstruct_fixed_degree(5, cycle.histogram()), cycle)
        with self.assertRaises(ValueError):
            reconstruct_fixed_degree(4, cycle.histogram())

    def test_scale_is_erased_only_by_normalization(self):
        cycle = ZeroCycle.from_dict({"a": 1, "b": 2})
        scaled = cycle.scale(7)
        self.assertEqual(cycle.histogram(), scaled.histogram())
        self.assertNotEqual(cycle.degree, scaled.degree)
        self.assertNotEqual(cycle.factor_exponents(), scaled.factor_exponents())
        self.assertEqual(curvature_coefficients(cycle), curvature_coefficients(scaled))

    def test_graded_mixture(self):
        left = ZeroCycle.from_dict({"a": 1, "b": 1})
        right = ZeroCycle.from_dict({"a": 1, "c": 2})
        row = weighted_mixture(left, right)
        self.assertTrue(row["exact"])
        self.assertEqual(dict(row["mixture"]),
                         {"a": Q(2, 5), "b": Q(1, 5), "c": Q(2, 5)})

    def test_exact_line_wasserstein(self):
        left = ZeroCycle.from_dict({"p": 1, "q": 1})
        right = ZeroCycle.from_dict({"p": 1, "r": 1})
        positions = {"p": 0, "q": 1, "r": 2}
        self.assertEqual(w2_line_squared(left, left.scale(9), positions), 0)
        self.assertEqual(w2_line_squared(left, right, positions), Q(1, 2))

    def test_log_and_moment_have_different_grades(self):
        cycle = ZeroCycle.from_dict({"a": 1, "b": 2})
        values = {"a": Q(4), "b": Q(-1)}
        self.assertEqual(factor_log_value(cycle, values), 2)
        self.assertEqual(factor_log_value(cycle.scale(3), values), 6)
        self.assertEqual(moment(cycle, values), Q(2, 3))
        self.assertEqual(moment(cycle.scale(3), values), Q(2, 3))


class BranchAndSourceTests(unittest.TestCase):
    def point(self, branch, resolution):
        return MetricClientPoint(
            semantic_key="C", degree=4, measure_key="mu_C",
            normalization_branch=branch, resolution_address=resolution)

    def test_resolution_collapse_and_branch_split_are_opposite_routes(self):
        a = self.point("12", "r1")
        a2 = self.point("12", "r2")
        b = self.point("13", "r3")
        self.assertEqual(route_pair(a, a2)["signal"], "resolution-collapse")
        split = route_pair(a, b)
        self.assertEqual(split["signal"], "normalization-split")
        self.assertTrue(split["same_measure"])

    def test_inconsistent_same_semantic_key_is_rejected(self):
        a = self.point("12", "r1")
        bad = MetricClientPoint(
            semantic_key="C", degree=4, measure_key="not-mu-C",
            normalization_branch="12", resolution_address="r2")
        self.assertEqual(route_pair(a, bad)["signal"], "inconsistent-client")

    def test_quartic_pair_addresses(self):
        self.assertEqual(quartic_branch_addresses(2), ("p1+p2",))
        self.assertEqual(quartic_branch_addresses(3),
                         ("p1+p2", "p1+p3", "p2+p3"))
        for invalid in (0, 1, 4):
            with self.assertRaises(ValueError):
                quartic_branch_addresses(invalid)

    def test_source_pin_and_v2_endpoint_shadow(self):
        self.assertEqual(
            SOURCE["v2"]["source_sha256"],
            "f53545931145d5cc1d8b8d414d58cbd14b64608a373e7cb4a4fa4081dd29d11b",
        )
        self.assertNotEqual(SOURCE["v1"]["source_sha256"],
                            SOURCE["v2"]["source_sha256"])
        self.assertTrue(quadratic_endpoint_fixture()["all_exact"])

    def test_curvature_normalization(self):
        self.assertTrue(all(row["equal"] for row in curvature_normalization_census(12)))

    def test_full_panel_scope_firewall(self):
        panel = compute()
        self.assertFalse(any(panel["scope_stops"].values()))
        self.assertFalse(panel["source_diff"]["global_dependency_reproof"])
        self.assertTrue(panel["quartic"]["delta3"]["all_branch_splits"])


if __name__ == "__main__":
    unittest.main()
