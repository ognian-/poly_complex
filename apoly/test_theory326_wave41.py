"""Exact native tests and hostile boundaries for the three Wave41 pilots."""
from copy import deepcopy
from fractions import Fraction as Q
import unittest

import theory326_wave41 as w


class Wave41Tests(unittest.TestCase):
    def test_compiler_coefficients_and_symbolic_jacobian(self):
        r = w.cubic_audit()
        self.assertEqual(r['jacobian'], [{'exponents': [0, 0, 0], 'coefficient': '1/2'}])
        self.assertEqual(r['marked_roots'], ['1', '2', '-3'])
        self.assertEqual(r['auxiliary_T_degree'], 3)
        self.assertEqual(r['coordinate_total_degrees'], [7, 6, 4])

    def test_exact_three_point_collision_and_perturbation(self):
        f = w.cubic_polynomials()
        outputs = [tuple(p.evaluate(v) for p in f) for v in w.COLLISION]
        self.assertEqual(len(set(outputs)), 1)
        changed = list(w.COLLISION[0]); changed[2] += 1
        self.assertNotEqual(tuple(p.evaluate(changed) for p in f), outputs[0])

    def test_wrong_constant_jacobian_sign_rejected_by_identity(self):
        f = w.cubic_polynomials()
        jac = w.determinant([[p.derivative(i) for i in range(3)] for p in f])
        self.assertNotEqual(jac, -Q(1, 2))
        self.assertEqual(w.determinant([[f[1].derivative(i) for i in range(3)],
                                       [f[0].derivative(i) for i in range(3)],
                                       [f[2].derivative(i) for i in range(3)]]), -Q(1, 2))

    def test_quartic_missing_unramified_sheet_and_path(self):
        r = w.quartic_boundary_audit()
        self.assertEqual((r['cover_length'], r['source_points']), (8, 7))
        self.assertEqual(r['omitted_zero_marking'], '-1')
        self.assertEqual(r['path_polynomial_residual'], [])
        self.assertEqual(r['six_sheet_compiler_residual'], [])
        self.assertEqual(r['six_sheet_marking_residual'], [])
        self.assertEqual(r['fibre_jacobian_in_t_a_at_0_minus1'], '-2')
        self.assertEqual(r['total_chart_jacobian_in_b_a_at_0_minus1'], '2')

    def test_quartic_path_exact_at_four_parameters(self):
        T = w.Poly.variable(1, 0)
        for t in (Q(1, 2), Q(1, 3), Q(1, 5), Q(-1, 7)):
            p = w.compiler(4, -t, 2/t, [12/t**2-2*t, 1-8/t**3], T)
            wanted = T**4-2*t**2*T**2+T-t+t**4
            self.assertEqual(p, wanted)
            self.assertEqual(p.evaluate([t]), 0)
            self.assertEqual(p.derivative(0).evaluate([t]), 1)

    def test_stacky_character_range_cocycle_and_coarse_obstruction(self):
        for k in range(-4, 5):
            r = w.stacky_audit(k)
            self.assertEqual(r['cocycle_residual'], [])
            self.assertEqual(r['descends_to_coarse'], k % 2 == 0)
            self.assertEqual(r['primitive_positive_ray_value'][0], str(Q(k, 2)))
        self.assertFalse(w.stacky_audit(1)['descends_to_coarse'])
        self.assertTrue(w.stacky_audit(2)['descends_to_coarse'])

    def test_isotropy_and_transition_transport_at_actual_overlap(self):
        for k in range(-4, 5):
            for s in (Q(2), Q(-3, 2)):
                self.assertEqual((-s)**k, Q(-1)**k*s**k)
                self.assertEqual(s**k*s**(-k), 1)
                self.assertEqual(1/s**2, 1/(-s)**2)

    def test_current_normalizations_and_exact_primitive(self):
        for power in (2, 3, 4):
            r = w.current_audit(power)
            self.assertEqual(r['normalization_masses'], ['1', '1'])
            self.assertTrue(r['same_class_distinct_positive_currents'])
            self.assertFalse(r['metric_collapse_theorem_imported'])

    def test_current_evenness_positive_support_and_half_periods(self):
        y = w.Poly.variable(1, 0)
        for width in (Q(1, 8), Q(1, 16)):
            for power in (2, 3, 4):
                pieces = w.bump(width, power)
                a, b, left = pieces[0]
                c, d, right = pieces[1]
                self.assertEqual(right, left.compose([1-y]))
                self.assertEqual(w.integral_between(left, a, b), Q(1, 2))
                for sample in (a, (a+b)/2, b):
                    self.assertGreaterEqual(left.evaluate([sample]), 0)
                for sample in (Q(0), Q(1, 16), Q(1, 2), Q(15, 16), Q(1)):
                    self.assertEqual(w.piece_at(pieces, sample), 0)

    def test_current_period_vector_and_regularities(self):
        r = w.current_audit()
        self.assertEqual(r['periods'], [['0','0'],['1','0'],['0','0'],['0','1'],['0','0'],['0','0']])
        self.assertEqual(r['regularity'], 'C^1 globally; piecewise polynomial, not C-infinity')
        self.assertGreater(Q(r['distinct_values'][0]), 0)
        self.assertEqual(r['distinct_values'][1], '0')

    def test_strict_unknown_receiver_and_coefficient_guards(self):
        for mode in ('marked-root', 'stacky-line', 'kummer-current'):
            for field, wrong in [('coefficient', 'R'), ('receiver', 'arbitrary'), ('claimed_theorem', True)]:
                p = w.fixture(mode); p[field] = wrong
                with self.assertRaises(ValueError): w.receive_packet(p)
            p = w.fixture(mode); del p['receiver']
            with self.assertRaises(ValueError): w.receive_packet(p)

    def test_boolean_float_range_and_global_claim_guards(self):
        for value in (True, 1.0, '1', 5, -5):
            p = w.fixture('stacky-line'); p['character'] = value
            with self.assertRaises(ValueError): w.receive_packet(p)
        for value in (True, 2.0, '2', 1, 5):
            p = w.fixture('kummer-current'); p['power'] = value
            with self.assertRaises(ValueError): w.receive_packet(p)
        p = w.fixture(); p['request'] = 'prove-Jacobian-conjecture'
        with self.assertRaises(ValueError): w.receive_packet(p)

    def test_no_mutation_and_independent_results(self):
        p = w.fixture('stacky-line'); old = deepcopy(p)
        r = w.receive_packet(p); r['result']['stacky_rays'][0] = 999
        self.assertEqual(p, old)
        self.assertEqual(w.receive_packet(p)['result']['stacky_rays'], [2, -1])


if __name__ == '__main__':
    unittest.main()
