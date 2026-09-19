#!/usr/bin/env python3
"""Independent native-mathematics tests for Theory 201."""
from __future__ import annotations

import unittest

from theory201_math import (
    Q, affine_hecke_packet, bass_chain_spectral_packet, bass_family,
    complete_graph_hecke_packet, congruence_depth_packet, dl_rank_one_packet,
    flag_a2_frobenius_packet, gauss_sum_packet, hkw_packet_interface,
    jones_packet, k7_tl_relation_packet, modular_hecke_walls,
    pgl2_spherical_packet, radial_jacobi_approximation,
    regular_tree_laplacian_logdet, tl_bar_packet,
)


class Theory201Tests(unittest.TestCase):
    def test_bass_one_sixth(self):
        self.assertEqual(bass_chain_spectral_packet()["l2_betti"]["b1"], Q(1, 6))

    def test_bass_positive_moments(self):
        self.assertTrue(bass_chain_spectral_packet()["positive_moment_agreement"])

    def test_bass_amenable_exception(self):
        row = bass_chain_spectral_packet(2, 2)
        self.assertTrue(row["amenable_line_exception"])
        self.assertAlmostEqual(row["positive_spectral_gap"], 0)

    def test_bass_family(self):
        self.assertTrue(all(row["positive_agreement"] for row in bass_family()["rows"]))

    def test_spherical_mass(self):
        for p in (2, 3, 5):
            self.assertAlmostEqual(pgl2_spherical_packet(p)["density_quadrature_moments"][0], 1, places=5)

    def test_spherical_second_moment(self):
        row = pgl2_spherical_packet(2)
        self.assertAlmostEqual(row["density_quadrature_moments"][2], row["normalized_satake_moments"][2], places=4)

    def test_radial_jacobi_bound(self):
        for kind in ("regular-adjacency", "bass-root-m", "bass-root-n"):
            row = radial_jacobi_approximation(kind, size=10)
            self.assertEqual(row["exact_through"], 19)
            self.assertTrue(row["verified_through_bound"])

    def test_tree_logdet(self):
        for p in (2, 3, 5):
            row = regular_tree_laplacian_logdet(p)
            self.assertLess(row["quadrature_error"], 2e-6)
            self.assertGreater(row["spectral_gap"], 0)

    def test_tl2_bar(self):
        row = tl_bar_packet(2, 2, 4)
        self.assertTrue(row["boundary_square_zero"])
        self.assertTrue(all(value == 0 for value in row["homology_dimensions"].values()))

    def test_tl2_wall(self):
        row = tl_bar_packet(2, 0, 4)
        self.assertTrue(all(value == 1 for value in row["homology_dimensions"].values()))

    def test_tl3_bar(self):
        row = tl_bar_packet(3, 2, 3)
        self.assertTrue(row["boundary_square_zero"])
        self.assertTrue(all(value == 0 for value in row["homology_dimensions"].values()))

    def test_tl3_spectral_wall(self):
        self.assertNotEqual(tl_bar_packet(3, 2, 3)["degree_one_counting_laplacian_moments"],
                            tl_bar_packet(3, 0, 3)["degree_one_counting_laplacian_moments"])

    def test_jones_markov(self):
        row = jones_packet()
        self.assertTrue(row["positive_markov"] and row["unknot_markov"])

    def test_k7_rotation_count(self):
        self.assertEqual(k7_tl_relation_packet()["rotation"]["edges"], 330)

    def test_k7_tl_overlap(self):
        row = k7_tl_relation_packet()
        self.assertEqual((row["intersection_edges"], row["rotation_only"]["edges"], row["tl_only"]["edges"]),
                         (210, 120, 266))
        self.assertTrue(row["spanning_connected_overlap"])

    def test_dl_point_towers(self):
        for row in dl_rank_one_packet()["rows"]:
            q = row["q"]
            self.assertTrue(all(x["points"] == q ** x["r"] - q for x in row["point_tower"]))

    def test_steinberg_characters(self):
        for row in dl_rank_one_packet()["rows"]:
            self.assertEqual(row["steinberg"]["character_inner_product"], 1)
            self.assertEqual(row["steinberg"]["steinberg_dimension"], row["q"])

    def test_a1_hecke(self):
        self.assertTrue(all(row["quadratic"] for row in complete_graph_hecke_packet()["rows"]))

    def test_a2_flag_counts(self):
        self.assertEqual(flag_a2_frobenius_packet(2)["rational_chambers"], 21)
        self.assertEqual(flag_a2_frobenius_packet(3)["rational_chambers"], 52)

    def test_a2_trace_tower(self):
        for q in (2, 3):
            self.assertTrue(all(row["flags"] == row["cohomology_trace"]
                                for row in flag_a2_frobenius_packet(q)["tower"]))

    def test_affine_hecke(self):
        for q in (2, 3):
            row = affine_hecke_packet(q)
            self.assertFalse(row["associativity_failures"])
            self.assertTrue(all(row["quadratic_relations"]))

    def test_modular_walls_independent(self):
        rows = modular_hecke_walls()["rows"]
        self.assertTrue(any(row["root_collision"] and not row["ell_equals_p"] for row in rows))
        self.assertTrue(any(row["ell_equals_p"] and not row["root_collision"] for row in rows))

    def test_congruence_depth(self):
        for row in congruence_depth_packet()["rows"]:
            self.assertTrue(all(x["successive_ratio"] in (None, Q(row["p"] ** 3)) for x in row["tower"]))

    def test_gauss_magnitudes(self):
        self.assertLess(max(row["error_from_p"] for row in gauss_sum_packet()["rows"]), 1e-12)

    def test_hkw_elliptic_kernel(self):
        self.assertEqual(hkw_packet_interface()["finite_toy"]["elliptic_kernel_dimension"], 2)


if __name__ == "__main__":
    unittest.main()
