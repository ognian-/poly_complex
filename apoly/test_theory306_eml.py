import unittest
import sympy as s
from theory306_eml import compile_polynomials,exact_jet,receipt
from theory306_deformation import VARIABLES
class EMLTest(unittest.TestCase):
    def test_native(self):
        r=receipt();self.assertEqual(r['gate_count'],938);self.assertEqual(r['node_count'],942)
    def test_other_point(self):
        x,y,t=VARIABLES;dag=compile_polynomials([x+y]);r,_=exact_jet(dag,[-1,2,0])
        self.assertEqual(r[0][0],1);self.assertEqual(r[0][1],s.Matrix([1,1,0]))
    def test_branch(self):
        bad={'nodes':[['one'],['variable','X'],['E',0,1]],'outputs':[2]}
        with self.assertRaises(ValueError):exact_jet(bad,[-1,0,0])
    def test_forward_address(self):
        with self.assertRaises(ValueError):exact_jet({'nodes':[['E',0,0]],'outputs':[0]},[1,0,0])
    def test_point(self):
        with self.assertRaises(ValueError):exact_jet({'nodes':[['one']],'outputs':[0]},[True,0,0])
if __name__=='__main__':unittest.main()
