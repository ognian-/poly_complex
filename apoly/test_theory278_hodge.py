import unittest

from theory278_hodge import f_character, run, twisted_product


class Theory278HodgeTests(unittest.TestCase):
    def test_exact_packet(self):
        packet = run()
        self.assertEqual(packet["diagonal_character_sector_dimension"], 12)
        self.assertEqual(len(packet["actual_cycle_six_sector"]), 6)
        self.assertEqual(len(packet["algebraic_class_candidate_slots"]), 2)

    def test_tate_twist_control(self):
        self.assertEqual(twisted_product((4, 0, 0), (4, 0, 0)), (0, 1, 2))

    def test_hodge_conjugates(self):
        for j in range(1, 8):
            for k in range(1, 8):
                e, p, w = f_character(j, k)
                ce, cp, cw = f_character(8 - j, 8 - k)
                self.assertEqual((ce, cp, cw), ((-e) % 8, w - p, w))

    def test_unit_eigenvalue_no_weight_shift(self):
        self.assertEqual(twisted_product((0, 1, 2), (2, 0, 0)), (2, 1, 2))


if __name__ == "__main__":
    unittest.main()
