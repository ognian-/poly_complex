"""Signed-target-stabilizer obstruction, exact native repair, oracle checks."""
from dataclasses import asdict
import itertools
import unittest

import theory264_ac_receiver as ac
import theory270_ac as previous
import theory271_ac as new
from test_theory270_ac_independent import independent_oracle, independent_states


class SignedStabilizerTests(unittest.TestCase):
    def test_eight_target_fixed_transforms_and_six_explicit_nonautomorphisms(self):
        audit = new.signed_stabilizer_audit()
        self.assertEqual(audit['target_stabilizer_size'], 8)
        self.assertEqual(audit['native_graph_automorphism_stabilizer_size'], 2)
        for row in audit['transforms']:
            if 'hostile' in row:
                h = row['hostile']
                self.assertNotIn(h['transformed_endpoint'], audit['literal_target_neighbors'])
                self.assertEqual(h['shortest_native_repair_certificate']['atomic_length'], 2)
                cert = h['original_native_certificate']
                self.assertEqual((cert['atomic_length'], cert['peak_total_length'], cert['work']), (1, 3, 5))

    def test_valid_actions_exactly_match_identity_and_rho(self):
        for state in independent_states(3):
            self.assertEqual(new.signed_action(state), state)
            self.assertEqual(new.signed_action(state, (1, 0)), previous.rho(state))

    def test_all_sixty_four_natural_transforms_have_eight_target_fixed_members(self):
        fixed = set()
        for perm in ((0, 1), (1, 0)):
            for row_signs in itertools.product((1, -1), repeat=2):
                for generator_perm in ((1, 2), (2, 1)):
                    for generator_signs in itertools.product((1, -1), repeat=2):
                        images = {g + 1: generator_perm[g] * generator_signs[g] for g in range(2)}
                        target = tuple((row_signs[i] * images[perm[i] + 1],) for i in range(2))
                        if target == ac.TARGET:
                            fixed.add((perm, row_signs))
        self.assertEqual(len(fixed), 8)

    def test_guard_bool_and_wrong_shapes(self):
        for perm, signs in (((False, True), (1, 1)), ((0, 1), (True, 1)),
                            ([0, 1], (1, 1)), ((0, 1), [1, 1]), ((0, 0), (1, 1))):
            with self.assertRaises(ac.GuardError):
                new.signed_action(ac.TARGET, perm, signs)

    def test_layer_oracle_against_unmerged_path_tree(self):
        limits = ac.Limits(3, 4, 13)
        for source in independent_states(2):
            oracle = independent_oracle(source, 3, 4, 13)
            layered = new.independent_layer_oracle(source, limits)
            self.assertEqual(layered['minimum_work_by_exact_depth'], oracle['minimum_work_by_exact_depth'])
            for arm in ('literal', 'target-stabilizer-fold'):
                result = previous.search(source, arm=arm, budget=None, limits=limits)
                self.assertEqual(result['status'] == 'found', layered['found'])


if __name__ == '__main__':
    unittest.main()
