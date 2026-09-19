#!/usr/bin/env python3
"""Independent native-mathematics tests for Theory 202."""
from __future__ import annotations

import math
import unittest

from theory202_math import (
    Q, annular_tl_packet, coxeter_a2_dl_packet, cyclic_cover_theorem_packet,
    cyclotomic_zero_packet, laurent_l2_packet, rank_one_soergel_packet,
    relation_mapping_cone_packet, resultant_factorization_packet,
    tame_gauss_packet, tlj_level_one_packet,
    trace_completion_separation_packet, two_color_pointed_tube_packet,
    weil_satake_family, z2_tube_packet,
)


class Theory202Tests(unittest.TestCase):
    def test_linear_mahler(self):
        row = laurent_l2_packet("linear-two", range(2, 10))
        self.assertEqual(row["fk_determinant"], 2)
        self.assertTrue(row["l2_acyclic"])

    def test_golden_mahler(self):
        row = laurent_l2_packet("golden-reciprocal", range(2, 10))
        self.assertAlmostEqual(row["fk_determinant"], (3 + math.sqrt(5)) / 2)

    def test_cyclic_resultants(self):
        for name in ("linear-two", "golden-reciprocal", "mixed-unit",
                     "cyclotomic-one", "cyclotomic-two"):
            self.assertTrue(laurent_l2_packet(name, range(2, 10))["all_resultants"])

    def test_cover_convergence(self):
        errors = cyclic_cover_theorem_packet()["terminal_errors"]
        self.assertTrue(all(error < 1e-10 for error in errors.values()))

    def test_mixed_unit_separation(self):
        row = laurent_l2_packet("mixed-unit", range(2, 10))
        self.assertFalse(row["l2_acyclic"])
        self.assertEqual(row["fk_determinant"], 2)
        self.assertTrue(all(item["determinant"] == 0 for item in row["cover_rows"]))

    def test_resultant_multiplicativity(self):
        self.assertTrue(resultant_factorization_packet()["all_multiplicative"])

    def test_cyclotomic_ns(self):
        rows = cyclotomic_zero_packet()["powers"]
        self.assertEqual([row["novikov_shubin_convention"] for row in rows],
                         [Q(1), Q(1, 2), Q(1, 3), Q(1, 4)])

    def test_cyclotomic_pseudodeterminant(self):
        for row in cyclotomic_zero_packet()["powers"]:
            for item in row["finite_rows"]:
                self.assertEqual(item["pseudo_determinant_d"], item["N"] ** row["power"])

    def test_annular_dimensions(self):
        self.assertEqual(annular_tl_packet(4, 2)["dimension"], 2)
        self.assertEqual(annular_tl_packet(6, 2)["dimension"], 5)

    def test_annular_relations(self):
        for points in (4, 6):
            self.assertTrue(all(annular_tl_packet(points, 2)["affine_TL_relations"].values()))

    def test_annular_adjoint(self):
        for points in (4, 6):
            row = annular_tl_packet(points, 2)
            self.assertTrue(row["generators_gram_self_adjoint"])
            self.assertTrue(row["gram_principal_minors_nonnegative"])

    def test_annular_rotation(self):
        row = annular_tl_packet(6, 2)
        self.assertTrue(row["rotation_order"] and row["rotation_gram_unitary"] and
                        row["rotation_covariance"])

    def test_tlj_radical(self):
        row = tlj_level_one_packet()
        self.assertEqual(row["root_gram_rank"], 1)
        self.assertEqual(row["markov_trace_f2"], 0)

    def test_tube_trace(self):
        row = z2_tube_packet()
        self.assertEqual(sum(x["central_idempotent_trace"] for x in row["minimal_central_sectors"]), 1)
        self.assertEqual(sum(x["trace_mass"] for x in row["laplacian_spectral_measure"]), 1)

    def test_two_color_spectrum(self):
        row = two_color_pointed_tube_packet()
        self.assertEqual(sum(x["trace_mass"] for x in row["spectral_measure"]), 1)
        self.assertEqual((row["mean"], row["second_moment"]), (4, 24))

    def test_k7_cone_counts(self):
        row = relation_mapping_cone_packet()
        self.assertEqual(row["edge_counts"], {"K7": 330, "TL6": 476, "common": 210})
        self.assertEqual(row["cycle_ranks"], {"K7": 199, "TL6": 345, "common": 79})

    def test_k7_cone_homology(self):
        self.assertEqual(relation_mapping_cone_packet()["mapping_cone_homology"],
                         {"H2": 120, "H1": 266, "H0": 0})

    def test_weil_action(self):
        self.assertTrue(weil_satake_family()["all_actions"])

    def test_weil_tempered(self):
        self.assertEqual(weil_satake_family()["tempered_count"], 3)

    def test_weil_central_character(self):
        for row in weil_satake_family()["clients"]:
            self.assertAlmostEqual(abs(row["central_character"] - 1), 0)

    def test_tame_gauss_norm(self):
        row = tame_gauss_packet()
        self.assertLess(row["max_norm_error"], 1e-10)
        self.assertLess(row["max_quadratic_error"], 1e-10)

    def test_a2_q2_counts(self):
        row = coxeter_a2_dl_packet(2)
        self.assertEqual([item["points"] for item in row["tower"][:3]], [0, 0, 24])
        self.assertTrue(row["brute_rank_control"]["agree"])

    def test_a2_q3_counts(self):
        row = coxeter_a2_dl_packet(3)
        self.assertEqual([item["points"] for item in row["tower"][:3]], [0, 0, 432])
        self.assertTrue(row["brute_rank_control"]["agree"])

    def test_a2_lefschetz(self):
        for q in (2, 3):
            self.assertTrue(all(item["agree"] for item in coxeter_a2_dl_packet(q)["tower"]))

    def test_soergel(self):
        row = rank_one_soergel_packet()
        self.assertTrue(row["native_algebraic"])
        self.assertEqual(row["graded_summands"], [1, -1])

    def test_trace_separation(self):
        row = trace_completion_separation_packet()
        self.assertEqual(row["counterexamples"][0]["positive_total_trace"], 2)
        self.assertEqual(row["counterexamples"][0]["supertrace"], 0)


if __name__ == "__main__":
    unittest.main()
