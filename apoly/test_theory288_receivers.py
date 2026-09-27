"""Regression tests for new supplied receiver boundaries and reviewed bug fix."""
import unittest
import sympy as s
from theory288_mellin import shifted_contour
from theory288_spectral import coefficients,recover

class ReceiverRegression(unittest.TestCase):
    def packet(self,**patch):
        return shifted_contour({'N':2,'r':2,'shift':'1/2','log_real':'0',
          'log_imag_pi':'0','truncation':'2','branch':'supplied-log','coefficient':'Q',**patch})
    def test_removable_derivatives(self):
        # H2=ell/(exp(ell)-1); first coefficients independently 1,-1/2,1/12,0,-1/720.
        self.assertEqual(s.sympify(self.packet()['value']),s.Rational(1,6))
        self.assertEqual(s.sympify(self.packet(N=3)['value']),s.Rational(2,15))
        self.assertTrue(self.packet()['removable_value_used'])
    def test_canceled_lattice_is_not_crossed_poles(self):
        p=self.packet(N=3)
        self.assertEqual(p['canceled_lattice_points'],['1/2','3/2'])
        self.assertEqual(p['actual_crossed_pole'],'5/2')
        self.assertEqual((p['pole_order'],p['required_jet'],p['polynomial_degree']),(2,1,4))
    def test_beta_specializations(self):
        for N in (1,2,3):
            p=self.packet(N=N,r=1)
            self.assertEqual(s.sympify(p['value']),s.factorial(N-1)/2**N)
    def test_boundaries(self):
        for patch in ({'N':True},{'r':False},{'log_imag_pi':'2'},{'log_imag_pi':'-2'},
                      {'branch':'principal'},{'coefficient':'C'},{'extra':1}):
            with self.assertRaises(ValueError):self.packet(**patch)
    def test_exact_rational_spectral_producer(self):
        c=s.Rational(2,3);alpha=(3+4*s.I)/5
        V=s.Matrix([[s.Rational(3,5),4*s.I/5],[4*s.I/5,s.Rational(3,5)]])
        w=(1,-2)
        self.assertEqual(recover(coefficients(w,c,alpha,V,2),c),(w,16*c*c))
    def test_shortword_rejection(self):
        for w in ((),(1,),(-1,),(2,),(-2,)):
            with self.assertRaises(ValueError):recover(coefficients(w,1,s.I,s.eye(2),2),1)
if __name__=='__main__':unittest.main()
