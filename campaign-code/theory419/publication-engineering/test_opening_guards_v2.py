"""Actual418 identity checks and hostile419 adapter fixtures; no opening writes."""
from pathlib import Path
from hashlib import sha256
import ast,copy,importlib.util,json,sys
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent
sys.path.insert(0,str(E))
import prepare_opening_scope_v2 as opening
from prepare_baseline_advisory_v1 import validate_goal_transition
from predecessor_invariants_v1 import reconstruct_counts
from opening_completeness_v1 import discovery_role_views,literal_role_views

def read(p):return opening.read(p)
def checked(ref):return opening.checked(ref)
def pin(p):return opening.pin(p)
capture=read(str(E.relative_to(R))+'/predecessor-input-pins-v1.json');roles=capture['roles']
scope=checked(roles['complete_successor']);portfolio=checked(roles['successor_portfolio'])
continuity=checked(roles['continuity_advisory'])
sources=checked(portfolio['source_followups']);probes=checked(portfolio['source_consumer_probes'])
discoveries=checked(portfolio['new_discovery_handoff']);routing=checked(portfolio['complete_receiver_routing'])
bindings=checked(portfolio['complete_binding_handoff']);variants=checked(continuity['literal_variant_adjudications']);qualifications=checked(roles['qualifications'])
counts=opening.derive_inventory(scope,portfolio,qualifications,sources,probes,discoveries,routing,variants)
assert counts['tests']==89 and counts['pending_pairs']==2272 and counts['completed_input_pairs']==158 and counts['contexts']==5353
assert counts['discovery_groups']==958 and counts['discovery_consumer_pairs']==5149 and counts['source_consumer_pairs']==1028 and counts['active_sources']==167 and counts['qualifications']==191
assert reconstruct_counts(scope,portfolio,checked)==capture['reconstructed_counts']
role_ordinals={name:r['ordinal_list'] for name,r in scope['assignments'].items()}
opening.validate_routing(role_ordinals,portfolio['tests'])
literals=literal_role_views(role_ordinals,portfolio['tests'],bindings['rows'],routing['rows'],portfolio['complete_binding_handoff'],portfolio['complete_receiver_routing'],roles['successor_portfolio'])
discovery_roles=discovery_role_views(role_ordinals,portfolio['tests'],discoveries,portfolio['new_discovery_handoff'])
assert sum(len(v['owned_literal_binding_indices']) for v in literals.values())==2272
assert sum(len(v) for v in discovery_roles.values())==5149
goal=read('campaign-code/theory419/root/goal-continuation-v1.json')['goal'];prior=checked(roles['predecessor_active_goal'])['goal']
validate_goal_transition(goal,prior)
results=[]
def rejects(name,callback):
 try:callback()
 except (AssertionError,ValueError):results.append(dict(name=name,rejected=True))
 else:raise AssertionError('Hostile accepted: '+name)
for field,value in [('status','complete'),('threadId','other-thread'),('createdAt',prior['createdAt']+1),('objective','New419 only goal')]:
 g=copy.deepcopy(goal);g[field]=value;rejects('changed_goal_'+field,lambda g=g:validate_goal_transition(g,prior))
p=copy.deepcopy(portfolio);p['tests'].pop();rejects('dropped_test',lambda:opening.derive_inventory(scope,p,qualifications,sources,probes,discoveries,routing,variants))
p=copy.deepcopy(portfolio);p['tests'][1]['id']=p['tests'][0]['id'];rejects('duplicate_test_identity',lambda:opening.derive_inventory(scope,p,qualifications,sources,probes,discoveries,routing,variants))
ro=copy.deepcopy(role_ordinals);next(iter(ro.values())).pop();rejects('dropped_primary_role',lambda:opening.validate_routing(ro,portfolio['tests']))
p=copy.deepcopy(portfolio);t=next(t for t in p['tests'] if t['source_specific_consumer_followups']);t['source_specific_consumer_followups'].pop();rejects('dropped_source_consumer',lambda:reconstruct_counts(scope,p,checked))
dd=copy.deepcopy(discoveries);q=dd['questions'][0];q['declared_primary_next_questions_by_consumer'].pop(next(iter(q['declared_primary_next_questions_by_consumer'])));rejects('dropped_discovery_consumer',lambda:discovery_role_views(role_ordinals,portfolio['tests'],dd,portfolio['new_discovery_handoff']))

# Execute only the actual inline discussion conservation block, with actual
# frozen manifests and hostile test rows; no prepare_inventory side effects.
tree=ast.parse((E/'prepare_opening_scope_v2.py').read_text())
prepare=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='prepare_inventory')
start=next(i for i,n in enumerate(prepare.body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Subscript) and isinstance(t.value,ast.Name) and t.value.id=='refs' and isinstance(t.slice,ast.Constant) and t.slice.value=='discussion_supplement' for t in n.targets))
end=next(i for i,n in enumerate(prepare.body[start:],start) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='documents' for t in n.targets))
block=compile(ast.Module(body=prepare.body[start:end],type_ignores=[]),'actual-discussion-block','exec')
def discussion(p):
 env=dict(original=p,refs={},checked=checked);exec(block,env);return env
ds=discussion(portfolio);assert len(ds['observed'])==54
p=copy.deepcopy(portfolio);next(t for t in p['tests'] if t['mandatory_discussion_consumer_followups'])['mandatory_discussion_consumer_followups'].pop();rejects('dropped_discussion_consumer',lambda:discussion(p))
clients=[dict(client_id=x) for x in ('classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid')]
opening.validate_blind_clients(clients);clients[1]=clients[0];rejects('duplicate_blind_client',lambda:opening.validate_blind_clients(clients))

# The exact same-goal batch continuation fragment must append418 once and keep
# all prior actual clean receipts; it cannot reset the batch to an empty list.
main=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='main')
start=next(i for i,n in enumerate(main.body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='completed' for t in n.targets))
end=next(i for i,n in enumerate(main.body[start:],start) if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute) and n.value.func.attr=='update' and isinstance(n.value.func.value,ast.Name) and n.value.func.value.id=='pointer')
batch=compile(ast.Module(body=main.body[start:end],type_ignores=[]),'actual-batch-fragment','exec')
pointer=read(str(E.relative_to(R))+'/predecessor-current-pointer-snapshot-v1.json');env=dict(predecessor=pointer);exec(batch,env);assert env['completed']==[418] and env['clean_receipts']==[pointer['actual_clean_closure']]
p=copy.deepcopy(pointer);p['batch_research_scopes_achieved']=[417];rejects('foreign_batch_history',lambda:exec(batch,dict(predecessor=p)))
opening.validate_blind_reference_namespace('campaign-code/theory419/blind-halo/advisory-v1.json')
for wrong in ('campaign-code/theory418/blind-halo/advisory-v1.json','/tmp/advisory-v1.json','campaign-code/theory419/blind-halo/../root/advisory-v1.json','campaign-code/theory419/blind-halo-evil/advisory-v1.json','campaign-code/theory419/root/advisory-v1.json'):
 rejects('foreign_blind_namespace_'+wrong,lambda wrong=wrong:opening.validate_blind_reference_namespace(wrong))
out=dict(schema='Theory419OpeningGuardValidation-v2',status='PASS-ADVISORY',actual_capture=pin(str(E.relative_to(R))+'/predecessor-input-pins-v1.json'),opening_implementation=pin(str(E.relative_to(R))+'/prepare_opening_scope_v2.py'),baseline_implementation=pin(str(E.relative_to(R))+'/prepare_baseline_advisory_v1.py'),counts=counts,complete_role_owned_bindings=2272,complete_discovery_role_consumers=5149,mandatory_discussion_consumers=54,batch_completed_after_opening=[418],same_active_goal_verified=True,hostile_checks=results,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0,opening_or_global_mutations=0,full_opening_preview_pending_fresh_blind_and_root_contract=True)
(E/'opening-guard-validation-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],hostiles=len(results),counts=counts),indent=2))
