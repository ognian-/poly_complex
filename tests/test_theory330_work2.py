import os
import sys
import unittest
from copy import deepcopy

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'apoly'))
from theory327_geometric import Laurent, multiply
from theory330_work2 import certificate, fixture, receive_packet


def ring_value(items, n):
    return Laurent(n, {tuple(row['exponents']): row['coefficient'] for row in items})


class MarkedCoverTests(unittest.TestCase):
    def test_actual_deck_image_and_integral_basis(self):
        out = certificate()['cover']['result']
        self.assertEqual(out['actual_cap_map'], [[1, 0], [0, 1], [1, 2], [2, 1]])
        self.assertEqual(out['basis_extension_determinant'], 1)
        columns = out['deck_monomials']
        self.assertEqual(columns[0], [{'exponents': [1, 0, 1, 2], 'coefficient': '1'}])
        self.assertEqual(columns[1], [{'exponents': [0, 1, 2, 1], 'coefficient': '1'}])

    def test_lifted_differential_independently(self):
        t = [Laurent.variable(4, i) for i in range(4)]
        f, g = t[0]*t[2]*t[3]**2-1, t[1]*t[2]**2*t[3]-1
        out = certificate()['cover']['result']['cellular_complex']
        d1 = [[ring_value(v, 4) for v in row] for row in out['d1']]
        d2 = [[ring_value(v, 4) for v in row] for row in out['d2']]
        self.assertEqual(d1, [[f, g]])
        self.assertEqual(d2, [[-g], [f]])
        self.assertEqual(multiply(d1, d2), [[0]])
        # Stress the generic syzygy identity outside a finite positive prefix.
        multiplier = t[0]**-7*t[1]**13+3*t[3]**-11
        self.assertEqual(multiply(d1, [[-multiplier*g], [multiplier*f]]), [[0]])

    def test_inverse_coordinates_and_proper_support(self):
        out = certificate()['cover']['result']
        self.assertEqual(out['coordinate_inverse_residual'], [[], [], [], []])
        self.assertEqual(out['coordinate_forward_residual'], [[], [], [], []])
        self.assertTrue(out['H0_module_nonzero'])
        self.assertTrue(out['zeroth_Fitting_ideal_is_proper'])
        for value in out['zeroth_Fitting_ideal_generators']:
            self.assertEqual(ring_value(value, 4).evaluate([1]*4), 0)
        self.assertEqual(out['all_Fitting_gcd_orders'], '1')
        self.assertEqual(out['homology']['H1'], '0')
        self.assertFalse(out['generic_AW_cap_or_transverse_cap_naturality_claimed'])

    def test_specialization_full_ideal_not_old_order(self):
        out = certificate()['specialization']['result']
        z = Laurent.variable(1, 0)
        for value in out['specialized_ideal_generators']:
            self.assertEqual(ring_value(value, 1), z-1)
        self.assertEqual(out['substituted_old_gcd_order'], '1')
        self.assertEqual(out['gcd_order_after_base_change'], 'z-1')
        self.assertTrue(out['old_order_specialization_is_wrong'])

    def test_specialized_new_cycle_and_nonflat_guard(self):
        out = certificate()['specialization']['result']
        self.assertEqual(out['specialized_H1'], 'S/(z-1)')
        self.assertEqual(out['new_H1_cycle_boundary_residual'], [[[]]])
        z = Laurent.variable(1, 0)
        self.assertEqual((z-1).evaluate([1]), 0)
        self.assertNotEqual(Laurent.constant(1, 1).evaluate([1]), 0)
        self.assertTrue(out['nonflat_base_change'])

    def test_wrong_native_map_and_boolean_entries_rejected(self):
        p = fixture()
        for value in (True, 2, '1'):
            q = deepcopy(p)
            q['cap_map'][0][0] = value
            self.assertRaises(ValueError, receive_packet, q)
        self.assertRaises(ValueError, receive_packet, {**p, 'cap_map': tuple(p['cap_map'])})

    def test_receiver_guards_and_unknown_fields(self):
        p = fixture()
        for key, value in [('coefficient', 'Q'), ('orientation', 'negative'),
                           ('cover', 'base-only'), ('retained_observer', 'gcd-order-only')]:
            self.assertRaises(ValueError, receive_packet, {**p, key: value})
        self.assertRaises(ValueError, receive_packet, {**p, 'native_filler': True})
        self.assertRaises(ValueError, fixture, 'all-covers')

    def test_packets_are_not_aliased(self):
        p = fixture()
        original = deepcopy(p)
        out = receive_packet(p)
        out['input']['cap_map'][0][0] = 9
        out['result']['actual_cap_map'][0][0] = 9
        self.assertEqual(p, original)
        self.assertEqual(receive_packet(p)['result']['actual_cap_map'][0][0], 1)


if __name__ == '__main__':
    unittest.main()
