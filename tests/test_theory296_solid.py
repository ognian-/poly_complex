import unittest
import sympy as s
from theory296_solid import exp_nil,log_unipotent,certificate

class InvolutionTests(unittest.TestCase):
    def test_formal_inverse(self):
        N=s.Matrix([[0,1,3],[0,0,2],[0,0,0]])
        self.assertEqual(log_unipotent(exp_nil(N)),N)
    def test_even_odd(self):
        row=certificate(s.Matrix([[2,3,4],[0,3,5],[0,0,4]]),s.diag(1,-1,1))
        self.assertTrue(row['invalid_reordering_rejected'])
    def test_non_nilpotent_rejected(self):
        with self.assertRaises(AssertionError):exp_nil(s.eye(2))
if __name__=='__main__':unittest.main()
