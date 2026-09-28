import unittest
import sympy as s
from theory306_deformation import *

class DeformationTests(unittest.TestCase):
    def test_actual_obstruction(self):
        r=receipt();self.assertEqual(r['obstruction_pairing'],4)
    def test_zero_direction(self):
        r=complex_at(constraints(),[1,0,1],[0,0,0]);self.assertTrue(r['second_order_lift_exists'])
    def test_scaled_direction(self):
        for n in (-3,-1,2):
            r=complex_at(constraints(),[1,0,1],[0,n,n])
            self.assertEqual((s.Matrix([[3,1,2,0]])*r['quadratic_residual'])[0],4*n*n)
    def test_regular_native_point(self):
        r=complex_at(constraints(s.Rational(1,2),1,-s.Rational(7,10),s.Rational(1,2)),
            [s.Rational(3,5),s.Rational(4,5),1],[0,0,0])
        self.assertEqual(r['cohomology_dimensions'],[0,0,0])
    def test_fake_relation_and_nontangent(self):
        with self.assertRaises(ValueError):complex_at(constraints(),[1,0,1],[0,1,1],[[1,0,0,0]])
        with self.assertRaises(ValueError):complex_at(constraints(),[1,0,1],[1,0,0])
        with self.assertRaises(ValueError):complex_at(constraints(),[0,0,0],[0,0,0])
    def test_metric_is_not_automatically_invariant(self):
        r=complex_at(constraints(),[1,0,1],[0,1,1])
        self.assertNotEqual(r['raw_metric_hessian_difference'],s.zeros(3))
    def test_literal_guards(self):
        p={'R':'1/2','rho':1,'a':'1/2','b':'-3/2','point':[1,0,1],'direction':[0,1,1]}
        self.assertFalse(construct(p)['data']['second_order_lift_exists'])
        for key,value in [('R',True),('rho',0),('a',1),('point',[1.,0,1]),('direction',[0,1])]:
            with self.assertRaises(ValueError):construct({**p,key:value})

if __name__=='__main__':unittest.main()
