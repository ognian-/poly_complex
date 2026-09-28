import json
import unittest

import sympy as s

from theory308_metric import (ROOT, integer_matrix, row_extension, smith_invariants,
                              load_native, k7_extension, receipt)


class IntegerCWMetricTests(unittest.TestCase):
    def test_native_adjacent_differentials_and_integral_kernel(self):
        matrices, _ = load_native()
        for k in range(1, 5):
            self.assertEqual(matrices[k]*matrices[k+1],
                             s.zeros(matrices[k].rows, matrices[k+1].cols))
        self.assertEqual(smith_invariants(matrices[3])['rank'], 101)
        self.assertEqual(smith_invariants(matrices[4])['nonzero_diagonal'], [1]*19)

    def test_unit_extension_has_integral_chain_and_sphere_homology(self):
        packet = k7_extension()
        self.assertEqual(packet['lower']*packet['down'], s.zeros(300, 21))
        self.assertEqual(packet['smith']['nonzero_diagonal'], [1]*21)
        self.assertEqual(packet['H3'], {'free_rank': 1, 'torsion': []})
        self.assertEqual(packet['H4'], {'free_rank': 0, 'torsion': []})

    def test_old_cycle_has_no_scalar_lift_and_no_nonzero_top_boundary(self):
        packet = k7_extension()
        self.assertEqual(packet['B_boundary'], s.zeros(122, 1).col_join(s.ones(1, 1)))
        scalar = s.Symbol('scalar')
        proposed = packet['native'][5].col_join(s.Matrix([scalar]))
        self.assertEqual((packet['down']*proposed)[-3:, :], s.Matrix([scalar, scalar, 1-scalar]))
        self.assertEqual(packet['down'].nullspace(), [])

    def test_energy_is_exact_theory307_energy(self):
        packet = k7_extension()
        A = packet['native'][4]
        v = s.eye(20)[:, :1].col_join(s.Matrix([-1]))
        self.assertEqual(packet['energy'], s.diag(A.T*A, s.Matrix([[2]]))+v*v.T)
        previous = json.loads((ROOT/'theory307-metric.json').read_text())['native_k7']
        self.assertEqual(str(packet['energy'].charpoly(s.Symbol('z')).as_expr()),
                         previous['full_characteristic_polynomial'])

    def test_identical_energy_can_hide_integral_torsion(self):
        for m in (2, 3, -2):
            with self.subTest(m=m):
                weighted = k7_extension(sphere_weights=(1, 1, m*m))
                changed_degrees = k7_extension(incidence_degree=m)
                self.assertEqual(weighted['energy'], changed_degrees['energy'])
                self.assertEqual(weighted['H3'], {'free_rank': 1, 'torsion': []})
                self.assertEqual(changed_degrees['H3'], {'free_rank': 1, 'torsion': [abs(m)]})

    def test_balanced_port_has_a_genuine_integral_top_cycle(self):
        packet = k7_extension(port=s.eye(20)[:1, :]-s.eye(20)[1:2, :])
        self.assertTrue(packet['top_cycle_survives'])
        self.assertEqual(packet['down']*packet['lifted_B'], s.zeros(123, 1))
        self.assertEqual(packet['H3'], {'free_rank': 2, 'torsion': []})
        self.assertEqual(packet['H4'], {'free_rank': 1, 'torsion': []})
        self.assertEqual(packet['energy']*packet['lifted_B'], s.zeros(21, 1))

    def test_general_extension_obstruction_and_hostile_old_boundary(self):
        packet = row_extension([[0]], [[0]], [[2], [0]], [[0], [1]])
        self.assertEqual(packet['down'], s.Matrix([[0, 0], [2, 0], [0, 1]]))
        self.assertEqual(smith_invariants(packet['down'])['torsion'], [2])
        with self.assertRaises(ValueError):
            row_extension([[1]], [[1]], [[0]], [[1]])
        with self.assertRaises(ValueError):
            row_extension([[0]], [[0]], [[0, 1]], [[1]])

    def test_positive_rational_weights_do_not_modify_chains(self):
        unit = k7_extension()
        weighted = k7_extension(sphere_weights=('1/2', '3/2', '2/3'))
        self.assertEqual(unit['down'], weighted['down'])
        self.assertEqual(unit['H3'], weighted['H3'])
        self.assertNotEqual(unit['energy'], weighted['energy'])

    def test_literal_integral_degree_and_positive_metric_guards(self):
        for value in (True, '1/2', 0.5, '1+1', s.sqrt(2)):
            with self.subTest(value=value), self.assertRaises(ValueError):
                integer_matrix([[value]])
        for value in (True, '1/2', 0):
            with self.subTest(degree=value), self.assertRaises(ValueError):
                k7_extension(incidence_degree=value)
        for weights in ((1, 1, 0), (1, 1, -1), (1, 1, True), (1, 1), (1, 1, 0.5)):
            with self.subTest(weights=weights), self.assertRaises(ValueError):
                k7_extension(sphere_weights=weights)
        with self.assertRaises(ValueError):
            k7_extension(port=s.ones(20, 1))

    def test_receipt_is_exact_and_reproducible(self):
        result = receipt()
        self.assertEqual(result['automatic_promotions'], 0)
        self.assertTrue(result['same_energy_different_torsion']['exact_same_energy'])
        path = ROOT/'theory308-metric.json'
        if path.exists():
            self.assertEqual(result, json.loads(path.read_text()))


if __name__ == '__main__':
    unittest.main()
