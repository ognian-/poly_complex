import unittest
import sympy as s
from theory297_interfaces import projection_service,chain_service,cycle_service

class InterfaceTests(unittest.TestCase):
    def test_integral_cycle_scheme(self):
        v={'basis_coefficients':[1,-2,0,1],'coefficient':'Z','receiver':'Fermat-octic-saturated-8ABCD'}
        r=cycle_service(v)
        self.assertEqual(r['actual_ABCD_Betti_coordinates'],[8,-16,0,8])
        self.assertEqual(len(r['signed_scheme_terms']),24)
        self.assertEqual(r['receiver_equations'],'x0^8+x1^8+x3^8+x4^8-x2^8-x5^8=0 in P5(C)')
        self.assertEqual(sum(x['integer_multiplicity'] for x in r['signed_scheme_terms']),0)
        self.assertEqual(r['signed_scheme_terms'][-1]['inverse_image_substitution'],{'x0':'zeta8^1*x0','x2':'zeta8^3*x2'})
        with self.assertRaises(ValueError):cycle_service({**v,'basis_coefficients':[True,0,0,0]})
        with self.assertRaises(ValueError):cycle_service({**v,'basis_coefficients':['1/2',0,0,0]})
    def test_signed_containment_all_orbits(self):
        x=s.symbols('x0:6');a=s.Symbol('a')
        F=x[0]**8+x[1]**8+x[3]**8+x[4]**8-x[2]**8-x[5]**8
        for r in range(8):
            eps=(-1)**r
            U=x[0]**4+eps*x[3]**4;V=eps*x[4]**4+x[1]**4
            # First two scheme equations imply these eighth powers, since a^4=-2.
            reduced=F.subs({x[2]**8:-2*eps*x[0]**4*x[3]**4,x[5]**8:-2*eps*x[1]**4*x[4]**4})
            self.assertEqual(s.expand(reduced-(U+s.I*V)*(U-s.I*V)),0)
    def test_projection_literal(self):
        v={'projection':[[1,0],[0,1]],'blocks':[[['3/5',0],[0,'3/5']],[['4/5',0],[0,'4/5']]],
           'coefficient':'Q','receiver':'finite-rational-projection-incidence'}
        self.assertTrue(projection_service(v)['result']['parseval'])
    def test_inner_negative(self):
        v={'projection':[[1,0],[0,1]],'blocks':[[[1,1],[0,0]]],
           'coefficient':'Q','receiver':'finite-rational-projection-incidence'}
        self.assertFalse(projection_service(v)['result']['parseval'])
    def test_boundary_defect(self):
        v={'d1':[[1,1]],'d2':[[1],[-1]],'w0':[[1]],'w1':[[1,0]],'w2':[[1]],
           'coefficient':'Q','receiver':'finite-rational-chain-coisometry'}
        self.assertFalse(chain_service(v)['compressed_boundary_squares_to_zero'])
    def test_no_float_no_formula(self):
        for x in (0.5,'sqrt(2)/2','2**1000'):
            v={'projection':[[1]],'blocks':[[[x]]],'coefficient':'Q','receiver':'finite-rational-projection-incidence'}
            with self.assertRaises(ValueError):projection_service(v)
    def test_native_receiver_cast(self):
        v={'projection':[[1]],'blocks':[[[1]]],'coefficient':'Q','receiver':'native-quaternion-multiplication'}
        with self.assertRaises(ValueError):projection_service(v)

if __name__=='__main__':unittest.main()
