import unittest
import sympy as s
from theory306_refinement import minimal_observed, transfer, artificial_pole_control, k7_observed, k7_composed


class ObservedPencilTests(unittest.TestCase):
    def test_repeated_eigenvalue_has_invisible_multiplicity(self):
        packet = minimal_observed(s.diag(2, 2, 5), s.eye(3), s.Matrix([1, 0, 0]))
        self.assertEqual(packet['minimal_observed_dimension'], 1)
        self.assertEqual(packet['hidden_dimension'], 2)
        self.assertEqual(transfer(packet, 1), s.Matrix([[s.Rational(1, 3)]]))

    def test_multiport_rank_not_number_of_distinct_poles(self):
        packet = minimal_observed(2*s.eye(3), s.eye(3), s.Matrix([[1, 0], [0, 1], [0, 0]]))
        self.assertEqual(packet['minimal_observed_dimension'], 2)
        self.assertEqual(packet['hankel_rank'], 2)

    def test_zero_observer_has_zero_dimensional_minimal_realization(self):
        packet = minimal_observed(s.diag(1, 2), s.eye(2), s.zeros(2, 1))
        self.assertEqual(packet['minimal_observed_dimension'], 0)
        self.assertEqual(transfer(packet, 1), s.zeros(1, 1))

    def test_nontrivial_metric_and_hankel_gram(self):
        G = s.Matrix([[2, 1], [1, 3]])
        K = s.diag(2, 5)
        C = s.Matrix([1, 0])
        packet = minimal_observed(K, G, C)
        self.assertEqual(packet['minimal_observed_dimension'], 2)
        B, L = G.inv()*C, G.inv()*K
        W = B.row_join(L*B)
        self.assertEqual((W.T*G*W).rank(), packet['hankel_rank'])
        self.assertEqual(transfer(packet, 2), C.T*(K+2*G).inv()*C)

    def test_artificial_schur_pole_is_removed(self):
        result = artificial_pole_control()
        self.assertTrue(result['cancelled_pole_is_not_a_spectral_mode'])

    def test_actual_k7_hidden_spectrum_is_not_erased(self):
        unfilled, filled = k7_observed(), k7_observed(True)
        self.assertEqual(unfilled['minimal_observed_dimension'], 1)
        self.assertEqual(unfilled['hidden_dimension'], 19)
        self.assertEqual(unfilled['observed_transfer_at_one'], [['20']])
        self.assertEqual(filled['observed_transfer_at_one'], [['20/21']])
        self.assertTrue(filled['full_spectrum_requires_hidden_sidecar'])

    def test_actual_k7_composition_keeps_first_dynamic_sidecar(self):
        result = k7_composed()
        self.assertEqual(result['dimensions'], [20, 3, 2])
        for row in result['probes']:
            self.assertTrue(row['staged_equals_joint'])
            self.assertTrue(row['discard_first_sidecar_changes_observer'])

    def test_spectral_parameter_and_matrix_guards(self):
        packet = minimal_observed(s.eye(2), s.eye(2), s.Matrix([1, 0]))
        with self.assertRaises(ValueError):
            transfer(packet, -1)
        for bad in (s.Matrix([[1, 1], [0, 1]]),):
            with self.assertRaises(ValueError):
                minimal_observed(bad, s.eye(2), s.Matrix([1, 0]))
        with self.assertRaises(ValueError):
            minimal_observed(s.eye(2), s.diag(1, 0), s.Matrix([1, 0]))
        with self.assertRaises(ValueError):
            minimal_observed([[0.5]], [[1]], [[1]])


if __name__ == '__main__':
    unittest.main()
