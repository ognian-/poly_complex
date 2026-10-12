from pathlib import Path
import sys,json,copy,hashlib,time
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(P))
import stein_native_draft_v1 as n
from theory261_search import ObjectRegistry,SearchEngine,GoalBinding,ref,step

def dump(name,x):(P/name).write_text(json.dumps(x,indent=2)+'\n')
d=json.load(open(P/'stein-positive-input-v1.json'));source=d['source'];r=n.run(d);dump('stein-positive-output-v1.json',r);assert r['status']=='constructed';print('valid nested2',flush=True)
x=copy.deepcopy(d);x['source']['feature_count']=8;r=n.run(x);dump('stein-changed-output-v1.json',r);assert r['status']=='constructed';print('changed nested2',flush=True)
x=copy.deepcopy(d);x['source']['right_family']='left';r=n.run(x);dump('stein-hostile-output-v1.json',r);assert r['status']=='no-certificate';checks=[dict(test='shared-family',rejected=True,checker_calls=r['actual_planner_execution']['checker_calls'])]
produced=n.source_call([source]);assert produced['status']=='constructed'
try:ObjectRegistry([dict(id='forged-intermediate',type='RetainedOriginalU2ThorinPair385',value=produced['value'])],extra_raw_types=n.RAW_TYPES)
except Exception as e:checks.append(dict(test='raw-intermediate-injection',rejected=True,reason=str(e)))
else:raise AssertionError('raw injection accepted')
x=copy.deepcopy(produced['value']);x['producer']['left_history']=['accept','forged-retained-history'];r=n.observer_call([x]);assert r['status']=='rejected';checks.append(dict(test='mismatched-retained-history',rejected=True,output=r))
x=copy.deepcopy(d);x['source']['producer']['bits']=True;r=n.run(x);assert r['status']=='no-certificate';checks.append(dict(test='failed-malformed-producer',rejected=True,checker_calls=r['actual_planner_execution']['checker_calls'],output=r))
original_producer=n.producer
try:
 n.producer=lambda _:dict(status='rejected',reason='deliberate structured producer rejection')
 r=n.run(d);assert r['status']=='no-certificate' and not r['actual_planner_execution']['partial_constructions'];checks.append(dict(test='structured-rejected-producer',rejected=True,no_invalid_intermediate=True,output=r))
finally:n.producer=original_producer
x=copy.deepcopy(source);p=x['producer'];p['left_prefixes']=[[0,0,0] for _ in p['left_prefixes']];p['right_prefixes']=[[0,0,0] for _ in p['right_prefixes']];r=n.run(dict(schema='Theory385DraftComposition-v1',source=x));assert r['status']=='constructed';checks.append(dict(test='all-stopped-producer',constructed_with_unconditional_error=True,output=r))
eng=SearchEngine(ObjectRegistry([dict(id='declared-source',type='DeclaredTwoLegProductBits385',value=source)],extra_raw_types=n.RAW_TYPES),extra_rules=n.RULES,extra_interfaces=n.INTERFACES)
goal=GoalBinding('GrowingBoundedOriginalSteinKernel385',(step(n.RULES[1].name,step(n.RULES[0].name,ref('declared-source'))),),('constructed',),'one-checker-budget')
r=eng.search(goal,reviewer='advisory-native-draft-audit',evidence='explicit budget hostile',checker_budget=1,max_steps=2,max_nodes=8,max_candidates=1);assert r['status']=='budget-stop' and len(r['partial_constructions'])==1;checks.append(dict(test='one-checker-budget',budget_stop=True,output=r))
dump('native-composition-hostiles-v1.json',dict(checks=checks,raw_identifier_independence_certification=False,automatic_promotions=0));print('allhostiles',flush=True)
