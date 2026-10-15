"""Preparation-schema tests. Every clean-closure fixture is virtual, never actual."""
from pathlib import Path
import importlib.util,json,copy
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('successor_adapter',D/'prepare_successor_opening_v1.py');a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
tests={}
def reject(name,fn):
 try:fn()
 except(ValueError,KeyError,AssertionError):tests[name]=True;return
 raise AssertionError('Hostile accepted: '+name)
contract=a.read(str((D/'routing-template-v1.json').relative_to(a.R)))
pref=a.pin('campaign-code/theory419/review-continuity/successor-test-portfolio-v1.json');portfolio=a.checked(pref)
views=a.role_views(portfolio,pref,contract)
tests['actual_final419_advisory_full_identity_partition']=views['counts']
assert sum(len(v['ordinal_list'])for v in views['roles'].values())==89
assert any(v['literal_binding_obligations']['peer_only_owned_bindings']for v in views['roles'].values())
tests['peer_only_owned_bindings_retained_without_execution_credit']=True
scope=a.read('campaign-code/theory419/root/execution-scope-v1.json');carry=a.carry_discussions(scope)
assert len(carry['historical_consumed_discussion_supplements'])==1 and carry['predecessor_current_consumed_discussion_supplements']==[]
assert carry['historical_consumed_discussion_supplements']==scope['historical_consumed_discussion_supplements']
tests['historical_discussion_not_lost_when_current_empty']=True
x=copy.deepcopy(scope);x['consumed_discussion_supplements']=copy.deepcopy(scope['historical_consumed_discussion_supplements']);assert a.carry_discussions(x)['historical_consumed_discussion_supplements']==carry['historical_consumed_discussion_supplements'];tests['duplicate_exact_discussion_pin_deduplicated']=True
x['consumed_discussion_supplements'][0]['sha256']='0'*64;reject('conflicting_discussion_digest',lambda:a.carry_discussions(x))
x=copy.deepcopy(contract);x['role_test_ordinals']['analytic']=x['role_test_ordinals']['analytic'][1:];reject('omitted_test',lambda:a.role_views(portfolio,pref,x))
x=copy.deepcopy(contract);x['role_test_ordinals']['analytic'].append(1);reject('duplicate_test',lambda:a.role_views(portfolio,pref,x))
x=copy.deepcopy(contract);x['planned_effort']['protected_implementation_units']=25;reject('planning_only_at_hard_floor',lambda:a.role_views(portfolio,pref,x))
x=copy.deepcopy(portfolio);x['tests'][0]['source_specific_consumer_followups']=[];reject('dropped_source_consumer',lambda:a.role_views(x,pref,contract))
x=copy.deepcopy(portfolio);target=next(t for t in x['tests']if t['mandatory_discussion_consumer_followups']);target['mandatory_discussion_consumer_followups']=[];reject('dropped_discussion_consumer',lambda:a.role_views(x,pref,contract))
x=copy.deepcopy(portfolio);target=next(t for t in x['tests']if t['additional_discovery_questions']);target['additional_discovery_questions']=[];reject('dropped_discovery_consumer',lambda:a.role_views(x,pref,contract))
# Fixtures below exercise pure gate semantics only and cannot run actual_plan.
head='a'*40;ref=dict(path='VIRTUAL-NONEXISTENT-CLOSURE.json',bytes=1,sha256='b'*64)
pointer=dict(active_campaign='Theory419',active_campaign_status='actual-clean-closed',authorized_campaigns=[418,419,420,421,422],campaign_index=2,goal_complete=False,enclosing_goal_still_active=True,actual_clean_closure=ref)
ready=dict(status='PASS',campaign=419,successor_campaign=420,head=head,upstream_head=head,remote_head=head,goal_complete=False,enclosing_goal_still_active=True,automatic_promotions=0,repository_writes=0,actual_clean_receipt=ref,**{k:True for k in ('clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor')})
a.validate_ready(pointer,ready,head);tests['VIRTUAL_ONLY_clean_gate_schema_positive']=True
for key,value in [('remote_head','c'*40),('clean_tree',False),('documentary_receipt_committed',False),('successor_campaign',421),('goal_complete',True)]:
 x=copy.deepcopy(ready);x[key]=value;reject('VIRTUAL_ONLY_reject_'+key,lambda x=x:a.validate_ready(pointer,x,head))
x=copy.deepcopy(pointer);x['active_campaign_status']='open';reject('VIRTUAL_ONLY_unclosed419',lambda:a.validate_ready(x,ready,head))
x=copy.deepcopy(pointer);x['campaign_index']=3;reject('VIRTUAL_ONLY_wrong_prior_index',lambda:a.validate_ready(x,ready,head))
g=a.read('campaign-code/theory419/root/goal-continuation-v1.json')['goal'];a.same_goal(g,g);tests['actual_same_active_goal_identity']=True
x=copy.deepcopy(g);x['createdAt']='other';reject('new_goal_identity',lambda:a.same_goal(g,x))
report=dict(schema='Theory420OpeningAdapterPreparationTests-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,actual420_opening_performed=False,actual419_clean_closure_observed=False,virtual_closure_fixtures_never_actual=True,mathematical_execution_credit=0,source_execution_credit=0,tests=tests,adapter=a.pin(str((D/'prepare_successor_opening_v1.py').relative_to(a.R))),routing_template=a.pin(str((D/'routing-template-v1.json').relative_to(a.R))),actual_advisory_portfolio=pref,limits='Read-only final419 advisory identity/schema checks and explicitly virtual closure predicates only. Actual invocation still requires exact clean committed/pushed419 closure and fresh root420 adjudication.')
p=D/'preparation-test-report-v1.json';raw=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw);print(json.dumps(report,indent=2))
