from copy import deepcopy
from fractions import Fraction as F
import unittest

import theory348_metric as m


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))


class ActualCellMetricTests(unittest.TestCase):
    def test_actual_differentials_green_and_unit_spectra(self):
        out = m.exact_unit_validation()
        self.assertEqual(out['actual_boundary_square_columns'], 891)
        self.assertEqual(out['actual_tensor_laplacian_columns'], 1296)
        self.assertEqual(out['exact_green_inverse_columns'], 81)
        self.assertEqual(out['actual_unit_spectral_projector_sector_reconstructions'], 10)
        for mode in m.MODES:
            for k, n in enumerate(m.counts(mode)):
                self.assertEqual(sum(count for _, count in m.unit_spectrum(k, mode)), n)
        self.assertEqual(m.unit_spectrum(3, m.RETAINED), [[0, 84], [3, 24], [6, 72], [9, 96], [12, 48]])
        self.assertEqual(m.unit_spectrum(4, m.COMPLETED), [[0, 1], [3, 8], [6, 24], [9, 32], [12, 16]])

    def test_all_actual_projector_and_weighted_green_columns(self):
        out = m.receive_packet(m.fixture(m.COMPLETED))['analysis']['result']
        checked = out['exact_validation']
        self.assertEqual(checked['actual_retained_harmonic_columns'], 324)
        self.assertEqual(checked['actual_attachment_difference_columns'], 324)
        self.assertEqual(checked['exact_weighted_green_columns'], 81)
        self.assertEqual([v['betti'] for v in out['degrees']], [1, 4, 6, 4, 1])
        self.assertEqual([v['uniform_complement_gap'] for v in out['degrees']], ['3', '3', '33/16', '33/16', '16/7'])
        self.assertEqual(out['positive_pseudodeterminant_multiplier_retained3'], '447265/419904')
        self.assertEqual(out['positive_pseudodeterminant_multiplier_attachment4'], '149035/139968')
        self.assertFalse(out['geometric_Hodge_or_deRham_identification'])
        self.assertFalse(out['positive_affine_concavity_claimed'])

    def test_noncommuting_family_and_actual_transport(self):
        s, t = F(-1, 4), F(1, 4)
        gs, gt = m.plus_identity(m.k_block(s)), m.plus_identity(m.k_block(t))
        ts, st = m.mul(gt, gs), m.mul(gs, gt)
        self.assertEqual([[a-b for a, b in zip(r, q)] for r, q in zip(ts, st)],
                         [[F(0), F(-1, 32)], [F(1, 32), F(0)]])
        for address in (0, 19, 323):
            x = m.vector(324, address)
            rs, rt = m.retained_projector(x, s), m.retained_projector(x, t)
            self.assertEqual(m.retained_projector(rs, t), rt)
            self.assertEqual(m.retained_projector(rt, s), rs)
            self.assertEqual(m.differential_apply(3, rs), m.differential_apply(3, rt))
            ns, nt = dot(rs, m.gram(rs, s)), dot(rt, m.gram(rt, t))
            self.assertLessEqual(F(11, 21)*ns, nt)
            self.assertLessEqual(nt, F(21, 11)*ns)
        hs, ht = m.metric_factors(s)[2], m.metric_factors(t)[2]
        for a, b in zip(hs, ht):
            self.assertEqual(m.retained_projector(a, t), list(b))
            self.assertEqual(m.completed_projector(a, t), list(b))

    def test_orthogonal_attachment_residual_and_metric_projection_obstruction(self):
        t = F(1, 4)
        x = m.retained_projector(m.vector(324, 0), t)
        f, a = m.completed_projector(x, t), m.attachment_projector(x, t)
        self.assertEqual([u+v for u, v in zip(f, a)], x)
        self.assertEqual(dot(f, m.gram(a, t)), 0)
        self.assertEqual(m.differential_apply(3, a), m.differential_apply(3, x))
        self.assertEqual(dot(x, m.gram(x, t)), dot(f, m.gram(f, t))+dot(a, m.gram(a, t)))
        self.assertLessEqual(dot(a, m.gram(a, t)), F(7, 16)*dot(m.differential_apply(3, x), m.differential_apply(3, x)))
        x0 = m.retained_projector(m.vector(324, 0), F(0))
        before = m.retained_projector(m.completed_projector(x0, F(0)), t)
        after = m.completed_projector(m.retained_projector(x0, t), t)
        self.assertEqual(after[0]-before[0], F(-5277176, 13331627855))

    def test_determinant_and_harmonic_quotient_norm_laws(self):
        for t in (F(-1, 4), F(0), F(1, 4)):
            retained, attachment = m.determinant_multipliers(t)
            self.assertEqual(retained, 1+F(17, 81)*t+F(5329, 26244)*t*t)
            self.assertEqual(attachment, 1+F(17, 81)*t+F(1723, 8748)*t*t)
            self.assertEqual(retained-attachment, F(40, 6561)*t*t)
            hgram = m.metric_factors(t)[3]
            self.assertEqual(m.det2([list(r[:2]) for r in hgram[:2]])/81**2, attachment/retained)
        # A genuine moving harmonic basis and off-diagonal quotient norm.
        h, hgram = m.metric_factors(F(1, 4))[2:4]
        self.assertNotEqual(h[0], tuple(F(i % 4 == 0) for i in range(324)))
        self.assertNotEqual(hgram[0][1], 0)

    def test_literal_receiver_hostiles(self):
        attacks = (
            ('mode', 'full-native-Freudenthal-4-torus'),
            ('parameter', '1/3'),
            ('parameter', 0.25),
            ('parameter', '1/0'),
            ('trace', 'normalized-von-Neumann'),
            ('metric_family', 'G3 has a zero eigenvalue'),
            ('orientation', 'deleted-four-cell-face'),
            ('coefficient', 'Z'),
            ('automatic_promotions', 1),
            ('automatic_promotions', False),
            ('dimensions', [81, 324, 486, 325]),
            ('periods', [True, 3, 3, 3]),
        )
        for field, value in attacks:
            with self.subTest(field=field, value=value):
                packet = deepcopy(m.fixture()); packet[field] = value
                with self.assertRaises(ValueError):
                    m.receive_packet(packet)
        packet = m.fixture(); packet['unexpected'] = 'changed differential'
        with self.assertRaises(ValueError):
            m.receive_packet(packet)


if __name__ == '__main__':
    unittest.main()
