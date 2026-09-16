import unittest
from theory169_comparison_object import build_panel

class TestTheory169ComparisonObject(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.p,cls.o=build_panel()
    def test_checks(self):self.assertEqual((self.p["passed"],self.p["failures"]),(self.p["check_count"],0))
    def test_homology_change(self):self.assertEqual((self.o["old_chain"]["betti"],self.o["enriched_chain"]["betti"]),([16,7,0,0],[16,5,0,0]))
    def test_open_horns_remain(self):self.assertIsNone(self.o["dispositions"]["arithmetic"]["filler"])

if __name__=="__main__":unittest.main()
