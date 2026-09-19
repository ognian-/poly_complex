#!/usr/bin/env python3
"""Focused regression tests for Theory 199 native mathematics and manifests."""
from __future__ import annotations

import json
import unittest

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory199_common import ROOT, digest, valid_digest
from theory199_math import (
    Q, bass_serre_packet, divisor_box_enumeration, divisor_box_formula,
    fano_building_packet, fano_spectral_packet, finite_action_groupoid_packet,
    psl2_index_six_packet,
)


class Theory199Tests(unittest.TestCase):
    def test_all_dimensional_reconstruction(self):
        for dimension in range(1, 9):
            formula = divisor_box_formula(dimension)
            enumeration = divisor_box_enumeration(dimension)
            for key in ("vertices", "edges", "distribution", "mean", "variance"):
                self.assertEqual(formula[key], enumeration[key])

    def test_bass_serre_l2(self):
        row = bass_serre_packet(2, 3)
        self.assertEqual(row["chain_trace_dimensions"], {"C0": Q(5, 6), "C1": Q(1)})
        self.assertEqual(row["cellular_euler"], Q(-1, 6))
        self.assertEqual(row["free_product_betti"]["b1"], Q(1, 6))
        self.assertEqual(row["forgotten_euler_residual"], Q(7, 6))

    def test_index_six_cover(self):
        row = psl2_index_six_packet()
        self.assertEqual((row["index"], row["kernel_euler"], row["kernel_free_rank"], row["l2_scaling"]),
                         (6, -1, 2, 1))

    def test_finite_action_groupoid(self):
        row = finite_action_groupoid_packet()
        self.assertEqual(len(row["arrows"]), 6)
        self.assertEqual(row["groupoid_cardinality"], Q(3, 2))
        self.assertTrue(row["orbit_stabilizer_check"])

    def test_fano_building(self):
        row = fano_building_packet()
        self.assertEqual(len(row["incidence"]), 21)
        self.assertEqual(len(row["apartments"]), 28)
        self.assertEqual(row["apartment_edge_frequency"], [(8, 21)])
        self.assertEqual(row["type_preserving_automorphisms"], 168)
        self.assertTrue(row["all_automorphisms_preserve_incidence_and_apartments"])
        self.assertGreater(row["inconsistent_overlap_horn"]["overlap_mismatches"], 0)

    def test_fano_spectrum(self):
        row = fano_spectral_packet()
        self.assertTrue(row["gram_identity"])
        self.assertEqual(row["poincare_gap"], "3-sqrt(2)")
        self.assertEqual(row["spike_test"]["rayleigh_quotient"], Q(42, 13))
        self.assertTrue(row["spike_test"]["passes_gap_numerically"])

    def test_phase_panels(self):
        for name in (
            "theory199-governance-panel.json", "theory199-exact-rdic-l2-panel.json",
            "theory199-complex-of-groups-panel.json", "theory199-measured-groupoid-panel.json",
            "theory199-a2-superrigidity-panel.json", "theory199-quantitative-observers-panel.json",
            "theory199-integration-panel.json", "theory199-publication-panel.json",
        ):
            row = json.loads((ROOT / name).read_text())
            self.assertTrue(valid_digest(row), name)
            self.assertEqual(row["failures"], 0, name)

    def test_coordinate_hashes(self):
        delta = json.loads((ROOT / "theory199-coordinate-delta.json").read_text())
        self.assertEqual(delta["new_count"], 36)
        self.assertEqual(delta["target_count"], 141)
        for row in delta["records"]:
            semantic = {key: value for key, value in row.items()
                        if key not in ("schema", "semantic_hash", "typed_value_hash", "raw_value_hash", "shape_hash")}
            self.assertEqual(digest(semantic), row["semantic_hash"])

    def test_search_boundary(self):
        row = json.loads((ROOT / "theory199-v3-search.json").read_text())
        self.assertEqual(row["driver"], "common-atlas-search/v3")
        self.assertEqual(row["payloads_copied"], 0)
        self.assertEqual(row["promotion"], "external-checker-only")
        self.assertEqual(row["digest"], digest(row["queries"]))

    def test_manifests(self):
        grammar_manifest = json.loads((ROOT / "atlas-deltas/theory199/grammar-manifest.json").read_text())
        atlas_manifest = json.loads((ROOT / "atlas-deltas/theory199/atlas/manifest.json").read_text())
        self.assertEqual(digest_value(reconstruct_grammar("atlas-deltas/theory199/grammar-manifest.json")),
                         grammar_manifest["target_digest"])
        self.assertEqual(digest_value(fast_materialize("atlas-deltas/theory199/atlas/manifest.json")),
                         atlas_manifest["target_semantic_digest"])


if __name__ == "__main__":
    unittest.main()
