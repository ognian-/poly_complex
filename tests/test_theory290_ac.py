"""Preparation budget and exact-gate controls; no fresh outcome tuning."""
import json
from itertools import product
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"apoly"))
import theory264_ac_receiver as ac
import theory290_ac as lane


def words(max_length):
    out = [()]
    for n in range(1, max_length+1):
        out.extend(w for w in product((1, -1, 2, -2), repeat=n) if ac.free_reduce(w) == w)
    return out


class PreparationBudget(unittest.TestCase):
    def test_exact_filter_all_small_reduced_pairs(self):
        checked = 0
        for state in product(words(2), repeat=2):
            for move in range(14):
                meter = lane.Meter(1000)
                predicted = lane.predicted_length(state, move, meter)
                self.assertEqual(predicted, lane.size(ac.apply(state, move, ac.ORDINARY)))
                self.assertGreater(meter.used, 0)
                checked += 1
        self.assertEqual(checked, 4046)

    def test_long_boundary_cancellation_and_empty_rows(self):
        for state in ((((1, 2, 1), (-1, -2, -1))), (((), (1,))), (((1,), ()))):
            for move in range(14):
                m = lane.Meter(1000)
                self.assertEqual(lane.predicted_length(state, move, m), lane.size(ac.apply(state, move)))

    def test_preparation_is_paid_even_without_certificate(self):
        source = ((1, 2, 1), (2, 1))
        for arm in lane.ARMS:
            for budget in (0, 1, 10, 100, 1000):
                out = lane.run(source, budget, arm)
                self.assertEqual(out["total_modeled_work"], sum(out["cost_by_phase"].values()))
                self.assertLessEqual(out["total_modeled_work"], budget)
                if out["certificate"]:
                    lane.independent_replay(out["certificate"])
                if out["materialized_successors"]:
                    self.assertGreater(out["cost_by_phase"]["preparation_native"], 0)

    def test_one_move_reconstruction_both_arms(self):
        source = ((1, 2), (2,))
        for arm in lane.ARMS:
            out = lane.run(source, 8192, arm)
            self.assertEqual(out["status"], "found")
            self.assertEqual(out["certificate"]["moves"], (3,))
            self.assertEqual(lane.independent_replay(out["certificate"]), 1)
            self.assertGreater(out["cost_by_phase"]["native_execution"], 0)
            self.assertGreater(out["cost_by_phase"]["native_replay"], 0)

    def test_no_free_completion_when_reserve_fails(self):
        source, path = ((1, 2), (2,)), (3,)
        states = [source, ac.TARGET]
        trace = 1+sum(lane.size(s) for s in states)
        exact = 1+len(path)+2*lane.materialization_charge(source, 3)+2*trace+trace+len(path)
        poor = lane.Meter(exact-1)
        certificate, rejected = lane.paid_completion(source, path, states, poor)
        self.assertIsNone(certificate)
        self.assertIsNotNone(rejected)
        self.assertEqual(poor.used, 1+len(path))
        full = lane.Meter(exact)
        certificate, rejected = lane.paid_completion(source, path, states, full)
        self.assertIsNotNone(certificate)
        self.assertIsNone(rejected)
        self.assertEqual(full.used, exact)

    def test_frozen_panel(self):
        root = Path(__file__).resolve().parents[1]
        actual = json.loads((root/"theory290-ac-design.json").read_text())
        self.assertEqual(actual, json.loads(json.dumps(lane.design())))
        self.assertEqual(sum(c["stratum"] == "fresh" for c in actual["cases"]), 8)
        self.assertEqual(sum(c["stratum"] == "inherited-unresolved" for c in actual["cases"]), 10)
        for c in actual["cases"]:
            state = tuple(tuple(w) for w in c["source"])
            self.assertEqual(abs(lane.determinant(state)), 1)

    def test_literal_and_budget_guards(self):
        for bad in (True, -1, 0.5):
            with self.assertRaises(ValueError):
                lane.Meter(bad)
        with self.assertRaises(ValueError):
            lane.run(ac.TARGET, 1000, "oracle")
        with self.assertRaises(ac.GuardError):
            lane.run(((1, 1), (2,)), 1000, "materialize")
        with self.assertRaises(lane.BudgetStop):
            lane.Meter(0).charge("preparation", 1)

    def test_frozen_receipt_costs_and_independent_paths(self):
        root = Path(__file__).resolve().parents[1]
        data = json.loads((root/"theory290-ac.json").read_text())
        positives = 0
        for row in data["cases"]:
            for result in row["arms"].values():
                self.assertEqual(result["total_modeled_work"], sum(result["cost_by_phase"].values()))
                self.assertLessEqual(result["total_modeled_work"], row["budget"])
                if result["certificate"]:
                    positives += 1
                    lane.independent_replay(result["certificate"])
        self.assertEqual(positives, 14)
        self.assertTrue(data["preparation_cost_is_in_total_budget"])


if __name__ == "__main__":
    unittest.main()
