import unittest

import theory168_hodge_naturality as lane


class HodgeNaturalityTests(unittest.TestCase):
    def test_panel(self):
        panel = lane.build_panel()
        self.assertEqual(panel["failures"], 0)
        self.assertEqual([row["dimension"] for row in panel["objects"]], [7, 9, 11])
        self.assertTrue(panel["category"]["quotient_natural"])
        self.assertTrue(panel["category"]["extension_composition"])
        self.assertTrue(panel["hostile_control"]["propagator_square_defective"])
        self.assertTrue(panel["hostile_control"]["twist_square_defective"])


if __name__ == "__main__": unittest.main()
