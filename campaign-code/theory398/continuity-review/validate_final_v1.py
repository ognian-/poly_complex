"""Full exact-pair/source/discovery conservation gate, independent of generation logic."""
from common_v1 import *
from collections import Counter
import ast
S=read('campaign-code/theory398/execution-scope-v1.json');M=read(OUT/'current-role-map-v1.json');V=M['current_roles'];C=read(M['root_selected'])['records'];N=len(C)
Q=read(OUT/'literal-producer-questions-v1.json.gz')['rows'];B=read(V['complete_binding_supplement']);P=read(V['current_parent_passes']);R=read(V['current_binding_probes']);T=read(V['successor_test_portfolio']);F=read(V['source_followups']);oldF=read(S['complete_inputs']['literal_and_supplemental_sources']);L=read(V['local_debt_lifecycle']);oldL=read(S['local_debt_lifecycle']);D=read(V['new_discovery_handoff']);IC=read(V['inherited_discovery_complete_consumers']);ID=read('campaign-code/theory398/opening-review/discovery-consumers-v1.json');request=read(M['input_request']);donor=read(OUT/'reviewed-donor-guard-decisions-v1.json')['records']
expected=set(map(tuple,read(S['operative_binding_view'])['operative_pairs']));pairs=lambda rr:{(r['commitment_id'],r['facet_id'])for r in rr}
assert N==len(T['tests']) and [c['ordinal']for c in C]==list(range(1,N+1))
assert len(B['rows'])==len(pairs(B['rows']))==2288 and pairs(B['rows'])==expected
assert len({r['facet_id']for r in B['rows']})==555 and len(P['parents'])==63
assert {r['commitment_id']for r in B['rows']}=={r['commitment_id']for r in P['parents']}==set(S['must_attempt_commitment_ids'])
assert sum(len(r['all_context_indices'])for r in B['rows'])==5211 and len({i for r in B['rows']for i in r['all_context_indices']})==5211
assert set(range(2290))-{r['binding_index']for r in B['rows']}=={195,1209}
for i,(q,b,r)in enumerate(zip(Q,B['rows'],R['rows'])):
 assert (b['commitment_id'],b['facet_id'],b['all_context_indices'])==(q['commitment_id'],q['facet_id'],q['all_historical_context_indices'])
 assert b['binding_index']==q['binding_index']==r['binding_index'] and b['current_array_index']==r['current_array_index']==i
 assert b['original_question']==q['literal_facet_question'] and b['original_completion_test']==q['literal_completion_test']
 assert b['original_parent_question']==q['original_parent_question'] and b['original_parent_completion_test']==q['original_parent_completion_test']
 assert b['query_sha256']==r['question_sha256']==q['query_sha256']
 assert not b['facet_closed'] and not b['broader_parent_closed'] and not b['original_literal_guard_executed'] and not r['whole_binding_closed']
 assert b['automatic_promotions']==0 and b['actual_primary_receiver_pass'] and b['registered_required_producer']
 assert b['exact_parent_investigation']['manifest']==V['current_parent_passes']
 aa=b['receiver_local_primary_argument'];ns=aa['matched_primary_producer_test_ordinals'];assert ns
 for ref,n in zip(aa['current_changed_producers'],ns):
  assert ref['manifest']==pin(OUT/'reviewed-donor-guard-decisions-v1.json') and ref['json_pointer']=='/records/'+str(n-1)
 for x in b['current_residual']['current_primary_remaining']:
  assert x['root_record']['manifest']==M['root_selected'] and x['remaining_operand_ref']['manifest']==M['root_selected'] and x['next_exact_test_ref']['manifest']==M['root_selected']
assert B['current_selected']==T['current_root_qualified_records']==M['root_selected']
for c,d in zip(C,donor):
 assert c['statement']==d['current_statement'] and c['actual_receiver']==d['actual_receiver'] and c['guards']==d['guards'] and c['remaining_operand']==d['remaining_operand'] and c['next_exact_test']==d['next_exact_test']
assert L['completed_bindings']==oldL['completed_bindings'] and len(L['completed_bindings'])==96
assert L['partial_completed_clauses']==oldL['partial_completed_clauses'] and L['partial_transitions']==oldL['partial_transitions']
assert len(L['new_completed_scoped_clauses'])==N and not L['new_exact_local_discharges'] and not L['current_precise_facet_discharges']
assert F['source_actions']==oldF['source_actions'] and len(F['source_actions'])==46
assert F['additional_source_followups'][:25]==oldF['additional_source_followups']
newsrc=F['additional_source_followups'][25:];assert len(newsrc)==len(request['accepted_new_source_proposals']) and len({r['id']for r in F['additional_source_followups']})==len(F['additional_source_followups'])
for c,t in zip(C,T['tests']):
 assert c['ordinal']==t['ordinal'] and t['consumes_record_ids']==[c['id']]
 assert t['current_exact_residuals']==[c['remaining_operand']] and t['current_qualified_guards']==c['guards'] and t['next_exact_test']==c['next_exact_test']
 assert t['current_scoped_input_ref']['manifest']==M['root_selected'] and t['broader_parents_remain_open'] and not t['whole_binding_coverage_from_this_test_alone']
 if c['ordinal']<=74:assert t['full_inherited_question_and_guards_ref']['manifest']==S['complete_inputs']['portfolio']
 else:assert t['new_discovery_test'] and t['full_inherited_question_and_guards_ref']['manifest']==M['root_selected']
expectedD={(r['discovery_id'],r['consumer_test_ordinal'])for r in ID['consumer_pairs']};actual={(r['discovery_id'],r['consumer_test_ordinal'])for r in IC['rows']}
assert actual==expectedD and len(IC['rows'])==len(actual)==287
assert {d['id']for d in ID['discoveries']}<={d['id']for d in D['questions']}
primary=read('campaign-code/theory398/surprise-continuity/continuity-audit-v1.json')['new_primary_discoveries'];bgroup={d['id']:d for d in D['questions']}
assert len(bgroup)==len(D['questions'])
for d in primary:
 curr=bgroup[d['id']];assert curr['tests']==d['consumer_test_ordinals'] and curr['full_primary_discovery_before_qualification']==d['full_record']
 assert set(curr['declared_primary_next_questions_by_consumer'])=={str(n)for n in d['consumer_test_ordinals']} and all(curr['declared_primary_next_questions_by_consumer'].values())
for d in request['additional_accepted_discoveries']:assert set(bgroup[d['id']]['tests'])==set(d['tests'])
for j,d in enumerate(D['questions']):
 assert d['tests'] and d['next_exact_test'] and d['mandatory_successor_consumers'] and not d['whole_parent_closed']
 for n in d['tests']:
  matches=[r for r in T['tests'][n-1]['additional_discovery_questions']if r['id']==d['id']]
  assert len(matches)==1 and matches[0]['next_exact_test']==d['next_exact_test'] and matches[0]['question']==dict(manifest=V['new_discovery_handoff'],json_pointer='/questions/'+str(j),full_record_preserved=True)
for did,n in expectedD:assert sum(r['discovery_id']==did for r in T['tests'][n-1]['inherited_discovery_consumer_followups'])==1
for src in newsrc:
 for n in src['candidate_successor_test_ordinals']:assert src['id']in T['tests'][n-1]['new_source_co_consumers']
SA=read(V['source_action_addenda']);assert len(SA['rows'])==46 and len(SA['supplemental_source_actions'])==len(F['additional_source_followups'])
assert [r['source_action_ordinal']for r in SA['rows']]==list(range(46))
assert T['source_followups']==V['source_followups'] and not T['successor_opened'] and T['successor_campaign']==399
RR=read(V['residual_decisions'])['residual_targets'];assert set(RR)=={c['id']for c in C}
assert all(not r['new_pending_records'] and not r['full_parent_closed']for r in RR.values())
actualpairs=set()
for target in RR.values():
 for key in ['existing_bindings','cross_line_guard_bindings']:actualpairs|=pairs(target[key])
assert actualpairs==expected
handoff=read(V['residual_handoff']);assert handoff['rows']==[dict(record_id=c['id'],**RR[c['id']])for c in C] and not handoff['standalone_pending']
SP=read(V['successor_preservation']);assert SP['completed_binding_canonical_sha256']==digest(oldL['completed_bindings']) and SP['new_completed_bindings']==[]
assert B['active_contexts']+B['completed_input_contexts']==B['historical_contexts']==5307
assert B['new_whole_binding_closures']==0 and len(L['completed_bindings'])==96
assert request['root_selected']==M['root_selected'] and request['new_whole_binding_closures']==0
for p in OUT.glob('*.py'):ast.parse(p.read_text())
assert all(p.stat().st_size<100000000 for p in OUT.iterdir()if p.is_file())
compactbytes=len(canonical(B));assert compactbytes<100000000
save('validation-v1.json',dict(schema='Theory398ContinuityAdvisoryValidation-v1',status='PASS-ADVISORY',current_selected=M['root_selected'],parents=63,facets=555,bindings=2288,current_binding_investigations=2288,literal_subclauses=sum(len(r['literal_subclause_probes'])for r in R['rows']),active_contexts=5211,completed_inputs=96,historical_contexts=5307,tests=N,literal_sources=46,supplemental_sources=len(F['additional_source_followups']),new_supplements=len(newsrc),new_discovery_questions=len(D['questions']),current_discovery_consumer_pairs=sum(len(d['tests'])for d in D['questions']),inherited_discovery_groups=51,inherited_discovery_consumer_pairs=287,whole_binding_closures=0,independent_binding_experiment_claims=0,all_current_qualifications_retained=True,canonical_completed_inputs_sha256=digest(L['completed_bindings']),projected_compact_coverage_bytes=compactbytes,automatic_promotions=0,root_adoption_required=True))
print('PASS-ADVISORY complete exact pairs/clauses,source prefixes,current guards and every discovery consumer;compact coverage',compactbytes,'bytes')
