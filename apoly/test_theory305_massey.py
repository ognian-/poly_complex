import unittest
from itertools import product
import sympy as s
from theory305_massey import mul,A,B,C,T,U,R,d1,d2,symbolic_checks,bar_period,receipt


class OrderedMasseyTests(unittest.TestCase):
    def test_all_variable_identities(self):
        self.assertTrue(symbolic_checks()['dR_equals_zero'])

    def test_integer_negative_values(self):
        for x,y,z in product(range(-3,4),repeat=3):
            g=(x,y,z,0);h=(y,z,x,1)
            self.assertTrue(U(g).is_Integer)
            self.assertTrue(s.sympify(R(g,h)).is_Integer)
            self.assertEqual(d1(C,g,h),A(g)*B(h))
            self.assertEqual(d1(U,g,h),A(g)*A(h))

    def test_cup_order_is_not_wedge_order(self):
        g=(1,0,0,0);h=(1,0,0,0);k=(0,1,0,0)
        self.assertEqual(d1(U,g,h),1)
        self.assertEqual(d2(lambda a,b:A(a)*C(b),g,h,k),-1)
        self.assertEqual(d2(R,g,h,k),0)

    def test_period_and_entire_ambiguity(self):
        out=receipt()
        self.assertEqual(out['representative_periods'],[-1,0,0,0])
        self.assertFalse(out['zero_in_affine_set'])
        self.assertEqual(out['indeterminacy_period_rows'],[[0,0,1,0],[0,0,0,-1]])

    def test_noncycle_rejected(self):
        with self.assertRaises(ValueError):
            bar_period(R,(1,0,0,0),(0,1,0,0))

    def test_integer_scaling_correction(self):
        g=(3,2,-1,2);h=(-2,3,2,1)
        for p,q in product(range(-3,4),repeat=2):
            transform=lambda v:(p*v[0],q*v[1],p*q*v[2],v[3])
            coefficient=s.Rational(q*(p-p*p),2)
            self.assertTrue(coefficient.is_Integer)
            self.assertEqual(R(transform(g),transform(h))-p*p*q*R(g,h),coefficient*d1(C,g,h))


if __name__=='__main__':
    unittest.main()
