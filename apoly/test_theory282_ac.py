"""Fresh abstract-pruning controls; execute only after the prospective freeze."""
import itertools
import unittest
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory279_ac as cyclic
import theory280_ac as producer
import theory281_ac as paid
import theory282_ac as new

DOMAINS = {}


class BoundTests(unittest.TestCase):
    def test_abstract_enclosure_all_short_paths(self):
        sources = (ac.TARGET, ((), ()), ((1, 2, -1), (2, 1, -2, -1)),
                   ((1, 1, -2, -2), (2, 1, 2)))
        checks = 0
        for source in sources:
            for n in range(4):
                for moves in itertools.product(range(14), repeat=n):
                    with patch.object(ac, "apply", side_effect=AssertionError("native bound")):
                        bound = new.lower_bound(source, moves)
                    state = source
                    for i, row in enumerate(bound["trace"]):
                        if i:
                            state = ac.apply(state, moves[i-1])
                        self.assertEqual(new.matrix(state), row["matrix"])
                        for j, word in enumerate(state):
                            self.assertLessEqual(row["lower"][j], len(word))
                            self.assertLessEqual(len(word), row["upper"][j])
                            self.assertLessEqual(row["cyclic_floor"][j], new.cyclic_length(word))
                    checks += 1
        DOMAINS["all_paths_depth_le_3_four_sources"] = checks

    def test_strict_dominance_and_equal_cost_paths(self):
        certificate = {"atomic_length": 3, "peak_total_length": 4, "work": 10, "moves": (0, 1, 0)}
        bound = dict(certificate)
        self.assertIsNone(new.pruning_reason(bound, [certificate], new.BOXES["wide"]))
        for key in ("atomic_length", "peak_total_length", "work"):
            larger = dict(bound); larger[key] += 1
            self.assertEqual(new.pruning_reason(larger, [certificate], new.BOXES["wide"])["reason"],
                             "certified_strict_dominance")
        alternative = dict(certificate, moves=(1, 0, 1))
        self.assertEqual(len(paid.frontier([certificate, alternative])), 2)

    def test_caps_and_complete_archive_equality(self):
        sources = (ac.TARGET, ((2,), (1,)), ((-1, -2, 1), (-2, -2, -2, -1, 2)),
                   ((-1, -2, -1), (2, 1, 1, 1, 2)))
        cases = 0
        for source in sources:
            for limits in (ac.Limits(96, 96, 8192), ac.Limits(96, 96, 51), ac.Limits(96, 9, 8192)):
                old = paid.portfolio(source, limits=limits)
                with patch.object(ac, "apply", wraps=ac.apply) as counted:
                    result = new.portfolio(source, limits=limits)
                self.assertEqual(result["native_calls_total"], counted.call_count)
                self.assertEqual(old["certificate"], result["certificate"])
                self.assertEqual(old["pareto_certificates"], result["pareto_certificates"])
                self.assertTrue(result["enumeration_complete_under_box"])
                self.assertLessEqual(counted.call_count, old["native_calls_total"])
                paid.audit_all(source, result)
                new.audit_proposals(source, result)
                for attempt in result["attempts"]:
                    outcome = attempt["outcome"]
                    self.assertEqual(outcome["native_calls_total"], 2*len(outcome["attempted_native_moves"]))
                cases += 1
        DOMAINS["archive_equality_controls"] = cases

    def test_guards_and_reserve_unknown(self):
        for source in (((True,), (2,)), ((3,), (2,)), ((1, -1), (2,)), ((1,),)):
            with self.assertRaises(ac.GuardError):
                new.portfolio(source)
        for moves in ((True,), (-1,), (14,)):
            with self.assertRaises(ac.GuardError):
                new.lower_bound(ac.TARGET, moves)
        for allowance in (True, -1, 1.5):
            with self.assertRaises(ac.GuardError):
                new.portfolio(ac.TARGET, allowance=allowance)
        with self.assertRaises(ac.GuardError):
            new.portfolio(ac.TARGET, target=((2,), (1,)))
        source = ((2,), (1,))
        atoms = producer.propose(source)["selected"]["predicted_exact_atoms"]
        rows = []
        for allowance in (0, 2*atoms-1, 2*atoms, 96, 4096):
            with patch.object(ac, "apply", wraps=ac.apply) as counted:
                result = new.portfolio(source, allowance=allowance)
            self.assertEqual(counted.call_count, result["native_calls_total"])
            self.assertLessEqual(counted.call_count, allowance)
            self.assertEqual(result["status"] == "found", allowance >= 2*atoms)
            if allowance < 2*atoms:
                self.assertFalse(result["enumeration_complete_under_box"])
            paid.audit_all(source, result)
            rows.append({"allowance": allowance, "native_calls": counted.call_count,
                         "unknown_skips": sum(s["reason"] == "insufficient_complete_replay_reserve" for s in result["skipped"])})
        DOMAINS["reserve_controls"] = rows


if __name__ == "__main__":
    unittest.main()
