"""Independent bounded current partition/closure contract check for Theory395."""
from pathlib import Path
from hashlib import sha256
import json

ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'campaign-code/theory395'
OUT=BASE/'review-publication'
checked={}

def pin(path):
    path=Path(path)
    if not path.is_absolute():path=ROOT/path
    raw=path.read_bytes()
    return {'path':str(path.relative_to(ROOT)), 'bytes':len(raw), 'sha256':sha256(raw).hexdigest()}

def load(path, expected=None):
    p=Path(path)
    if not p.is_absolute():p=ROOT/p
    raw=p.read_bytes()
    actual={'path':str(p.relative_to(ROOT)), 'bytes':len(raw), 'sha256':sha256(raw).hexdigest()}
    if expected is not None:
        assert all(actual[k]==expected[k] for k in ['bytes','sha256']),str(p)
    checked[actual['path']]=actual
    return json.loads(raw)

def pinned(ref):return load(ref['path'],ref)
def here(name):return load(BASE/name)
def pairs(rows):return [(r['commitment_id'],r['facet_id']) for r in rows]

scope=here('execution-scope-v1.json')
versions=here('root/input-versions-v1.json')
roles={k:pinned(v) for k,v in versions['inputs'].items()}
old_lifecycle=pinned(scope['local_debt_lifecycle'])
opening=pinned(scope['operative_binding_view'])
local=here('root/local-binding-completion-v1.json')
coverage=here('root/complete-receiver-coverage-v1.json')
advisory=here('continuity-review/advisory-packet-v3.json')
summary=pinned(advisory['summary'])
preservation=pinned(advisory['successor_preservation'])
validation=pinned(advisory['validation'])
parent_passes=pinned(advisory['current_parent_passes'])
assert pinned(advisory['root_selected'])==roles['selected_records']
lifecycle=roles['local_debt_lifecycle']
residual=roles['residual_decisions']
selected=roles['selected_records']

# The only mathematical-typing edit to selected v1 is the reviewed handedness.
v1=here('root/selected-records-input-v1.json')
v2=here('root/selected-records-input-v2.json')
for i,(a,b) in enumerate(zip(v1['records'],v2['records'])):
    if i!=4:assert a==b
    else:
        a=json.loads(json.dumps(a)); b=json.loads(json.dumps(b))
        assert a['guards'][1]=='Integral/right module versus field/left source assumptions remain explicit.'
        assert b['guards'][1]=="Integral LEFT module versus the source's field/left-module coefficient assumptions remain explicit."
        a['guards']=b['guards']
        assert b['evidence'][:len(a['evidence'])]==a['evidence']
        assert len(b['evidence'])==len(a['evidence'])+1
        a['evidence']=b['evidence']
        assert a==b
assert len(v1['records'])==len(v2['records'])==74
pub=here('root/publication-decisions-v2.json')
assert sum(r['total']for r in pub['effort_rows'])==352
assert sum(r['protected']for r in pub['effort_rows'])==142

old=old_lifecycle['completed_bindings']; now=lifecycle['completed_bindings']
assert now==old and len(now)==94
completed=set(pairs(now)); assert len(completed)==94
historical=[tuple(p) for p in opening['all_historical_pairs']]
operative=[tuple(p) for p in opening['operative_pairs']]
assert len(historical)==len(set(historical)) and len(operative)==len(set(operative))==2290
assert set(operative)==set(historical)-completed
assert set(map(tuple,opening['completed_local_pairs']))==completed
actual=pairs(coverage['rows'])
assert len(actual)==len(set(actual))==2290 and set(actual)==set(operative)
assert len({f for _,f in actual})==556
parents={p for p,_ in historical}
assert len(parents)==63 and parents==set(scope['carried_commitment_ids'])
assert {r['commitment_id']for r in lifecycle['parent_lifecycle']}==parents
assert {r['commitment_id']for r in parent_passes['parents']}==parents
assert lifecycle['adjudicated_by']=='root'
for key in ['all_broad_original_parents_pending','preserve_all_historical_contexts','operative_exclusions_are_exact_completed_bindings']:
    assert lifecycle[key] is True
assert lifecycle['new_exact_local_discharges']==[]
assert lifecycle['new_completed_scoped_clauses']==len(selected['records'])==74
assert local['completed_bindings']==local['record_ids']==[]
assert local['new_whole_binding_closures']==0 and local['full_parent_closed'] is False
assert local['root_adjudicated'] is True and local['adjudicated_by']=='root'
assert local['remaining_broader_questions_retained'] is True
assert local['old_completed_inputs']==local['new_completed_inputs']==94
assert local['prospective_binding_investigations']==2290
assert local['independent_binding_experiments']==0
for r in coverage['rows']:
    assert r['automatic_promotions']==0 and r['broader_parent_closed'] is False
    assert r['facet_closed'] is False and r['independent_experiment_per_binding'] is False
    assert r['adjudicated_by']=='root'
contexts={n for r in coverage['rows']for n in r['all_context_indices']}
assert len(contexts)==coverage['active_contexts']==5213
assert coverage['completed_input_contexts']==94
assert coverage['historical_contexts']==5213+94==5307
assert coverage['independent_binding_experiment_claims']==coverage['new_whole_binding_closures']==0
assert residual['root_adjudicated'] is True
touched=set()
for target in residual['residual_targets'].values():
    assert not target.get('full_parent_closed') and not target.get('new_pending_records')
    for key in ['existing_bindings','cross_line_guard_bindings']:
        touched.update(pairs(target.get(key,[])))
assert touched<=set(operative) and not touched&completed
for data in [versions,scope,opening,local,coverage,advisory,lifecycle,residual]:
    assert data['automatic_promotions']==0
assert summary['all_original_parents_pending'] is True
assert validation['whole_binding_closures']==0
assert preservation['new_completed_bindings']==[]
assert preservation['inherited_completed_count']==94

report={
    'schema':'Theory395IndependentLocalBindingReview-v1',
    'automatic_promotions':0,
    'recommendation':'PRESERVE-EXACT-COMPLETED-PREFIX',
    'bindings':[], 'record_ids':[], 'new_producers':[],
    'completed_prefix_exactly_preserved':True,
    'new_whole_binding_closures':0, 'broad_parent_closures':0,
    'do_not_rewrite_historical_record_or_contexts':True,
    'preserve_completed_binding_as_input_and_reopen_after_dependency_change':True,
    'old_completed_inputs':94, 'total_completed_inputs':94,
    'parents':63, 'facets':556, 'operative_bindings':2290,
    'historical_contexts':5307, 'completed_input_contexts':94,
    'new_scoped_results':74,
    'independent_binding_experiment_claims':0,
    'root_selected_v2_typing_correction_verified':True,
    'declared_paper_effort':{'protected':142,'total':352,'fraction':'71/176'},
    'current_partition_matches_opening_exactly':True,
    'all_proposed_residual_targets_remain_operative':True,
    'status':'PASS',
    'actual_published_successor_view_reviewed':False,
    'remaining_gate':'finish_campaign_v5.exact_partition must compare the actual published successor operative view with the pinned opening view. No future output was synthesized for this independent review.',
    'authority':'Independent bounded admission and exact partition review. Scoped results are reusable inputs, not whole-binding completions; counted binding investigations are not independent mathematical experiments.',
    'inputs':list(checked.values()),
    'implementation':pin(Path(__file__)),
}
OUT.mkdir(exist_ok=True)
target=OUT/'local-binding-review-v1.json'
raw=json.dumps(report,indent=2,sort_keys=True)+'\n'
if target.exists():assert target.read_text()==raw
else:target.write_text(raw)
print(json.dumps({'status':'PASS','parents':63,'facets':556,'bindings':2290,'completed_inputs':94,'input_pins':len(checked),'new_whole_binding_closures':0},indent=2))
