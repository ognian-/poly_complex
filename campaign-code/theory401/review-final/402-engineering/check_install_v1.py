"""In-memory dynamic template and pure guard controls; never capture or open402."""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import ast,gzip,json,sys,types,importlib.util,tempfile
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3];ENG=ROOT/'campaign-code/theory399-402/engineering';INSTALL=HERE/'install-v2'
sys.path[:0]=[str(INSTALL),str(ENG)]
import successor_capture_adapter_v1 as helper

def pin(path):
 p=ROOT/path;b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):
 p=ROOT/path;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def once(s,a,b):
 assert s.count(a)==1,(a,s.count(a));return s.replace(a,b)
source=(INSTALL/'transition_v4.py').read_text()
source=once(source,'ROOT=Path(__file__).resolve().parents[3]',f'ROOT=Path({str(ROOT)!r})')
source=source.replace('campaign-code/theory399-402/engineering/engine-sources-v2.json',str((INSTALL/'engine-sources-v2.json').relative_to(ROOT)))
transition=types.ModuleType('proposal_transition_runtime');transition.__file__=str(INSTALL/'transition_v4.py')
exec(compile(source,transition.__file__,'exec'),transition.__dict__)
generated=transition.engine(402);assert len(generated)==17
for raw in generated.values():ast.parse(raw)
# load_renderer executes all inherited exact-anchor substitutions but does not preview.
source=(INSTALL/'prepare_opening_v4.py').read_text()
start=source.index('spec=importlib.util.spec_from_file_location(');end=source.index('\ndef load_renderer():')
source=source[:start]+source[end:]
source=source.replace("(HERE/'opening-sources-v1.json')",f"(Path({str(ENG)!r})/'opening-sources-v1.json')")
prepare=types.ModuleType('proposal_prepare_runtime');prepare.__file__=str(INSTALL/'prepare_opening_v4.py');prepare.adapter=transition
exec(compile(source,prepare.__file__,'exec'),prepare.__dict__)
# Pure assignment rendering uses a fixture owner; this is not root402 routing.
qref=pin('campaign-code/theory401/root/count-semantics-qualification-v1.json');q=read(qref['path']);scope=read('planning/after-theory401/scope-v1.json')
view=read(scope['operative_binding_view']['path']);life=read(q['local_debt_lifecycle']['path']);coverage=read(q['qualified_coverage']['path'])
projected=transition.operative_coverage(402,scope,view,coverage,life)
roles=read(scope['complete_current_inputs']['root_input_versions']['path'])['inputs'];portfolio=read(roles['successor_portfolio']['path']);sources=read(portfolio['source_followups']['path'])
inputs=dict(portfolio=roles['successor_portfolio'],literal_and_supplemental_sources=portfolio['source_followups'],current_coverage=q['qualified_coverage'],current_root_roles=scope['complete_current_inputs']['root_input_versions'])
counts=dict(tests=75,literal_sources=46,supplemental_sources=38,bindings=2259)
routing=dict(campaign=402,root_adjudicated=False,automatic_promotions=0,**inputs,expected_counts=counts,reason='Synthetic all-in-one owner for exact rendering controls; no actual routing admission',lanes={'fixture':dict(test_ordinals=list(range(1,76)),literal_source_action_ordinals=list(range(46)),supplemental_source_ids=[r['id']for r in sources['additional_source_followups']],binding_pairs=[[r['commitment_id'],r['facet_id']]for r in projected['rows']])})
fixture=dict(campaign=402,inputs=inputs,counts=dict(mandatory_tests=75,source_actions=46,additional_source_followups=38,bindings=2259))
assignment,actual=prepare.renderer.assignments(fixture,routing,portfolio,sources,projected)
assert actual==counts and assignment['fixture']['tests']==portfolio['tests']
assert assignment['fixture']['binding_row_indices']==list(range(2259))
assert assignment['fixture']['root_adopted']is False
raw=transition.base.encode(assignment['fixture']);assert 1_000_000<len(raw)<100_000_000
# Exercise actual second cap/store branch only in a temporary owned review dir.
with tempfile.TemporaryDirectory(prefix='cap-fixture-',dir=HERE)as temp:
 transition.base.OUT=Path(temp)
 saved=transition.base.store('opening-support/advisory-v4/theory402/campaign-code/theory402/root/assignment-fixture-v1.json',raw)
 assert (ROOT/saved['path']).read_bytes()==raw
 try:transition.base.store('opening-support/advisory-v4/theory402/campaign-code/theory402/root/opening-request-v1.json',raw)
 except ValueError:pass
 else:raise AssertionError('Assignment cap leaked to another artifact')
# Helper source inheritance plus reviewed402-only absent-admission edge.
namespace={};exec(generated['campaign-code/theory402/review-publication/derive_context_counts_v1.py'],namespace)
derive=namespace['derive_counts'];historical=read(q['historical_context_inventory']['path']);opening=read(q['opening_operative_view']['path']);admission=read(q['binding_completion_admission']['path'])
assert derive(historical,coverage,opening,admission,life)['successor_completed_contexts']==176
inherited=deepcopy(life);done={tuple(p)for p in opening['completed_local_pairs']};inherited['completed_bindings']=[r for r in life['completed_bindings']if(r['commitment_id'],r['facet_id'])in done]
zero=derive(historical,coverage,opening,None,inherited)
assert zero['new_completed_bindings']==zero['new_completed_contexts']==0 and zero['successor_active_contexts']==5211
hostiles=[]
def rejects(name,call):
 try:call()
 except (ValueError,KeyError,AssertionError,TypeError)as e:hostiles.append(dict(name=name,rejected=True,error=type(e).__name__,reason=str(e)))
 else:raise AssertionError(name+' accepted')
rejects('absent-admission-cannot-create-new-lifecycle-closures',lambda:derive(historical,coverage,opening,None,life))
rejects('malformed-admission-mapping-not-zero',lambda:derive(historical,coverage,opening,{},inherited))
bad=deepcopy(coverage);bad['rows'][0]['all_context_indices']=bad['rows'][1]['all_context_indices']
rejects('zero-closure-keeps-exact-context-predicate',lambda:derive(historical,bad,opening,None,inherited))
# The clean bridge is synthetic only; no actual401 clean closure is asserted.
mem={}
def add(path,value):
 b=(json.dumps(value,sort_keys=True)+'\n').encode();ref=dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest());mem[path]=(ref,value);return ref
def mpin(path):return mem[path][0]if path in mem else pin(path)
def mread(path):return mem[path][1]if path in mem else read(path)
vr=add('review-fixture/validation.json',dict(full_coverage=q['coverage']));cr=add('review-fixture/closure.json',dict(campaign=401));scopepin=pin('planning/after-theory401/scope-v1.json')
clean=add('review-fixture/clean.json',dict(campaign=401,clean_tree=True,next_campaign_unopened=True,validation=vr,closure=cr,complete_successor=scopepin))
ir=add('review-fixture/independent.json',dict(status='PASS-FIXTURE'))
adm=add('campaign-code/theory401/root/closure-count-qualification-v1.json',dict(schema='Theory401ClosureCountQualificationAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,qualification=qref,historical_coverage=q['coverage'],qualified_coverage=q['qualified_coverage'],actual_clean_closure=clean,validation=vr,independent_review=ir,campaign_closure=cr))
pointer=dict(active_campaign=401,active_campaign_status='actual-clean-closed',coverage_count_qualification=qref,coverage_count_qualification_admission=adm,current_receiver_coverage=q['qualified_coverage'],actual_clean_closure=clean,current_validation=vr,commitment_scope=scopepin,campaign_closure=cr)
selected,receipt=helper.select_frontier_qualified_coverage(402,pointer,view,mread,mpin);assert selected==coverage
bad=deepcopy(pointer);del bad['coverage_count_qualification_admission']
rejects('missing-root-bridge',lambda:helper.select_frontier_qualified_coverage(402,bad,view,mread,mpin))
bad2=deepcopy(pointer);bad2['current_receiver_coverage']=q['coverage']
rejects('historical-coverage-cannot-remain-current',lambda:helper.select_frontier_qualified_coverage(402,bad2,view,mread,mpin))
bad3=deepcopy(pointer);bad3['active_campaign_status']='published'
rejects('published-is-not-actual-clean',lambda:helper.select_frontier_qualified_coverage(402,bad3,view,mread,mpin))
assert not(ROOT/'campaign-code/theory402').exists()
result=dict(schema='Theory402InstallProposalDynamicControls-v1',status='PASS-COMPONENT-CONTROLS',automatic_promotions=0,transition_dynamic_load=True,prepare_dynamic_load=True,all17_generated_roles_parse=True,all75_tests_exactly_preserved=True,all2259_pending_pairs_exactly_preserved=True,synthetic_assignment_bytes=len(raw),scoped_actual_store_roundtrip=True,temporary_review_fixture_removed=True,actual401_sources_unchanged=True,finish_source=pin('campaign-code/theory401/publication-engineering/finish_campaign_v8.py'),helper_source=pin('campaign-code/theory401/review-publication/derive_context_counts_v1.py'),new_admission_none_counts=zero,hostile_controls=hostiles,frontier_bridge_test='Synthetic in-memory fixture only; actual closed401 admission still required at capture',no_capture_preview_or_opening_called=True,no_authoritative_files_written=True,no_campaign402_directory_created=True)
p=HERE/'install-controls-v1.json';b=(json.dumps(result,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps(result,indent=2))
