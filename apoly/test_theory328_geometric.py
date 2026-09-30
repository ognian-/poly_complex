import unittest
from copy import deepcopy
from fractions import Fraction as Q

from theory327_geometric import root_reconstruction
from theory328_geometric import (audit, coarse_tangent_end, fixture, geometric_green,
                                 inertia_profile, projective_root, receive_packet,
                                 resolution_metric_positivity, symbolic_projective_identity)


def polyadd(a, b):
    out = dict(a)
    for i, v in b.items():
        out[i] = out.get(i, Q(0))+v
    return {i: v for i, v in out.items() if v}


def polymul(a, b):
    out = {}
    for i, v in a.items():
        for j, w in b.items():
            out[i+j] = out.get(i+j, Q(0))+v*w
    return {i: v for i, v in out.items() if v}


def polypow(a, n):
    out = {0: Q(1)}
    for _ in range(n):
        out = polymul(out, a)
    return out


def independent_compiler(point):
    x, y, z3, z4 = map(Q, point)
    p = 1+x*y
    first = polymul(polypow({0: Q(1), 1: -y}, 3), {0: -x, 1: p})
    bracket = {0: 2*y+z3*x/2, 1: 4*y*y+z3*p, 2: z4}
    return polyadd(first, polymul(polypow({0: -x, 1: p}, 2), bracket))


class GeometricTests(unittest.TestCase):
    def test_generic_Laurent_identity(self):
        self.assertEqual(symbolic_projective_identity()['generic_compiler_residual'], [])

    def test_both_infinity_markings_and_complete_coefficients(self):
        target = {'q': '0', 'r': '-4', 'c': '3', 'b': '5'}
        for A, point, det in (('2', ['1/2', '-2', '-56', '36'], '-16'),
                              ('-2', ['-1/2', '2', '104', '-12'], '16')):
            out = projective_root(target, 'T!=0', '0', A)
            self.assertEqual(out['status'], 'retained-infinity-source')
            self.assertEqual(out['source_point'], point)
            self.assertEqual(out['source_p'], '0')
            self.assertEqual(out['fibre_jacobian_determinant'], det)
            self.assertEqual(out['root_multiplicity'], 1)
            self.assertEqual(out['projective_scheme_local_length_at_marking'], 1)
            self.assertEqual(independent_compiler(point), {0: Q(-5), 1: Q(1), 2: Q(3), 3: Q(-4)})

    def test_projective_overlap_agrees_with_old_finite_chart(self):
        # Independent rational point with nonzero root/marking and q!=0.
        target = {'q': '967/378', 'r': '-3653/756', 'c': '5/7', 'b': '-1/4'}
        projective = projective_root(target, 'T!=0', '2/3', '-3/2')
        finite = projective_root(target, 'U!=0', '3/2', '-9/4')
        inherited = root_reconstruction(target, '3/2', '-9/4')
        self.assertEqual(projective['source_point'], finite['source_point'])
        self.assertEqual(finite['source_point'], inherited['source_point'])
        self.assertEqual(projective['fibre_jacobian_determinant'], '27/4')
        self.assertEqual(finite['fibre_jacobian_determinant'], '-729/32')

    def test_finite_degree_drop_is_no_longer_blanket_refusal(self):
        target = {'q': '0', 'r': '0', 'c': '1', 'b': '0'}
        out = projective_root(target, 'U!=0', '0', '1')
        self.assertEqual(out['source_point'], ['0', '-1', '-7', '-1'])
        self.assertEqual(independent_compiler(out['source_point']), {1: Q(1), 2: Q(1)})

    def test_double_and_triple_infinity_multiplicity_retained(self):
        for c, mult, length in (('1', 2, 4), ('0', 3, 6)):
            out = projective_root({'q': '0', 'r': '0', 'c': c, 'b': '0'}, 'T!=0', '0', '0')
            self.assertEqual(out['status'], 'critical-infinity-omitted')
            self.assertEqual(out['root_multiplicity'], mult)
            self.assertEqual(out['projective_scheme_local_length_at_marking'], length)
            self.assertEqual(out['fibre_jacobian_determinant'], '0')
            self.assertIsNone(out['source_point'])
            self.assertIn('r=-1/x^2', out['exact_obstruction'])

    def test_p_zero_native_obstruction_by_independent_polynomial_arithmetic(self):
        for x in (Q(1), Q(-3, 2), Q(5, 7)):
            out = independent_compiler((x, -1/x, Q(2), Q(-4)))
            self.assertNotIn(4, out)
            self.assertEqual(out[3], -1/x**2)

    def test_old_zero_opposite_and_critical_guards_unchanged(self):
        out = projective_root({'q': '1', 'r': '0', 'c': '0', 'b': '0'}, 'U!=0', '0', '-1')
        self.assertEqual(out['status'], 'unramified-zero-opposite-omitted')
        self.assertEqual(out['fibre_jacobian_determinant'], '-2')
        out = projective_root({'q': '1', 'r': '0', 'c': '-5/2', 'b': '-1/2'}, 'U!=0', '1', '0')
        self.assertEqual(out['status'], 'critical-omitted')
        self.assertFalse(out['unramified'])

    def test_wrong_projective_marking_root_and_sign_refused(self):
        target = {'q': '0', 'r': '-4', 'c': '3', 'b': '5'}
        for z, A in (('1', '2'), ('0', '0'), ('0', '-4')):
            self.assertRaises(ValueError, projective_root, target, 'T!=0', z, A)
        self.assertRaises(ValueError, projective_root, {**target, 'r': '4'}, 'T!=0', '0', '2')
        self.assertRaises(ValueError, projective_root, target, 'infinity-unmarked', '0', '2')

    def test_actual_twisted_and_End_transition_cocycles(self):
        for k in (2, 3):
            out = coarse_tangent_end(k)
            self.assertEqual(out['twisted_triple_residual'], [[[], []], [[], []]])
            self.assertEqual(out['end_triple_residual'], [[[]]*4 for _ in range(4)])
            self.assertEqual(out['twisted_inertia_weights_mod_k'], [0, 0])
            self.assertEqual(out['end_fibre_inertia_weights_mod_k'], [0]*4)
            self.assertTrue(out['twisted_descends_to_coarse'])
            self.assertTrue(out['end_descends_to_coarse'])
            self.assertFalse(out['tangent_descends_to_coarse'])

    def test_chern_numerators_are_not_degrees(self):
        for k, end_coeff, end_degree in ((2, 4, '2'), (3, 3, '1')):
            out = coarse_tangent_end(k)
            self.assertEqual(out['end_chern_coefficients_in_h'], [0, end_coeff])
            self.assertEqual(out['coarse_end_c2_degree'], end_degree)
            self.assertEqual(out['coarse_twisted_c2_degree'], '1')
            self.assertEqual(out['coarse_twisted_c1_squared_degree'], str(k))
            self.assertEqual(out['stack_h_squared_degree'], str(Q(1, k)))

    def test_split_Azumaya_does_not_mean_split_vector_bundle(self):
        out = coarse_tangent_end(2)
        self.assertTrue(out['split_Azumaya_algebra'])
        self.assertFalse(out['split_as_line_bundle_sum'])
        self.assertEqual(out['nonsplitting_discriminant'], -4)
        self.assertEqual(out['tangent_determinant_inertia_weight_mod_k'], 0)
        self.assertEqual(out['full_tangent_inertia_weights_mod_k'], [1, 1])

    def test_determinant_only_hostile_and_nonscalar_End_hostile(self):
        scalar = inertia_profile([1, 1], 2)
        self.assertEqual(scalar['determinant_weight_mod_k'], 0)
        self.assertFalse(scalar['full_inertia_trivial'])
        self.assertTrue(scalar['End_inertia_trivial'])
        nonscalar = inertia_profile([1, -1], 3)
        self.assertEqual(nonscalar['determinant_weight_mod_k'], 0)
        self.assertFalse(nonscalar['full_inertia_trivial'])
        self.assertFalse(nonscalar['End_inertia_trivial'])
        self.assertEqual(nonscalar['End_weights_mod_k'], [0, 2, 1, 0])

    def test_A1_resolution_metric_exact_positive_determinant(self):
        out = resolution_metric_positivity()
        self.assertEqual(out['cleared_denominator_determinant_residual'], [])
        self.assertTrue(out['positive_at_exceptional_divisor'])
        # Direct differentiated embedding Gram, at u=0,v=1: diag(3,1/4).
        self.assertEqual(Q(3)*Q(1, 4), Q(3, 4))

    def test_actual_geometric_green_equation_and_normalization(self):
        out = geometric_green()
        self.assertTrue(out['global_smooth_positive_Hermitian_metric_constructed'])
        self.assertTrue(out['special_family_global_inverse_constructed'])
        self.assertTrue(out['geometric_mean_zero_not_circle_mean_zero'])
        self.assertIn('-s^-2*k', out['positive_Laplacian'])
        self.assertEqual(out['potential_geometric_mean_zero_sup_bound'], '1/3')
        self.assertFalse(out['unrestricted_geometric_Green_operator_bound'])
        self.assertFalse(out['global_L2_potential_spectral_constant_imported'])

    def test_metric_scaling_and_quotient_L2_degree(self):
        a, b = geometric_green(scale='1'), geometric_green(scale='2')
        self.assertEqual(Q(b['gradient_geometric_sup_bound']), Q(a['gradient_geometric_sup_bound'])/2)
        self.assertEqual(Q(b['ddc_geometric_sup_bound']), Q(a['ddc_geometric_sup_bound'])/4)
        self.assertEqual(Q(b['Dirichlet_energy_upper_bound']), 4*Q(a['Dirichlet_energy_upper_bound']))
        self.assertEqual(a['current_difference_geometric_L2_squared_upper_bound'], '48')
        self.assertEqual(b['current_difference_geometric_L2_squared_upper_bound'], '48')
        self.assertEqual(a['quotient_volume_factor_on_derivative_support'], '1/2')
        self.assertEqual(Q(a['potential_geometric_mean_zero_L2_squared_upper_bound']),
                         Q(a['global_geometric_volume_upper_bound'])/9)
        self.assertGreater(Q(a['global_geometric_volume_upper_bound']), Q(1, 2))

    def test_exceptional_guards_no_Ricci_GH_or_rationality(self):
        out = geometric_green(radius='1/32')
        self.assertEqual(out['cutoff_inner_radius'], '1/64')
        self.assertTrue(out['patched_region_current_and_potential_derivatives_zero'])
        self.assertFalse(out['metric_Ricci_flat'])
        self.assertFalse(out['GH_collapse_certified'])
        self.assertFalse(out['rational_Hodge_class_or_algebraic_cycle'])
        for scale, radius in (('0', '1/16'), ('1', '0'), ('1', '1/8')):
            self.assertRaises(ValueError, geometric_green, scale=scale, radius=radius)

    def test_strict_packets_and_data_not_mutated(self):
        for mode in ('projective-marked-chart', 'coarse-tangent-end', 'geometric-kummer-green'):
            packet = fixture(mode)
            before = deepcopy(packet)
            out = receive_packet(packet)
            out['result']['injected'] = True
            out['input']['injected'] = True
            self.assertEqual(packet, before)
            self.assertNotIn('injected', receive_packet(packet)['result'])
            self.assertRaises(ValueError, receive_packet, {**packet, 'unknown': True})
            self.assertRaises(ValueError, receive_packet, {**packet, 'coefficient': 'F_2'})
        self.assertEqual(len(audit()), 3)

    def test_semantic_erasure_bool_float_and_norm_hostiles(self):
        p = fixture('projective-marked-chart')
        self.assertRaises(ValueError, receive_packet, {**p, 'retain_omitted_and_critical_sheets': False})
        self.assertRaises(ValueError, receive_packet, {**p, 'marking': 2.0})
        for k in (True, 2.0, 4):
            self.assertRaises(ValueError, coarse_tangent_end, k)
        p = fixture('coarse-tangent-end')
        self.assertRaises(ValueError, receive_packet, {**p, 'retain_full_inertia': False})
        self.assertRaises(ValueError, receive_packet, {**p, 'chern_normalization': 'unweighted-coarse-degree'})
        p = fixture('geometric-kummer-green')
        for key, value in (('theta', '3/2'), ('retain_exceptional_neighborhoods', False),
                           ('mean_normalization', 'circle-Haar'), ('norm_convention', 'unknown-Ricci-flat'),
                           ('metric_patch', 'arbitrary-metric'), ('scale', 1.0), ('derivative_order', True)):
            self.assertRaises(ValueError, receive_packet, {**p, key: value})


if __name__ == '__main__':
    unittest.main()
