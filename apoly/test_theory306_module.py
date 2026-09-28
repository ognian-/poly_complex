import unittest
from theory306_module import construct,receipt
class ModuleTest(unittest.TestCase):
    def test_half(self):
        r=receipt();self.assertEqual(r['half_rank']['von_Neumann_chain_dimensions'],['3/2','2','1/2'])
        self.assertEqual(r['half_rank']['von_Neumann_cohomology_dimensions'],['1/2','1/2','0'])
    def test_other(self):
        self.assertEqual(construct({'matrix_size':3,'projection_rank':2})['von_Neumann_cohomology_dimensions'],['2/3','2/3','0'])
    def test_guards(self):
        for n,k in ((True,1),(2,0),(2,3),(9,1),(2,1.0)):
            with self.assertRaises(ValueError):construct({'matrix_size':n,'projection_rank':k})
if __name__=='__main__':unittest.main()
