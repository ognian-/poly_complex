import unittest
from copy import deepcopy
import theory335_uniform as m
import theory330_completion as arithmetic


class Approximation(unittest.TestCase):
    def test_all_fixtures(self):
        for mode in ('shared-factor-lift','representative-change','independent-obstruction'):
            p=m.fixture(mode); before=deepcopy(p)
            self.assertEqual(m.receive_packet(p),m.analyze(p))
            self.assertEqual(p,before)

    def test_all_point_identity_companion(self):
        d=[[-1,1]]
        for n in list(range(21))+['infinity']:
            for r in range(21):
                q,u,w=m.shared_values(d,n,r)
                self.assertEqual(q,arithmetic._add(u,w,3))
                self.assertTrue(all(v['copy_index']<=2*r for v in u))
                if n=='infinity' or r>=n:
                    self.assertEqual(w,[])

    def test_uncountable_nonzero_positive(self):
        out=m.analyze(m.fixture())['result']
        self.assertTrue(out['native_image_producer'])
        self.assertTrue(out['base_Hw_class_nonzero'])
        self.assertFalse(out['arbitrary_compact_comparison_onto'])

    def test_representative_decomposition(self):
        result=m.analyze(m.fixture('representative-change'))['result']
        self.assertTrue(result['representative_changed'])
        self.assertEqual(result['point_outer_support_bound'],2)
        self.assertEqual(result['absorbed_point_outer_support_bound'],4)
        self.assertTrue(all(r['identity_verified'] for r in result['point_checks']))

    def test_absorption_preserves_two_different_lifts(self):
        result=m.analyze(m.fixture('representative-change'))['result']
        self.assertTrue(result['alternate_lift_difference_nonzero_in_Hu'])
        for row in result['point_checks']:
            self.assertEqual(row['representative'],arithmetic._add(row['absorbed_uniform_lift'],row['absorbed_weak_residual'],3))
            if row['outer']>result['absorbed_point_outer_support_bound']:
                self.assertEqual(row['absorbed_weak_residual'],[])
        r3=next(row for row in result['point_checks'] if row['outer']==3)
        self.assertEqual(r3['weak_residual'],[])
        self.assertNotEqual(r3['absorbed_weak_residual'],[])

    def test_infinity(self):
        p=m.fixture();p['product_point']={'prefix':[],'tail':{'kind':'infinity'}}
        result=m.analyze(p)['result']
        self.assertEqual(result['point_outer_support_bound'],-1)
        self.assertTrue(all(not r['q'] for r in result['point_checks']))

    def test_generated_large_indices(self):
        p=m.fixture();p['product_point']['prefix'][0]=128;p['outer_probes']=[32]
        self.assertEqual(m.analyze(p)['result']['point_checks'][0]['q'][0]['copy_index'],160)

    def test_independent_residual(self):
        result=m.analyze(m.fixture('independent-obstruction'))['result']
        self.assertFalse(result['native_image_producer'])
        self.assertGreater(result['inner'],result['uniform_bound'])
        self.assertGreater(result['inner'],result['diagonal_inner_bound'])

    def test_wrong_semantics(self):
        for key in ('coefficient','category','parameter','site','topologies'):
            p=m.fixture();p[key]='wrong'
            with self.assertRaises(ValueError):m.analyze(p)

    def test_zero_or_wrong_field(self):
        for key,value in [('principal_part',[]),('ell',True),('ell',4)]:
            p=m.fixture();p[key]=value
            with self.assertRaises(ValueError):m.analyze(p)

    def test_indices_strict(self):
        for values in ([0,0],[True],[-1],[33],[]):
            p=m.fixture();p['outer_probes']=values
            with self.assertRaises(ValueError):m.analyze(p)

    def test_global_and_unknown_keys(self):
        p=m.fixture();p['promote_to_global_theorem']=True
        with self.assertRaises(ValueError):m.analyze(p)

    def test_duplicate_and_invalid_rows(self):
        p=m.fixture('representative-change');p['finite_weak_correction']*=2
        with self.assertRaises(ValueError):m.analyze(p)
        p=m.fixture('independent-obstruction');p['uniform_inner_bounds']={'prefix':[],'tail_slope':0,'tail_shift':0}
        p['uniform_row_at_witness'][0]['copy_index']=1
        with self.assertRaises(ValueError):m.analyze(p)


if __name__=='__main__':unittest.main()
