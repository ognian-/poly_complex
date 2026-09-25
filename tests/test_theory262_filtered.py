import unittest
from copy import deepcopy
from fractions import Fraction as F
from theory262_filtered import (
    GuardError,add,compile_linear,construct,digest,expand_history,eye,inverse,
    iszero,matrix,mul,neg,quotient_transport,replay_history,roos_pilot,
    sample_linear,sub,three_term_input,three_term_pilot,transfer_hpl,
    verify_linear,wire,zero,
)


def doubled_quotient():
    s=sample_linear();n=len(s['grades'])
    def block(a):return [r+[0]*n for r in a]+[[0]*n+r for r in a]
    source={**s,'object_id':'two-labelled-copies','grades':s['grades']*2,
            'horizontal':block(s['horizontal']),'return':block(s['return']),
            'rhs':s['rhs']+[[2*x[0]] for x in s['rhs']], 'seed':[[0] for _ in range(2*n)]}
    return {'source':source,'quotient_object_id':'sum-of-labelled-copies',
        'quotient_grades':s['grades'],'projection':[r+r for r in eye(n)],
        'section':eye(n)+zero(n,n)}


class LinearCompilerTests(unittest.TestCase):
    def test_horizontal_and_return_solution(self):
        p=sample_linear();r=compile_linear(p)
        self.assertEqual(r['representative'],[['1'] for _ in range(6)])
        self.assertEqual(r['depth_bound'],3)
        self.assertTrue(iszero(matrix(r['original_equation_residual'])))
        self.assertTrue(verify_linear(p,r))

    def test_every_target_effective_quotient(self):
        for A in range(5):
            p=sample_linear();p['target_grade']=A;r=compile_linear(p)
            self.assertEqual(r['effective_quotient']['dimension'],2*min(A,3))
            self.assertEqual(r['quotient_value'],[['1'] for _ in range(2*min(A,3))])

    def test_finite_residual_is_not_silently_zero_upstairs(self):
        p=sample_linear();p['target_grade']=1;r=compile_linear(p)
        self.assertFalse(iszero(matrix(r['original_equation_residual'])))
        self.assertEqual(r['original_equation_residual'][:2],[['0'],['0']])

    def test_seed_bound_and_stable_tail(self):
        p=sample_linear();p['seed']=[[1] for _ in range(6)]
        r=compile_linear(p);self.assertEqual(r['depth_bound'],0)
        self.assertEqual(r['representative'],[['1'] for _ in range(6)])

    def test_multiple_rhs(self):
        p=sample_linear();p['rhs']=[[x[0],2*x[0]] for x in p['rhs']]
        p['seed']=[[0,0] for _ in range(6)]
        r=compile_linear(p);self.assertEqual(r['representative'],[['1','2'] for _ in range(6)])

    def test_horizontal_local_solver_not_graph_label(self):
        p=sample_linear();p['horizontal'][0][0]=1
        with self.assertRaisesRegex(GuardError,'not nilpotent'):compile_linear(p)

    def test_zero_gain_rejected(self):
        p=sample_linear();p['return'][0][0]=1
        with self.assertRaisesRegex(GuardError,'return filtration gain'):compile_linear(p)

    def test_negative_horizontal_gain_rejected(self):
        p=sample_linear();p['horizontal'][0][2]=1
        with self.assertRaisesRegex(GuardError,'horizontal filtration'):compile_linear(p)

    def test_gain_not_declared_without_matrix_check(self):
        p=sample_linear();p['gain']=2
        with self.assertRaisesRegex(GuardError,'return filtration gain'):compile_linear(p)

    def test_float_boolean_coefficient_and_extra_fields(self):
        for key,value in [('coefficient','R'),('gain',True),('target_grade',-1)]:
            p=sample_linear();p[key]=value
            self.assertEqual(construct('filtered-spc',p)['status'],'rejected')
        for bad in [0.1,True,'1.0','1e-3','+-1','--2','1/+-2','1/0']:
            p=sample_linear();p['rhs'][0][0]=bad
            self.assertEqual(construct('filtered-spc',p)['status'],'rejected')
        p=sample_linear();p['native_filler']=True
        self.assertEqual(construct('filtered-spc',p)['status'],'rejected')

    def test_rational_input_and_unordered_grades(self):
        p=sample_linear();p['rhs'][0][0]='1/3'
        r=compile_linear(p);self.assertEqual(r['representative'],[['1/3'] for _ in range(6)])
        order=[4,0,3,1,5,2];q={**p,'grades':[p['grades'][i] for i in order]}
        for key in ['horizontal','return']:q[key]=[[p[key][i][j] for j in order] for i in order]
        for key in ['rhs','seed']:q[key]=[p[key][i] for i in order]
        self.assertEqual(compile_linear(q)['representative'],[r['representative'][i] for i in order])

    def test_history_all_words_and_independent_evaluation(self):
        r=compile_linear(sample_linear());h=r['history']
        words=expand_history(h);self.assertEqual(len(words),22)
        total=zero(6,1)
        for term in words:
            value=matrix(term['value'])
            for op in reversed(term['word']):value=mul(matrix(h['operators'][op]),value)
            total=add(total,value)
        self.assertEqual(total,matrix(r['quotient_value']))
        self.assertEqual(replay_history(h),total)
        # D0 and R do not commute: endpoint equality cannot erase their order.
        self.assertNotEqual(mul(matrix(h['operators']['D0']),matrix(h['operators']['R'])),
                            mul(matrix(h['operators']['R']),matrix(h['operators']['D0'])))
        self.assertTrue(any(t['word'][:2]==['D0','R'] for t in words))
        self.assertTrue(any(t['word'][:2]==['R','D0'] for t in words))

    def test_history_budget_retains_dag(self):
        r=compile_linear(sample_linear());original=deepcopy(r['history'])
        with self.assertRaisesRegex(GuardError,'budget exhausted'):expand_history(r['history'],2)
        self.assertEqual(r['history'],original)

    def test_deep_valid_history_uses_budget_not_recursion_limit(self):
        n=20
        p={'object_id':'deep-history-budget-hostile','coefficient':'Q','grades':[0]*n,
           'horizontal':zero(n,n),'return':zero(n,n),'rhs':[[1]]+zero(n-1,1),
           'seed':zero(n,1),'nilpotence_bound':n+1,'gain':1,'target_grade':64}
        r=compile_linear(p);original=digest(r['history'])
        with self.assertRaisesRegex(GuardError,'budget exhausted'):
            expand_history(r['history'],1)
        self.assertEqual(digest(r['history']),original)

    def test_stale_and_tampered_receipts_rejected(self):
        p=sample_linear();r=compile_linear(p);forged=deepcopy(r);forged['depth_bound']=0
        with self.assertRaisesRegex(GuardError,'stale'):verify_linear(p,forged)
        p['rhs'][0][0]=2
        with self.assertRaisesRegex(GuardError,'stale'):verify_linear(p,r)

    def test_dag_cycle_rejected(self):
        h=compile_linear(sample_linear())['history']
        h['nodes'][2]={'op':'apply','operator':'R','input':2}
        with self.assertRaisesRegex(GuardError,'forward DAG'):replay_history(h)


class QuotientTests(unittest.TestCase):
    def test_strict_quotient_transport_and_histories(self):
        r=quotient_transport(doubled_quotient())
        self.assertEqual(r['quotient_certificate']['representative'],[['3'] for _ in range(6)])
        self.assertTrue(iszero(matrix(r['transport_difference'])))
        self.assertNotEqual(r['source_certificate']['history_digest'],r['quotient_certificate']['history_digest'])

    def test_section_independent_induced_operators(self):
        p=doubled_quotient();left=quotient_transport(p)
        p['section']=[[v/2 for v in row] for row in eye(6)]*2
        right=quotient_transport(p)
        self.assertEqual(left['induced_operators'],right['induced_operators'])
        self.assertEqual(left['quotient_certificate']['representative'],right['quotient_certificate']['representative'])

    def test_return_kernel_instability_has_exact_witness(self):
        source={'object_id':'unstable-kernel','coefficient':'Q','grades':[0,1,2],
          'horizontal':zero(3,3),'return':[[0,0,0],[0,0,0],[0,1,0]],
          'rhs':[[1],[0],[0]],'seed':zero(3,1),'nilpotence_bound':1,'gain':1,'target_grade':3}
        p={'source':source,'quotient_object_id':'forget-grade-one','quotient_grades':[0,2],
           'projection':[[1,0,0],[0,0,1]],'section':[[1,0],[0,0],[0,1]]}
        r=construct('filtered-quotient',p)
        self.assertEqual(r['status'],'rejected');self.assertIn('return does not preserve',r['reason'])
        self.assertTrue(iszero(matrix(r['witness']['projection_of_vector'])))
        self.assertFalse(iszero(matrix(r['witness']['projection_after_operator'])))

    def test_horizontal_kernel_instability(self):
        p=doubled_quotient();p['source']['horizontal'][1][0]=2
        r=construct('filtered-quotient',p)
        self.assertEqual(r['status'],'rejected');self.assertIn('horizontal does not preserve',r['reason'])

    def test_missing_right_inverse(self):
        p=doubled_quotient();p['section']=zero(12,6)
        self.assertEqual(construct('filtered-quotient',p)['status'],'rejected')

    def test_nonfiltered_section(self):
        p=doubled_quotient();p['section'][6][2]=1;p['section'][0][2]=-1
        r=construct('filtered-quotient',p)
        self.assertEqual(r['status'],'rejected');self.assertIn('section filtration',r['reason'])


class ThreeTermTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packets={A:three_term_pilot(A) for A in [1,2,3,5]}

    def test_all_normalized_hpl_identities(self):
        for r in self.packets.values():self.assertTrue(all(r['transfer']['checks'].values()))

    def test_genuine_square_cancellation(self):
        r=self.packets[3]
        self.assertTrue(r['nontrivial_square_cancellation'])
        self.assertFalse(iszero(matrix(r['delta_squared'])))
        self.assertEqual(matrix(r['delta_squared']),neg(matrix(r['d_delta_plus_delta_d'])))

    def test_nontrivial_both_reduced_differentials(self):
        q=matrix(self.packets[5]['transfer']['d_H'])
        self.assertEqual([q[4*k+1][0] for k in range(5)],list(map(F,[0,1,0,-1,1])))
        self.assertEqual([q[4*k+3][2] for k in range(5)],list(map(F,[0,-1,0,2,1])))
        self.assertTrue(iszero(mul(q,q)))

    def test_independent_conjugation_and_comparison_homotopy(self):
        r=self.packets[5];I=matrix(r['transfer']['I']);ref=matrix(r['independent_reference']['I'])
        self.assertNotEqual(I,ref)
        self.assertTrue(r['independent_comparison_equal'])
        self.assertFalse(iszero(matrix(r['comparison_homotopy'])))

    def test_compatibility_of_separately_compiled_precisions(self):
        lo=self.packets[3]['transfer'];hi=self.packets[5]['transfer']
        for key,rows,cols in [('D',24,24),('I',24,12),('P',12,24),('H',24,24),('d_H',12,12)]:
            self.assertEqual([r[:cols] for r in hi[key][:rows]],lo[key])

    def test_omit_higher_compatibility_terms_rejected(self):
        p,_=three_term_input(3)
        p['delta']=[[v if p['grades'][i]-p['grades'][j]<=1 else '0' for j,v in enumerate(row)] for i,row in enumerate(p['delta'])]
        r=construct('filtered-hpl',p)
        self.assertEqual(r['status'],'rejected');self.assertIn('perturbed differential square',r['reason'])
        self.assertFalse(iszero(matrix(r['witness']['D_squared'])))

    def test_bad_grading_and_base_side_conditions(self):
        p,_=three_term_input(3);p['delta'][0][0]='1'
        self.assertIn('degree',construct('filtered-hpl',p)['reason'])
        p,_=three_term_input(3);p['h'][1][4]='2'
        self.assertIn('contraction',construct('filtered-hpl',p)['reason'])

    def test_uncorrected_base_maps_fail_after_perturbation(self):
        p,_=three_term_input(3);D=add(matrix(p['d']),matrix(p['delta']));i=matrix(p['i'])
        q=matrix(self.packets[3]['transfer']['d_H'])
        self.assertNotEqual(mul(D,i),mul(i,q))

    def test_roos_nonzero_degree_minus_two_correction(self):
        r=roos_pilot();self.assertTrue(r['bridge_equal'])
        self.assertFalse(iszero(matrix(r['omitted_correction_defect'])))
        self.assertTrue(r['nonzero_degree_minus_two_correction'])

    def test_api_clamps_and_precision_limits(self):
        self.assertEqual(construct('filtered-three-term',{'precision':3})['status'],'constructed')
        for p in [{'precision':9},{'precision':True},{'precision':3,'formal_limit':True}]:
            self.assertEqual(construct('filtered-three-term',p)['status'],'rejected')
        self.assertEqual(construct('untyped-spc',{})['status'],'rejected')


if __name__=='__main__':unittest.main()
