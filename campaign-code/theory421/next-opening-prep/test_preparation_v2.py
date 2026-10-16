"""Current advisory preservation and explicitly virtual future opening gates."""
from pathlib import Path
from hashlib import sha256
import ast, copy, importlib.util, json, sys
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
STAGE=HERE/'proposed-helpers-v2'
sys.path.insert(0,str(STAGE))
def module(name):
    s=importlib.util.spec_from_file_location('staged_'+name,STAGE/(name+'.py'))
    m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
a=module('prepare_successor_opening_v1');opening=module('prepare_opening_scope_v3')
checks={}
def reject(label,fn):
    try:fn()
    except (AssertionError,ValueError,KeyError):checks[label]='REJECTED';return
    raise AssertionError('Hostile input accepted: '+label)
contract=a.read(str((HERE/'routing-template-v1.json').relative_to(a.R)))
portfolio_ref=a.pin('campaign-code/theory421/review-continuity/successor-test-portfolio-v1.json')
portfolio=a.checked(portfolio_ref)
views=a.role_views(portfolio,portfolio_ref,contract)
sources=a.checked(portfolio['source_followups']);discoveries=a.checked(portfolio['new_discovery_handoff'])
source_rows=a.checked(portfolio['source_consumer_probes'])['rows']
expected=dict(tests=len(portfolio['tests']),literal_bindings=portfolio['counts']['bindings'],source_identities=len(sources['source_actions'])+len(sources['additional_source_followups']),source_consumer_pairs=len(source_rows),discovery_identities=len(discoveries['questions']),discovery_consumer_pairs=sum(len(q['declared_primary_next_questions_by_consumer'])for q in discoveries['questions']),discussion_identities=len(a.checked(portfolio['mandatory_discussion_supplement'])['commitments']),discussion_consumer_pairs=54)
assert views['counts']==expected
assert expected['tests']==89 and expected['literal_bindings']==2272
checks['actual421_advisory_complete_inventory_derived_not_frozen_future_counts']=expected
checks['complete_literal_role_views']=sum(len(v['literal_binding_obligations']['rows'])for v in views['roles'].values()) if all('rows'in v['literal_binding_obligations']for v in views['roles'].values()) else 'Exact inherited helper retained'
peer={role:len(row['literal_binding_obligations']['peer_only_owned_bindings'])for role,row in views['roles'].items()}
assert sum(peer.values())==94
checks['all94_peer_only_obligations_retained']=peer
assert views['source4_runtime87_anomaly_guard']['independent_execution_credit']==0
checks['source4_runtime87_metadata_only_guard']=views['source4_runtime87_anomaly_guard']
for label,mutate in (
    ('omitted_test',lambda c:c['role_test_ordinals']['analytic'].pop()),
    ('duplicated_test',lambda c:c['role_test_ordinals']['analytic'].append(1)),
    ('only25_percent_prospective_headroom',lambda c:c['planned_effort'].update(protected_implementation_units=25))):
    changed=copy.deepcopy(contract);mutate(changed)
    reject(label,lambda changed=changed:a.role_views(portfolio,portfolio_ref,changed))
for key in ('source_specific_consumer_followups','mandatory_discussion_consumer_followups','additional_discovery_questions','inherited_discovery_consumer_followups'):
    changed=copy.deepcopy(portfolio);target=next(t for t in changed['tests']if t[key]);target[key]=[]
    reject('lost_'+key,lambda changed=changed:a.role_views(changed,portfolio_ref,contract))
for n in (77,79,83,88,89):
    row=portfolio['tests'][n-1]
    assert row['ordinal']==n and row['inherited_discovery_consumer_followups']
    changed=copy.deepcopy(portfolio);changed['tests'][n-1]['inherited_discovery_consumer_followups']=[]
    reject('lost_octic_or_marking_consumer_'+str(n),lambda changed=changed:a.role_views(changed,portfolio_ref,contract))
altered=copy.deepcopy(a.checked(portfolio['source_consumer_probes']))
for row in altered['rows']:
    if row['source_kind']=='literal'and str(row['source_id'])=='4'and row['consumer_test_ordinal']==87:row['independent_execution_credit']=1
reject('metadata_anomaly_mislabeled_execution',lambda:a.role_views(portfolio,portfolio_ref,contract,check=lambda ref:altered if ref==portfolio['source_consumer_probes']else a.checked(ref)))
scope=a.read('campaign-code/theory421/root/execution-scope-v1.json')
carry=a.carry_discussions(scope)
assert carry['historical_consumed_discussion_supplements']
checks['full_discussion_history_retained']=len(carry['historical_consumed_discussion_supplements'])
changed=copy.deepcopy(scope);changed['consumed_discussion_supplements']=copy.deepcopy(carry['historical_consumed_discussion_supplements'])
assert a.carry_discussions(changed)['historical_consumed_discussion_supplements']==carry['historical_consumed_discussion_supplements']
checks['exact_duplicate_discussion_pin_deduplicates']=True
changed['consumed_discussion_supplements'][0]['sha256']='0'*64
reject('conflicting_discussion_pin',lambda:a.carry_discussions(changed))
goal=a.read('campaign-code/theory421/root/goal-continuation-v1.json')['goal']
a.same_goal(goal,goal)
checks['same_active418_422_goal_retained']=True
for key,value in [('threadId','virtual-other'),('status','complete'),('createdAt','virtual-other')]:
    g=copy.deepcopy(goal);g[key]=value
    reject('changed_goal_'+key,lambda g=g:a.same_goal(goal,g))
# These values are never written as an actual baseline or closure receipt.
head='a'*40;vref=dict(path='VIRTUAL-NONEXISTENT.json',bytes=1,sha256='b'*64)
pointer=dict(active_campaign='Theory421',active_campaign_status='actual-clean-closed',authorized_campaigns=[418,419,420,421,422],campaign_index=4,goal_complete=False,enclosing_goal_still_active=True,actual_clean_closure=vref)
ready=dict(status='PASS',campaign=421,successor_campaign=422,head=head,upstream_head=head,remote_head=head,goal_complete=False,enclosing_goal_still_active=True,automatic_promotions=0,repository_writes=0,actual_clean_receipt=vref,**{k:True for k in ('clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor')})
a.validate_ready(pointer,ready,head);checks['VIRTUAL_ONLY_future421_closure_schema']=True
for key,value in [('campaign',420),('successor_campaign',423),('remote_head','c'*40),('clean_tree',False),('documentary_receipt_committed',False),('goal_complete',True)]:
    changed=copy.deepcopy(ready);changed[key]=value
    reject('VIRTUAL_ONLY_wrong_readiness_'+key,lambda changed=changed:a.validate_ready(pointer,changed,head))
for key,value in [('active_campaign','Theory420'),('active_campaign_status','open'),('campaign_index',3)]:
    changed=copy.deepcopy(pointer);changed[key]=value
    reject('VIRTUAL_ONLY_wrong_pointer_'+key,lambda changed=changed:a.validate_ready(changed,ready,head))
opening.validate_blind_reference_namespace('campaign-code/theory422/blind-halo/advisory-v1.json')
for path in ('campaign-code/theory421/blind-halo/advisory-v1.json','/tmp/blind.json','campaign-code/theory422/blind-halo/../advisory.json'):
    reject('wrong_blind_namespace_'+path,lambda path=path:opening.validate_blind_reference_namespace(path))
clients=[dict(client_id=x)for x in ('classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid')]
opening.validate_blind_clients(clients)
reject('missing_blind_client',lambda:opening.validate_blind_clients(clients[:-1]))
reject('duplicate_blind_client',lambda:opening.validate_blind_clients(clients[:-1]+clients[:1]))
assert opening.D=='campaign-code/theory422/root/'and opening.A=='campaign-code/theory422/root/opening/'
checks['root_owned422_outputs_and_fresh_four_clients']=True
stage=a.read(str((HERE/'opening-helper-stage-map-v2.json').relative_to(a.R)))
assert len(stage['helpers'])==8
for row in stage['helpers']:
    assert a.pin(row['source']['path'])==row['source']and a.pin(row['proposed']['path'])==row['proposed']
    assert row['target'].startswith('campaign-code/theory422/publication-engineering/')
    ast.parse((a.R/row['proposed']['path']).read_text())
checks['eight_pinned_parseable_current_operative_adapters']=True
assert 'from verify_predecessor_v2 import verify' in (STAGE/'prepare_opening_scope_v3.py').read_text()
assert "need(pin(ref['path']) == ref, 'Changed adopted raw-role bytes: ' + name)" in (STAGE/'verify_predecessor_v2.py').read_text()
checks['heterogeneous_markdown_role_bytes_not_JSON']=True
report=dict(schema='Theory422OpeningPreparationTests-v1',status='PASS-ADVISORY',checks=checks,actual_advisory_portfolio=portfolio_ref,helper_stage_map=a.pin(str((HERE/'opening-helper-stage-map-v2.json').relative_to(a.R))),routing_template=a.pin(str((HERE/'routing-template-v1.json').relative_to(a.R))),implementation=a.pin(str(Path(__file__).resolve().relative_to(a.R))),actual421_clean_closure_observed=False,baseline_captured=False,actual422_opening_performed=False,virtual_closure_fixtures_never_actual=True,root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0,limits='This checks current421 advisory preservation and virtual gate rejection only. Actual invocation must derive identities and counts again from committed final421 publication after its clean closure.')
b=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();p=HERE/'preparation-test-report-v2.json'
assert not p.exists()or p.read_bytes()==b
if not p.exists():p.write_bytes(b)
print(json.dumps(dict(status=report['status'],checks=len(checks),counts=expected,report=a.pin(str(p.relative_to(a.R))),campaign_opened=False,baseline_captured=False)))
