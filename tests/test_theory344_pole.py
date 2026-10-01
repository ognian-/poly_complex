import unittest
from fractions import Fraction as F
import theory344_pole as m


class Metric(unittest.TestCase):
    def test_modes(self):
        for mode in m.MODES:self.assertTrue(m.receive_packet(m.fixture(mode))['accepted'])

    def test_middle_degree_and_current_adapter(self):
        r=m.receive_packet(m.fixture())['analysis']['result']
        self.assertEqual(r['form_density_scales']['1'],'4')
        self.assertEqual(r['form_density_scales']['2'],'1')
        self.assertEqual(r['Q_added_B'],'3/4')
        self.assertEqual(r['Q_normal_order'],3)
        self.assertEqual(r['determinant_scale'],'1/16')
        self.assertEqual(r['native_wall_center'],'-3')

    def test_mass_one_does_not_scale(self):
        for c in map(F,['1/4','1/2','1','2','4']):
            self.assertEqual(m.affine_eigenvalue(F(1),c),1)
            if c!=1:self.assertNotEqual(m.affine_eigenvalue(F(1),c),1/c**2)

    def test_shifted_wall_and_naive_miss(self):
        p=m.fixture('shifted-wall');p['epsilon']=['-3','0']
        r=m.receive_packet(p)['analysis']['result']
        self.assertEqual(r['fixed_epsilon_heat_threshold'],4)
        p['epsilon']=['0','0']
        self.assertEqual(m.receive_packet(p)['analysis']['result']['fixed_epsilon_heat_threshold'],3)

    def test_alternate_convention_not_same_packet(self):
        p=m.fixture();p['force_convention']='fixed-covariant-two-forms';p['epsilon']=['0','0']
        r=m.receive_packet(p)['analysis']['result']
        self.assertEqual(r['Q_normal_order'],2)
        self.assertEqual(r['determinant_scale'],'1')
        self.assertEqual(r['native_wall_center'],'0')
        self.assertEqual(r['fixed_epsilon_heat_threshold'],4)

    def test_finite_exact_spectrum_and_model_grid(self):
        for c in ['1/4','1/2','1','2','4']:
            for convention in m.CONVENTIONS:
                for eps in [['0','0'],['-3','0'],['1/5','1/3']]:
                    p=m.fixture();p.update(scale=c,force_convention=convention,epsilon=eps)
                    r=m.receive_packet(p)['analysis']['result']
                    self.assertTrue(r['finite_controls']['mass_one_retained'])
                    self.assertFalse(r['model']['actual_full_Schur_evaluated'])

    def test_compact_and_realization_guards(self):
        for key,value in [('scale','0'),('scale','1/8'),('scale','8'),('scale',True),
                          ('degrees','all forces degree2'),('operator','c^-2*A'),
                          ('chart','six coordinates'),('force_convention','unspecified'),
                          ('automatic_promotions',1)]:
            p=m.fixture();p[key]=value
            with self.assertRaises(ValueError):m.receive_packet(p)


if __name__=='__main__':unittest.main()
