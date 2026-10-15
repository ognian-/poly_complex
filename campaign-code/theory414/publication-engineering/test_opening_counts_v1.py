from pathlib import Path
from hashlib import sha256
import copy,json,sys
sys.path.insert(0,str(Path(__file__).parent))
from opening_count_partition_v1 import derive
R=Path(__file__).resolve().parents[3]
D=Path(__file__).parent
cap=json.loads((D/'predecessor-input-pins-v1.json').read_text())
def read(ref):
 raw=(R/ref['path']).read_bytes();assert len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'];return json.loads(raw)
contexts=read(cap['roles']['complete_context_inventory'])['contexts']
scope=read(cap['roles']['complete_successor']);view=read(scope['operative_binding_view'])
actual=derive(contexts,view)
assert actual==dict(historical_bindings=2430,pending_bindings=2287,completed_bindings=143,pending_facets=560,historical_contexts=5353,active_contexts=5119,completed_contexts=234)
controls=[]
def reject(name,ctx,v):
 try:derive(ctx,v)
 except (ValueError,KeyError,TypeError):controls.append(dict(name=name,status='REJECTED'));return
 raise AssertionError(name)
v=copy.deepcopy(view);v['completed_local_pairs']=v['completed_local_pairs'][:-12];reject('drop_twelve_completed_bindings',contexts,v)
v=copy.deepcopy(view);v['operative_pairs'].append(v['completed_local_pairs'][-1]);reject('resurrect_completed_without_removal',contexts,v)
v=copy.deepcopy(view);v['operative_pairs'].append(v['operative_pairs'][0]);reject('duplicate_pending',contexts,v)
v=copy.deepcopy(view);v['completed_local_pairs'].append(v['completed_local_pairs'][0]);reject('duplicate_completed',contexts,v)
v=copy.deepcopy(view);v['all_historical_pairs']=v['all_historical_pairs'][:-1];reject('drop_historical_pair',contexts,v)
v=copy.deepcopy(view);v['operative_pairs'][0][0]=True;reject('boolean_pair_identifier',contexts,v)
ctx=copy.deepcopy(contexts);ctx[0]['facet_id']='invented_missing_binding';reject('invent_context_binding',ctx,view)
assert actual['active_contexts']!=5168 and actual['completed_contexts']!=185
out=dict(schema='Theory414OpeningCountTest-v1',status='PASS',actual=actual,positive_cases=1,hostile_cases=controls,
 stale413_opening_context_counts_rejected=True,root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
print(json.dumps(out,indent=2,sort_keys=True))
