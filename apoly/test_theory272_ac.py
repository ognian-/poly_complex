"""Local checks; independent native kernel is inherited, not a new lineage."""
import unittest

import theory264_ac_receiver as ac
import theory270_ac as previous
import theory272_ac as new
from test_theory270_ac_independent import independent_states, independent_trace
from theory271_ac import independent_layer_oracle


class PaidSignedTransportTests(unittest.TestCase):
    def test_transport_endpoints_costs_all_small_edges(self):
        for state in independent_states(3):
            for g in new.GROUP:
                for move in range(14):
                    packet = new.transport_certificate(state, (move,), g)
                    independent = independent_trace(new.action(state, g), packet['transported_path'])
                    self.assertEqual(independent['states'], packet['transported_states'])
                    self.assertEqual((independent['atomic_length'], independent['peak_total_length'], independent['work']),
                                     packet['transported_cost'])

    def test_group_and_coherence(self):
        for g in new.GROUP:
            self.assertEqual(new.action(ac.TARGET, g), ac.TARGET)
            for h in new.GROUP:
                gh = new.compose(g, h)
                for state in independent_states(2):
                    self.assertEqual(new.action(new.action(state, h), g), new.action(state, gh))
                for m in range(14):
                    twice = new.transport_path(g, new.transport_move(h, m))
                    once = new.transport_move(gh, m)
                    self.assertEqual(new.cancel_inversion_backtracks(twice), once)

    def test_no_free_macro_or_false_target(self):
        g = ((0, 1), (-1, 1))
        packet = new.transport_certificate(ac.TARGET, (2,), g)
        self.assertEqual(packet['original_cost'], (1, 3, 5))
        self.assertEqual(packet['transported_cost'], (3, 3, 10))
        self.assertEqual(packet['transported_path'], (0, 2, 0))
        with self.assertRaises(ac.GuardError):
            ac.replay(ac.TARGET, packet['transported_path'], limits=ac.Limits(1, 3, 5))
        for arm in new.ARMS:
            self.assertEqual(new.search(ac.TARGET[::-1], arm=arm, budget=None,
                                       limits=ac.Limits(0, 2, 2))['status'], 'capped_infeasible')

    def test_small_exhaustive_search_oracle(self):
        limits = ac.Limits(3, 4, 13)
        for state in independent_states(2):
            expected = independent_layer_oracle(state, limits)['found']
            for arm in new.ARMS:
                outcome = new.search(state, arm=arm, budget=None, limits=limits)
                self.assertEqual(outcome['status'] == 'found', expected)
                self.assertNotEqual(outcome['status'], 'budget_stop')

    def test_same_baseline_and_partial_macro_budget(self):
        source = ((-1,), (1, 2))
        for arm, old in (('literal', 'literal'), ('C2', 'target-stabilizer-fold')):
            a = new.search(source, arm=arm, budget=2000)
            b = previous.search(source, arm=old, budget=2000)
            self.assertEqual(a['status'], b['status'])
            self.assertEqual(a['certificate'], b['certificate'])
            self.assertEqual(a['native_calls'], b['online_native_calls'])
        for quota in range(4):
            a = new.search(source, arm='C2-paid-left', budget=quota)
            self.assertEqual(a['native_calls'], quota)
            self.assertEqual(a['status'], 'budget_stop')


if __name__ == '__main__':
    unittest.main()
