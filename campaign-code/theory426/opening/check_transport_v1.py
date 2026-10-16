"""Bounded transport checks. No ledger preparation or installation."""
import copy,json
from transport_v1 import Store,pin,need,canonical,write,current_headers,CURRENT_CONTRACT_FIELDS,DEPS,SELF,OWN
from project_roles_v1 import load_scope,inherit_routing
s=Store();scope,p,tests=load_scope('planning/after-theory425/scope-v2.json',s)
need(len(tests)==89 and [t['id']for t in tests]==['t426-'+str(i)for i in range(1,90)],'Test identity mismatch')
for o,t in zip(p['test_occurrences'],tests):
 for k,v in o['overrides'].items():need(t[k]==v,'Current override lost')
inputs=scope['complete_current_inputs'];bindings=s.checked(inputs['complete_binding_handoff']);routing=s.checked(inputs['complete_receiver_routing']);triples=set()
for row in bindings['rows']:
 triples.add((row['facet_id'],canonical(s.resolve(row['exact_original_question'])),canonical(s.resolve(row['exact_original_completion']))))
need(len(triples)==596,'Original triple set changed')
need(len(s.checked(scope['completed_scoped_operand_metadata'])['rows'])==11,'Completed operands lost')
for row in routing['rows']:
 current=inherit_routing(row,s)
 need(current['current_changed_producer_test_ordinals']==row['current_changed_producer_test_ordinals'],'Current routing lost')
 need('execution_owner'in current and 'binding_index'in current,'Historical routing missing')
# This fixture tests field transport only and is never accepted as root authority.
fixture={k:copy.deepcopy(scope.get(k))for k in CURRENT_CONTRACT_FIELDS}
fixture.update(campaign_goal_status='active',successor_campaign=427,successor_opened=False,complete_successor_freeze_pending=True,mathematical_scope='Fixture426 scope',primary_frontier='Fixture426 frontier',goal_continuation={'fixture426':True})
new=copy.deepcopy(scope);fpin={'fixture_contract':426};current_headers(new,scope,fixture,fpin)
need(new['prospective_research_contract']==new['prospective_campaign_contract']==fpin,'Stale contract header')
for k in CURRENT_CONTRACT_FIELDS:need(new[k]==fixture[k],'Stale operative field: '+k)
changed=set(CURRENT_CONTRACT_FIELDS)|{'historical_theory425_opening_metadata','prospective_research_contract','prospective_campaign_contract','campaign_opened'}
for k,v in scope.items():
 if k not in changed:need(new[k]==v,'Inherited scope payload changed: '+k)
for k in CURRENT_CONTRACT_FIELDS:need(new['historical_theory425_opening_metadata'][k]==scope.get(k),'Historical header lost')
rejections=0
for key,value in [('campaign_goal_status','complete'),('successor_campaign',426),('successor_opened',True),('complete_successor_freeze_pending',False)]:
 bad=copy.deepcopy(fixture);bad[key]=value
 try:current_headers(copy.deepcopy(scope),scope,bad,fpin)
 except ValueError:rejections+=1
 else:raise ValueError('Invalid current header accepted: '+key)
s.finish()
out=dict(schema='Theory426OpeningTransportChecks-v2',status='PASS',recursive_tests=89,pending_routing_rows=2272,distinct_original_facet_question_completion_triples=596,completed_scoped_inputs=11,current_header_checks=len(CURRENT_CONTRACT_FIELDS),hostile_header_rejections=rejections,all_other_scope_payloads_unchanged=True,root_installation_performed=False,canonical_staged_check='Pending actual clean closure/blind/prospective root admission',automatic_promotions=0,dependencies=[pin(x)for x in DEPS],implementation=pin(SELF),projection_implementation=pin(OWN+'project_roles_v1.py'),check_implementation=pin(OWN+'check_transport_v1.py'))
print(json.dumps(write(OWN+'transport-checks-v2.json',out),indent=2))
