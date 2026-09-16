#!/usr/bin/env python3
"""Regression tests for the Theory 163 adaptive operator engine."""
from __future__ import annotations

from fractions import Fraction as Q
from pathlib import Path
import tempfile
import unittest

from adaptive_operator_chart import (
    AtlasOperatorChartDecoder, BoundarySidecar, ChartCell,
    ContentAddressedObserverCache, OperatorChart, SignedBoundary,
    TypedObserverRegistry, digest,
)
from atlas_adaptive_spectral_loop_v1 import (
    AdaptiveAblationHarness, AdaptiveLoopConfig, AdaptiveSpectralLoop,
    OccurrenceMobiusClientStub, OverlayEchoBackend, ProspectiveMask,
    V3SearchBackend, retrieved_ids,
)
from persistent_federated_atlas import PersistentFederatedAtlas


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "atlas-deltas/theory162/atlas/manifest.json"


def feedback_template():
    return {
        "id": "weighted-refinement-template",
        "name": "weighted occurrence quotient review",
        "premises": ["adaptive-weighted-occurrence-separation"],
        "conclusion": "weighted-occurrence-quotient-review",
        "features": ["weighted", "occurrence", "review"],
        "fiber": {"carrier": "operator-review", "authority": "candidate-only",
                  "quantifier": "finite"},
        "guard": "external reconstruction required",
        "residual": "synthetic client is not theorem evidence",
    }


class OperatorChartTests(unittest.TestCase):
    def test_unsigned_incidence_does_not_become_boundary(self):
        chart = OperatorChart("unsigned", (
            ChartCell("v0", 0), ChartCell("v1", 0),
            ChartCell("e", 1, structural_incidence=("v0", "v1")),
        ), "unit-test")
        matrix, _lower, upper, _authority = chart.boundary_matrix(1)
        self.assertEqual(upper, ())
        self.assertEqual(matrix, [[], []])
        self.assertEqual(chart.operator_authority()["unsigned"], ("e",))

    def test_sidecar_is_content_addressed_and_explicit(self):
        raw = {"source": "unit-test", "entries": {
            "e": {"boundary": {"v0": -1, "v1": 1}, "verified": True,
                  "authority": "independent-unit-test", "address": "edge:0"}}}
        sidecar = BoundarySidecar.from_dict(raw)
        self.assertEqual(sidecar.entries[0].coefficients, (("v0", Q(-1)), ("v1", Q(1))))
        broken = dict(raw); broken["source_digest"] = "0" * 64
        with self.assertRaises(ValueError):
            BoundarySidecar.from_dict(broken)

    def test_hypothetical_channel_is_not_verified(self):
        chart = OperatorChart("hypothetical", (
            ChartCell("v0", 0), ChartCell("v1", 0),
            ChartCell("e", 1, boundary=SignedBoundary.make(
                {"v0": -1, "v1": 1}, verified=False, authority="guess")),
        ), "unit-test")
        registry = TypedObserverRegistry()
        spec = next(x for x in registry.specs if x.name == "hodge")
        cache = ContentAddressedObserverCache()
        self.assertIsNone(registry.observe(chart, spec, cache, hypothetical=False))
        observed = registry.observe(chart, spec, cache, hypothetical=True)
        self.assertFalse(observed.verified)
        self.assertEqual(observed.authority, "hypothetical-operator-diagnostic")

    def test_observers_and_cache_are_exact_and_reusable(self):
        chart = OccurrenceMobiusClientStub._chart("occurrence-12-stub", refined=True)
        registry = TypedObserverRegistry()
        with tempfile.TemporaryDirectory() as directory:
            cache = ContentAddressedObserverCache(Path(directory))
            observations = [registry.observe(chart, spec, cache)
                            for spec in registry.specs]
            self.assertTrue(all(item is not None for item in observations))
            misses = cache.misses
            again = [registry.observe(chart, spec, cache) for spec in registry.specs]
            self.assertEqual(cache.misses, misses)
            self.assertEqual(cache.hits, len(registry.specs))
            self.assertEqual([x.signature for x in observations], [x.signature for x in again])
            cold_process_view = ContentAddressedObserverCache(Path(directory))
            from_disk = [registry.observe(chart, spec, cold_process_view)
                         for spec in registry.specs]
            self.assertEqual(cold_process_view.misses, 0)
            self.assertEqual(cold_process_view.hits, len(registry.specs))
            self.assertEqual([x.signature for x in observations], [x.signature for x in from_disk])

    def test_actual_atlas_residual_and_address_exposure(self):
        atlas = PersistentFederatedAtlas(ROOT, MANIFEST)
        try:
            meta = atlas.record_meta("T162-RES-RESULT-001")
            self.assertEqual(meta["kernel"], "ordered squarefree support")
            self.assertEqual(meta["residual"], "no further loss under stated adapter")
            chart = AtlasOperatorChartDecoder(atlas).decode(
                "receipt-edge", ["t162-e-work-8901"])
        finally:
            atlas.connection.close()
        cells = {cell.identifier: cell for cell in chart.cells}
        self.assertTrue(cells["t162-e-work-8901"].boundary.verified)
        self.assertEqual(cells["t162-theory"].address, "retained")
        self.assertEqual(cells["t162-work-8901"].address, "retained")
        self.assertEqual(cells["t162-e-work-8901"].address, "unspecified")


class AdaptiveLoopTests(unittest.TestCase):
    def setUp(self):
        self.mask = ProspectiveMask.freeze(
            "weighted occurrence collision", "occurrence-18-stub",
            ("occurrence-12-stub",))

    def test_mask_integrity_and_no_direct_search_seed(self):
        self.assertTrue(self.mask.integrity())
        self.assertNotIn(self.mask.target, self.mask.mask_digest)

    def test_rejected_and_open_horn_ids_are_not_feedback_facts(self):
        result = {
            "strict": [{"ids": ["proved"]}],
            "rejected": [{"ids": ["forbidden"]}],
            "horns": [{"id": "open-horn", "matched_faces": ["face"]}],
            "residual_followups": [{"id": "residual"}],
        }
        self.assertEqual(retrieved_ids(result), ("face", "proved", "residual"))

    def test_four_way_ablation(self):
        panel = AdaptiveAblationHarness(
            OverlayEchoBackend(), OccurrenceMobiusClientStub()).run(
                masks=(self.mask,), layer1_templates=(feedback_template(),))
        rows = {row["mode"]: row for row in panel["rows"]}
        self.assertEqual(rows["v3"]["recovered"], 0)
        self.assertEqual(rows["static-spectral"]["recovered"], 0)
        self.assertEqual(rows["active-recomputation"]["recovered"], 1)
        self.assertEqual(rows["full-adaptive"]["recovered"], 1)
        self.assertEqual(rows["full-adaptive"]["candidates"], 1)
        self.assertTrue(all(row["promotions"] == 0 for row in rows.values()))

    def test_delayed_reentry_and_external_only_review(self):
        result = AdaptiveSpectralLoop(
            OverlayEchoBackend(), OccurrenceMobiusClientStub(),
            config=AdaptiveLoopConfig(mode="full-adaptive",
                                      external_checker="unit-test-external"),
        ).run(masks=(self.mask,), layer1_templates=(feedback_template(),))
        witness = "adaptive-weighted-occurrence-separation"
        visible_round = next(row["round"] for row in result["rounds"]
                             if witness in row["newly_visible"])
        candidate_round = next(row["round"] for row in result["rounds"]
                               if row["feedback"] and row["feedback"]["new_candidates"])
        self.assertGreaterEqual(candidate_round, visible_round)
        self.assertEqual(result["promotion_count"], 0)
        self.assertEqual(result["review_queue"][0]["checker"], "unit-test-external")
        self.assertEqual(result["review_queue"][0]["promotion"], "not-authorized")

    def test_overlay_cap_is_finite(self):
        result = AdaptiveSpectralLoop(
            OverlayEchoBackend(), OccurrenceMobiusClientStub(),
            config=AdaptiveLoopConfig(mode="active-recomputation", overlay_cap=2),
        ).run(masks=(self.mask,))
        self.assertLessEqual(len(result["verified_overlay"]), 2)

    def test_actual_v3_adapter_smoke(self):
        query = {
            "name": "theory163-adaptive-v3-smoke",
            "channels": [["engine-smoke-seed"]],
            "required_tokens": ["t163enginesmokexyz"],
            "axes": {"authority": "proposal-only", "quantifier": "finite"},
            "max_inputs": 1, "hops": 0, "beam_width": 4,
            "top_per_channel": 2, "mask_labels": True,
            "expected_targets": ["engine-smoke-seed"],
            "adaptive_axes": [], "seek_horns": False, "seek_residuals": False,
        }
        overlay = ({
            "id": "engine-smoke-seed", "collection": "nodes", "name": "masked",
            "lineage": "theory163-test", "features": ["t163enginesmokexyz"],
            "fiber": {"authority": "proposal-only", "quantifier": "finite",
                      "carrier": "operator-chart"},
            "status": "temporary-candidate-only", "residual": "smoke",
        },)
        result = V3SearchBackend(ROOT, MANIFEST, query).run(overlay, 0)
        self.assertTrue(result["holdout"]["complete"])
        self.assertIn("engine-smoke-seed", result["retrieved_ids"])
        self.assertEqual(result["payloads_copied"], 0)
        self.assertEqual(result["promotion"], "forbidden-to-driver")


if __name__ == "__main__":
    unittest.main()
