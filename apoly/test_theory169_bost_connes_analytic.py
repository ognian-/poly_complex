import unittest
from theory169_bost_connes_analytic import build_panel

class TestTheory169BostConnesAnalytic(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.p=build_panel()
    def test_checks(self):self.assertEqual((self.p["passed"],self.p["failures"]),(self.p["check_count"],0))
    def test_compression_not_representation(self):self.assertFalse(self.p["maps"]["compression_A_std_to_operator_system"]["multiplicative"])
    def test_faithfulness_not_inferred(self):self.assertEqual(self.p["maps"]["q_A_univ_to_A_std"]["injective"],"not established")

if __name__=="__main__":unittest.main()
