"""Goal stabilizers, native suffix transport, caps and finite oracle controls."""
import unittest
from dataclasses import asdict

import theory264_ac_receiver as ac
import theory267_ac_graph as graph
import theory270_ac as new
from test_theory269_ac_independent import full_path_tree, step


class GoalStabilizerTests(unittest.TestCase):
    def test_involution_native_equivariance_and_fixed_points(self):
        self.assertEqual(new.rho(ac.TARGET), ac.TARGET)
        self.assertEqual([new.conjugate_move(m) for m in range(14)],
                         [1, 0, 4, 5, 2, 3, 12, 13, 10, 11, 8, 9, 6, 7])
        states = graph.states_at_cap(3)
        self.assertEqual(len(states), 217)
        self.assertEqual(len({new.orbit_key(s) for s in states}), 111)
        self.assertEqual(sum(new.rho(s) == s for s in states), 5)
        for s in states:
            self.assertEqual(new.rho(new.rho(s)), s)
            for move in range(14):
                self.assertEqual(new.rho(step(s, move)), step(new.rho(s), new.conjugate_move(move)))

    def test_actual_suffix_transport_has_no_extra_native_atom(self):
        source = ((-1,), (1, 2))
        path = (11, 0, 5)
        original = ac.replay(source, path, target=ac.TARGET)
        transported = ac.replay(new.rho(source), new.transport_path(path), target=ac.TARGET)
        self.assertNotEqual(source, new.rho(source))
        self.assertEqual((original.atomic_length, original.work, original.peak_total_length),
                         (transported.atomic_length, transported.work, transported.peak_total_length))

    def test_row_swap_and_generator_swap_are_not_free_goal_symmetries(self):
        self.assertNotEqual(ac.TARGET, ac.TARGET[::-1])
        generator_only = tuple(tuple(new.rename_letter(a) for a in w) for w in ac.TARGET)
        self.assertEqual(generator_only, ac.TARGET[::-1])
        self.assertNotEqual(new.orbit_key(ac.TARGET), new.orbit_key(ac.TARGET[::-1]))
        for arm in ('literal', 'target-stabilizer-fold'):
            result = new.search(ac.TARGET[::-1], arm=arm, budget=None, limits=ac.Limits(0, 2, 2))
            self.assertEqual(result['status'], 'capped_infeasible')

    def test_nonfixed_target_guard(self):
        target = ((1,), (1, 2))
        self.assertNotEqual(new.rho(target), target)
        with self.assertRaises(ac.GuardError):
            new.search(target, target=target, arm='target-stabilizer-fold')
        self.assertEqual(new.search(target, target=target, arm='literal')['status'], 'found')

    def test_all_small_sources_against_independent_unpruned_oracle(self):
        limits = ac.Limits(2, 4, 12)
        for source in graph.states_at_cap(2):
            oracle = full_path_tree(source, asdict(limits))
            for arm in ('literal', 'target-stabilizer-fold'):
                result = new.search(source, arm=arm, budget=None, limits=limits)
                self.assertEqual(result['status'] == 'found', oracle['found'])
                self.assertIn(result['status'], ('found', 'capped_infeasible'))

    def test_inherited_orientation_hostile_survives_genuine_fold(self):
        source = ((-1,), (1, 2))
        limits = ac.Limits(3, 5, 600)
        result = new.search(source, arm='target-stabilizer-fold', budget=None, limits=limits)
        self.assertEqual(result['status'], 'found')
        self.assertEqual(result['certificate']['target'], ac.TARGET)
        self.assertLessEqual(result['certificate']['atomic_length'], 3)

    def test_budget_guards_and_fixed_peak_query(self):
        for arm in ('literal', 'target-stabilizer-fold'):
            self.assertEqual(new.search(ac.TARGET, arm=arm, budget=0)['status'], 'found')
            self.assertEqual(new.search(ac.TARGET[::-1], arm=arm, budget=0)['status'], 'budget_stop')
            for bad in (-1, True, 0.5):
                with self.assertRaises(ac.GuardError):
                    new.search(ac.TARGET, arm=arm, budget=bad)
        with self.assertRaises(ac.GuardError):
            new.rho(((1,), (3,)))
        with self.assertRaises(ac.GuardError):
            new.rename_letter(True)


if __name__ == '__main__':
    unittest.main()
