"""Positive, stabilizer, quota, cap, and hostile checks for the new engine."""
import unittest

import theory264_ac_receiver as ac
import theory267_ac_graph as graph
import theory268_ac_experiment as old
import theory268_ac_transport as transport
import theory269_ac as new


class OrientationSearchTests(unittest.TestCase):
    def test_key_is_literal_bijection_with_nonfree_fixed_points(self):
        states = graph.states_at_cap(3)
        keys = {new.oriented_key(s) for s in states}
        self.assertEqual(len(keys), len(states))
        for state in states:
            self.assertEqual(new.decode_key(new.oriented_key(state)), state)
            if state == state[::-1]:
                self.assertEqual(new.oriented_key(state)[1], 0)
                with self.assertRaises(ac.GuardError):
                    new.decode_key((state, 1))
        with self.assertRaises(ac.GuardError):
            new.decode_key((ac.TARGET, True))

    def test_inherited_calibration_not_fresh_case(self):
        heat, _ = old.guide(3, 8)
        source = ((-1,), (1, 2))
        limits = ac.Limits(3, 5, 600)
        corrected = new.search(source, heat=heat, budget=2000, limits=limits)
        literal = new.search(source, heat=heat, policy='literal', budget=2000, limits=limits)
        original = old.search(source, 'heat-fold', heat, budget=2000, limits=limits)
        self.assertEqual(corrected['status'], 'found')
        self.assertEqual(corrected['certificate']['moves'], (11, 0, 5))
        self.assertEqual(corrected['certificate'], literal['certificate'])
        self.assertEqual(corrected['online_native_calls'], literal['online_native_calls'])
        self.assertEqual(original['status'], 'bounded_stop')
        self.assertEqual(original['reason'], 'finite capped queue exhausted')
        self.assertEqual(original['online_native_calls'], 840)

    def test_no_premature_quotient_goal_shortcut(self):
        source, target = ((), (1,)), ((1,), ())
        self.assertEqual(transport.representative(source), transport.representative(target))
        self.assertEqual(len(transport.swap_moves(source)), 4)
        result = new.search(source, target=target, budget=None, limits=ac.Limits(2, 2, 4))
        self.assertEqual(result['status'], 'found')
        self.assertEqual(result['certificate']['moves'], (2, 5))
        self.assertEqual(result['certificate']['work'], 4)

    def test_fixed_peak_dominance_is_not_peak_optimization(self):
        low_aw = ac.replay(ac.TARGET, (2, 3))
        low_peak = ac.replay(ac.TARGET, (0, 0, 0, 0))
        self.assertEqual(low_aw.target, low_peak.target)
        self.assertTrue(new.dominates((2, low_aw.work), (4, low_peak.work)))
        self.assertEqual((low_aw.work, low_aw.peak_total_length), (7, 3))
        self.assertEqual((low_peak.work, low_peak.peak_total_length), (10, 2))
        limits = ac.Limits(5, 3, 12)
        ac.replay(ac.TARGET, low_aw.moves + (0,), limits=limits)
        ac.replay(ac.TARGET, low_peak.moves + (0,), limits=limits)
        with self.assertRaises(ac.GuardError):
            ac.replay(ac.TARGET, low_aw.moves, limits=ac.Limits(5, 2, 12))
        ac.replay(ac.TARGET, low_peak.moves, limits=ac.Limits(5, 2, 12))

    def test_exact_depth_oracle_and_literal_trace_agree(self):
        limits = ac.Limits(2, 4, 12)
        for source in graph.states_at_cap(2):
            corrected = new.search(source, budget=None, limits=limits)
            literal = new.search(source, policy='literal', budget=None, limits=limits)
            oracle = new.literal_oracle(source, limits=limits)
            self.assertEqual(corrected['status'], oracle['status'])
            self.assertEqual({k: v for k, v in corrected.items() if k != 'policy'},
                             {k: v for k, v in literal.items() if k != 'policy'})

    def test_quota_stop_is_not_capped_infeasibility(self):
        result = new.search(((2,), (1,)), budget=0)
        self.assertEqual(result['status'], 'budget_stop')
        self.assertEqual(result['online_native_calls'], 0)
        self.assertEqual(new.search(ac.TARGET, budget=0)['status'], 'found')
        exhausted = new.search(((2,), (1,)), budget=0, limits=ac.Limits(0, 2, 2))
        self.assertEqual(exhausted['status'], 'capped_infeasible')

    def test_guards_and_exact_cost_caps(self):
        for bad_budget in (-1, True, 1.5):
            with self.assertRaises(ac.GuardError):
                new.search(ac.TARGET, budget=bad_budget)
        for limits in (ac.Limits(2, 1, 10), ac.Limits(2, 2, 1)):
            with self.assertRaises(ac.GuardError):
                new.search(ac.TARGET, limits=limits)
        self.assertEqual(new.search(((), (1,)), target=((1,), ()), budget=None,
            limits=ac.Limits(2, 2, 3))['status'], 'capped_infeasible')


if __name__ == '__main__':
    unittest.main()
