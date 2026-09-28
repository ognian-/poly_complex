import unittest
import sympy as s
from theory298_circulation import boundaries,packet,evidence

class OverlapResponse(unittest.TestCase):
    def test_actual_shared_incidence(self):
        a,b=boundaries();self.assertEqual(a*b,s.zeros(4,2))
        self.assertEqual(b.T*b,s.Matrix([[3,1],[1,3]]))
    def test_spectrum_and_response(self):
        e=evidence();self.assertEqual(e['primary']['determinant'],1536)
        self.assertTrue(e['isospectral_but_addressed_response_differs'])
    def test_other_exact_weights(self):
        for a,b in [(1,1),(1,2),(s.Rational(1,2),s.Rational(2,3))]:
            p=packet(a,b);self.assertEqual(p['determinant'],256*a*b)
    def test_zero_face_is_not_positive_receiver(self):
        with self.assertRaises(ValueError):packet(0,1)
    def test_response_poles_not_spectral(self):
        p=packet();z=s.Symbol('z')
        self.assertEqual(s.gcd(s.sympify(p['response_pole_polynomial']),s.sympify(p['characteristic_polynomial'])),1)

if __name__=='__main__':unittest.main()
