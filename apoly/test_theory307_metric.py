import unittest

import sympy as s

from theory306_refinement import minimal_observed, transfer
from theory307_metric import (literal_matrix, component, compose_ports, small_hostile,
                              retired_port_example, k7_coupled, feedback_transfer)


class PortCompleteMetricTests(unittest.TestCase):
    def test_small_hostile_activates_missing_local_mode(self):
        packet, wrong = small_hostile()
        self.assertEqual(packet['dimensions'], {'full': 4, 'port_complete_before_gluing': 3,
                         'external_minimal_after_gluing': 3, 'old_hidden': 1,
                         'new_hidden_after_gluing': 0})
        self.assertEqual(transfer(packet['final'], 1), s.Matrix([[s.Rational(19, 50), s.Rational(3, 50)],
                                                                [s.Rational(3, 50), s.Rational(11, 50)]]))
        self.assertEqual(wrong, s.Matrix([[s.Rational(5, 14), s.Rational(1, 14)],
                                         [s.Rational(1, 14), s.Rational(3, 14)]]))

    def test_postgluing_can_make_additional_hidden_sidecar(self):
        packet = retired_port_example()
        self.assertEqual(packet['dimensions'], {'full': 4, 'port_complete_before_gluing': 3,
                         'external_minimal_after_gluing': 1, 'old_hidden': 1,
                         'new_hidden_after_gluing': 2})
        z = s.Symbol('z')
        self.assertEqual(s.factor(packet['new_hidden_characteristic_polynomial']), z**2-7*z+11)
        self.assertEqual(transfer(packet['final'], 1), s.Matrix([[s.Rational(1, 2)]]))

    def test_native_k7_gluing_recovers_later_visible_modes(self):
        packet, wrong, source = k7_coupled()
        self.assertEqual(source['sha256'], '3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011')
        self.assertEqual(packet['dimensions'], {'full': 21, 'port_complete_before_gluing': 11,
                         'external_minimal_after_gluing': 11, 'old_hidden': 10,
                         'new_hidden_after_gluing': 0})
        self.assertNotEqual(wrong, transfer(packet['final'], 1))

    def test_nontrivial_metric_and_dual_load_covariance(self):
        K, G = s.diag(2, 5), s.Matrix([[2, 1], [1, 3]])
        E, P = s.Matrix([1, 0]), s.Matrix([0, 1])
        F = s.Matrix([[1, 2], [0, 1]])
        original = compose_ports([component(K, G, E, P)], [[3]])
        changed = compose_ports([component(F.T*K*F, F.T*G*F, F.T*E, F.T*P)], [[3]])
        self.assertEqual(transfer(original['final'], 1), transfer(changed['final'], 1))
        self.assertEqual(original['full_characteristic_polynomial'], changed['full_characteristic_polynomial'])

    def test_direct_postgluing_minimality_agrees(self):
        packet, _ = small_hostile()
        direct = minimal_observed(packet['K'], packet['G'], packet['external'])
        self.assertEqual(direct['minimal_observed_dimension'], packet['final']['minimal_observed_dimension'])
        self.assertEqual(direct['observed_characteristic_polynomial'], packet['external_characteristic_polynomial'])

    def test_singular_coupling_uses_no_inverse_of_coupling_matrix(self):
        packet, _ = small_hostile()
        self.assertEqual(packet['coupling'].det(), 0)
        for z in (1, 3):
            self.assertEqual(feedback_transfer(packet, z), transfer(packet['final'], z))

    def test_staged_gluing_keeps_ports_and_accumulates_sidecars(self):
        raw = component(s.diag(1, 2, 7), s.eye(3), s.Matrix([1, 0, 0]),
                        s.Matrix([[1, 0], [0, 1], [0, 0]]))
        J1, J2 = s.Matrix([[1, -1], [-1, 1]]), s.diag(2, 3)
        first = compose_ports([raw], J1)
        second = compose_ports([component(first['Ko'], first['Go'], first['Eo'], first['Po'])], J2)
        joint = compose_ports([raw], J1+J2)
        self.assertEqual(transfer(second['final'], 1), transfer(joint['final'], 1))
        # A staged caller must retain the first packet's old hidden sidecar.
        self.assertEqual(s.expand(second['full_characteristic_polynomial']
                                 *first['old_hidden_characteristic_polynomial']),
                         joint['full_characteristic_polynomial'])

    def test_zero_external_observer_keeps_full_hidden_spectrum(self):
        packet = compose_ports([component([[2]], [[1]], [[0]], [[1]])], [[3]])
        self.assertEqual(packet['dimensions']['external_minimal_after_gluing'], 0)
        self.assertEqual(packet['dimensions']['new_hidden_after_gluing'], 1)
        self.assertEqual(transfer(packet['final'], 1), s.zeros(1, 1))

    def test_all_zero_declared_loads_and_no_internal_ports(self):
        packet = compose_ports([component(s.diag(2, 3), s.eye(2), s.zeros(2, 1), s.zeros(2, 0))], s.zeros(0))
        self.assertEqual(packet['dimensions']['port_complete_before_gluing'], 0)
        self.assertEqual(packet['dimensions']['old_hidden'], 2)
        self.assertEqual(transfer(packet['final'], 1), s.zeros(1, 1))

    def test_hidden_singularity_is_not_a_full_inverse(self):
        packet = compose_ports([component(s.diag(2, 3), s.eye(2), s.Matrix([1, 0]), s.zeros(2, 0))], s.zeros(0))
        self.assertEqual(transfer(packet['final'], -3), s.Matrix([[-1]]))
        with self.assertRaises(ValueError):
            compose_ports([component(s.diag(2, 3), s.eye(2), s.Matrix([1, 0]), s.zeros(2, 0))], s.zeros(0), probes=(-3,))

    def test_rejects_coercible_nonliteral_entries(self):
        for bad in (True, False, 0.5, '1+1', '0.5', '1/0', '1/02', s.sqrt(2), s.Symbol('x')):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                literal_matrix([[bad]])
        self.assertEqual(literal_matrix([['1/2', -3]]), s.Matrix([[s.Rational(1, 2), -3]]))
        for bad in ([[1], [1, 2]], (), '[[1]]'):
            with self.assertRaises(ValueError):
                literal_matrix(bad)

    def test_metric_symmetry_dimension_and_record_guards(self):
        valid = component([[2]], [[1]], [[1]], [[1]])
        for bad in (component([[2]], [[0]], [[1]], [[1]]),
                    component([[2]], [[1]], [[1], [1]], [[1]]),
                    {**valid, 'unclaimed': 1}):
            with self.assertRaises(ValueError):
                compose_ports([bad], [[1]])
        with self.assertRaises(ValueError):
            compose_ports([valid], [[1, 2], [0, 1]])
        with self.assertRaises(ValueError):
            compose_ports([valid], [[True]])
        with self.assertRaises(ValueError):
            compose_ports([valid], [[1]], probes=(True,))
        with self.assertRaises(ValueError):
            compose_ports([component([[1, 1], [0, 1]], s.eye(2), s.Matrix([1, 0]), s.Matrix([0, 1]))], [[1]])


if __name__ == '__main__':
    unittest.main()
