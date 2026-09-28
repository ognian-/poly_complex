import unittest
import sympy as s
from apoly.theory297_rdic import incidence,quaternion_units,quaternion_module_example,chain_residual

class ProjectionIncidenceTests(unittest.TestCase):
    def test_hamilton_fractional_module(self):
        e=quaternion_module_example()
        self.assertEqual(e['module_trace_rank'],s.Rational(4,3))
        self.assertEqual(e['weighted_trace_contributions'],[s.Rational(12,25),s.Rational(64,75)])
        self.assertTrue(e['parseval'])
    def test_rational_parseval_and_gram(self):
        e=incidence(s.eye(2),[s.eye(2)*s.Rational(3,5),s.eye(2)*s.Rational(4,5)])
        self.assertTrue(e['parseval']);self.assertEqual(e['gram']**2,e['gram'])
        self.assertEqual(e['kernel_dimension'],2)
    def test_exact_dual_not_parseval(self):
        e=incidence(s.eye(2),[s.diag(2,3)])
        self.assertFalse(e['parseval']);self.assertEqual(e['dual'],s.diag(s.Rational(1,2),s.Rational(1,3)))
    def test_equal_trace_not_equal_projection(self):
        p=s.diag(1,0);q=s.ones(2)/2
        self.assertEqual(s.trace(p),s.trace(q));self.assertNotEqual(p,q)
        with self.assertRaises(ValueError):incidence(p,[q])
    def test_trace_mass_without_reconstruction(self):
        e=incidence(s.eye(2),[s.Matrix([[1,1],[0,0]])])
        self.assertEqual(s.trace(e['frame']),2)
        self.assertFalse(e['parseval']);self.assertFalse(e['full_target_range'])
    def test_hamilton_not_automatic(self):
        i,j,k=quaternion_units();u=s.diag(1,-1,1,1)
        self.assertTrue(incidence(s.eye(4),[u])['parseval'])
        self.assertNotEqual(u*i,i*u)
    def test_not_multiplicative(self):
        c=s.Rational(3,5);self.assertNotEqual(c,c*c)
    def test_chain_leakage(self):
        self.assertEqual(chain_residual([[1,1]],[[1],[-1]],[[1]],[[1,0]],[[1]]),s.ones(1))
    def test_invariant_chain(self):
        self.assertEqual(chain_residual([[1,0]],[[0],[1]],[[1]],s.eye(2),[[1]]),s.zeros(1))
    def test_bad_projection(self):
        with self.assertRaises(ValueError):incidence([[2]],[[[1]]])
    def test_gap_collapse(self):
        for n in (2,4,8):
            e=incidence(s.eye(2),[s.diag(1,s.Rational(1,n))])
            self.assertEqual(e['dual'][1,1],n)

if __name__=='__main__':unittest.main()
