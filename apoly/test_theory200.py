#!/usr/bin/env python3
"""Independent unit tests for Theory 200 native mathematics."""
from __future__ import annotations

import math
import unittest

from theory200_math import (
    Q, addressed_two_vertex_spectrum, bass_serre_spectral_packet, braid_tl_packet,
    circle_laplacian_cdf, circle_quadrature_packet, cyclic_cover_packet,
    free_product_defect_family, hilbert_complex_schema, k7_tl_bijection_packet,
    planar_standard_invariant_schema, subfactor_l2_packet, tl_packet,
    weak_log_counterexample,
)


class Theory200Tests(unittest.TestCase):
    def test_hilbert_fields(self):
        self.assertEqual(len(hilbert_complex_schema()["fields"]), 7)

    def test_local_spectral_sum(self):
        row = addressed_two_vertex_spectrum()
        self.assertEqual(sum(atom["weight"] for atoms in row["local_measures"].values() for atom in atoms), 2)

    def test_circle_endpoints(self):
        self.assertEqual(circle_laplacian_cdf(0), 0)
        self.assertEqual(circle_laplacian_cdf(4), 1)

    def test_circle_near_zero(self):
        row = circle_quadrature_packet()
        self.assertAlmostEqual(row["near_zero_rows"][-1]["cdf_over_sqrt_lambda"], 1 / math.pi, places=8)

    def test_circle_ns(self):
        row = circle_quadrature_packet()
        self.assertLess(abs(row["near_zero_rows"][-1]["ns_doubled_slope"] - 1), 0.1)

    def test_circle_logdet(self):
        self.assertLess(abs(circle_quadrature_packet()["numeric_log_moment"]), 2e-4)

    def test_cyclic_pdet(self):
        for row in cyclic_cover_packet()["rows"]:
            self.assertLess(abs(row["pseudodeterminant"] - row["n"] ** 2) / row["n"] ** 2, 1e-10)

    def test_cyclic_heat(self):
        row = cyclic_cover_packet()["rows"][-1]
        self.assertLess(max(sample["error"] for sample in row["heat"]), 1e-10)

    def test_weak_log(self):
        row = weak_log_counterexample()["family"][-1]
        self.assertEqual(row["mass_near_zero"], Q(1, 32))
        self.assertEqual(row["log_moment"], -32)

    def test_bass_weights(self):
        row = bass_serre_spectral_packet()
        self.assertEqual(row["unimodular_type_weights"], [Q(3, 5), Q(2, 5)])
        self.assertTrue(row["weights_agree"])

    def test_bass_cavity(self):
        row = bass_serre_spectral_packet()
        self.assertLess(max(sample["cavity_residual"] for sample in row["samples"]), 1e-10)

    def test_planar_grades(self):
        self.assertEqual(len(planar_standard_invariant_schema()["independent_gradings"]), 6)

    def test_tl_counts(self):
        self.assertEqual([row["basis_count"] for row in tl_packet()["basis_counts"]], [1, 2, 5, 14, 42, 132])

    def test_tl_relations(self):
        rel = tl_packet()["relations"]
        self.assertTrue(rel["square_has_one_loop_and_same_diagram"])
        self.assertTrue(rel["distant_commute"])
        self.assertTrue(rel["e0e1e0_equals_e0"])

    def test_markov_collision(self):
        row = tl_packet()["markov_trace_collision"]
        self.assertTrue(row["distinct"] and row["same_trace"])

    def test_k7_tl6(self):
        row = k7_tl_bijection_packet()
        self.assertEqual((row["k7_vertices"], row["tl6_basis"], row["facet_count"]), (132, 132, 20))
        self.assertTrue(row["same_pairing_set"])

    def test_braid_relation(self):
        self.assertTrue(braid_tl_packet()["braid_relation_exact"])

    def test_subfactor_controls(self):
        rows = subfactor_l2_packet()["controls"]
        self.assertEqual(rows[1]["numeric"], 0)
        self.assertEqual(rows[2]["exact"], "1/sqrt(5)")
        self.assertEqual(rows[3]["numeric"], 1)

    def test_group_sixth(self):
        self.assertEqual(subfactor_l2_packet()["group_control"]["beta1_free_product"], Q(1, 6))

    def test_defect_family(self):
        rows = free_product_defect_family()["rows"]
        self.assertEqual([row["defect"] for row in rows], [Q(1, 6), Q(0), Q(1)])


if __name__ == "__main__":
    unittest.main()
