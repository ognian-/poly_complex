import json
import unittest

import theory294_ac as a
import theory293_ac as prior


class NativeStripTests(unittest.TestCase):
    def strip(self, source, **kwargs):
        meter = a.p.Meter(100000)
        dag = a.WordDAG(meter)
        state = tuple(dag.encode(word) for word in source)
        limits = {"remaining_depth": 96, "remaining_work": 8192, "peak": 96}
        limits.update(kwargs)
        result = a.cyclic_strip(dag, state, meter, **limits)
        return result, [dag.decode(s) for s in result["states"]], meter

    def test_two_rows_literal_native_conjugations(self):
        source = ((2, 2, 1, -2, -2), (1, 2, -1))
        result, states, meter = self.strip(source)
        self.assertEqual(result["status"], "expanded")
        self.assertEqual(result["moves"], (9, 9, 11))
        self.assertEqual(states[-1], a.p.ac.TARGET)
        self.assertEqual(result["lengths"], [6, 4, 2])
        replay = a.p.independent_trace(source, result["moves"])
        self.assertEqual(replay["states"][1:], states)
        self.assertGreater(meter.counts["macro_endpoint"], 0)
        self.assertEqual(meter.counts["macro_plan_atom"], 3)

    def test_already_cyclic_reduced_is_not_free_successor(self):
        result, states, meter = self.strip(((1, 2), (2, 1)))
        self.assertEqual(result["status"], "empty")
        self.assertEqual(result["moves"], ())
        self.assertEqual(states, [])
        self.assertEqual(meter.counts["macro_endpoint"], 4)

    def test_depth_cap_counts_atoms(self):
        result, states, _ = self.strip(((2, 2, 1, -2, -2), (2,)), remaining_depth=1)
        self.assertEqual(result["status"], "path_cap")
        self.assertEqual(len(result["moves"]), 1)
        self.assertEqual(len(states), 1)

    def test_work_cap_counts_interior(self):
        result, states, _ = self.strip(((2, 2, 1, -2, -2), (2,)), remaining_work=3)
        self.assertEqual(result["status"], "work_cap")
        self.assertEqual(result["lengths"], [4])

    def test_peak_guard_not_skipped(self):
        result, _, _ = self.strip(((2, 2, 1, -2, -2), (2,)), peak=3)
        self.assertEqual(result["status"], "window")

    def test_every_first_letter_and_both_rows(self):
        for letter in (1, -1, 2, -2):
            middle = 2 if abs(letter) == 1 else 1
            word = (letter, middle, -letter)
            for row in (0, 1):
                source = (word, (2,)) if row == 0 else ((1,), word)
                result, states, _ = self.strip(source)
                expected = source[:row] + ((middle,),) + source[row + 1:]
                self.assertEqual(states[-1], expected)
                self.assertEqual(len(result["moves"]), 1)


class SearchAccountingTests(unittest.TestCase):
    def test_zero_budget(self):
        for arm in a.ARMS:
            result = a.run(a.p.ac.TARGET, 0, arm)
            self.assertEqual(result["total_modeled_work"], 0)
            self.assertIsNone(result["certificate"])

    def test_paid_target(self):
        for arm in a.ARMS:
            result = a.run(a.p.ac.TARGET, 2048, arm)
            self.assertEqual(result["status"], "found")
            a.p.independent_replay(result["certificate"])

    def test_macro_target_full_atomic_certificate(self):
        source = ((2, 2, 1, -2, -2), (1, 2, -1))
        result = a.run(source, 8192, "native-strip")
        self.assertEqual(result["status"], "found")
        self.assertEqual(result["certificate"]["atomic_length"], 3)
        self.assertEqual(result["certificate"]["work"], 20)
        self.assertEqual(result["certificate"]["peak_total_length"], 8)
        a.p.independent_replay(result["certificate"])
        self.assertGreater(result["cost_by_phase"]["native_execution"], 0)
        self.assertGreater(result["cost_by_phase"]["native_replay"], 0)

    def test_baseline_matches_existing_length_arm(self):
        # This is a necessary adapter check, not a historical-outcome replay.
        source = ((2, 1, -2), (2,))
        for budget in (64, 2048, 8192):
            old, new = prior.run(source, budget, "length"), a.run(source, budget, "atomic")
            for key in ("status", "total_modeled_work", "cost_by_phase", "event_digest",
                        "certificate", "stop_counts", "expanded_states"):
                self.assertEqual(old[key], new[key], (budget, key))

    def test_every_paid_event_fits_budget(self):
        source = ((2, 2, 1, -2, -2), (1, 2, -1))
        for arm in a.ARMS:
            for budget in (0, 1, 64, 128, 256, 2048):
                result = a.run(source, budget, arm)
                self.assertLessEqual(result["total_modeled_work"], budget)
                self.assertEqual(sum(result["cost_by_phase"].values()), result["total_modeled_work"])

    def test_invalid_arm_and_nonunimodular_source(self):
        with self.assertRaises(ValueError):
            a.run(a.p.ac.TARGET, 2048, "cyclic")
        with self.assertRaises(a.p.ac.GuardError):
            a.run(((1, 1), (2, 2)), 2048, "atomic")

    def test_frozen_panel_freshness_and_reproduction(self):
        frozen = json.loads((a.ROOT / "theory294-ac-design.json").read_text())
        self.assertEqual(frozen, json.loads(json.dumps(a.design())))
        excluded, _ = a.excluded_orbits()
        new_keys = []
        for row in frozen["cases"]:
            if row["stratum"] == "fresh":
                source = tuple(tuple(w) for w in row["source"])
                key = a.p.cyclic.signed_key(source)
                self.assertNotIn(key, excluded)
                self.assertEqual(abs(a.p.determinant(source)), 1)
                new_keys.append(key)
        self.assertEqual(len(set(new_keys)), 4)
        self.assertEqual(len(frozen["cases"]), 14)


if __name__ == "__main__":
    unittest.main()
