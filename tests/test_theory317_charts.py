import copy
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import theory317_charts as c


class Charts317(unittest.TestCase):
    def test_complex_chart_and_metric_transport(self):
        r=c.receive_packet(c.fixture())
        self.assertEqual(r['Jacobian_cocycle_checks'],27)
        self.assertTrue(r['positive_orthogonal_fibre_projection'])
        self.assertEqual(r['tautological_rank'],1)
        self.assertFalse(r['global_tangent_subbundle_certified'])
        self.assertFalse(r['orthogonal_projection_holomorphic'])

    def test_homogeneous_scaling(self):
        p=c.fixture();z=[c.gaussian(v) for v in p['homogeneous']]
        q=copy.deepcopy(p);q['homogeneous']=c.enc([v*c.G(c.F(2),c.F(3)) for v in z])
        a,b=c.receive_packet(p),c.receive_packet(q)
        for key in ('chart_coordinates','jacobians','FS_metrics','tautological_projection'):
            self.assertEqual(a[key],b[key])

    def test_equal_rank_orthogonal_projections_do_not_glue(self):
        p=c.fixture();z=[c.gaussian(v) for v in p['homogeneous']]
        p['tangent_projections']=c.enc([c.projection_first(c.metric(z,i)) for i in range(3)])
        r=c.receive_packet(p)
        self.assertTrue(all(t['idempotent'] and t['Hermitian_for_FS'] for t in r['tangent_projection_analysis']))
        self.assertEqual([t['trace'] for t in r['tangent_projection_analysis']],[['1','0']]*3)
        self.assertFalse(r['supplied_fibre_projections_compatible'])
        self.assertFalse(r['positive_orthogonal_fibre_projection'])

    def test_orthogonal_not_octonion_automorphism(self):
        r=c.receive_packet(c.fixture())['law_bundle']
        self.assertTrue(r['all_transported_laws_glue'])
        self.assertFalse(r['same_fixed_law_glues'])
        self.assertTrue(any(x['fixed_law_defect_squared'] for x in r['fixed_law_overlap_analysis']))
        p=c.fixture();p['octonion_sign_gauges']=[[1]*8 for _ in range(3)]
        self.assertTrue(c.receive_packet(p)['law_bundle']['same_fixed_law_glues'])

    def test_wrong_metric_rejected_as_positive_analysis(self):
        p=c.fixture();p['tangent_projections']=c.enc([[[c.coerce(1),c.G()],[c.G(),c.G()]] for _ in range(3)])
        r=c.receive_packet(p)
        self.assertFalse(all(t['Hermitian_for_FS'] for t in r['tangent_projection_analysis']))

    def test_literal_hostiles(self):
        mutations=[('receiver','P2-nonholomorphic'),('claimed_gluing',True),('homogeneous',[["0","0"]]*3),
                   ('homogeneous',[[1,0]]*3),('homogeneous',[["1.0","0"]]*3),
                   ('tangent_projections',[]),('octonion_sign_gauges',[[True]*8]*3)]
        for key,value in mutations:
            p=c.fixture();p[key]=value
            with self.assertRaises(ValueError):c.receive_packet(p)

    def test_input_output_isolation(self):
        p=c.fixture();r=c.receive_packet(p);r['input']['homogeneous'][0][0]='99'
        self.assertEqual(p['homogeneous'][0][0],'1')


if __name__=='__main__':unittest.main()
