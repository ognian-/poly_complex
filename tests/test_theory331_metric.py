import json
import os
import sys
import unittest
from copy import deepcopy
from fractions import Fraction as Q

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'apoly'))
from theory329_metric import local_metric
from theory330_metric import dirichlet_forcing
from theory331_metric import (boundary_flux_gluing, certificate, finite_schur,
                              fixture, receive_packet)


class NativeBoundaryGluingTests(unittest.TestCase):
    def test_generated_companion_exact_replay(self):
        artifact = os.path.join(os.path.dirname(__file__), '..', 'theory331-metric.json')
        with open(artifact, encoding='utf-8') as stream:
            self.assertEqual(json.load(stream), certificate())

    def test_actual_geometry_coefficients_and_cp_are_unchanged(self):
        out = boundary_flux_gluing()
        old = dirichlet_forcing()
        for key in ('a', 'domain', 'poincare_squared', 'density_lower_bound',
                    'density_upper_bound', 'W_eigenvalue_lower_bound',
                    'W_eigenvalue_upper_bound', 'forcing_L2_norm_squared',
                    'forcing_geometric_integral', 'local_operator_certificate'):
            self.assertEqual(out[key], old[key])
        self.assertTrue(out['exceptional_curve_not_removed'])
        self.assertEqual(out['interface'], 'Gamma={x=0,y^2<a,p^2+q^2<1}')

    def test_quotient_trace_not_unrestricted_half_sobolev(self):
        out = boundary_flux_gluing()
        self.assertIn('ker(gamma)', out['trace_space'])
        self.assertIn('H0^1(Omega_minus)', out['V0'])
        self.assertFalse(out['unrestricted_Half_Sobolev_trace_space_claimed'])
        self.assertEqual(out['Schur_inverse_trace_energy_operator_norm'], '1')
        M, c = Q(out['W_eigenvalue_upper_bound']), Q(out['W_eigenvalue_lower_bound'])
        self.assertEqual(Q(out['Schur_inverse_gradient_trace_operator_norm_upper_bound']), 1/c)
        self.assertEqual(Q(out['individual_DtN_energy_coercivity_lower_bound']), 1/(1+M/c))

    def test_native_opposite_normals_and_tangential_metric_terms(self):
        out = boundary_flux_gluing()
        self.assertEqual(out['interface_outward_normals'], {'minus': '+dx', 'plus': '-dx'})
        self.assertIn('q_minus+q_plus', out['corrected_internal_residual'])
        metric = local_metric(['0', '1/8192', '1/3', '1/4'])
        y, p, q = Q(1, 8192), Q(1, 3), Q(1, 4)
        r = p*p+q*q
        self.assertLess(y*y, Q(out['a']))
        self.assertEqual(metric['W'][0][2], -y*q*(1+2*r))
        self.assertEqual(metric['W'][0][3], y*p*(1+2*r))
        self.assertNotEqual(metric['W'][0][2], 0)
        self.assertIn('u_p', out['actual_interface_conormal'])

    def test_independent_one_forcing_has_nonzero_native_interface_defect(self):
        out = boundary_flux_gluing()
        defect = out['uncorrected_internal_defect']
        self.assertFalse(out['forcing_constructed_as_Laplacian_of_potential'])
        self.assertIn('proved nonzero', defect['nonzero_status'])
        self.assertEqual(defect['pairing_strict_sign'], 'negative')
        self.assertFalse(defect['uncorrected_patch_gluing_is_solution'])
        self.assertFalse(defect['evaluated_native_flux_emitted'])
        self.assertIn('negative part', defect['nonzero_proof'])

    def test_negative_constant_reverses_defect_sign_not_orientation(self):
        p = fixture()
        p['forcing']['terms'][0]['coefficient'] = '-2'
        out = receive_packet(p)['result']
        self.assertEqual(out['uncorrected_internal_defect']['pairing_strict_sign'], 'positive')
        self.assertEqual(out['interface_outward_normals'], {'minus': '+dx', 'plus': '-dx'})

    def test_zero_forcing_has_zero_native_defect_and_bounds(self):
        p = fixture()
        p['forcing']['terms'] = []
        out = receive_packet(p)['result']
        self.assertTrue(out['uncorrected_internal_defect']['uncorrected_patch_gluing_is_solution'])
        for key in ('interface_defect_dual_energy_norm_squared_upper_bound',
                    'interface_trace_energy_norm_squared_upper_bound',
                    'whole_solution_energy_upper_bound',
                    'whole_solution_L2_norm_squared_upper_bound'):
            self.assertEqual(out[key], '0')

    def test_nonconstant_forcing_does_not_inherit_constant_separator(self):
        p = fixture()
        p['forcing']['terms'] = [
            {'exponents': [1, 0, 0, 0], 'coefficient': '1'}]
        out = receive_packet(p)['result']
        defect = out['uncorrected_internal_defect']
        self.assertIsNone(defect['uncorrected_patch_gluing_is_solution'])
        self.assertNotIn('pairing_strict_sign', defect)
        self.assertIn('not decided', defect['nonzero_status'])

    def test_energy_bounds_use_actual_cp(self):
        out = boundary_flux_gluing()
        C2, F2, c = (Q(out[key]) for key in ('poincare_squared',
                        'forcing_L2_norm_squared_upper_bound', 'W_eigenvalue_lower_bound'))
        self.assertEqual(Q(out['interface_trace_energy_norm_squared_upper_bound']), C2*F2)
        self.assertEqual(Q(out['harmonic_lift_gradient_squared_upper_bound']), C2*F2/c)
        self.assertEqual(Q(out['whole_solution_energy_upper_bound']), C2*F2)
        self.assertEqual(Q(out['whole_solution_L2_norm_squared_upper_bound']), C2*C2*F2)
        self.assertIn('E(u0)+E(H(t))', out['orthogonal_energy_identity'])

    def test_outer_flux_and_global_kummer_debt_survive_internal_gluing(self):
        out = certificate()['inherited_moment_hostile_with_outer_flux_retained']['result']
        self.assertIn('-<conormal_flux', out['outer_harmonic_moment_flux_identity'])
        self.assertIn('+q_outer', out['zero_extension_distribution'])
        self.assertFalse(out['zero_extension_is_global_green_solution'])
        self.assertFalse(out['global_gap_Ricci_flatness_or_Kahler_claimed'])
        self.assertFalse(out['solution_function_emitted'])
        self.assertFalse(out['numerical_PDE_solver_claimed'])
        self.assertFalse(out['graph_connectivity_alone_certifies_coercivity'])

    def test_strict_native_literal_schema_rejects_guard_changes(self):
        p = fixture()
        changes = [
            ('receiver', 'global-Kummer-Green'),
            ('metric', 'flat-torus'), ('interface', 'exceptional-curve-puncture'),
            ('trace_space', 'unrestricted-H^(1/2)-Gamma'),
            ('outer_boundary_condition', 'mean-zero-Neumann'),
            ('mean_condition', 'geometric-mean-zero'),
            ('coefficient', 'complex-L2'), ('patch_id', True),
            ('radius', '1/8'), ('radius', '2/32'), ('scale', '0'),
            ('orientation', {'minus_outward_normal': '+dx', 'plus_outward_normal': '+dx'})]
        for key, value in changes:
            with self.subTest(key=key, value=value):
                self.assertRaises(ValueError, receive_packet, {**p, key: value})
        self.assertRaises(ValueError, receive_packet, {**p, 'evaluated_flux': '1'})
        self.assertRaises(ValueError, receive_packet, {**p, 'forcing': None})

    def test_forcing_resources_and_mutation_safety(self):
        p = fixture()
        bad = {'kind': 'polynomial', 'terms': [
            {'exponents': [True, 0, 0, 0], 'coefficient': '1'}]}
        self.assertRaises(ValueError, receive_packet, {**p, 'forcing': bad})
        bad = {'kind': 'polynomial', 'terms': [
            {'exponents': [9, 0, 0, 0], 'coefficient': '1'}]}
        self.assertRaises(ValueError, receive_packet, {**p, 'forcing': bad})
        original = deepcopy(p)
        out = receive_packet(p)
        out['input']['orientation']['plus_outward_normal'] = '+dx'
        out['result']['supplied_forcing']['terms'][0]['coefficient'] = '8'
        self.assertEqual(p, original)


class ExactFiniteSchurCompanionTests(unittest.TestCase):
    def test_asymmetric_independent_loads_and_signed_schur_solution(self):
        out = receive_packet(fixture('finite-schur-companion'))['result']
        self.assertEqual(out['patch_zero_trace_interior_values'], ['1/2', '2/3'])
        self.assertEqual(out['patch_DtN'], ['3/2', '5/3'])
        self.assertEqual(out['Schur'], '19/6')
        self.assertEqual(out['uncorrected_internal_defect'], '-7/6')
        self.assertEqual(out['matching_interface_value'], '7/19')
        self.assertEqual(out['corrected_interior_values'], ['13/19', '15/19'])
        self.assertEqual(out['corrected_outward_fluxes'], ['1/19', '-1/19'])
        self.assertEqual(out['outward_flux_sum'], '0')
        self.assertEqual(out['wrong_same_coorientation_difference'], '2/19')
        self.assertEqual(out['assembled_equation_residual'], ['0', '0', '0'])

    def test_exact_orthogonal_energy_and_companion_authority(self):
        out = receive_packet(fixture('finite-schur-companion'))['result']
        self.assertEqual(out['energy'], '43/19')
        self.assertEqual(out['zero_trace_patch_energy'], '11/6')
        self.assertEqual(out['harmonic_correction_energy'], '49/114')
        self.assertEqual(out['energy_identity_residual'], '0')
        self.assertIn('not the native A1 PDE', out['scope'])
        self.assertFalse(out['native_flux_evaluated'])

    def test_independent_interface_loads_and_full_assembled_equation(self):
        out = finite_schur([['2', '1'], ['1', '2']],
                           [['1', '-1/2'], ['-1/2', '1']],
                           ['-2', '3'], ['1', '-1'])
        self.assertEqual(out['assembled_load'], ['-2', '1', '2'])
        self.assertEqual(out['assembled_equation_residual'], ['0', '0', '0'])
        self.assertEqual(out['outward_flux_sum'], '0')

    def test_zero_load_and_prematched_defect_cases(self):
        mats = ([['1', '0'], ['0', '1']], [['2', '0'], ['0', '3']])
        zero = finite_schur(*mats, ['0', '0'], ['0', '0'])
        self.assertEqual(zero['energy'], '0')
        balanced = finite_schur(*mats, ['1', '2'], ['3', '-2'])
        self.assertEqual(balanced['uncorrected_internal_defect'], '0')
        self.assertEqual(balanced['matching_interface_value'], '0')
        self.assertEqual(balanced['corrected_outward_fluxes'], ['-2', '2'])

    def test_connected_singular_forms_and_wrong_orientation_rejected(self):
        p = fixture('finite-schur-companion')
        bad_matrices = [
            [['1', '-1'], ['-1', '1']],
            [['1', '2'], ['2', '1']],
            [['1', '1/2'], ['-1/2', '1']],
            [['1', '0'], ['0', '0']],
            [['2/2', '0'], ['0', '1']],
            [['17', '0'], ['0', '1']]]
        for matrix in bad_matrices:
            self.assertRaises(ValueError, receive_packet, {**p, 'matrix_minus': matrix})
        self.assertRaises(ValueError, receive_packet, {**p, 'orientation': 'outward-fluxes-subtract'})
        self.assertRaises(ValueError, receive_packet, {**p, 'load_plus': [True, '0']})
        self.assertRaises(ValueError, receive_packet, {**p, 'matrix_plus': [['1']]})


if __name__ == '__main__':
    unittest.main()
