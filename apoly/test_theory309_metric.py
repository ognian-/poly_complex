import json
import unittest

import sympy as s

from theory308_metric import ROOT, k7_extension, smith_invariants
from theory309_metric import (incidence_normal_form, spring_normal_form,
                              schur_response, filled_upper_energy,
                              integral_observed_split, reduce_k7_integer_port,
                              integer_port_certificate, receipt)


class UnimodularMetricReductionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.unit = k7_extension()
        cls.normal = spring_normal_form(cls.unit)
        cls.balanced_packet = k7_extension(port=s.eye(20)[:1, :]-s.eye(20)[1:2, :])
        cls.balanced = spring_normal_form(cls.balanced_packet)

    def test_generic_signed_graph_tree_reconstruction(self):
        A = s.Matrix([[1, -1, 0], [0, 1, -1], [1, 0, -1], [-1, 1, 0]])
        for root in range(3):
            out = incidence_normal_form(A, root)
            self.assertEqual(out['codomain_inverse']*A*out['domain_basis'], out['normal'])
            self.assertEqual(out['codomain_inverse']*out['codomain_basis'], s.eye(4))
            self.assertEqual(abs(out['codomain_basis'].det()), 1)
            self.assertEqual(out['domain_basis'][:, -1:], s.ones(3, 1))

    def test_incidence_rejects_disconnected_nonintegral_and_nonedge_rows(self):
        bad = ([[1, -1, 0]], [[2, -2]], [[0, 0]], [[1, 1]], [[True, -1]], [[0.5, -0.5]])
        for A in bad:
            with self.subTest(A=A), self.assertRaises(ValueError):
                incidence_normal_form(A)
        for root in (True, -1, 2):
            with self.assertRaises(ValueError):
                incidence_normal_form([[1, -1]], root)

    def test_actual_addressed_unimodular_witness_reconstructs_chain(self):
        out = self.normal
        P, Q, W = out['domain_basis'], out['codomain_basis'], out['codomain_inverse']
        self.assertEqual(W*self.unit['down']*P, out['down'])
        self.assertEqual(Q*out['down']*P.inv(), self.unit['down'])
        self.assertEqual(abs(P.det()), 1)
        self.assertTrue(all(v.q == 1 for M in (P, Q, W) for v in M))
        self.assertEqual(out['down'][:21, :], s.eye(21))
        self.assertEqual(out['lower']*out['down'], s.zeros(300, 21))

    def test_chain_contraction_is_not_only_smith_counts(self):
        out = self.normal
        h, D = out['homotopy_normal_coordinates'], out['down']
        self.assertEqual(h*D, s.eye(21)-out['projection4'])
        self.assertEqual(D*h, s.eye(123)-out['projection3'])
        self.assertEqual(out['projection3']*D, D*out['projection4'])
        self.assertEqual(out['lower']*out['projection3'], out['lower'])

    def test_arbitrary_port_integral_extension_class_is_m_times_sum(self):
        port = s.zeros(1, 20)
        port[0, 0], port[0, 1], port[0, 2] = 1, 2, -1
        for m in (3, -2):
            packet = k7_extension(port=port, incidence_degree=m)
            out = spring_normal_form(packet, root=2)
            self.assertEqual(out['core_degree'], 2*m)
            self.assertEqual(smith_invariants(packet['down'])['nonzero_diagonal'], [1]*20+[abs(2*m)])
            self.assertEqual(packet['H3'], {'free_rank': 1, 'torsion': [abs(2*m)]})
        self.assertEqual(self.balanced['core_degree'], 0)
        self.assertEqual(self.balanced_packet['H3'], {'free_rank': 2, 'torsion': []})

    def test_full_metric_covariance_and_inverse_reconstruction(self):
        out = self.normal
        P, Q = out['domain_basis'], out['codomain_basis']
        self.assertEqual(out['lower_metric'], Q.T*self.unit['metric_C3']*Q)
        self.assertEqual(out['energy'], P.T*self.unit['energy']*P)
        self.assertEqual(out['state_metric'].det(), 1)
        self.assertEqual(out['state_metric'][-1, -1], 20)
        self.assertEqual(out['state_metric'][:19, -1:], s.ones(19, 1))
        self.assertNotEqual(out['state_metric'], s.eye(21))

    def test_same_gram_retains_different_integral_normal_degrees(self):
        weighted = spring_normal_form(k7_extension(sphere_weights=(1, 1, 4)))
        degree2 = spring_normal_form(k7_extension(incidence_degree=2))
        self.assertEqual(weighted['energy'], degree2['energy'])
        self.assertEqual(weighted['state_metric'], degree2['state_metric'])
        self.assertEqual((weighted['core_degree'], degree2['core_degree']), (1, 2))
        self.assertNotEqual(weighted['lower_metric'], degree2['lower_metric'])

    def test_dynamic_schur_keeps_effective_loads_direct_term_and_determinant(self):
        out = self.normal
        E = s.diag(self.unit['native'][5], s.ones(1))
        Eb = out['domain_basis'].T*E
        old = json.loads((ROOT/'theory307-metric.json').read_text())['native_k7']['probes']
        for parameter, previous in zip((1, 3), old):
            probe = schur_response(out['energy'], out['state_metric'], Eb, [20], parameter)
            self.assertEqual([[str(v) for v in probe['response'].row(i)] for i in range(2)], previous['external_transfer'])
            self.assertEqual(probe['full_determinant'], probe['eliminated_determinant']*probe['schur'].det())
            self.assertNotEqual(probe['direct_response'], s.zeros(2))
            self.assertNotEqual(probe['effective_load'], Eb[-1:, :])

    def test_schur_rejects_singular_block_even_when_full_pencil_regular(self):
        with self.assertRaises(ValueError):
            schur_response([[0, 1], [1, 0]], s.eye(2), s.ones(2, 1), [1], 0)
        with self.assertRaises(ValueError):
            schur_response(s.eye(2), s.eye(2), s.ones(2, 1), [1], -1)
        with self.assertRaises(ValueError):
            schur_response([[0.5]], [[1]], [[1]], [0], 1)

    def test_filled_upper_term_requires_transformed_metric_on_both_sides(self):
        out = self.balanced
        fill = filled_upper_energy(out, '3/2')
        b = self.balanced_packet['lifted_B']
        full = self.balanced_packet['energy']+s.Rational(2, 3)*b*b.T
        P = out['domain_basis']
        self.assertEqual(fill['filled_energy'], P.T*full*P)
        self.assertNotEqual(fill['upper_energy'], fill['top_boundary']*fill['top_boundary'].T/s.Rational(3, 2))
        self.assertEqual((out['state_metric'].inv()*fill['upper_energy']).trace(), s.Rational(40, 3))
        with self.assertRaises(ValueError):
            filled_upper_energy(self.normal)
        with self.assertRaises(ValueError):
            filled_upper_energy(out, 0)

    def test_balanced_full_filling_changes_only_the_fundamental_cycle_eigenvalue(self):
        K = self.balanced_packet['energy']
        b = self.balanced_packet['lifted_B']
        self.assertEqual(K*b, s.zeros(21, 1))
        self.assertEqual((K+b*b.T)*b, 20*b)
        z = s.Symbol('z')
        self.assertEqual(s.expand(z*(K+b*b.T).charpoly(z).as_expr()-(z-20)*K.charpoly(z).as_expr()), 0)

    def test_frozen_receipt_and_true_spectral_sidecars(self):
        result = receipt()
        bundle = result['full_spectral_response_bundle']
        self.assertEqual((bundle['schur_numerator_degree'], bundle['schur_denominator_degree']), (11, 10))
        self.assertTrue(bundle['common_factor_equals_inherited_hidden_determinant'])
        self.assertEqual(result['balanced_filled']['filled_observed_dimension'], 12)
        self.assertEqual(result['automatic_promotions'], 0)
        path = ROOT/'theory309-metric.json'
        if path.exists():
            self.assertEqual(result, json.loads(path.read_text()))

    def test_independent_full_krylov_projector_obstructs_integral_spectral_split(self):
        K = self.unit['energy']
        E = s.diag(self.unit['native'][5], s.ones(1))
        blocks, block = [], E
        for _ in range(21):
            blocks.append(block)
            block = K*block
        # Reconstruct from the orthogonal kernel of the whole Krylov block,
        # not the observed column-space basis used by the companion.
        Q = s.Matrix.hstack(*blocks)
        V = s.Matrix.hstack(*Q.T.nullspace())
        independent = s.eye(21)-V*(V.T*V).inv()*V.T
        out = integral_observed_split(K, s.eye(21), E)
        self.assertEqual(out['projector'], independent)
        self.assertEqual(out['fractional_entry_witness'], [1, 1, '19/48'])
        self.assertFalse(out['unimodular_adapted_basis_exists'])
        self.assertEqual(Q.rank(), 11)

    def test_integral_projector_positive_case_with_nondiagonal_metric(self):
        F = s.Matrix([[1, 1], [0, 1]])
        G = F.inv().T*F.inv()
        K = F.inv().T*s.diag(2, 3)*F.inv()
        E = F.inv().T*s.Matrix([1, 0])
        out = integral_observed_split(K, G, E)
        self.assertTrue(out['unimodular_adapted_basis_exists'])
        self.assertEqual(out['projector'], F*s.diag(1, 0)*F.inv())

    def test_bounded_literal_port_api_and_hostile_inputs(self):
        ell = [[1, -2]+[0]*18]
        out = reduce_k7_integer_port(ell, -3)
        self.assertEqual(out['core_degree'], 3)
        self.assertEqual(out['H3'], {'free_rank': 1, 'torsion': [3]})
        self.assertFalse(out['ordinary_spectral_truncation_claimed'])
        for value in (True, '1/2', 0.5, '1+1', 65):
            with self.subTest(value=value), self.assertRaises(ValueError):
                reduce_k7_integer_port([[value]+[0]*19])
        for m in (0, True, '1/2', -65):
            with self.subTest(m=m), self.assertRaises(ValueError):
                reduce_k7_integer_port(ell, m)
        with self.assertRaises(ValueError):
            reduce_k7_integer_port([[1]*19])

    def test_root_closed_schema_integer_port_service(self):
        value = {'coefficient': 'Z', 'receiver': 'addressed-K7-integral-core',
                 'degree': 2, 'port': [1]+[0]*19}
        out = integer_port_certificate(value)
        self.assertEqual(out['core_degree'], 2)
        self.assertEqual(out['schema'], 'Theory309IntegerPortCertificate-v1')
        for change in ({'coefficient': 'Q'}, {'receiver': 'synthetic'}, {'degree': True},
                       {'degree': 9}, {'port': [True]+[0]*19}, {'extra': 0}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                integer_port_certificate({**value, **change})


if __name__ == '__main__':
    unittest.main()
