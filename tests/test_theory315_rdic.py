import unittest
from copy import deepcopy
from fractions import Fraction as Q
from theory315_rdic import E,mul,assoc,tensor_certificate,trace_module,multiplication_residual,certificate

class OctonionicRDIC(unittest.TestCase):
    def raw(self):return {'coefficient':'C','receiver':'central-supported-octonionic-module','trace_parameter':'1/3'}
    def test_tensor(self):
        c=tensor_certificate();self.assertEqual(c['Leibniz_rank'],50);self.assertEqual(c['derivation_dimension'],14)
        self.assertEqual(c['pentagon_checks'],4096);self.assertEqual(c['associator_rank'],7)
    def test_trace_not_fractional_basis(self):
        c=trace_module(self.raw());self.assertEqual(c['trace_dimensions']['E'],'8/3')
        self.assertEqual(c['trace_dimensions']['E_tensor_E'],'64/3')
        self.assertEqual(c['trace_dimensions']['derivations'],'14/3')
    def test_fold_not_multiplicative(self):
        c=multiplication_residual(trace_module(self.raw()))
        self.assertEqual(c['fold_defect_Wmu_minus_muWW']['cross_units'],'-12/25')
        self.assertEqual(c['compressed_product_scale'],'91/125')
    def test_tampering_rejects(self):
        c=trace_module(self.raw());c['trace_dimensions']['E']='8'
        with self.assertRaises(ValueError):multiplication_residual(c)
        c=trace_module(self.raw());c['automatic_promotions']=False
        with self.assertRaises(ValueError):multiplication_residual(c)
        c=trace_module(self.raw());c['tensor']['Leibniz_matrix_shape']=(512,64)
        with self.assertRaises(ValueError):multiplication_residual(c)
    def test_cache_isolation(self):
        c=trace_module(self.raw());c['tensor']['derivation_dimension']=2
        self.assertEqual(trace_module(self.raw())['tensor']['derivation_dimension'],14)
    def test_guards(self):
        for val in (True,0,'0','-1','4/3','2/6','0.5'):
            with self.assertRaises(ValueError):trace_module({**self.raw(),'trace_parameter':val})
        with self.assertRaises(ValueError):trace_module({**self.raw(),'coefficient':'R'})
    def test_norm_composition(self):
        a=tuple(Q(i-2,3) for i in range(8));b=tuple(Q(3-i,5) for i in range(8))
        self.assertEqual(sum(v*v for v in mul(a,b)),sum(v*v for v in a)*sum(v*v for v in b))
    def test_noncommuting_coefficients_control(self):
        c=certificate()['noncommutative_alternativity_hostile']
        self.assertTrue(any(c['associator_x_x_y']['octonion_vector']))

if __name__=='__main__':unittest.main()
