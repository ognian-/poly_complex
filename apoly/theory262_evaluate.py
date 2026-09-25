"""Frozen supplied-object execution, then explicit main key adjudication."""
import json
from collections import Counter
from fractions import Fraction
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory262_search import engine
from theory260_planner import prof
from theory260_equipment import coend_compose
from theory262_equipment import right_internal_hom,search_transformation

def load(p):return json.loads((ROOT/p).read_text())
def at(v,path):
    for k in path:v=v[k]
    return v

def freeze_v2():
    old=load('theory262-search-freeze.json');new={p:file_sha(ROOT/p) for p in old['pins']}
    changed=[p for p,h in old['pins'].items() if new[p]!=h]
    assert changed==['apoly/theory262_filtered.py'] or set(changed)=={'apoly/theory262_filtered.py'}
    r={**old,'schema':'Theory262SearchFreeze-v2','pins':new,'parent_freeze_sha256':file_sha(ROOT/'theory262-search-freeze.json'),
      'post_freeze_change':'Only lossless history expansion traversal made iterative, preventing Python recursion failure. It is not called by target search; interface/strategy and mathematical compiler unchanged.',
      'heldout_questions_already_authored':True,'fresh_independent_strategy_holdout':False,
      'change_evidence':{'path':'theory262-filtered-v2.json','sha256':file_sha(ROOT/'theory262-filtered-v2.json')}}
    install('theory262-search-freeze-v2.json',json_data(r))

def run():
    f=load('theory262-search-freeze-v2.json')
    assert all(file_sha(ROOT/p)==h for p,h in f['pins'].items())
    rows=[];comparisons=[]
    for q in load('theory262-heldout-questions.json')['questions']:
        e=engine(q['given'])
        if q.get('execution')=='translate':
            r=e.translate(q.get('question',q.get('text')));r['checker_calls']=0
        else:
            goal=e.bind(q['interface'],q['names'])
            r=e.search(goal,reviewer='Theory262 main',evidence='independent named instance '+q['id'],checker_budget=3)
        rows.append({'id':q['id'],'family':q['family'],'result':r})
        if q.get('comparison_interface'):
            goal=e.bind(q['comparison_interface'],q['names'])
            forward=e.search(goal,reviewer='Theory262 main',evidence='paired identical occurrence comparison',checker_budget=3)
            # Equal combined candidate-function cap, not merely equal calls
            # to a wrapper with differently sized internal budgets.
            given={r['id']:r['value'] for r in q['given']};H,Z,X=[prof(given[n]) for n in q['names']]
            cap=10;back=right_internal_hom(H,Z,cap);used=back['candidates_tested']
            if back['status']=='constructed':
                b=search_transformation(X,back['witness'].profunctor,cap-used)
                bstat=b['status'];used+=b['candidates_tested']
            else:bstat='budget_stop'
            direct=search_transformation(coend_compose(X,H).profunctor,Z,cap)
            comparisons.append({'id':q['id'],'forward_wrapper':forward,
              'equal_function_candidate_cap':cap,'backward_status':bstat,'forward_status':direct['status'],
              'backward_candidates':used,'forward_candidates':direct['candidates_tested'],
              'cost_scope':'complete candidate function tables; does not equalize construction/serialization or CPU cost'})
    install('theory262-heldout-runs.json',json_data({'schema':'Theory262Runs-v1','results':rows,'comparisons':comparisons,
      'pins':{p:file_sha(ROOT/p) for p in ('theory262-search-freeze-v2.json','theory262-heldout-questions.json')},'automatic_promotions':0}))

def adjudicate():
    runs=load('theory262-heldout-runs.json');key=load('theory262-heldout-key.json');answers={a['id']:a for a in key['answers']}
    decisions=[];trajectories=[]
    for row in runs['results']:
        a=answers[row['id']];r=row['result'];checks=[]
        checks.append({'check':'scoped status','passed':r['status']==a['expected_status']})
        for c in a['checks']:
            value=at(r,c['path'])
            if c['kind']=='path_equals':passed=value==c['equals']
            elif c['kind']=='all_true':passed=bool(value) and all(value.values())
            elif c['kind']=='poly_entry':
                term=next(v for v in value['coefficients'] if v['t']==c['t'] and v['shift']==c['shift'])
                passed=Fraction(term['matrix'][c['row']][c['col']])==Fraction(c['equals'])
            else:raise ValueError(c['kind'])
            checks.append({'check':c,'passed':passed})
        if r.get('certificate'):
            ids=[x['object_id'] for x in r['certificate']['input_bindings']] if isinstance(r['certificate']['input_bindings'],list) else None
            # The requested goal is already independently supplied to execute;
            # record exact bindings rather than assuming equal tables identify occurrences.
            checks.append({'check':'expression belongs to requested alternatives',
                           'passed':r['certificate']['expression'] in r['goal']['alternatives']})
        assert all(c['passed'] for c in checks),(row['id'],checks)
        decisions.append({'id':row['id'],'status':r['status'],'proof':a['proof'],'checks':checks,'main_adjudicated':True})
        trajectories.append({'question':row['id'],'family':row['family'],'goal':r.get('goal'),
          'events':r.get('events',[]),'disposition':r['status'],'partial_constructions':r.get('partial_constructions',{}),
          'question_source_sha256':file_sha(ROOT/'theory262-heldout-questions.json'),'automatic_promotions':0})
    install('theory262-search-adjudication.json',json_data({'schema':'Theory262MainAdjudication-v1','decisions':decisions,
      'counts':dict(Counter(d['status'] for d in decisions)),'all_scoped_dispositions_pass':True,
      'comparisons':[{k:v for k,v in c.items() if k!='forward_wrapper'} for c in runs['comparisons']],
      'automatic_promotions':0,'proof_authority':'receiver-local arguments and exact witnesses, not agreement with answer labels'}))
    install('adjudication/theory262/policy-trajectories-v1.jsonl',(''.join(json.dumps(t,sort_keys=True)+'\n' for t in trajectories)).encode())
    install('theory262-policy-readiness.json',json_data({'schema':'Theory262PolicyReadiness-v1','questions':len(trajectories),
      'paired_mechanism_families':6,'additional_abstention_and_typing_controls':2,
      'effective_independent_samples':'not estimated; paired instances are not independent',
      'known_lineage_exposure':True,'whole_lineage_holdout':False,'post_strategy_instance_authorship':True,
      'post_freeze_ancillary_robustness_fix':True,'trained_models':0,'RL_ready':False,'weights_written':False,
      'automatic_promotions':0,'reopening':'broader independent whole-lineage tasks; action rewards distinguishing comparison/equivalence and internal construction cost'}))
    print({d['id']:d['status'] for d in decisions});print(runs['comparisons'][0]['backward_candidates'],runs['comparisons'][1]['backward_candidates'])

if __name__=='__main__':
    import sys
    {'freeze':freeze_v2,'run':run,'adjudicate':adjudicate}[sys.argv[1]]()
