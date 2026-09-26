"""New producer validation. Native tests are run only after panel freeze."""
import copy
import itertools
import unittest
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory279_ac as cyclic
import theory280_ac as transport
import theory281_ac as paid
import theory282_ac as prior
import theory283_ac as new
import test_theory270_ac_independent as independent

DOMAINS = {}


class ProducerTests(unittest.TestCase):
    def test_all_helpers_and_first_match(self):
        # Complete reduced words through length three; total <= five.
        words = [()] + [w for n in range(1, 4) for w in itertools.product((1, -1, 2, -2), repeat=n)
                        if all(a != -b for a, b in zip(w, w[1:]))]
        states = choices = calls = 0
        for source in itertools.product(words, repeat=2):
            if sum(map(len, source)) > 5:
                continue
            with patch.object(ac, "apply", side_effect=AssertionError("native recognition")):
                all_data = new.recognize_all(source)["recognitions"]
                try:
                    old = cyclic.recognize(source)
                except ac.GuardError:
                    self.assertEqual(all_data, [])
                    continue
                self.assertEqual(old, all_data[0])
            states += 1
            for data in all_data:
                moves, _ = transport.streaming_schedule(source, data)
                trace = independent.independent_trace(source, moves)
                self.assertEqual(trace["target"], ac.TARGET)
                self.assertEqual(len(moves), data["exact_streaming_atoms"])
                self.assertLessEqual(trace["peak_total_length"], data["peak_bound"])
                self.assertLessEqual(trace["work"], data["work_bound"])
                choices += 1
                calls += len(moves)
        DOMAINS["small_recognized_states"] = states
        DOMAINS["all_small_helper_paths"] = choices
        DOMAINS["all_small_helper_audit_calls"] = calls

    def test_depth_four_basis_and_native_expansions(self):
        witnesses = transport.coordinate_paths(4)
        self.assertEqual(len(witnesses), 161)
        self.assertEqual(len(transport.coordinate_paths(2)), 17)
        for witness in witnesses:
            beta, gamma = transport.coordinates(witness)
            self.assertEqual(independent.independent_trace(ac.TARGET, witness)["target"], beta)
            self.assertEqual(tuple(transport.substitute(w, gamma) for w in beta), ac.TARGET)
        sources = (ac.TARGET, ((2,), (1,)), ((-1, -2, 1), (-2, -2, -2, -1, 2)))
        proposals = 0
        for source in sources:
            with patch.object(ac, "apply", side_effect=AssertionError("native proposal")):
                proposal = new.propose(source)
            registry = {c["candidate_id"]: c for c in proposal["candidates"]}
            new.audit_registry(source, registry)
            proposals += len(registry)
        DOMAINS["depth_four_witnesses"] = len(witnesses)
        DOMAINS["full_expansion_controls"] = proposals

    def test_baseline_agreement_and_pruning_preservation(self):
        source = ((2,), (1,))
        for limits in (ac.Limits(96, 96, 8192), ac.Limits(96, 24, 160)):
            old = prior.portfolio(source, limits=limits)
            baseline = new.portfolio(source, arm="depth2-first", limits=limits)
            self.assertEqual(old["certificate"], baseline["certificate"])
            self.assertEqual(old["pareto_certificates"], baseline["pareto_certificates"])
            self.assertEqual(old["native_calls_total"], baseline["native_calls_total"])
            for arm in new.ARMS:
                complete = new.portfolio(source, arm=arm, limits=limits, allowance=100000, prune=False)
                with patch.object(ac, "apply", wraps=ac.apply) as counted:
                    pruned = new.portfolio(source, arm=arm, limits=limits, allowance=100000)
                self.assertEqual(pruned["native_calls_total"], counted.call_count)
                self.assertTrue(complete["enumeration_complete_under_box"])
                self.assertTrue(pruned["enumeration_complete_under_box"])
                self.assertEqual(complete["pareto_certificates"], pruned["pareto_certificates"])
                self.assertLessEqual(pruned["native_calls_total"], complete["native_calls_total"])
                for attempted in pruned["attempts"]:
                    outcome = attempted["outcome"]
                    self.assertEqual(outcome["native_calls_total"], 2*len(outcome["attempted_native_moves"]))
        DOMAINS["unpruned_pruned_archive_controls"] = 6

    def test_guards_and_forged_proposals(self):
        for source in (((True,), (2,)), ((3,), (2,)), ((1, -1), (2,)), ((1,),)):
            with self.assertRaises(ac.GuardError):
                new.portfolio(source)
        for allowance in (True, -1, 1.5):
            with self.assertRaises(ac.GuardError):
                new.portfolio(ac.TARGET, allowance=allowance)
        for depth in (True, -1, 5, 2.0):
            with self.assertRaises(ac.GuardError):
                new.propose(ac.TARGET, depth=depth)
        with self.assertRaises(ac.GuardError):
            new.portfolio(ac.TARGET, target=((2,), (1,)))
        candidate = new.propose(((2,), (1,)))["candidates"][0]
        for field, value in (("helper_choice", (4, 9)), ("native_path", ()),
                             ("predicted_exact_atoms", 0), ("phases", ("forged",))):
            forged = copy.deepcopy(candidate)
            forged[field] = value
            with self.assertRaises(ac.GuardError):
                new.execute(((2,), (1,)), forged)
        for allowance in (0, 1, 9, 10, 96, 4096):
            with patch.object(ac, "apply", wraps=ac.apply) as counted:
                result = new.portfolio(((2,), (1,)), allowance=allowance)
            self.assertEqual(result["native_calls_total"], counted.call_count)
            self.assertLessEqual(counted.call_count, allowance)
            if allowance == 0:
                self.assertTrue(any(d["reason"] == "insufficient_complete_replay_reserve" for d in result["decisions"]))
                self.assertFalse(result["certificate"])
        DOMAINS["reserve_controls"] = (0, 1, 9, 10, 96, 4096)


if __name__ == "__main__":
    unittest.main()
