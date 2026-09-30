import os
import sys
import unittest
from copy import deepcopy
from fractions import Fraction as Q

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'apoly'))
from theory327_geometric import Laurent
from theory329_metric import local_metric
from theory330_metric import (certificate, dirichlet_forcing, fixture, flip_witness,
                              overlap_observability, polynomial_weighted_integral,
                              receive_packet)


class NativeDirichletTests(unittest.TestCase):
    def test_actual_metric_bounds_and_dirichlet_constants(self):
        out = dirichlet_forcing()
        a = Q(1, 16)**4/128
        M, dmax = 4+5*a, 1+6*a
        self.assertEqual(Q(out['W_eigenvalue_lower_bound']), 1/(4*M))
        self.assertEqual(Q(out['poincare_squared']), 16*a*M*dmax)
        self.assertLess(Q(out['domain_rho_fourth_upper_bound']),
                        Q(out['actual_A1_region_rho_fourth_bound']))
        self.assertIn('H0^1', out['solution_space'])
        self.assertNotIn('mean-zero', out['solution_space'])

    def test_constant_forcing_norm_is_actual_volume(self):
        out = dirichlet_forcing()
        a = Q(out['a'])
        expected = {'factor': 'pi^2', 'constant': str(3*a/2+5*a*a/3),
                    'log2_coefficient': str(-a),
                    'definition': 'pi^2*(constant+log2_coefficient*log(2))'}
        self.assertEqual(out['forcing_L2_norm_squared'], expected)
        self.assertEqual(out['forcing_geometric_integral'], expected)
        self.assertFalse(out['forcing_constructed_as_Laplacian_of_potential'])
        self.assertTrue(out['forcing_need_not_have_mean_zero'])
        self.assertFalse(out['solution_function_emitted'])

    def test_exact_weighted_moments_and_parity(self):
        a = Q(1, 7)
        x = Laurent.variable(4, 0)
        one = Laurent.constant(4, 1)
        odd = polynomial_weighted_integral(x, a)
        self.assertEqual(odd['constant'], '0')
        self.assertEqual(odd['log2_coefficient'], '0')
        even = polynomial_weighted_integral(x*x, a)
        # Angular average of x² is e/2; radial integrals independently.
        self.assertEqual(Q(even['constant']), 5*a**3/9+3*a*a/8)
        self.assertEqual(Q(even['log2_coefficient']), -a*a/4)
        volume = polynomial_weighted_integral(one, a)
        self.assertEqual(Q(volume['constant']), 5*a*a/3+3*a/2)
        p = Laurent.variable(4, 2)
        v_moment = polynomial_weighted_integral(p*p, a)
        self.assertEqual(Q(v_moment['constant']), 25*a*a/48-a/2)
        self.assertEqual(Q(v_moment['log2_coefficient']), a)

    def test_zero_forcing_has_zero_norm_and_solution_bounds(self):
        p = fixture()
        p['forcing']['terms'] = []
        out = receive_packet(p)['result']
        self.assertEqual(out['forcing_L2_norm_squared']['constant'], '0')
        self.assertEqual(out['solution_L2_norm_squared_upper_bound'], '0')
        self.assertEqual(out['solution_gradient_energy_upper_bound'], '0')

    def test_supplied_nonconstant_polynomial_and_exact_square(self):
        p = fixture()
        p['forcing']['terms'] = [
            {'exponents': [0, 0, 0, 0], 'coefficient': '2'},
            {'exponents': [1, 0, 0, 0], 'coefficient': '-3'}]
        out = receive_packet(p)['result']
        a = Q(out['a'])
        norm = out['forcing_L2_norm_squared']
        self.assertEqual(Q(norm['constant']), 4*(3*a/2+5*a*a/3)+9*(3*a*a/8+5*a**3/9))
        self.assertEqual(Q(norm['log2_coefficient']), -4*a-9*a*a/4)
        self.assertEqual(Q(out['forcing_L2_norm_squared_upper_bound']), 250*a*(1+6*a))

    def test_old_hostile_is_solved_on_new_receiver_not_erased(self):
        out = certificate()['old_harmonic_moment_hostile_now_Dirichlet']['result']
        self.assertTrue(out['unique_weak_solution_defined'])
        self.assertIn('nonzero', out['old_compact_support_range_separator'])
        self.assertIn('conormal', out['boundary_flux_debt'])
        self.assertFalse(out['zero_extension_is_global_green_solution'])
        self.assertIn('-<conormal_flux', out['harmonic_moment_flux_identity'])

    def test_no_global_scale_spectral_substitution(self):
        first, second = dirichlet_forcing(), dirichlet_forcing(scale='2')
        self.assertEqual(first['poincare_squared'], second['poincare_squared'])
        self.assertEqual(first['forcing_L2_norm_squared'], second['forcing_L2_norm_squared'])
        self.assertFalse(first['global_gap_Ricci_flatness_or_Kahler_claimed'])
        self.assertEqual(local_metric(['0', '0', '0', '0'])['D'], 1)

    def test_boundary_and_mean_scope_guards(self):
        p = fixture()
        for key, value in [('receiver', 'global-green'), ('mean_condition', 'geometric-mean-zero'),
                           ('boundary_condition', 'compact-support'), ('coefficient', 'Q-only'),
                           ('metric', 'flat-torus'), ('radius', '1/8'), ('patch_id', True),
                           ('scale', '0'), ('radius', '2/32')]:
            self.assertRaises(ValueError, receive_packet, {**p, key: value})
        self.assertRaises(ValueError, receive_packet, {**p, 'solution': 'entered-symbol'})

    def test_forcing_schema_and_resource_guards(self):
        p = fixture()
        bad = [
            {'kind': 'polynomial', 'terms': [{'exponents': [True, 0, 0, 0], 'coefficient': '1'}]},
            {'kind': 'polynomial', 'terms': [{'exponents': [9, 0, 0, 0], 'coefficient': '1'}]},
            {'kind': 'polynomial', 'terms': [{'exponents': [0, 0, 0, 0], 'coefficient': '2/2'}]},
            {'kind': 'polynomial', 'terms': p['forcing']['terms']*2},
            {'kind': 'polynomial', 'terms': p['forcing']['terms'], 'norm': '1'},
            {'kind': 'manufactured-Delta-potential', 'amplitude': '1'},
            {'kind': 'harmonic-moment-bump', 'amplitude': '0'}]
        for forcing in bad:
            self.assertRaises(ValueError, receive_packet, {**p, 'forcing': forcing})

    def test_immutable_nested_forcing_and_results(self):
        p = fixture()
        original = deepcopy(p)
        out = receive_packet(p)
        out['input']['forcing']['terms'][0]['coefficient'] = '8'
        out['result']['supplied_forcing']['terms'][0]['coefficient'] = '8'
        self.assertEqual(p, original)


class PortableFiniteKernelTests(unittest.TestCase):
    def test_overlap_requires_coercivity_not_just_count(self):
        out = overlap_observability([['1', '0'], ['0', '1/2']], ['1', '1'])
        self.assertEqual(Q(out['coercivity_squared_lower_bound']), Q(1, 5))
        self.assertFalse(out['connected_graph_alone_certifies_gluing'])
        self.assertRaises(ValueError, overlap_observability,
                          [['1', '0'], ['2', '0']], ['1', '1'])
        self.assertRaises(ValueError, overlap_observability,
                          [['1', '0'], ['0', '1']], ['1', '0'])

    def test_thin_overlap_loses_uniform_constant(self):
        a = overlap_observability([['1', '0'], ['0', '1']], ['1', '1'])
        b = overlap_observability([['1', '0'], ['0', '1/100']], ['1', '1'])
        self.assertLess(Q(b['coercivity_squared_lower_bound']), Q(a['coercivity_squared_lower_bound']))

    def test_flip_identity_and_simultaneous_witness(self):
        out = flip_witness([['1', '1/2'], ['1/2', '1']], ['0', '0'])
        self.assertEqual(out['flip_differences'], ['2', '2'])
        self.assertTrue(out['simultaneous_normalized_slab_avoidance'])
        self.assertEqual(out['witness_Euclidean_norm_squared'], 2)
        self.assertFalse(out['arbitrary_functionals_basis_minimization_constructed'])

    def test_shifted_flip_exact_enumeration(self):
        out = flip_witness([['2', '-1'], ['-1', '3']], ['4', '-3'])
        self.assertTrue(all(Q(v) >= 0 for v in out['flip_differences']))
        self.assertTrue(all(Q(v) >= 0 for v in out['signed_threshold_margins']))

    def test_open_slab_endpoint_not_strict_or_closed_avoidance(self):
        out = flip_witness([['1', '0'], ['0', '1']], ['0', '0'])
        self.assertEqual(out['signed_threshold_margins'], ['0', '0'])
        self.assertEqual(out['flip_differences'], ['0', '0'])
        self.assertIn('OPEN', out['slab_scope'])
        self.assertFalse(out['strict_threshold_or_closed_slab_avoidance_claimed'])

    def test_no_unsymmetrized_or_nonoptimal_cast(self):
        self.assertRaises(ValueError, flip_witness,
                          [['1', '3/2'], ['-3/2', '1']], ['0', '0'])
        self.assertRaises(ValueError, flip_witness,
                          [['1', '1/2'], ['1/2', '1']], ['0', '0'], [1, -1])
        self.assertRaises(ValueError, flip_witness, [['1']], ['0'], [True])


if __name__ == '__main__':
    unittest.main()
