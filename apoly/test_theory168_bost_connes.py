import unittest
import theory168_bost_connes as lane


class BostConnesTests(unittest.TestCase):
    def test_panel(self):
        p=lane.build_panel();self.assertEqual(p["failures"],0)
        self.assertTrue(p["relations"]["all_exact"])
        self.assertGreater(p["relations"]["total_checks"],100000)
        self.assertTrue(p["symmetry"]["all_automorphisms"])
        self.assertEqual(p["standard_representation"]["faithful"],"not established here")


if __name__=="__main__":unittest.main()
