"""Read-only checks of proposed engineering helpers; outputs only beside this file."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import ast,gzip,importlib.util,json,sys
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
sys.path.insert(0,str(HERE))
from successor_adapter_proposal_v1 import replace_generated_publication_roles,REPLACEMENTS,ADDITIONAL_ROLES,check_opening_artifact
from successor_adapter_proposal_v2 import select_qualified_coverage
ENG=ROOT/'campaign-code/theory399-402/engineering'
sys.path.insert(0,str(ENG))
spec=importlib.util.spec_from_file_location('reviewed_transition',ENG/'transition_v3.py')
transition=importlib.util.module_from_spec(spec);spec.loader.exec_module(transition)
def pin(path):
    p=ROOT/path;b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):
    p=ROOT/path;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def out(name,value):
    p=HERE/name;b=(json.dumps(value,indent=2,sort_keys=True)+'\n').encode()
    assert not p.exists()or p.read_bytes()==b
    p.write_bytes(b)
qpath='campaign-code/theory401/root/count-semantics-qualification-v1.json'
qref=pin(qpath);q=read(qpath)
scope=read('planning/after-theory401/scope-v1.json')
view=read(scope['operative_binding_view']['path']);life=read(q['local_debt_lifecycle']['path'])
qualified,qualification=select_qualified_coverage(qref,q['coverage'],view,read,pin)
original=read(q['coverage']['path'])
try:
    transition.operative_coverage(402,scope,view,original,life)
except ValueError as error: old_rejection=str(error)
else:raise AssertionError('Unqualified original context header unexpectedly accepted')
projection=transition.operative_coverage(402,scope,view,qualified,life)
assert projection['rows']==[r for r in original['rows']if not r['facet_closed']]
assert projection['active_contexts']==5131 and projection['completed_input_contexts']==176
roles=read(scope['complete_current_inputs']['root_input_versions']['path'])['inputs']
portfolio=read(roles['successor_portfolio']['path']);sources=read(portfolio['source_followups']['path'])
records=read(roles['selected_records']['path'])['records']
counts=transition.base.dynamic_counts(scope,view,projection,portfolio,sources,life,records)
assert counts['bindings']==2259 and counts['facets']==550 and counts['completed_inputs']==125
assert counts['source_actions']==46 and counts['additional_source_followups']==38
controls=[]
def reject(name,reader=read,ref=qref,incoming_view=view):
    try:select_qualified_coverage(ref,q['coverage'],incoming_view,reader,pin)
    except (ValueError,KeyError)as e:controls.append(dict(name=name,rejected=True,reason=str(e)))
    else:raise AssertionError(name+' was accepted')
badq=deepcopy(q);badq['completed_contexts']=125
reject('completed-bindings-cast-to-contexts',lambda p:badq if p==qpath else read(p))
badq2=deepcopy(q);badq2['root_adjudicated']=False
reject('unadjudicated-count-qualification',lambda p:badq2 if p==qpath else read(p))
changed=deepcopy(qualified);changed['rows'][0]['original_question']='changed literal'
reject('changed-qualified-literal-row',lambda p:changed if p==q['qualified_coverage']['path']else read(p))
badpin=dict(qref,sha256='0'*64);reject('changed-qualification-pin',ref=badpin)
badview=deepcopy(view);badview['operative_pairs']=badview['operative_pairs'][1:]
reject('dropped-pending-binding',incoming_view=badview)
previous_routing=read('campaign-code/theory401/root/routing-adjudication-v1.json')['test_ordinals']
sizes={}
for lane,ns in previous_routing.items():
    raw=transition.base.encode(dict(tests=[r for r in portfolio['tests']if r['ordinal']in ns]))
    sizes[lane]=len(raw)
    assert len(raw)>1_000_000
    assert check_opening_artifact(f'campaign-code/theory402/root/assignment-{lane}-v1.json',raw)==100_000_000
    try:check_opening_artifact('campaign-code/theory402/root/opening-request-v1.json',raw)
    except ValueError:pass
    else:raise AssertionError('Larger cap leaked to compact opening request')
legacy=transition.engine(402)
current_roles=set(REPLACEMENTS.values())|ADDITIONAL_ROLES
sources_by_role={role:(ROOT/'campaign-code/theory401'/role).read_text()for role in current_roles}
generated=replace_generated_publication_roles(legacy,sources_by_role)
for source in generated.values():ast.parse(source.decode())
assert len(legacy)==15 and len(generated)==17
assert not any('theory401/root/'in generated['campaign-code/theory402/'+role].decode()for role in current_roles)
role_plan=dict(schema='Theory402ProposedEngineRolePlan-v2',automatic_promotions=0,root_admission_required=True,
    current_source_overrides=[dict(destination_role=role,source_campaign=401,source=pin('campaign-code/theory401/'+role),already_storage_and_search_adapted=True)for role in sorted(current_roles)],
    removes=list(REPLACEMENTS),inherited_source_manifest=pin('campaign-code/theory399-402/engineering/engine-sources-v1.json'),
    generated_in_memory=[dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())for path,raw in sorted(generated.items())],
    generated_repository_files_written=0)
out('proposed-engine-role-plan-v2.json',role_plan)
result=dict(schema='Theory402OpeningEngineeringAssessmentControls-v2',status='PASS-PROPOSAL-CONTROLS',automatic_promotions=0,
    no_campaign402_files_created=True,no_capture_preview_or_opening_called=True,no_clean_closure_claim=True,
    actual_root_count_qualification=qref,coverage_selection=qualification,
    original_header_rejected=old_rejection,qualified_v2_row_equivalence=True,
    unchanged_transition_projection_passed=True,projected_counts=counts,
    projected_active_contexts=5131,projected_completed_contexts=176,
    hostile_controls=controls,
    assignment_test_payload_only_pretty_bytes=sizes,
    larger_assignment_cap=100_000_000,other_opening_artifact_cap=1_000_000,
    inheritance=dict(legacy_engine_roles=15,proposed_engine_roles=17,all_generated_sources_parse=True,generated_files_written=0),
    existing_successor_freeze=pin('planning/after-theory401/scope-v1.json'),
    source_and_discovery_inheritance='Exact source arrays and complete portfolio are pinned/copied, including46 literal actions,38 supplements,260 discovery groups and1357 consumer pairs. No new402 root routing has been chosen.')
out('assessment-controls-v2.json',result)
print(json.dumps(result,indent=2))
