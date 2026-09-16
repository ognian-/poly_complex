import unittest
from theory169_parahoric_satake import build_panel

class TestTheory169ParahoricSatake(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.p=build_panel()
    def test_all_checks(self): self.assertEqual((self.p["passed"],self.p["failures"]),(self.p["check_count"],0))
    def test_boundary_defect_retained(self):
        self.assertEqual(self.p["affine_compression"]["commutator_rank"],2)
        self.assertTrue(self.p["affine_compression"]["outer_shell_support"])
    def test_scope(self): self.assertIn("bounded Satake isomorphism",self.p["comparison_interface"]["withheld"])

if __name__=="__main__":unittest.main()
