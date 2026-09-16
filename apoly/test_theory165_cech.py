#!/usr/bin/env python3
import unittest

from theory165_cech import chart_packet, cech_operator_chart, full_panel


class ThreeChartTests(unittest.TestCase):
    def test_cohomology_progression(self):
        self.assertEqual(chart_packet(0)["cohomology"],{"H0":1,"H1":6,"H2":0})
        self.assertEqual(chart_packet(1)["cohomology"],{"H0":1,"H1":3,"H2":0})
        self.assertEqual(chart_packet(2)["cohomology"],{"H0":1,"H1":0,"H2":0})

    def test_triple_square(self):
        for degree in range(4):self.assertTrue(chart_packet(degree)["square_zero"])

    def test_transitions(self):
        p=full_panel()["transitions"]
        self.assertTrue(p["coordinate_cocycle"] and p["Jacobian_cocycle"] and p["Hessian_cocycle"])

    def test_curvature(self):
        p=full_panel()["curvature"]
        self.assertTrue(p["pullback_covariant"])
        self.assertTrue(p["same_formula_not_covariant"])

    def test_operator_charts(self):
        for degree in (1,2):self.assertFalse(cech_operator_chart(degree).boundary_square_failures())

    def test_coefficients(self):
        for p in full_panel()["coefficients"]:
            self.assertTrue(p["all_good_preserve_rank"])
            self.assertTrue(p["excluded_primes"])


if __name__=="__main__":unittest.main()
