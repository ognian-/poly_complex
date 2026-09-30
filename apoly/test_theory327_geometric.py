import unittest
from copy import deepcopy
from fractions import Fraction as Q

from theory327_geometric import (Laurent, audit, fixture, green_client,
                                quartic_compiler, receive_packet,
                                root_reconstruction, smooth_derivative_polynomials,
                                tangent_client)


class GeometricTests(unittest.TestCase):
    def test_independent_ring_derivative_and_laurent_substitution(self):
        x, y = (Laurent.variable(2, i) for i in range(2))
        self.assertEqual((x ** -2 * y).derivative(0), -2 * x ** -3 * y)
        self.assertEqual((x ** -2 * y).substitute([y, x ** -1]), y ** -2 * x ** -1)

    def test_omitted_unramified_zero_marking(self):
        r = receive_packet(fixture('root-reconstruction'))['result']
        self.assertEqual(r['status'], 'unramified-omitted')
        self.assertEqual(r['fibre_jacobian_determinant'], '-2')
        self.assertEqual(r['inverse_y_pole_numerator'], '2')

    def test_retained_zero_branch_for_changed_target(self):
        r = root_reconstruction({'q': '2', 'r': '3', 'c': '-1', 'b': '0'}, '0', '1')
        self.assertEqual(r['source_point'], ['0', '1', '-4', '3'])
        self.assertEqual(r['compiler_residual'], [])

    def test_generic_inverse_on_entire_literal_escape_family(self):
        for t in (Q(1), Q(1, 2), Q(-1, 3), Q(2, 5)):
            r = root_reconstruction({'q': '1', 'r': '0', 'c': str(-2*t*t),
                                     'b': str(t-t**4)}, str(t), '-1')
            self.assertEqual(r['source_point'], [str(-t), str(2/t), str(12/t**2-2*t), str(1-8/t**3)])
            self.assertEqual(r['compiler_residual'], [])

    def test_other_regular_marking_reconstructs(self):
        r = root_reconstruction({'q': '1', 'r': '0', 'c': '-2', 'b': '0'}, '1', '1')
        self.assertEqual(r['source_point'], ['1', '0', '2', '1'])

    def test_critical_sheet_is_not_unramified_boundary(self):
        r = root_reconstruction({'q': '1', 'r': '0', 'c': '-5/2', 'b': '-1/2'}, '1', '0')
        self.assertEqual(r['status'], 'critical-omitted')
        self.assertFalse(r['unramified'])
        self.assertEqual(r['fibre_jacobian_determinant'], '0')

    def test_wrong_root_marking_and_degree_drop_rejected(self):
        c = {'q': '1', 'r': '0', 'c': '0', 'b': '0'}
        self.assertRaises(ValueError, root_reconstruction, c, '1', '1')
        self.assertRaises(ValueError, root_reconstruction, c, '0', '2')
        self.assertRaises(ValueError, root_reconstruction, {**c, 'q': '0'}, '0', '1')

    def test_stacky_three_actual_overlaps(self):
        for k in (2, 3):
            r = tangent_client(k)
            self.assertEqual(r['triple_overlap_residual'], [[[], []], [[], []]])
            self.assertEqual(r['inertia_residuals'], [[], [], [], []])
            self.assertFalse(r['split_as_two_line_bundles'])
            self.assertFalse(r['rank_less_than_dimension_source_gate'])

    def test_chern_nonsplitting_is_not_finite_integer_search(self):
        self.assertEqual(tangent_client(2)['chern_coefficients_in_h'], [4, 5])
        self.assertEqual(tangent_client(2)['splitting_discriminant'], -4)
        self.assertEqual(tangent_client(3)['splitting_discriminant'], -3)

    def test_determinant_does_not_detect_full_mu2_fibre(self):
        r = tangent_client(2)
        self.assertEqual(r['determinant_inertia_weight_mod_k'], 0)
        self.assertEqual(r['stack_point_fibre_weights_mod_k'], [1, 1])
        self.assertFalse(r['coarse_pullback_descent'])

    def test_all_supported_smooth_bounds_and_width_pairs(self):
        for j in range(7):
            for widths in (('1/8','1/16'), ('1/16','1/32'), ('1/32','1/8')):
                r = green_client(widths, j)
                self.assertEqual(len(r['derivative_polynomials']), j+1)
                self.assertEqual(r['Green_mean'], '0')
                self.assertEqual(r['Green_derivative_jump'], '-1')
                self.assertLess(Q(r['exp_4_over_3_upper_rational']), 4)
                self.assertFalse(r['normalization_integral_numerically_evaluated'])

    def test_smooth_seed_first_derivatives_reconstructed(self):
        d = smooth_derivative_polynomials(2)
        self.assertEqual(d[0]['derivative_absolute_bound'], '1')
        self.assertEqual(d[1]['P_j'], [{'exponents':[1,2], 'coefficient':'-2'}])
        self.assertEqual(d[1]['derivative_absolute_bound'], '4')
        self.assertEqual(d[2]['derivative_absolute_bound'], '148')

    def test_regular_current_does_not_claim_metric(self):
        r = green_client()
        self.assertEqual(r['regularity'], 'C-infinity; all boundary jets vanish')
        self.assertFalse(r['native_metric_produced'])
        self.assertFalse(r['GH_collapse_certified'])
        self.assertFalse(r['rational_Hodge_class_or_algebraic_cycle'])

    def test_unknown_fields_and_coefficient_changes_rejected(self):
        for mode in ('root-reconstruction', 'stacky-tangent', 'smooth-kummer-green'):
            p = fixture(mode)
            self.assertRaises(ValueError, receive_packet, {**p, 'global_theorem': True})
            self.assertRaises(ValueError, receive_packet, {**p, 'coefficient': 'F_2'})
            self.assertRaises(ValueError, receive_packet, {**p, 'receiver': 'unbounded-generic'})

    def test_geometry_guards_and_resource_caps(self):
        self.assertRaises(ValueError, receive_packet, {**fixture('stacky-tangent'), 'retain_isotropy': False})
        self.assertRaises(ValueError, receive_packet, {**fixture('root-reconstruction'), 'retain_omitted_sheets': False})
        self.assertRaises(ValueError, receive_packet, {**fixture('smooth-kummer-green'), 'theta': '3/2'})
        self.assertRaises(ValueError, receive_packet, {**fixture('smooth-kummer-green'), 'fixed_point_neighborhoods': False})
        for k in (True, 2.0, 4):
            self.assertRaises(ValueError, tangent_client, k)
        for j in (True, 4.0, 7):
            self.assertRaises(ValueError, smooth_derivative_polynomials, j)
        self.assertRaises(ValueError, green_client, ('1/8','1/8'))
        self.assertRaises(ValueError, green_client, ('1/4','1/16'))

    def test_literal_inputs_and_results_not_mutated(self):
        for mode in ('root-reconstruction', 'stacky-tangent', 'smooth-kummer-green'):
            p = fixture(mode)
            frozen = deepcopy(p)
            r = receive_packet(p)
            r['result']['injected'] = True
            self.assertEqual(p, frozen)
            self.assertNotIn('injected', receive_packet(p)['result'])
        self.assertEqual(len(audit()), 3)


if __name__ == '__main__':
    unittest.main()
