"""Operational freeze/authority tests;not geometric or analytic proof."""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "apoly"))
from theory344_exploration import request, displayed, flatten, digest, file_digest
from theory344_exploration_diagnostic import graph_operators
from theory245_sketch_v3 import Constructor, Rule, Seed, port


class ProspectiveExplorationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.deck = json.loads((ROOT / "theory344-exploration-questions.json").read_text())

    def test_eight_open_questions_and_separate_clocks(self):
        self.assertEqual(len(self.deck["questions"]), 8)
        self.assertEqual(len({q["id"] for q in self.deck["questions"]}), 8)
        self.assertEqual(self.deck["expected_answers"], [])
        self.assertEqual(self.deck["expected_target_ids"], [])
        self.assertFalse(self.deck["future_theory344_visibility"])
        self.assertIn("follows the separate native release", self.deck["release_clock_note"])

    def test_hard_axes_no_adapters_no_target_ids(self):
        for question in self.deck["questions"]:
            req = request(self.deck, question, "test")
            self.assertEqual(req["hops"], 2)
            self.assertEqual(req["beam_width"], 8)
            self.assertEqual(req["max_inputs"], 2)
            self.assertEqual(req["relaxable_axes"], [])
            self.assertEqual(req["adaptive_axes"], [])
            self.assertEqual(req["expected_targets"], [])
            self.assertEqual(req["max_adapter_cost"], 0)

    def test_only_four_actual343_literals_are_input_seeds(self):
        self.assertEqual(len(self.deck["seed_ports"]), 4)
        for spec in self.deck["seed_ports"]:
            given = json.loads((ROOT / spec["path"]).read_text())
            selected = [x for x in given if x["id"] == spec["object_id"]]
            self.assertEqual(len(selected), 1)
            self.assertEqual(selected[0]["type"], spec["sort"])
            self.assertEqual(file_digest(spec["path"]), self.deck["pins"][spec["path"]])
            self.assertIn("t343", spec["path"])
            self.assertNotIn("344", spec["path"])

    def test_equal_display_cap_and_lossless_source_results(self):
        result = {"reviewed_roles": {"portfolio": [{"id": "a"}, {"id": "b"}]},
                  "metadata": {"portfolio": [{"id": "a"}, {"id": "c"}]}}
        snapshot = json.loads(json.dumps(result))
        self.assertEqual([x["card"]["id"] for x in displayed(result, 2)], ["a", "b"])
        self.assertEqual(result, snapshot)

    def test_projection_preserves_negative_route_fields(self):
        rows = flatten({"strict": [{"ids": ["a"], "score": 3}],
                        "rejected": [{"id": "b", "hard_mismatch": "coefficient"}]})
        self.assertEqual([r["id"] for r in rows], ["a", "b"])
        self.assertEqual(rows[1]["candidate"]["hard_mismatch"], "coefficient")
        self.assertEqual(digest({"a": 1, "b": 2}), digest({"b": 2, "a": 1}))

    def test_same_sort_wrong_coefficient_is_hard_and_other_sort_is_absent(self):
        seed = Seed("cover", port("NativeFourDimensionalCoverInput", coefficient="Z"),
                    "test-only", "test-only")
        checker = Constructor([seed], (), ())
        self.assertEqual(checker.solve(port("NativeFourDimensionalCoverInput", coefficient="Q"), depth=1), [])
        self.assertEqual(checker.rejections[0]["reason"], "hard-type-unification")
        absent = Constructor([seed], (), ())
        partials = absent.solve(port("RelativeHigherHomInput", coefficient="Q"), depth=1)
        self.assertEqual(len(partials), 1)
        self.assertEqual(partials[0]["leaves"], [])
        self.assertEqual(partials[0]["holes"][0]["reason"], "no-visible-constructor-or-seed")

    def test_guard_text_does_not_certify_bound_context(self):
        rule = Rule("hostile", (), port("Target"), "test", "test", "test-only",
                    hard_guards=("actual-bound-source-target-square",))
        checker = Constructor([], (rule,), ())
        self.assertEqual(checker.solve(port("Target"), depth=1), [])
        self.assertEqual(checker.rejections[0]["reason"], "hard-guard-unmet")

    def test_actual_graph_incidence_not_atlas_or_stub(self):
        packet = json.loads((ROOT / "theory343-cross-evidence.json").read_text())
        probe = packet["modes"]["congruence-embedding"]["probe"]
        d, erased, changed, connected = graph_operators(probe)
        self.assertEqual((len(d), len(d[0]), connected), (81, 324, 81))
        self.assertEqual(len(changed), 108)
        self.assertTrue(all(sum(row[j] for row in d) == 0 for j in range(324)))
        for j in range(324):
            sign = probe["embedded_edge_indices"][j]["orientation"]
            self.assertTrue(all(erased[i][j] == sign * d[i][j] for i in range(81)))

    def test_graph_orientation_mutation_is_rejected(self):
        packet = json.loads((ROOT / "theory343-cross-evidence.json").read_text())
        probe = packet["modes"]["congruence-embedding"]["probe"]
        probe["embedded_edge_indices"][0]["orientation"] *= -1
        with self.assertRaisesRegex(ValueError, "orientation"):
            graph_operators(probe)

    def test_initial_receipt_has_matched_frozen_arms(self):
        result = json.loads((ROOT / "theory344-exploration-initial-results.json").read_text())
        self.assertEqual(result["native_checker_calls"], 0)
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertFalse(result["future344_visibility"])
        self.assertEqual(len(result["queries"]), 8)
        for question in result["queries"]:
            self.assertEqual(len(question["arms"]), 2)
            self.assertTrue(all(len(arm["displayed"]) <= 4 for arm in question["arms"].values()))

    def test_positive_channels_do_not_auto_bind(self):
        issuance = json.loads((ROOT / "theory344-exploration-followup-issuance.json").read_text())
        reviews = issuance["source_inspections"]
        self.assertEqual(len(reviews), 8)
        self.assertEqual(sum(bool(x["role_channels"]) for x in reviews), 2)
        self.assertTrue(all(x["inspection_spend_each_arm"] == 2 for x in reviews))
        self.assertEqual(len(issuance["chart_requests"]), 10)
        self.assertEqual(len(issuance["sketch_jobs"]), 8)
        self.assertEqual(issuance["native_checker_calls"], 0)

    def test_real_diagnostic_is_scoped_and_not_a_proof(self):
        result = json.loads((ROOT / "theory344-exploration-diagnostic-results.json").read_text())
        self.assertTrue(result["sign_erased_same_laplacian"])
        self.assertEqual(result["changed_labelled_boundary_column_count"], 108)
        self.assertEqual(result["graph_cycle_rank_over_Q"], 244)
        self.assertEqual(result["native_checker_calls"], 0)
        self.assertFalse(result["stub_used"])
        self.assertIn("not native filling", result["authority"])

    def test_saved_sketches_are_only_conditional_partials(self):
        path = ROOT / "theory344-exploration-followup-results.json"
        if not path.exists():
            self.skipTest("followup not finished")
        result = json.loads(path.read_text())
        self.assertEqual(len(result["sketches"]), 8)
        self.assertEqual(result["native_checker_calls"], 0)
        for row in result["sketches"]:
            self.assertTrue(row["packets"])
            for packet in row["packets"]:
                self.assertEqual(packet["status"], "partial-latent")
                self.assertIn("native-checker-not-run", packet["missing_hypotheses"])
                self.assertGreaterEqual(len(packet["latent_objects"]), 2)


if __name__ == "__main__":
    unittest.main()
