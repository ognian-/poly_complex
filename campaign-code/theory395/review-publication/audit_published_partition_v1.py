"""Compare the actual published Theory395 successor partition; no authority writes."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json

ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'campaign-code/theory395'
OUT=BASE/'review-publication'
pins={}

def read(path, expected=None):
    p=Path(path)
    if not p.is_absolute():p=ROOT/p
    raw=p.read_bytes()
    observed={'path':str(p.relative_to(ROOT)),'bytes':len(raw),'sha256':sha256(raw).hexdigest()}
    if expected is not None:
        assert all(observed[k]==expected[k] for k in ['bytes','sha256']),str(p)
    pins[observed['path']]=observed
    return json.loads(raw)

def pinned(ref):return read(ref['path'],ref)
def source_pin(path):
    raw=path.read_bytes()
    return {'path':str(path.relative_to(ROOT)),'bytes':len(raw),'sha256':sha256(raw).hexdigest()}

opening=read(BASE/'execution-scope-v1.json')
versions=read(BASE/'root/input-versions-v1.json')
conservation=read(BASE/'root/continuity-conservation-v1.json')
successor=pinned(conservation['successor'])
old_lifecycle=pinned(opening['local_debt_lifecycle'])
current_lifecycle=pinned(versions['inputs']['local_debt_lifecycle'])
old_view=pinned(opening['operative_binding_view'])
actual_view=pinned(conservation['operative_view'])
local=read(BASE/'root/local-binding-completion-v1.json')
review=read(OUT/'local-binding-review-v1.json')
residual=pinned(versions['inputs']['residual_decisions'])

implementation=BASE/'closure-prep/finish_campaign_v5.py'
spec=importlib.util.spec_from_file_location('theory395_published_partition_gate',implementation)
gate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)
partition=gate.exact_partition(old_lifecycle,current_lifecycle,old_view,
                               actual_view,local,review,residual)
assert gate.APPLY is False and gate.PLANNED=={}
assert partition=={'parents':63,'facets':556,'bindings':2290,
                  'completed_inputs':94,'new_whole_binding_closures':0}
assert successor['operative_binding_view']==conservation['operative_view']
assert successor['local_debt_lifecycle']==versions['inputs']['local_debt_lifecycle']
assert successor['successor_campaign']==396
assert successor['successor_opened'] is False and successor['goal_complete'] is False
assert conservation['status']=='PASS'
for key in ['parents','facets','bindings']:
    assert conservation['inherited_'+key]==partition[key]
assert conservation['successor_facets']==partition['facets']
assert conservation['successor_bindings']==partition['bindings']
assert conservation['completed_local_bindings']==partition['completed_inputs']
assert conservation['inherited_contexts']==conservation['successor_contexts']==5307
assert conservation['new_pending_records']==0
parent_ids={p for p,_ in actual_view['all_historical_pairs']}
assert {q['commitment_id']for q in successor['questions']}==parent_ids

report={
    'schema':'Theory395IndependentPublishedPartitionReview-v1',
    'status':'PASS', 'automatic_promotions':0,
    'actual_published_successor_view_reviewed':True,
    'exact_partition_function_executed':True,
    'partition':partition,
    'completed_prefix_exactly_preserved':True,
    'historical_pair_order_and_content_exactly_preserved':True,
    'operative_pairs_exactly_preserved':True,
    'published_scope_and_conservation_pins_agree':True,
    'residuals_exclude_completed_bindings':True,
    'historical_context_count':5307,
    'new_pending_records':0,
    'broad_parent_closures':0,
    'independent_binding_experiment_claims':0,
    'successor_campaign':396,
    'successor_opened':False,
    'goal_complete':False,
    'authority':'Independent exact publication-contract comparison of actual files. No claim that 2290 binding investigations are independent proofs, no new mathematical promotion, and no clean campaign/goal completion claim.',
    'reviewed_inputs':list(pins.values()),
    'exact_partition_implementation':source_pin(implementation),
    'audit_implementation':source_pin(Path(__file__)),
    'authority_file_writes':0,
}
raw=json.dumps(report,sort_keys=True,indent=2)+'\n'
target=OUT/'published-partition-review-v1.json'
if target.exists():assert target.read_text()==raw
else:target.write_text(raw)
print(json.dumps({'status':'PASS','partition':partition,'reviewed_pins':len(pins),'review':str(target.relative_to(ROOT))},indent=2))
