import json
import unittest

import theory295_ac as a
import theory294_ac as prior


class CrossRelatorMacroTests(unittest.TestCase):
    def macro(self, source=((-2, 1), (2,)), **kwargs):
        meter = a.p.Meter(100000)
        dag = a.WordDAG(meter)
        state = tuple(dag.encode(word) for word in source)
        guards = {"remaining_depth": 96, "remaining_work": 8192, "peak": 96}
        guards.update(kwargs)
        result = a.cross_overlap(dag, state, meter, **guards)
        return result, [dag.decode(s) for s in result["states"]], meter

    def test_native_cross_relator_expansion(self):
        result, states, meter = self.macro()
        self.assertEqual(result["moves"], (11, 2, 10))
        self.assertEqual(result["lengths"], [5, 4, 2])
        self.assertEqual(states[-1], a.p.ac.TARGET)
        self.assertEqual(states[0][1], (-1, 2, 1))
        self.assertEqual(states[-1][1], (2,))
        self.assertEqual(meter.events["overlap_prediction_native"], 48)
        self.assertEqual(meter.events["overlap_plan_candidate"], 16)

    def test_intermediates_replay_and_full_work(self):
        result, states, _ = self.macro()
        trace = a.p.independent_trace(((-2, 1), (2,)), result["moves"])
        self.assertEqual(trace["states"][1:], states)
        self.assertEqual(trace["work"], 14)
        self.assertNotEqual(trace["work"], 3+2)

    def test_depth_peak_and_work_guards(self):
        for guard in ({"remaining_depth": 2}, {"peak": 4}, {"remaining_work": 10}):
            result, states, meter = self.macro(**guard)
            self.assertEqual(result["status"], "empty")
            self.assertEqual(states, [])
            self.assertEqual(meter.events["overlap_prediction_native"], 48)

    def test_nonshortening_proposal_not_admitted(self):
        result, states, _ = self.macro(a.p.ac.TARGET)
        self.assertEqual(result["status"], "empty")
        self.assertEqual(states, [])

    def test_hostile_altered_replay(self):
        result = a.hostile_replay_audit()
        self.assertEqual(len(result["alterations_rejected"]), 3)
        self.assertTrue(result["missing_restore_is_not_target"])


class SearchAndPanelTests(unittest.TestCase):
    def test_baseline_adapter_unchanged(self):
        source = ((-2, 1), (2,))
        for budget in (64, 2048, 8192):
            old, new = prior.run(source, budget, "atomic"), a.run(source, budget, "atomic")
            for key in ("status", "total_modeled_work", "cost_by_phase", "event_digest",
                        "certificate", "stop_counts", "expanded_states"):
                self.assertEqual(old[key], new[key], (budget, key))

    def test_synthetic_success_pays_replay(self):
        result = a.run(((-2, 1), (2,)), 8192, "cross-overlap")
        self.assertEqual(result["status"], "found")
        self.assertEqual(result["certificate"]["work"], 14)
        self.assertEqual(result["certificate"]["moves"], (11, 2, 10))
        a.p.independent_replay(result["certificate"])
        self.assertGreater(result["cost_by_phase"]["native_execution"], 0)
        self.assertGreater(result["cost_by_phase"]["native_replay"], 0)

    def test_budget_conservation_including_interrupted_planning(self):
        for arm in a.ARMS:
            for budget in (0, 1, 64, 256, 2048):
                result = a.run(((-2, 1), (2,)), budget, arm)
                self.assertEqual(result["total_modeled_work"], sum(result["cost_by_phase"].values()))
                self.assertLessEqual(result["total_modeled_work"], budget)

    def test_frozen_fresh_panel_and_no_outcome_retuning(self):
        frozen = json.loads((a.ROOT / "theory295-ac-plan.json").read_text())
        self.assertEqual(frozen, json.loads(json.dumps(a.design())))
        excluded, _ = a.excluded_orbits()
        fresh = [r for r in frozen["cases"] if r["stratum"] == "fresh"]
        keys = []
        for row in fresh:
            source = tuple(tuple(w) for w in row["source"])
            key = a.p.cyclic.signed_key(source)
            self.assertNotIn(key, excluded)
            self.assertEqual(abs(a.p.determinant(source)), 1)
            keys.append(key)
        self.assertEqual(len(set(keys)), 4)
        self.assertEqual(len(frozen["cases"]), 14)

    def test_invalid_arm_and_nonunimodular_guard(self):
        with self.assertRaises(ValueError):
            a.run(a.p.ac.TARGET, 2048, "native-strip")
        with self.assertRaises(a.p.ac.GuardError):
            a.run(((1, 1), (2, 2)), 2048, "atomic")


if __name__ == "__main__":
    unittest.main()
