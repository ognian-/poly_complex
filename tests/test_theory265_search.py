import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
from theory265_search_experiment import build, verify_pins, restore_plan, QUESTION_PINS


class NativeSearchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.search, cls.policy = build()
        cls.rows = {r["id"]: r for r in cls.search["rows"]}

    def test_frozen_inputs_and_key_preserved(self):
        verify_pins(QUESTION_PINS)
        self.assertTrue(self.search["all_frozen_key_checks_pass"])
        self.assertEqual(len(self.rows), 12)

    def test_actual_counts_not_success_only(self):
        self.assertEqual(self.search["status_counts"], {
            "constructed": 7, "budget-stop": 1, "no-certificate": 3, "unresolved-input": 1})
        self.assertEqual(self.search["cost"], {"primary_checker_calls": 12,
            "deterministic_replay_checker_calls": 4, "feedback_checker_calls": 4,
            "total_checker_calls": 20, "calls_are_not_equal_CPU_work": True})

    def test_translation_used_and_missing_chart_not_invented(self):
        self.assertTrue(all(r["translation"]["status"] == "bound" for k, r in self.rows.items() if k != "I265-04"))
        self.assertEqual(self.rows["I265-04"]["translation"]["status"], "unresolved-input")
        self.assertIsNone(self.rows["I265-04"]["execution"])

    def test_budget_prefix_preserved(self):
        execution = self.rows["I265-02"]["execution"]
        self.assertIsNone(execution["certificate"])
        self.assertEqual(len(execution["partial_constructions"]), 1)
        self.assertEqual(execution["events"][0]["step"]["rule"], "sufficient-statistic")

    def test_inconclusive_not_retroactively_promoted(self):
        original = self.rows["I265-06"]["execution"]["result"]
        self.assertEqual(original["detected"], ["0"])
        self.assertIn("inconclusive", original["zero_means"])
        feedback = self.search["feedback"][1]["execution"]["execution"]
        self.assertEqual(feedback["result"]["detected"], ["0", "7"])
        self.assertEqual([e["step"]["rule"] for e in feedback["events"]],
                         ["cokernel-annihilator", "monodromy-detector"])

    def test_replay_and_source_pins(self):
        self.assertEqual(len(self.search["deterministic_replay"]), 3)
        self.assertTrue(all(r["exact_equal"] for r in self.search["deterministic_replay"]))
        verify_pins(self.search["environment"]["source_pins"])
        self.assertIn("apoly/theory265_hodge.py", self.search["environment"]["source_pins"])
        for row in self.rows.values():
            if row["execution"]:
                restored = restore_plan(row["execution"]["plan"], self.search["environment"]["source_pins"])
                self.assertEqual(restored["digest"], row["execution"]["packet_digest"])

    def test_trajectories_and_correlated_companions(self):
        self.assertEqual(len(self.policy["trajectories"]), 14)
        self.assertEqual(self.policy["declared_mathematical_families"], 11)
        group = self.policy["family_grouping"]["ind265-restricted-six"]
        self.assertEqual(group, ["I265-01", "I265-02", "F265-budget-reopen"])
        for t in self.policy["trajectories"]:
            self.assertEqual(t["automatic_promotions"], 0)
            for action in t["actions"]:
                self.assertEqual(len(action["state_before"]), 64)
                self.assertEqual(len(action["state_after"]), 64)

    def test_training_gate_closed(self):
        self.assertTrue(all(self.policy["training"][k] is False for k in (
            "model_training", "new_weights", "supervised_ready", "return_conditioned_ready", "RL_ready")))
        self.assertEqual(self.policy["baseline"]["arms"], 1)
        self.assertEqual(self.policy["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
