from pathlib import Path
import sys,json,copy,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
sys.path.insert(0,str(ROOT/'campaign-code/theory385/analytic'))
import stein_native_draft_v1 as n
from theory261_search import ObjectRegistry,SearchEngine,GoalBinding,step,ref
d=json.loads((ROOT/'campaign-code/theory385/analytic/stein-positive-input-v1.json').read_text());d['source']['feature_count']=3
o=n.source_call([d['source']]);assert o['status']=='constructed'
checks=[]
try:ObjectRegistry([dict(id='forged',type='RetainedOriginalU2ThorinPair385',value=o['value'])],extra_raw_types=n.RAW_TYPES)
except Exception as e:checks.append(dict(test='raw-intermediate-injection',rejected=True,reason=str(e)))
else:raise AssertionError('raw intermediate admitted')
bad=copy.deepcopy(o['value']);bad['producer']['right_history'].append('forged');r=n.observer_call([bad]);assert r['status']=='rejected';checks.append(dict(test='history-edit-with-stale-digest',rejected=True,reason=r['value']['reason']))
bad=copy.deepcopy(d['source']);bad['producer']['observers']=['2'];r=n.source_call([bad]);assert r['status']=='rejected';checks.append(dict(test='changed-producer-observer-role',rejected=True,reason=r['value']['reason']))
engine=SearchEngine(ObjectRegistry([dict(id='source',type='DeclaredTwoLegProductBits385',value=d['source'])],extra_raw_types=n.RAW_TYPES),extra_rules=n.RULES,extra_interfaces=n.INTERFACES)
goal=GoalBinding('GrowingBoundedOriginalSteinKernel385',(step(n.RULES[1].name,step(n.RULES[0].name,ref('source'))),),('constructed',),'independent budget boundary')
r=engine.search(goal,reviewer='independent analytic reviewer',evidence='runtime boundary audit',checker_budget=1,max_steps=2,max_nodes=8,max_candidates=1)
assert r['status']=='budget-stop' and len(r['partial_constructions'])==1
checks.append(dict(test='one-checker-budget',status=r['status'],checker_calls=r['checker_calls'],retained_partial_count=1))
changed=json.loads((P/'stein-changed-output-v1.json').read_text())['actual_planner_execution']
assert changed['checker_calls']==2 and changed['status']=='constructed'
value=changed['certificate']['result']['value'];assert len(value['kernel'])==5 and value['infinite_kernel_uniform_tail']=='1/32'
assert value['retained_histories']['left']==o['value']['producer']['left_history'] and value['retained_histories']['right']==o['value']['producer']['right_history']
checks.append(dict(test='public-changed-two-rule-composition',status='constructed',checker_calls=2,features=5,retained_histories_equal_producer=True))
out=dict(schema='Theory385AnalyticIndependentRuntimeBoundary-v1',checks=checks,
    recommended_admission='Optional separately declared two-rule compositional pilot with this trusted callback and verified dependency closure; no global default native installation inferred.',
    external_premise='Product-fair-bit law on named disjoint coordinates; syntax and identifiers do not certify physical independence.',
    integrity_boundary='retained_digest detects unintended mutation; it is not a signature or mathematical source-law certificate. Intermediate authenticity comes from trusted typed rule execution.',
    actual_search_space='one explicit nested AST, two checkers, at most eight nodes; not unrestricted automatic composition discovery',
    dependency_boundary='Draft run() passes only its own file pin to SearchEngine. Public pilot must verify the full532 repository-dependency manifest plus admitted wrapper/config pins before execution.',
    automatic_promotions=0,installed_native_rules_by_reviewer=0)
(P/'runtime-boundary-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent runtime boundaries')
