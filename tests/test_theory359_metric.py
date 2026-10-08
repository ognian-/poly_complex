import unittest
from copy import deepcopy
from fractions import Fraction as F
import theory359_metric as m

def packet():return dict(input_sort=m.INPUT,automatic_promotions=0,carrier='1+z1^3+z2^3+z3^3+z4^3=0 in (C*)^4',normal_indices=[1,2,3],epsilon='1/5',root_index=1,branch='principal cube root of h with Re(h)>0',phase_grid12=[0,1,2],metric='full pullback of sum |dlog zi|^2')

class MetricTests(unittest.TestCase):
    def test_full_tensor_and_inverse(self):
        out=m.construct(packet());a=[[F(x)for x in row]for row in out['normalized_full_gram']]
        b=[[F(x)for x in row]for row in out['inverse_normalized_gram']]
        self.assertTrue(any(a[i][j] for i in range(3)for j in range(3)if i!=j))
        self.assertEqual([[sum(a[i][j]*b[j][k]for j in range(3))for k in range(3)]for i in range(3)],[[F(i==k)for k in range(3)]for i in range(3)])
    def test_nonconstant_volume_tensor(self):
        p=packet();a=m.construct(p);p['phase_grid12']=[0,0,0];b=m.construct(p)
        self.assertNotEqual(a['determinant'],b['determinant']);self.assertNotEqual(a['normalized_full_gram'],b['normalized_full_gram'])
    def test_coordinate_radius_family(self):
        for e in ['1/3','1/7']:
            for normal in [[1,2,3],[1,2,4],[1,3,4],[2,3,4]]:
                p=packet();p.update(epsilon=e,normal_indices=normal);out=m.construct(p)
                self.assertGreater(F(out['spectral_gap_lower']),0);self.assertFalse(out['trace_normalization_computed'])
    def test_wrong_metric_branch_and_scalar_rejected(self):
        for key,val in [('metric','volume only'),('branch','arbitrary root'),('epsilon','1'),('epsilon',True),('normal_indices',[1,1,3]),('automatic_promotions',False),('phase_grid12',[0,1,True])]:
            p=packet();p[key]=val
            with self.assertRaises(ValueError):m.construct(p)
        p=packet();p['determinant']='1'
        with self.assertRaises(ValueError):m.construct(p)
    def test_actual_moment_morse_signs(self):
        p=packet();p.pop('metric');p.pop('phase_grid12');p.update(input_sort=m.MOMENT_INPUT,primitive='sum (s_i-log epsilon) dtheta_i',hamiltonian='sum cos theta_i',moment_convention='i_X omega=dmu');out=m.moment(p)
        self.assertEqual(out['integral_morse_ranks'],[1,3,3,1]);self.assertEqual(out['integral_product_morse_differential'],0);self.assertFalse(out['floer_equivalence_claimed']);self.assertEqual(out['relative_pi2'],0)
        p['moment_convention']='opposite convention'
        with self.assertRaises(ValueError):m.moment(p)
    def test_gamma_trace_boundary_and_probability_state(self):
        p=packet();p.pop('phase_grid12');p.update(input_sort=m.GAMMA_INPUT,clock='Psi(a)=1/2 integral_0^infinity exp(-x) log(1+3a/(4x^2)) dx',time='3')
        self.assertFalse(m.gamma_trace(p)['hilbert_trace_class'])
        for u,want in [('1/2',False),('299/100',False),('301/100',True),('4',True)]:
            p['time']=u;o=m.gamma_trace(p);self.assertEqual(o['hilbert_trace_class'],want);self.assertTrue(o['normalized_probability_trace_preserved']);self.assertFalse(o['infinite_order_spatial_smoothing'])
        p['clock']='heat clock a'
        with self.assertRaises(ValueError):m.gamma_trace(p)
