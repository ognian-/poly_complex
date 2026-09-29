import unittest
from fractions import Fraction as F
from copy import deepcopy
from theory325_specialization import fixture, analysis

class GeometricTraceTest(unittest.TestCase):
    def test_all_finite_cases(self):
        for n in range(1,13):
            for r in ('1/2','1','3/2','2'):
                for z in (-1,1):
                    a=analysis({**fixture(),'degree':n,'radius':r,'base_phase':z})
                    self.assertEqual(F(a['finite_fibre_determinant']),(1-F(r)**n*z)**2)
    def test_point_and_diffuse_distinct(self):
        a=analysis(fixture()); self.assertEqual(a['finite_fibre_kernel_trace'],'1/3')
        self.assertEqual(a['diffuse_kernel_trace'],'0'); self.assertFalse(a['diffuse_range_closed'])
    def test_positive_radius(self):
        for r in ('0','-1','1/3','3'):
            with self.assertRaises(ValueError): analysis({**fixture(),'radius':r})
    def test_metric_trace_measure_hostiles(self):
        for k,v in [('metric','coefficient-Euclidean'),('trace','ordinary-Tr'),('measure','point-z=1'),
                    ('basis','monomial-is-orthonormal'),('coefficient','F2')]:
            with self.assertRaises(ValueError): analysis({**fixture(),k:v})
    def test_no_unknown_atom(self):
        with self.assertRaises(ValueError): analysis({**fixture(),'spectral_atom':'1/3'})
    def test_boolean_rejection(self):
        for k in ('degree','base_phase'):
            with self.assertRaises(ValueError): analysis({**fixture(),k:True})
        with self.assertRaises(ValueError): analysis({**fixture(),'chain_degrees':[False,True]})
    def test_degree_bounds(self):
        for n in (0,13,-1,'3'):
            with self.assertRaises(ValueError): analysis({**fixture(),'degree':n})
    def test_etale_branch(self):
        a=analysis({**fixture(),'base_phase':-1})
        self.assertEqual(a['finite_fibre_kernel_trace'],'0'); self.assertEqual(a['finite_fibre_determinant'],'4')
    def test_gap_and_log(self):
        for r,log in [('1/2','0'),('1','0'),('3/2','2*log(3/2)')]:
            a=analysis({**fixture(),'radius':r}); self.assertEqual(a['diffuse_logdet_laplacian'],log)
    def test_native_Gram(self):
        a=analysis({**fixture(),'degree':3,'radius':'1/2'})
        self.assertEqual(a['geometric_Gram'],[['1','0','0'],['0','1/4','0'],['0','0','1/16']])
    def test_moving_cover_exact_hostile(self):
        for n in range(1,13):
            gap=F(1,2**(n*n)); self.assertEqual(gap*gap,F(1,2**(2*n*n)))
        self.assertFalse(analysis(fixture())['moving_finite_cover_hostile']['uniform_log_integrability'])
    def test_no_input_mutation(self):
        p=fixture(); before=deepcopy(p); analysis(p); self.assertEqual(p,before)

if __name__=='__main__': unittest.main()
