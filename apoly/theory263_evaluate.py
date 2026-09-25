"""Execute post-freeze supplied instances, then main-adjudicate exact witnesses."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory263_search import engine

def load(p):return json.loads((ROOT/p).read_text())
def at(x,path):
    for k in path:x=x[k]
    return x

def run():
    freeze=load('theory263-search-freeze.json')
    assert all(file_sha(ROOT/p)==h for p,h in freeze['pins'].items())
    qs=load('theory263-heldout-questions.json')
    assert qs['strategy_freeze_sha256']==file_sha(ROOT/'theory263-search-freeze.json')
    rows=[]
    for q in qs['questions']:
        e=engine(q['given'])
        if q.get('execution')=='translate':
            r=e.translate(q['question']);r['checker_calls']=0
        else:
            r=e.search(e.bind(q['interface'],q['names']),reviewer='Theory263 main',
              evidence='independently supplied instance '+q['id'],checker_budget=q['checker_budget'])
        rows.append({'id':q['id'],'family':q['family'],'result':r})
        print(q['id'],r['status'],flush=True)
    install('theory263-heldout-runs.json',json_data({'schema':'Theory263Runs-v1','results':rows,
      'pins':{p:file_sha(ROOT/p) for p in ('theory263-search-freeze.json','theory263-heldout-questions.json',
        'theory263-heldout-key.json')},'automatic_promotions':0}))

def adjudicate():
    runs=load('theory263-heldout-runs.json');key=load('theory263-heldout-key.json')
    answers={a['id']:a for a in key['answers']};ds=[];trajectories=[]
    for row in runs['results']:
        a=answers[row['id']];r=row['result']
        checks=[{'check':'scoped status','passed':r['status']==a['expected_status']}]
        for c in a['checks']:
            val=at(r,c['path'])
            passed=(val==c['equals']) if c['kind']=='path_equals' else bool(val) and all(val.values())
            checks.append({'check':c,'passed':passed})
        if r.get('certificate'):
            checks.append({'check':'requested expression','passed':r['certificate']['expression'] in r['goal']['alternatives']})
            ids=list(r['certificate']['input_bindings'])
            checks.append({'check':'requested occurrences','passed':ids==a['requested_occurrences']})
        assert all(c['passed'] for c in checks),(row['id'],checks)
        ds.append({'id':row['id'],'status':r['status'],'proof':a['proof'],'checks':checks,
          'main_adjudicated':True,'authority':'receiver-local proof and exact witness; key agreement alone is not proof'})
        trajectories.append({'question':row['id'],'family':row['family'],'goal':r.get('goal'),
          'events':r.get('events',[]),'disposition':r['status'],'partial_constructions':r.get('partial_constructions',{}),
          'question_sha256':file_sha(ROOT/'theory263-heldout-questions.json'),'automatic_promotions':0})
    install('theory263-search-adjudication.json',json_data({'schema':'Theory263MainSearchAdjudication-v1',
      'decisions':ds,'counts':dict(Counter(d['status'] for d in ds)),'all_scoped_dispositions_pass':True,
      'comparison':{'equal_candidate_cap':3,'forward_case':'R01','backward_case':'R02','reopen_cap4':'R03',
        'scope':'full function tables only, not CPU, allocation, constraints or serialization'},
      'automatic_promotions':0}))
    install('adjudication/theory263/policy-trajectories-v1.jsonl',
      ''.join(json.dumps(t,sort_keys=True)+'\n' for t in trajectories).encode())
    install('theory263-policy-readiness.json',json_data({'schema':'Theory263PolicyReadiness-v1',
      'questions':len(trajectories),'correlation_groups':key['exposure']['correlation_groups'],
      'effective_independent_samples':'not estimated; four principal mechanisms and correlated hostile variants',
      'temporal_holdout':'instances authored after frozen strategy; known source and lineage exposure',
      'whole_lineage_holdout':False,'equal_checker_budget':2,'equal_candidate_comparison_cap':3,
      'hostile_outcomes':{d['id']:d['status'] for d in ds if d['status']!='constructed'},
      'trained_models':0,'RL_ready':False,'weights_written':False,'automatic_promotions':0,
      'reason':'insufficient independent action families for leakage-resistant learned-policy claims',
      'reopening':'new independent whole-lineage construction tasks with explicit action and internal-cost rewards'}))
    print(dict(Counter(d['status'] for d in ds)))

if __name__=='__main__':
    import sys
    {'run':run,'adjudicate':adjudicate}[sys.argv[1]]()
