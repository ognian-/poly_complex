"""Actual closed419 input and changed420 opening boundary checks; no opening."""
from pathlib import Path
from hashlib import sha256
import ast,copy,importlib.util,json,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());D=Path(__file__).resolve().parent
S=R/'campaign-code/theory419/publication-engineering/successor-prep/opening-helpers-v1';sys.path.insert(0,str(S))
import prepare_opening_scope_v2 as opening
from prepare_baseline_advisory_v1 import validate_goal_transition
from predecessor_invariants_v1 import reconstruct_counts
from opening_completeness_v1 import literal_role_views,discovery_role_views
read,checked,pin=opening.read,opening.checked,opening.pin
advisory=read('campaign-code/theory420/root/opening-routing-advisory-v1.json');pointer=read('campaign-code/theory420/root/predecessor-current-pointer-v1.json');scope=checked(pointer['commitment_scope']);rootroles=checked(pointer['root_input_versions'])['inputs'];portfolio=checked(rootroles['successor_portfolio']);continuity=checked(advisory['inputs']['continuity'])
source=checked(portfolio['source_followups']);probes=checked(portfolio['source_consumer_probes']);discoveries=checked(portfolio['new_discovery_handoff']);routing=checked(portfolio['complete_receiver_routing']);bindings=checked(portfolio['complete_binding_handoff']);variants=checked(continuity['literal_variant_adjudications']);quals=checked(pointer['current_qualified_record_manifest'])
counts=opening.derive_inventory(scope,portfolio,quals,source,probes,discoveries,routing,variants)
assert [counts[k]for k in ('tests','pending_pairs','completed_input_pairs','contexts','active_sources','source_consumer_pairs','discovery_groups','discovery_consumer_pairs','qualifications')]==[89,2272,158,5353,173,1131,1004,5474,280]
reconstructed=reconstruct_counts(scope,portfolio,checked)
ro={k:r['ordinal_list']for k,r in advisory['role_views'].items()};opening.validate_routing(ro,portfolio['tests'])
literal=literal_role_views(ro,portfolio['tests'],bindings['rows'],routing['rows'],portfolio['complete_binding_handoff'],portfolio['complete_receiver_routing'],rootroles['successor_portfolio']);dr=discovery_role_views(ro,portfolio['tests'],discoveries,portfolio['new_discovery_handoff'])
assert sum(len(x['owned_literal_binding_indices'])for x in literal.values())==2272 and sum(map(len,dr.values()))==5474
prior=checked(pointer['active_goal'])['goal'];goal=read('campaign-code/theory420/root/goal-continuation-v1.json')['goal'];validate_goal_transition(goal,prior)
checks={}
def reject(name,fn):
 try:fn()
 except(AssertionError,ValueError):checks[name]=True;return
 raise AssertionError('Hostile accepted: '+name)
for k,v in [('status','complete'),('threadId','other'),('createdAt',prior['createdAt']+1),('objective','only420')]:
 x=copy.deepcopy(goal);x[k]=v;reject('changed_goal_'+k,lambda x=x:validate_goal_transition(x,prior))
x=copy.deepcopy(ro);next(iter(x.values())).pop();reject('missing_primary_test',lambda:opening.validate_routing(x,portfolio['tests']))
x=copy.deepcopy(ro);next(iter(x.values())).append(89);reject('duplicate_primary_test',lambda:opening.validate_routing(x,portfolio['tests']))
x=copy.deepcopy(portfolio);next(t for t in x['tests']if t['source_specific_consumer_followups'])['source_specific_consumer_followups'].pop();reject('lost_source_consumer',lambda:reconstruct_counts(scope,x,checked))
x=copy.deepcopy(discoveries);q=x['questions'][0];q['declared_primary_next_questions_by_consumer'].pop(next(iter(q['declared_primary_next_questions_by_consumer'])));reject('lost_discovery_consumer',lambda:discovery_role_views(ro,portfolio['tests'],x,portfolio['new_discovery_handoff']))
historical,current,union=opening.inherited_discussion_union(scope);assert len(union)==1 and not current and union==historical
x=copy.deepcopy(scope);x['consumed_discussion_supplements']=historical;assert opening.inherited_discussion_union(x)[2]==union
x=copy.deepcopy(x);x['consumed_discussion_supplements'][0]['sha256']='0'*64;reject('conflicting_discussion_pin',lambda:opening.inherited_discussion_union(x))
tree=ast.parse((S/'prepare_opening_scope_v2.py').read_text());main=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='main')
start=next(i for i,n in enumerate(main.body)if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='completed'for t in n.targets));end=next(i for i,n in enumerate(main.body[start:],start)if isinstance(n,ast.Expr)and isinstance(n.value,ast.Call)and isinstance(n.value.func,ast.Attribute)and n.value.func.attr=='update'and isinstance(n.value.func.value,ast.Name)and n.value.func.value.id=='pointer')
batch=compile(ast.Module(body=main.body[start:end],type_ignores=[]),'actual420batch','exec');env=dict(predecessor=pointer);exec(batch,env);assert env['completed']==[418,419]and len(env['clean_receipts'])==2
x=copy.deepcopy(pointer);x['batch_research_scopes_achieved']=[417,418];reject('foreign_batch_history',lambda:exec(batch,dict(predecessor=x)))
opening.validate_blind_reference_namespace('campaign-code/theory420/blind-halo/advisory-v1.json')
for path in ['campaign-code/theory419/blind-halo/advisory-v1.json','/tmp/advisory-v1.json','campaign-code/theory420/blind-halo/../root/advisory-v1.json','campaign-code/theory420/blind-halo-evil/advisory-v1.json']:
 reject('blind_namespace_'+path,lambda path=path:opening.validate_blind_reference_namespace(path))
prepare=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='prepare_inventory');start=next(i for i,n in enumerate(prepare.body)if isinstance(n,ast.Assign)and any(isinstance(t,ast.Subscript)and isinstance(t.value,ast.Name)and t.value.id=='refs'and isinstance(t.slice,ast.Constant)and t.slice.value=='discussion_supplement'for t in n.targets));end=next(i for i,n in enumerate(prepare.body[start:],start)if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='documents'for t in n.targets));block=compile(ast.Module(body=prepare.body[start:end],type_ignores=[]),'actual420discussion','exec')
def discussion(p):
 env=dict(original=p,refs={},checked=checked);exec(block,env);return env
assert len(discussion(portfolio)['observed'])==54
x=copy.deepcopy(portfolio);next(t for t in x['tests']if t['mandatory_discussion_consumer_followups'])['mandatory_discussion_consumer_followups'].pop();reject('lost_discussion_consumer',lambda:discussion(x))
# Exact changed prospective reserve guard, without fresh420 blind/contract fiction.
reserve=next(n for n in prepare.body if isinstance(n,ast.Assert)and 'Fraction(35, 100)'in ast.unparse(n));code=compile(ast.Module(body=[reserve],type_ignores=[]),'actual420reserve','exec')
from fractions import Fraction
exec(code,dict(Fraction=Fraction,effort=dict(protected_implementation_units=38,total_substantive_units=100)))
reject('reserve_at_hard_floor_only',lambda:exec(code,dict(Fraction=Fraction,effort=dict(protected_implementation_units=25,total_substantive_units=100))))
assert (S/'opening_completeness_v1.py').read_bytes()==(R/'campaign-code/theory419/publication-engineering/opening_completeness_v1.py').read_bytes()
assert (S/'opening_count_partition_v1.py').read_bytes()==(R/'campaign-code/theory419/publication-engineering/opening_count_partition_v1.py').read_bytes()
for p in S.glob('*.py'):ast.parse(p.read_text())
r=dict(schema='Theory420OpeningStageTests-v1',status='PASS-ADVISORY',repository_commit=advisory['repository_commit'],actual_clean_observation=pin('campaign-code/theory420/root/predecessor-final-readiness-v1.json'),opening_helper_stage=pin('campaign-code/theory419/publication-engineering/successor-prep/opening-helper-stage-map-v1.json'),counts=counts,reconstructed_counts=reconstructed,hostiles=checks,historical_discussion_union_preserved=True,complete_discovery_role_consumers=5474,complete_literal_owned_bindings=2272,complete_discussion_consumers=54,batch_completed_after_opening=[418,419],same_active_goal_verified=True,root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0,actual420_opening_performed=False,actual_current_workspace_claimed_clean=False,full_opening_preview_pending_root_contract_and_blind=True)
raw=(json.dumps(r,sort_keys=True,indent=2)+'\n').encode();p=D/'opening-stage-tests-v1.json';assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw);print(json.dumps(dict(status=r['status'],hostiles=len(checks),counts=counts),indent=2))
