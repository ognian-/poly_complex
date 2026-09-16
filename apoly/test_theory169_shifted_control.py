import unittest
from theory169_shifted_control import build_panel

class TestTheory169ShiftedControl(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.p,_=build_panel()
    def test_checks(self):self.assertEqual((self.p["passed"],self.p["failures"]),(self.p["check_count"],0))
    def test_prospective(self):self.assertFalse(self.p["policy"]["results_present"])
    def test_no_promotion(self):self.assertEqual(self.p["automatic_promotions"],0)

if __name__=="__main__":unittest.main()
