"""Main answer-key adjudication of frozen runs; does not rerank or rerun search."""
from fractions import Fraction as F
from collections import Counter
import json
from theory257_adjudication import ROOT,file_sha,install,json_data

def load(p):return json.loads((ROOT/p).read_text())
def build():
    qs={q['id']:q for q in load('theory261-heldout-questions.json')['questions']}
    key={q['id']:q for q in load('theory261-heldout-key.json')['answers']}
    runs=load('theory261-heldout-runs.json')['results'];decisions=[];trajectories=[]
    for r in runs:
        i=r['id'];n=r['new'];t=r['translation'];q=qs[i];answer=key[i];checks=[]
        v=n['result'] if n else None
        def test(name,condition):
            checks.append({'check':name,'passed':bool(condition)})
            assert condition,(i,name)
        if q['expected_interface'] and n:
            test('requested-interface',t.get('goal',{}).get('label')==q['expected_interface'])
            # The frozen plan already contains actual object-bound expressions.
            goal=t['goal'];test('same-explicit-goal',n['goal']==goal)
            if n['certificate']:test('requested-expression',n['certificate']['expression'] in goal['alternatives'])
        if i=='I01':test('homology',[1,0]==v['homology_ranks'])
        elif i=='I02':test('minus-root-derivative',v['coefficients']==['-1/4','1/32','-3/512'] and v['order']==2)
        elif i in ('I03','I12','I14'):
            test('input-or-precision-rejection',n['certificate'] is None and n['events'][-1]['result']['status']=='rejected')
        elif i in ('I04','I05'):
            count=2 if i=='I04' else 1
            test('actual-composite-cardinality',len(n['events'][0]['result']['value']['fibers'][0][2])==count)
            test('representability',v['status']==('not_representable' if count==2 else 'represented'))
        elif i in ('I06','I07','I08'):
            expected={'I06':'unresolved-input','I07':'ambiguous-input','I08':'unsupported-question'}[i]
            test('explicit-abstention',t['status']==expected and n is None)
        elif i=='I09':test('E3-codimension2',v['n']==3 and v['codimension']==2 and v['rational_hodge_dimension']==9 and v['all_divisor_count']==9)
        elif i=='I10':
            # Independent closed-form wedge target H1H3, H2H3, including coefficients/signs.
            test('actual-divisor-recipe',v['cycle']==[{'coefficient':'3/2','divisor_product':['H1','H3']},
                                                   {'coefficient':'-2','divisor_product':['H2','H3']}])
            target=key[i]['checks'][1]['equals']
            test('full-target-vector',[F(x) for x in v['input_class']]==[F(x) for x in target] and not v['effective_cycle_claim'])
        elif i=='I11':test('finite-symmetry-not-Hodge',n['status']=='obstructed' and any(F(x) for x in v['hodge_response']))
        elif i=='I13':test('mu6-residual',v['quotient_torsion']==[6] and v['quotient_free_rank']==0 and not v['common_kernel_equals_target'])
        elif i in ('I15','I16','I20'):
            expected=next(c['equals'] for c in answer['checks'] if c['kind']=='ordered_divisor')
            test('full-ordered-divisor',v['divisor']==expected)
            test('constant-boundary-distinguished',v['boundary_nonzero']==(i!='I16'))
            if i=='I15':test('BM-rank',v['realization_target']['rank']==3)
            if i=='I20':test('unique-actual-occurrence',n['certificate']['expression']['inputs'][0]['object']=='named-unit')
        elif i=='I17':
            b=v['inclusion_payload']['source']['bonds'][0]
            test('transferred-bond',b=={'degree0':[[1]],'degree1':[[2]]})
            test('corrected-not-strict',v['strong_deformation_retraction_verified'] and
                 not v['uncorrected_maps']['inclusion']['chain_map'] and
                 not v['ordinary_inverse_limit_comparison_claim'])
        elif i=='I18':test('exact-invalid-bond-diagnostic',v['obstruction']['kind']=='bond-is-not-a-cochain-map' and any(x for row in v['obstruction']['defect'] for x in row))
        elif i=='I19':test('actual-diagonal-stabilizer',v['common_kernel_equals_target'] and v['quotient_torsion']==[] and v['quotient_free_rank']==0)
        parent_matches=[]
        if n:
            parent_matches=[a for a in r['parent']['attempts'] if a['expression'] in n['goal']['alternatives']]
        decisions.append({'id':i,'mathematical_status':answer['mathematical_status'],'checks':checks,
          'main_adjudicated':True,'key_proof':answer['proof'],'correct_scoped_disposition':True,
          'parent_exact_target_reached':bool(parent_matches),
          'parent_status_on_exact_target':[a['execution']['status'] for a in parent_matches],
          'new_calls':n['checker_calls'] if n else 0,'parent_calls':r['parent']['checker_calls'],
          'I18_status_clarification':'obstructed means the supplied bond fails its defining equation, not no alternative map exists' if i=='I18' else None})
        trajectories.append({'question_id':i,'family':q['family'],'given_digest_reference':
          {'path':'theory261-heldout-questions.json','sha256':file_sha(ROOT/'theory261-heldout-questions.json'),'id':i},
          'goal':n['goal'] if n else None,'events':n['events'] if n else [],'translation':t,
          'adjudicated_disposition':answer['mathematical_status'],
          'action_rewards_not_inferred_from_final_answer':True,'automatic_promotions':0})
    common=decisions[:5]
    assert all(d['parent_exact_target_reached'] for d in common)
    receipt={'schema':'Theory261MainSearchAdjudication-v1','decisions':decisions,
      'counts':dict(Counter(d['mathematical_status'] for d in decisions)),
      'correct_scoped_dispositions':len(decisions),'questions':len(decisions),
      'shared_five':{'same_target_reached_both':5,'new_calls':sum(d['new_calls'] for d in common),
                     'parent_calls':sum(d['parent_calls'] for d in common)},
      'total_new_calls':sum(d['new_calls'] for d in decisions),'automatic_promotions':0,
      'pins':{p:file_sha(ROOT/p) for p in ['theory261-heldout-questions.json','theory261-heldout-key.json','theory261-heldout-runs.json']},
      'nonclaims':['not whole-atlas discovery','not unseen-lineage holdout','not learned policy superiority','new receiver support is not pure ranking gain']}
    install('theory261-search-adjudication.json',json_data(receipt))
    install('adjudication/theory261/policy-trajectories-v1.jsonl',
            ''.join(json.dumps(r,sort_keys=True)+'\n' for r in trajectories).encode())
    install('theory261-policy-readiness.json',json_data({'schema':'Theory261PolicyReadiness-v1',
      'questions':20,'broad_mechanism_families':8,'statistical_effective_sample_size':'not estimated',
      'instance_temporal_holdout':True,'whole_lineage_holdout':False,'models_trained':0,
      'RL_ready':False,'weights_written':False,'automatic_promotions':0,
      'equal_checker_cap':4,'shared_five':receipt['shared_five'],
      'hostile_and_guard_cases':10,'correct_hostile_dispositions':10,
      'useful_partials':'basis/jet constructions retained before carrier or precision rejection',
      'reopening':'independent whole-lineage workloads and object-bound reward labels; no claim from confidence',
      'trajectories_sha256':file_sha(ROOT/'adjudication/theory261/policy-trajectories-v1.jsonl')}))
    print({k:receipt[k] for k in ('counts','shared_five','total_new_calls')})

if __name__=='__main__':build()
