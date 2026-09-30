import os
import sys
import unittest
from copy import deepcopy
from fractions import Fraction as Q

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'apoly'))

from theory329_metric import (certificate, fixture, local_metric, receive_packet,
                              supported_green, symbolic_operator_certificate)


def independent_embedding_gram(point):
    """Differentiate the three complex embedding coordinates at an exact point."""
    x, y, p, q = map(Q, point)
    # Complex pairs, with no complex floating arithmetic.
    def cmul(z, w):
        return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])
    def norm(z):
        return z[0]*z[0]+z[1]*z[1]
    u, v = (x, y), (p, q)
    iu, iv = (-y, x), (-q, p)
    columns = [[(1, 0), cmul(v, v), v],
               [(0, 1), cmul(iv, v), iv],
               [(0, 0), tuple(2*z for z in cmul(u, v)), u],
               [(0, 0), tuple(2*z for z in cmul(iu, v)), iu]]
    G = [[sum(z[0]*w[0]+z[1]*w[1] for z, w in zip(columns[i], columns[j]))
          for j in range(4)] for i in range(4)]
    fs = 1/(1+norm(v))**2
    G[2][2] += fs
    G[3][3] += fs
    return G


class PatchMetricTests(unittest.TestCase):
    def test_actual_embedding_gram_including_cross_signs(self):
        for point in (['0', '0', '0', '0'], ['1/7', '-2/9', '1/3', '2/5'],
                      ['-1/8', '1/6', '-3/4', '1/2']):
            self.assertEqual(local_metric(point)['G'], independent_embedding_gram(point))

    def test_complete_symbolic_divergence_and_cofactor_identities(self):
        out = symbolic_operator_certificate()
        self.assertEqual(out['metric_cofactor_residual'], [[[]]*4 for _ in range(4)])
        self.assertEqual(out['column_divergence_residual'], [[], [], [], []])
        self.assertTrue(out['local_cancellation_not_asserted_for_global_cutoff_shell'])

    def test_density_is_actual_determinant_not_flat_density(self):
        out = local_metric(['0', '0', '1/4', '0'])
        A = 1+Q(1, 16)+Q(1, 256)
        self.assertEqual(out['D'], A/(1+Q(1, 16))**2)
        self.assertNotEqual(out['D'], 1)
        self.assertEqual(out['G'][2][2], Q(256, 289))

    def test_forcing_nonconstant_on_exceptional_curve_and_not_old_zero(self):
        a = supported_green()
        b = supported_green(probe_point=['0', '0', '1/4', '0'])
        self.assertEqual(a['probe']['native_forcing'], '-4')
        self.assertEqual(b['probe']['native_forcing'], '-289/64')
        self.assertTrue(a['nonconstant_patch_forcing'])
        self.assertTrue(a['forcing_not_old_zero_patch_torus_family'])

    def test_support_strictly_within_changed_patch_for_each_radius(self):
        for R in ('1/16', '1/32', '1/64'):
            out = supported_green(radius=R)
            self.assertLess(Q(out['support_rho_fourth_upper_bound']),
                            Q(out['inner_patch_rho_fourth_bound']))
            self.assertTrue(out['support_is_strictly_inside_actual_A1_region'])

    def test_explicit_local_poincare_and_range_inverse_bound(self):
        out = certificate()['result']
        a = Q(1, 16)**4/128
        c = 16*a*(4+5*a)*(1+6*a)
        self.assertEqual(Q(out['support_poincare_squared_constant']), c)
        self.assertEqual(Q(out['supported_inverse_L2_norm_upper_bound']), c)
        self.assertIn('compactly supported potentials', out['Poincare_scope'])
        self.assertFalse(out['global_spectral_gap_lower_bound_claimed'])

    def test_geometric_adjoint_mean_and_actual_range_are_retained(self):
        out = certificate()['result']
        self.assertIn('sqrt(det G)', out['formal_adjoint'])
        self.assertIn('Vol_g X', out['Green_solution'])
        self.assertIn('D(e,r)', out['mean_numerator'])
        self.assertTrue(out['mean_is_geometric_not_circle_Haar'])
        self.assertTrue(out['manufactured_forcing_certificate'])
        self.assertFalse(out['general_forcing_inversion_claimed'])
        self.assertIn('integral h*x>0', out['hostile_supported_mean_zero_forcing_not_in_supported_range'])

    def test_linearity_and_global_scale_is_not_local_flat_scale(self):
        a, b = supported_green(), supported_green(scale='2', amplitude='-3')
        self.assertEqual(Q(b['probe']['native_forcing']), -3*Q(a['probe']['native_forcing']))
        self.assertEqual(a['support_poincare_squared_constant'], b['support_poincare_squared_constant'])
        self.assertEqual(Q(b['potential_mean_zero_L2_squared_upper_bound']),
                         9*Q(a['potential_mean_zero_L2_squared_upper_bound']))
        self.assertFalse(supported_green(amplitude='0')['nonconstant_patch_forcing'])

    def test_immutable_packets_and_public_certificates(self):
        p = fixture()
        original = deepcopy(p)
        out = receive_packet(p)
        out['input']['probe_point'][0] = '2'
        out['result']['probe']['G'][0][0] = '0'
        self.assertEqual(p, original)
        self.assertEqual(receive_packet(p)['result']['probe']['G'][0][0], '1')
        self.assertEqual(certificate()['automatic_promotions'], 0)

    def test_receiver_and_spectral_shortcuts_are_rejected(self):
        p = fixture()
        for key, value in (('receiver', 'circle-spectrum'),
                           ('forcing_family', 'arbitrary-mean-zero-input'),
                           ('inverse_scope', 'all-forcings'),
                           ('mean_normalization', 'circle-Haar'),
                           ('global_metric_authority', 'Ricci-flat-Kahler'),
                           ('Laplacian_convention', 'negative-Euclidean'),
                           ('metric_patch', 'unmodified-flat'), ('theta', '3/2')):
            self.assertRaises(ValueError, receive_packet, {**p, key: value})
        self.assertRaises(ValueError, receive_packet, {**p, 'intrinsic_gap': '4*pi^2'})
        self.assertRaises(ValueError, fixture, 'arbitrary-green')

    def test_resource_and_plateau_guards_are_not_erased(self):
        p = fixture()
        for key, value in (('radius', '1/8'), ('radius', '0'), ('scale', '0'),
                           ('amplitude', '17'), ('amplitude', 1.0), ('patch_id', True),
                           ('patch_id', 16), ('probe_point', ['0', '0', '1', '0']),
                           ('probe_point', ['1', '0', '0', '0']),
                           ('probe_point', ('0', '0', '0', '0'))):
            self.assertRaises(ValueError, receive_packet, {**p, key: value})
        self.assertRaises(ValueError, receive_packet, {**p, 'radius': '2/32'})


if __name__ == '__main__':
    unittest.main()
