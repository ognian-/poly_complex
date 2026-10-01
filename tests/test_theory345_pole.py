from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import unittest
import theory345_pole as m

class Metric(unittest.TestCase):
    def test_literal_modes(self):
        for mode in m.MODES:
            r=m.receive_packet(m.fixture(mode))['analysis']['result']
            self.assertTrue(r['form_domain_unchanged'])
            self.assertFalse(r['unchanged_Fourier_basis'])
            self.assertEqual(r['global_determinant_upper_bound'],'-9/262144')
    def test_quaternion_identity_polynomial_and_zero_cases(self):
        from sage.all import PolynomialRing,QQ
        R=PolynomialRing(QQ,16,'v');v=R.gens()
        result=m.quaternion_identity([v[i:i+4] for i in range(0,16,4)])
        self.assertIn('determinant',result)
        for i in range(12):
            vecs=[[F((i+2*j+k)%7-3) for k in range(4)] for j in range(4)]
            m.quaternion_identity(vecs)
        m.quaternion_identity([[F(0)]*4,[F(1)]*4,[F(2)]*4,[F(3)]*4])
    def test_remainder_and_zero_metric(self):
        p=m.fixture();p['epsilon']='0'
        r=m.receive_packet(p)['analysis']['result']
        self.assertEqual(r['remainder_prefactor'],'0')
        self.assertEqual(r['sandwich_exponents'],['0','0'])
    def test_jet_product_rule_exact(self):
        from sage.all import PolynomialRing,QQ
        R=PolynomialRing(QQ,2,'y');x,y=R.gens()
        # Multiplication by a finite jet must keep its derivative wedge term.
        a=1-2*x+2*x*x;b=3+x*y
        self.assertEqual((a*b).derivative(x),a*b.derivative(x)+a.derivative(x)*b)
        self.assertNotEqual((a*b).derivative(x),a*b.derivative(x))
    def test_no_wrong_branch_or_dimension(self):
        for key,val in [('lambda_','1/8'),('branch','negative square root'),('domain','six coordinates'),
                        ('epsilon',True),('epsilon','1'),('phi_sup','0'),('automatic_promotions',1)]:
            p=m.fixture();p[key]=val
            with self.assertRaises(ValueError):m.receive_packet(p)
    def test_numerical_samples_not_proof(self):
        r=m.receive_packet(m.fixture())['analysis']['result']
        self.assertFalse(r['numerical_samples']['universal_nonvanishing_from_samples'])
        self.assertFalse(r['free_product_F4_constructed'])
        self.assertFalse(r['full_Fox_or_trace_cast'])

if __name__=='__main__':unittest.main()
