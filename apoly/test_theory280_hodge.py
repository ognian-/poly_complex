import unittest

from apoly import theory280_hodge as h


class Hodge280Tests(unittest.TestCase):
    def test_component_characters(self):
        self.assertEqual(h.boundary_modes(), [(2, 6, 6), (4, 4, 4), (6, 2, 2)])

    def test_full_boundary_algebra(self):
        self.assertTrue(h.boundary_algebra())

    def test_cut_and_idempotence_controls(self):
        self.assertEqual(len(h.cut_character_controls()), 4)

    def test_tate_and_non_tate_controls(self):
        self.assertEqual(h.twist((4, 0, 0), (4, 0, 0)), (0, 1, 2))
        rows = [h.boundary_hodge(m) for m in [(2, 6, 6), (6, 2, 2)]]
        self.assertEqual([r["weight"] for r in rows], [3, 3])

    def test_advisory_receipt(self):
        packet = h.run()
        self.assertEqual(packet["localization_middle_rank"], 4)
        self.assertFalse(packet["trace_value_evaluated"])
        self.assertEqual(packet["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
