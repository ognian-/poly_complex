"""Operational authority/bounds tests, not proofs of exploration outcomes."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "apoly"))
from theory343_exploration import requested_chart, flatten_chart, digest
from theory245_sketch_v3 import Constructor, Rule, Seed, port


class ExplorationFreezeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.deck = json.loads((ROOT / "theory343-exploration-questions.json").read_text())

    def test_eight_distinct_open_questions(self):
        questions = self.deck["questions"]
        self.assertEqual(len(questions), 8)
        self.assertEqual(len({row["id"] for row in questions}), 8)
        self.assertEqual(self.deck["expected_answers"], [])
        self.assertFalse(self.deck["future_theory343_sources_allowed"])

    def test_validated_requests_never_grant_adapters_or_expected_targets(self):
        for question in self.deck["questions"]:
            request = requested_chart(self.deck, question)
            self.assertEqual(request["channels"], [])
            self.assertEqual(request["expected_targets"], [])
            self.assertEqual(request["relaxable_axes"], [])
            self.assertEqual(request["max_adapter_cost"], 0)
            self.assertEqual(request["max_relaxed_axes"], 0)
            self.assertEqual(request["adaptive_axes"], [])
            self.assertEqual(request["max_inputs"], 2)

    def test_only_genuine_frozen_literals_are_eligible_seed_ports(self):
        for seed in self.deck["seed_ports"]:
            packet = json.loads((ROOT / seed["path"]).read_text())
            entered = [row for row in packet if row["id"] == seed["object_id"]]
            self.assertEqual(len(entered), 1)
            self.assertEqual(entered[0]["type"], seed["sort"])
            self.assertIn(seed["path"], self.deck["pins"])
            self.assertNotIn("343", seed["path"])

    def test_lossless_candidate_address_projection_preserves_channels(self):
        result = {channel: [] for channel in ("strict", "multi_input",
                  "adapter_relaxed", "horns", "residual_followups", "rejected")}
        result["strict"] = [{"ids": ["a"], "score": 3, "extra": "retained"}]
        result["multi_input"] = [{"ids": ["a", "b"], "score": 4}]
        result["horns"] = [{"id": "c", "missing_faces": ["d"]}]
        rows = flatten_chart(result)
        self.assertEqual([row["id"] for row in rows], ["a", "a", "b", "c"])
        self.assertEqual(rows[0]["candidate"]["extra"], "retained")
        self.assertEqual(rows[-1]["candidate"]["missing_faces"], ["d"])

    def test_canonical_digest_is_key_order_independent(self):
        self.assertEqual(digest({"a": 1, "b": 2}), digest({"b": 2, "a": 1}))

    def test_incompatible_supplied_coefficient_is_rejected_not_latent(self):
        source = Seed("wrong-coefficient", port("ExactMap", coefficient="F3"),
                      "synthetic-hostile-operational-fixture", "test-only")
        constructor = Constructor([source], (), ())
        result = constructor.solve(port("ExactMap", coefficient="Z"), depth=1)
        self.assertEqual(result, [])
        self.assertEqual(constructor.rejections[0]["reason"], "hard-type-unification")
        self.assertEqual(constructor.proposal_questions[0]["status"],
                         "no-compatible-visible-producer")

    def test_missing_context_guard_is_not_certified_by_source_similarity(self):
        rule = Rule("guarded-test", (), port("Target"), "test-shape", "test-source",
                    "test-only", hard_guards=("bound-native-context",))
        constructor = Constructor([], (rule,), ())
        self.assertEqual(constructor.solve(port("Target"), depth=1), [])
        self.assertEqual(constructor.rejections[0]["reason"], "hard-guard-unmet")

    def test_saved_prospective_sketches_are_only_partials(self):
        path = ROOT / "theory343-exploration-followup-results.json"
        if not path.exists():
            self.skipTest("followup has not run yet")
        result = json.loads(path.read_text())
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(result["native_checker_calls"], 0)
        self.assertEqual(len(result["sketches"]), 7)
        for question in result["sketches"]:
            for packet in question["packets"]:
                self.assertEqual(packet["status"], "partial-latent")
                self.assertGreaterEqual(len(packet["latent_objects"]), 2)
                self.assertIn("native-checker-not-run", packet["missing_hypotheses"])


if __name__ == "__main__":
    unittest.main()
