"""Pure hostile closure predicates; no campaign stage or repository mutation."""
from pathlib import Path
from hashlib import sha256
import copy,json
import finish_campaign_v3 as c
D=Path(__file__).resolve().parent;R=D.parents[2]
checks=[]
def passcheck(name,fn):fn();checks.append(dict(name=name,status='PASS'))
def reject(name,fn):
 try:fn()
 except(ValueError,KeyError,TypeError):checks.append(dict(name=name,status='PASS'));return
 raise AssertionError('Hostile accepted: '+name)
base=dict(campaign=389,successor_campaign=390,clean_tree=True,actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=True,baseline_is_ancestor=True,synthesis_is_ancestor=True,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0)
passcheck('actual clean documentary pushed state eligible but goal staysfalse',lambda: (lambda r: c.need(r['eligible_for_tool_goal_completion']and r['goal_complete']is False,'tool goal prematurely closed'))(c.final_state_assertions(base)))
for k,v in [('campaign',387),('successor_campaign',388),('clean_tree',False),('actual_clean_receipt_verified',False),('complete_successor_verified',False),('documentary_receipt_committed',False),('baseline_is_ancestor',False),('synthesis_is_ancestor',False),('head','x'*40),('upstream_head','b'*40),('remote_head','c'*40),('automatic_promotions',True)]:
 reject('reject final '+k,lambda k=k,v=v:c.final_state_assertions(dict(base,**{k:v})))
# Deliberately tiny different partition; verifies exactsets without assuming2290.
pair=dict(commitment_id='old-parent',facet_id='old-completed',evidence='frozen proof')
old=dict(automatic_promotions=0,completed_bindings=[pair]);life=dict(automatic_promotions=0,adjudicated_by='root',completed_bindings=[copy.deepcopy(pair)],all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True)
view=dict(automatic_promotions=0,all_historical_pairs=[['old-parent','old-completed'],['new-parent','new-question']],completed_local_pairs=[['old-parent','old-completed']],operative_pairs=[['new-parent','new-question']],historical_contexts_preserved=True,scoped_results_are_inputs=True,pending_record_ids=[])
local=dict(automatic_promotions=0,root_adjudicated=True,adjudicated_by='root',completed_bindings=[],record_ids=[],new_whole_binding_closures=0,full_parent_closed=False,remaining_broader_questions_retained=True,old_completed_inputs=1,new_completed_inputs=1,prospective_binding_investigations=1)
review=dict(automatic_promotions=0,recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',bindings=[],record_ids=[],new_producers=[],completed_prefix_exactly_preserved=True,new_whole_binding_closures=0,broad_parent_closures=0,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,old_completed_inputs=1,total_completed_inputs=1)
res=dict(automatic_promotions=0,root_adjudicated=True,residual_targets={'clause':dict(full_parent_closed=False,new_pending_records=[],existing_bindings=[dict(commitment_id='new-parent',facet_id='new-question')])})
args=[old,life,view,copy.deepcopy(view),local,review,res]
passcheck('different exact completed and operative partition accepted',lambda:c.exact_partition(*args))
mutations=[('changed completed evidence',1,lambda x:x['completed_bindings'][0].update(evidence='rewritten')),('duplicate historical pair',2,lambda x:x['all_historical_pairs'].append(x['all_historical_pairs'][0])),('dropped operative pair',3,lambda x:x.update(operative_pairs=[])),('completed overlaps operative',3,lambda x:x['operative_pairs'].append(['old-parent','old-completed'])),('unreviewed whole binding closure',4,lambda x:x.update(new_whole_binding_closures=1)),('fake producer for no closure',4,lambda x:x.update(record_ids=['new-clause'])),('generated pass count differs',4,lambda x:x.update(prospective_binding_investigations=2)),('independent review promotes parent',5,lambda x:x.update(broad_parent_closures=1)),('residualpoints completed binding',6,lambda x:x['residual_targets']['clause'].update(existing_bindings=[dict(commitment_id='old-parent',facet_id='old-completed')]))]
for name,i,mut in mutations:
 trial=copy.deepcopy(args);mut(trial[i]);reject(name,lambda trial=trial:c.exact_partition(*trial))
pub=dict(cumulative_reviewed_records=5,cumulative_scoped=3,cumulative_pending=2)
pr=dict(status='PASS',automatic_promotions=0,aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,literal_fenced_commands=1,checked_invocations=[dict(service_id='fresh-service',passed=True,returncode=0,command=['python3','checker','execute'],input=dict(path='input.json',bytes=2,sha256='a'*64),output=dict(path='output.json',bytes=2,sha256='b'*64))],manual_commands=[dict(command=['check'],passed=True,returncode=0,expected_returncode=0)],reviewed_library=dict(total=5,scoped_results=3,pending_questions=2))
passcheck('different valid public review counts accepted',lambda:c.public_review_counts(pr,{'fresh-service'},pub))
reject('uninvoked fresh service rejected',lambda:c.public_review_counts(pr,{'fresh-service','unrun'},pub))
x=copy.deepcopy(pr);x['checked_invocations'][0]['returncode']=2;reject('only hostile service call cannot establish positive invocation',lambda:c.public_review_counts(x,{'fresh-service'},pub))
x=copy.deepcopy(pr);x['manual_commands'][0]['expected_returncode']=2;reject('manual command unexpected exit rejected',lambda:c.public_review_counts(x,{'fresh-service'},pub))
# Pure count routing: different root counts are allowed, inherited Source is not union.
contract=dict(record_count=7,work_count=2,coordinate_count=3,new_checked_services=2,new_native_rules=3,new_native_interfaces=1)
pub=dict(scoped_mathematical_records=7,pending_new_questions=0,total_checked_services=157,new_checked_services=2,new_native_rules=3,new_native_interfaces=1)
cap=dict(previous_checked_service_count=155,first_work_number=42044,native_rules=427,native_interfaces=439)
ext=dict(current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,replaces_source_owner=False,cross_component_casts=0)
cfg=dict(runtime_revision=dict(native_rules=427,native_interfaces=439),entrypoint='apoly/current_atlas_search_389.py',native_composition_extension=ext)
runtime=dict(total_services=157,new_services=2,new_native_rules=3,new_native_interfaces=1,inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440)
native=dict(new_native_rules=3,new_native_interfaces=1,rules=['a','b','c'],interfaces=['x'],entrypoint='apoly/current_atlas_search_389.py',current_entrypoint_rule_union=430,current_entrypoint_interface_union=440)
args=[contract,pub,cap,cfg,runtime,native,7,157,[42044,42045],3]
passcheck('dynamic root counts not stale campaign constants',lambda:c.count_routing(*args))
for name,i,mut in [('Source overwritten by union',3,lambda x:x['runtime_revision'].update(native_rules=430)),('wrong current union',3,lambda x:x['native_composition_extension'].update(current_entrypoint_interface_union=439)),('service count stale',1,lambda x:x.update(total_checked_services=155)),('work range gap',8,lambda x:x.__setitem__(1,42046)),('duplicate work',8,lambda x:x.__setitem__(1,42044)),('wrong router',3,lambda x:x.update(entrypoint='apoly/current_atlas_search_qualified.py')),('unadmitted native rule',0,lambda x:x.update(new_native_rules=4)),('boolean count',0,lambda x:x.update(coordinate_count=True))]:
 a=copy.deepcopy(args);mut(a[i]);reject(name,lambda a=a:c.count_routing(*a))
state=base;result=c.final_state_assertions(state)
try:dict(**state,**result)
except TypeError:checks.append(dict(name='old duplicate-key final-report bug reproduced',status='PASS'))
else:raise AssertionError('Missing regression trigger')
passcheck('safe merge serializes shared zero promotion once',lambda:json.loads(json.dumps(c.merge_final_report(state,result,status='PASS'))))
reject('conflicting promotion rejected',lambda:c.merge_final_report(state,{**result,'automatic_promotions':1}))
reject('metadata goal shadow rejected',lambda:c.merge_final_report(state,result,goal_complete=True))
# Root-selected versioned role maps: synthesize actual guarded files in temp only.
import tempfile
from input_versions_v1 import ROLE_STEMS,validate_role_map
with tempfile.TemporaryDirectory() as td:
 root=Path(td);d=root/'campaign-code/theory389/root';d.mkdir(parents=True);inputs={}
 for role,stem in ROLE_STEMS.items():
  payload=dict(automatic_promotions=0,root_adjudicated=True,adjudicated_by='root');p=d/(stem+'-v7.json');raw=json.dumps(payload).encode();p.write_bytes(raw);inputs[role]=dict(path=str(p.relative_to(root)),bytes=len(raw),sha256=sha256(raw).hexdigest())
 roles=dict(schema='Theory389RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs=inputs)
 passcheck('exact later root role versions accepted',lambda:validate_role_map(roles,root))
 for name,mut in [('wrong role stem',lambda x:x['inputs']['selected_records'].update(path=x['inputs']['residual_decisions']['path'])),('changed role digest',lambda x:x['inputs']['selected_records'].update(sha256='0'*64)),('unadjudicated role map',lambda x:x.update(root_adjudicated=False))]:
  x=copy.deepcopy(roles);mut(x);reject(name,lambda x=x:validate_role_map(x,root))
passcheck('actual frozen trajectory schema accepted without old field names',lambda:c.trajectory_check(c.read('campaign-code/theory389/review-runtime/trajectory/evaluation-v1.json')))
# Preview writer cannot create a root receipt or mutate an alias.
with tempfile.TemporaryDirectory() as td:
 previous=c.R;c.R=Path(td);c.APPLY=False;c.PLANNED={}
 result=c.put('receipt.json',dict(automatic_promotions=0));need=result['path']=='receipt.json'and not(c.R/'receipt.json').exists();assert need
 checks.append(dict(name='default writer only plans bytes',status='PASS'));c.R=previous;c.PLANNED={}
# Exact current documentary pins follow the finalized contract, including future versions.
with tempfile.TemporaryDirectory() as td:
 root=Path(td);d=root/'campaign-code/theory389/root';d.mkdir(parents=True)
 fixture=dict(root_adjudicated=True,automatic_promotions=0)
 for role,name,raw in [('mathematical_adjudication','mathematical-adjudication-v8.md',b'Current reviewed note.\n'),('coordinate_specification','coordinate-specs-v9.json',b'{"coordinates": []}')]:
  p=d/name;p.write_bytes(raw);fixture[role]=dict(path=str(p.relative_to(root)),bytes=len(raw),sha256=sha256(raw).hexdigest())
 passcheck('exact later note and coordinate versions accepted',lambda:c.current_documentary_inputs(fixture,root))
 for name,mut in [('wrong documentary stem',lambda x:x['mathematical_adjudication'].update(path=x['coordinate_specification']['path'])),('changed documentary digest',lambda x:x['mathematical_adjudication'].update(sha256='0'*64)),('boolean documentary byte count',lambda x:x['coordinate_specification'].update(bytes=True)),('unadmitted documentary contract',lambda x:x.update(root_adjudicated=False))]:
  x=copy.deepcopy(fixture);mut(x);reject(name,lambda x=x:c.current_documentary_inputs(x,root))
actual=c.read('campaign-code/theory389/root/publication-contract-v1.json')
passcheck('actual finalized root contract note/specification exact pins',lambda:c.current_documentary_inputs(actual))
specs={'coordinates':[['label','receiver',{'a':3}]]};coords={'new_count':1,'records':[{'name':'label','carrier':'receiver','values':{'a':3}}]}
passcheck('actual coordinate semantic fields preserved',lambda:c.coordinate_specification_check(specs,coords))
bad=copy.deepcopy(coords);bad['records'][0]['values']['a']=4
reject('changed coordinate value rejected despite unchanged count',lambda:c.coordinate_specification_check(specs,bad))
# Actual forthcoming independent-review schema against the real pending partition.
b=c.read(c.BASELINE);roles=c.validate_input_versions(c.R);rp=lambda key:roles['inputs'][key]['path'];op=c.read_pinned(c.R,b['operative_binding_view'])
passcheck('actual local review schema and lifecyclev3 preserve94 inputs2290 pending',lambda:c.exact_partition(c.read_pinned(c.R,b['local_debt_lifecycle']),c.read(rp('local_debt_lifecycle')),op,copy.deepcopy(op),c.read(c.D+'local-binding-completion-v1.json'),c.read(c.LOCAL_REVIEW),c.read(rp('residual_decisions'))))
# Existing work-manifest convention retains old rows through an exact parent pin.
previous=dict(path='old-works.json',bytes=2,sha256='a'*64)
workmanifest=dict(automatic_promotions=0,parent=previous,works=[dict(path='work-42044.md'),dict(path='work-42045.md')])
passcheck('new work rows plus exact parent pin accepted',lambda:c.work_manifest_check(workmanifest,previous,[42044,42045]))
for name,mut in [('old rows duplicated into new manifest',lambda x:x['works'].insert(0,dict(path='work-42043.md'))),('wrong work parent pin',lambda x:x['parent'].update(sha256='b'*64)),('wrong new work range',lambda x:x['works'][1].update(path='work-42046.md'))]:
 x=copy.deepcopy(workmanifest);mut(x);reject(name,lambda x=x:c.work_manifest_check(x,previous,[42044,42045]))
# An earlier frozen decision may lack a future review ref; both are checked separately.
local=c.read(c.D+'local-binding-completion-v1.json');review=c.read(c.LOCAL_REVIEW)
passcheck('independent later review need not occur in earlier decision evidence',lambda:c.exact_partition(c.read_pinned(c.R,b['local_debt_lifecycle']),c.read(rp('local_debt_lifecycle')),op,copy.deepcopy(op),local,review,c.read(rp('residual_decisions'))))
result=dict(schema='Theory389ClosureEngineeringSelfcheck-v3',status='PASS',automatic_promotions=0,checks=checks,closure_stages_executed=False,global_mutations=False,implementation_sha256=sha256((D/'finish_campaign_v3.py').read_bytes()).hexdigest())
(D/'selfcheck-v3.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
