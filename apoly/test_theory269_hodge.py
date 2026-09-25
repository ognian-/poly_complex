import unittest
import sympy as S
from theory269_hodge import endpoint_chart,transition_certificate
class EndpointTests(unittest.TestCase):
    def test_eight_exact_chart_substitutions(self):
        for b in ('first','second'):
            for c in ('slope','R','z','A'):self.assertTrue(endpoint_chart(b,c)['exact_substitution_checked'])
    def test_old_exceptional_factor_cannot_be_erased(self):
        p=endpoint_chart('first','slope')
        self.assertEqual(p['original_R_factors'],['s','rho'])
        self.assertNotEqual(p['original_R_factors'],['rho'])
    def test_both_root_directions_are_simple(self):
        x=S.Symbol('x')
        for sign in (-1,1):self.assertEqual(S.gcd(x**4-sign,4*x**3),1)
    def test_weighted_ideal_units(self):
        p=transition_certificate();self.assertEqual(p['weighted_generators'],17)
        self.assertEqual(p['slope_common_unit'],'lam^-4')
    def test_native_domain_is_not_a_trust_flag(self):
        for b,c in [(True,'R'),('first',{}),('third','R'),('first','global')]:
            with self.assertRaises(ValueError):endpoint_chart(b,c)
    def test_extra_central_stratum_gradients(self):
        u,v,a,b=S.symbols('u v a b')
        for f in (u*v-a**8-b**8+1,u*v-1-a**8+b**8,u*v-1-a**8):
            g=S.groebner([f]+[S.diff(f,x)for x in (u,v,a,b)],u,v,a,b)
            self.assertEqual(list(g),[S.Integer(1)])
if __name__=='__main__':unittest.main()
