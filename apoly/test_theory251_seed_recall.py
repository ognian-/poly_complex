#!/usr/bin/env python3
"""Explicit source-known atlas seeds survive the ranked V3 beam."""
import json
from pathlib import Path
import unittest

from mechanism_runtime import run_round
from mechanism_seed_recall import seed_retaining_v3_adapter


ROOT = Path(__file__).resolve().parents[1]


class SeedRecallTests(unittest.TestCase):
    def test_lie_seed_survives_without_theorem_promotion(self):
        questions = json.loads((ROOT / "theory251-frozen-questions.json").read_text())
        state = questions["cases"][1]["state"]
        query = {"name": "t251-lie-seed-test",
                 "channels": [["t227-client-building-overlap"]],
                 "required_tokens": ["building", "apartment"],
                 "optional_tokens": ["kernel", "overlap"],
                 "hops": 1, "beam_width": 4, "top_per_channel": 2,
                 "max_inputs": 2, "mask_labels": True,
                 "external_checker": "manual-receiver-local"}
        result = run_round(
            state, [seed_retaining_v3_adapter(
                ROOT, "atlas-deltas/theory250/atlas/manifest.json", query)],
            round_id="seed-test")
        rows = result["derivations"]
        addresses = {tuple(item["row"]["addresses"])
                     for paths in rows.values() for item in paths}
        self.assertIn(("t227-client-building-overlap",), addresses)
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(result["reports"][0]["authority"], "retrieval-only")


if __name__ == "__main__":
    unittest.main()
