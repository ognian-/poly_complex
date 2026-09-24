"""Small exact regression suite for the Theory255 finite receivers."""

import unittest

from theory255_receivers import arrow_cone, main, rank


class Theory255ReceiverTests(unittest.TestCase):
    def test_two_term_cone_linear_algebra(self):
        self.assertEqual(arrow_cone(1, 2, [[1], [1]]),
                         {"degree_1_kernel": 0, "degree_0_cokernel": 1, "rank": 1})
        self.assertEqual(arrow_cone(2, 1, [[1, 1]]),
                         {"degree_1_kernel": 1, "degree_0_cokernel": 0, "rank": 1})
        self.assertEqual(rank([[1, 1], [2, 2]]), 1)

    def test_receiver_scope_and_hostiles(self):
        packet = main()
        self.assertEqual(packet["toric"]["total_cokernel_character"], [0, 3, 9, 4])
        self.assertEqual(packet["toric_P2_transfer"]["total_loss"], [0, 2, 1])
        self.assertEqual(packet["toric_P2_transfer"]["surviving_rank_shift_weights"],
                         [[-1, 0], [0, -1]])
        self.assertNotEqual(packet["toric"]["monodromy_hostile_T_equals_1"],
                            packet["toric"]["monodromy_hostile_T_equals_2"])
        self.assertEqual(packet["stacky"]["ordered_kernel_filtration_ranks"], [1, 2, 1])
        self.assertFalse(packet["stacky"]["generated_grammar_edges_are_geometric_maps"])
        self.assertFalse(packet["theory128"]["edge_is_coefficient_bearing_map"])
        self.assertEqual(packet["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
