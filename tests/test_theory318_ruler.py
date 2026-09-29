import copy
from fractions import Fraction as Q
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'apoly'))
import theory318_ruler as r


class Ruler318(unittest.TestCase):
    def test_native_point_and_bound(self):
        out = r.receive_packet(r.example_packet())
        self.assertGreaterEqual(Q(out['pointwise_bound_slack']), 0)
        self.assertEqual(out['jet']['sharp_quartic_coefficient'], '4/7')
        self.assertEqual(out['jet']['constraint_elimination_quartic_coefficient'], '2')
        self.assertFalse(out['global_positive_quartic_bound_claimed'])

    def test_exact_repair_and_margin(self):
        out = r.receive_packet(r.example_packet())['coefficient_repair']
        self.assertEqual(out['right_inverse_correction'], [['-1/1000', '1/1000'], ['1/1000', '-1/1000']])
        self.assertEqual(out['correction_row_norm'], '1/500')
        self.assertEqual(out['retained_floor'], '999/500')
        self.assertEqual(out['repaired_Gram'], [['3', '1'], ['1', '5']])

    def test_symbolic_identity_and_modulus_limit(self):
        import sympy as s
        X, Y, z, d = s.symbols('X Y z d')
        F = [(z-s.Rational(1, 2))**2+s.Rational(3, 4)-(2*z-1)*X+Y,
             (z+s.Rational(1, 2))**2-s.Rational(5, 4)-X-(2*z+1)*Y,
             X*X+Y*Y-1]
        x0, y0 = (z*z+1)/(2*z), (z*z-1)/(2*z)
        c1 = (-(2*z+1)*(X+x0)+(Y+y0))/(4*z*z)
        c2 = (-(X+x0)-(2*z-1)*(Y+y0))/(4*z*z)
        self.assertEqual(s.factor(F[2]-c1*F[0]-c2*F[1]-(z*z-1)**2/(2*z*z)), 0)
        formula = r.local_modulus(d)['quartic_lower_bound_constant']
        self.assertEqual(s.limit(formula, d, 0), s.Rational(4, 7))

    def test_jet_SOS_and_equality_independent(self):
        import sympy as s
        a, b = s.symbols('a b')
        residual = s.Matrix([-a+b+1, -a-3*b-1, 2*a+1])
        u, v = a+s.Rational(3, 14), b+s.Rational(5, 14)
        self.assertEqual(s.expand((residual.T*residual)[0]/2-s.Rational(4, 7)-3*u*u-2*u*v-5*v*v), 0)
        self.assertEqual(s.expand(3*u*u+2*u*v+5*v*v-3*(u+v/3)**2-s.Rational(14, 3)*v*v), 0)

    def test_explicit_path_sharpness(self):
        import sympy as s
        t = s.symbols('t')
        X, Y, z = 1-3*t*t/14, t-5*t*t/14, 1+t
        F = r.constraints((X, Y, z))
        E = sum(f*f for f in F)/2
        self.assertEqual(s.limit(E/t**4, t, 0), s.Rational(4, 7))
        self.assertEqual(s.expand(F[0]), 6*t*t/7+3*t**3/7)

    def test_zero_energy_reconstructs_real_marks(self):
        out = r.receive_packet({**r.example_packet(), 'point': [1, 0, 1]})
        self.assertEqual(out['exact_energy'], '0')
        self.assertTrue(out['zero_energy_equality']['holds_at_input'])
        p, q = [[Q(x) for x in pair] for pair in out['zero_energy_equality']['reconstructed_marks']]
        self.assertEqual(sum((q[i]-p[i])**2 for i in range(2)), 1)
        self.assertEqual((p[0]-1)**2+p[1]**2, Q(1, 2))
        self.assertEqual(q[0]**2+(q[1]-1)**2, Q(5, 2))

    def test_grid_is_only_corroboration(self):
        from itertools import product
        d = Q(1, 4)
        c = r.local_modulus(d)['quartic_lower_bound_constant']
        for a, b, t in product((-d, Q(0), d), repeat=3):
            point = (1+a, b, 1+t)
            self.assertGreaterEqual(r.energy(point), c*t**4)
            r.elimination_identity(point)

    def test_exact_elimination_is_not_transverse_stationarity(self):
        z = Q(11, 10)
        X, Y = (z*z+1)/(2*z), (z*z-1)/(2*z)
        F = r.constraints((X, Y, z))
        self.assertEqual(F[:2], (0, 0))
        self.assertNotEqual(F[2], 0)
        self.assertNotEqual(2*X*F[2], 0)

    def test_native_stationary_family_transverse_hostile(self):
        import sympy as s
        X, Y, z = s.symbols('X Y z')
        E = sum(f*f for f in r.constraints((X, Y, z)))/2
        p = {X: 2, Y: 0, z: 1}
        self.assertEqual(s.diff(E, z).subs(p), 0)
        self.assertEqual(s.diff(E, z, 2).subs(p), 14)
        self.assertEqual([s.diff(E, x).subs(p) for x in (X, Y, z)], [14, 2, 0])

    def test_global_positive_quartic_bound_is_false(self):
        self.assertEqual(r.energy((Q(-1), Q(0), Q(-1))), 0)
        self.assertNotEqual((Q(-1)-1)**4, 0)

    def test_false_floor_and_failed_repair_reject(self):
        p = r.example_packet()
        with self.assertRaises(ValueError):
            r.receive_packet({**p, 'certified_floor': '3'})
        with self.assertRaises(ValueError):
            r.receive_packet({**p, 'approximate_Gram': [[100, 0], [0, 100]], 'certified_floor': '1'})
        with self.assertRaises(ValueError):
            r.receive_packet({**p, 'approximate_Gram': [[3, 0], [1, 5]]})

    def test_literal_and_receiver_guards(self):
        for key, value in [('coefficient', 'R'), ('receiver', 'sphere-energy'),
                           ('radius', 0), ('radius', '1/3'), ('radius', True),
                           ('point', [1.0, 0, 1]), ('point', [1, 0, -1]),
                           ('certified_floor', '1e-8'), ('claim', True),
                           ('approximate_Gram', [[True, 1], [1, 5]])]:
            p = copy.deepcopy(r.example_packet()); p[key] = value
            with self.assertRaises(ValueError, msg=key):
                r.receive_packet(p)


if __name__ == '__main__':
    unittest.main()
