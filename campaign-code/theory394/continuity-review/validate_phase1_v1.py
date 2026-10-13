"""Independent semantic checks for the frozen prospective investigation, before root selection."""
from common_v1 import *
import collections
s=read('campaign-code/theory394/execution-scope-v1.json');qdoc=read(OUT/'literal-producer-questions-v1.json.gz');Q=qdoc['rows'];oldQ=read('campaign-code/theory393/continuity-review/literal-producer-questions-v1.json.gz')['rows'];B=read(s['complete_inputs']['current_coverage'])['rows'];C=read(OUT/'candidate-catalogue-v1.json')['records'];R=read(OUT/'producer-probe-results-v1.json.gz')['rows'];P=read(OUT/'parent-substantive-passes-v1.json')['parents'];reg=read('campaign-code/theory394/root/proposed-service-registry-v1.json');G=read(OUT/'exact-shared-guard-groups-v1.json.gz')['groups'];prior=read(s['complete_inputs']['portfolio']);cache={};checked=set()
def at(ref):
 p=ref['manifest'];z=cache.get(p['path'])
 if z is None:z=read(p);cache[p['path']]=z;checked.add(p['path'])
 for k in ref['json_pointer'].strip('/').split('/'):
  if k:z=z[int(k)]if isinstance(z,list)else z[k.replace('~1','/').replace('~0','~')]
 return z
def leaves(x,p=''):
 if isinstance(x,list):return [v for i,a in enumerate(x)for v in leaves(a,p+'/'+str(i))]
 if isinstance(x,dict):return [v for k,a in x.items()for v in leaves(a,p+'/'+k)]
 return [(p,x)]
keys=['binding_index','commitment_id','facet_id','all_historical_context_indices','literal_facet_question','literal_completion_test','guards','original_parent_question','original_parent_completion_test','original_question_ref','original_registered_test_payload','registered_producer_obligation']
for i,(q,o,b,r)in enumerate(zip(Q,oldQ,B,R)):
 assert all(q[k]==o[k]for k in keys),(i,'literal changed')
 assert q['incoming_current_residual']==b['current_residual']
 assert q['all_historical_context_indices']==b['all_context_indices']
 assert digest(q['new_prospective_query_operands'])==q['query_sha256']==r['question_sha256']
 assert [(t['literal_completion_pointer'],t['required_original_operand'])for t in r['literal_subclause_probes']]==leaves(q['literal_completion_test'])
 assert not r['whole_binding_closed'] and r['automatic_promotions']==0
 assert r['service_probe']['executed_mathematical_services']==0
 assert r['service_probe']['inspected_contract_indices']==list(range(190))
 assert r['service_probe']['matching_typed_input_contracts']==[]
 assert len(r['bounded_all73_candidate_incidence'])==73
 assert digest(G[r['exact_guard_group']]['exact_receiver_predicate_tuple'])==r['exact_guard_group']
 assert i in G[r['exact_guard_group']]['binding_indices']
 assert all(not t['original_operand_discharged']for t in r['literal_subclause_probes'])
assert len(Q)==len(R)==2290 and len({q['facet_id']for q in Q})==556
assert len(P)==63 and {p['commitment_id']for p in P}==set(s['carried_commitment_ids'])
for q,p in zip(s['questions'],P):
 assert q['question']==p['original_parent_question']and q['completion_test']==p['original_completion_test']
 assert p['all_binding_indices']==[r['binding_index']for r in Q if r['commitment_id']==q['commitment_id']]
 assert len(p['receiver_local_argument'])>200 and p['reviewed_changed_candidate_ordinals']
 assert not p['broader_parent_closed']
assert len(C)==73 and [c['ordinal']for c in C]==list(range(1,74))
assert {x for c in C for x in c['consumes_record_ids']}>={x['record_id']for x in prior['complete_consumption_mapping']}
for c in C:
 assert at(c['current_receiver_ref'])['actual_receiver']==c['actual_receiver']
 assert c['historical_controls_not_reasserted_as_current']
 assert len(c['guards'])>0
 original=at(c['full_original_record_refs'][0]);assert original['statement']==c['statement']and original['remaining_operand']==c['remaining_operand']
 assert not c['native_composable']and c['automatic_promotions']==0
oldreg=read(reg['previous_registry']);assert reg['services'][:188]==oldreg['services']and len(reg['services'])==190
probe=read(OUT/'crossline-metric-probe-v1.json');assert len(probe['rows'])==4
assert [r['positive_solution']for r in probe['rows']]==[True,False,False,False]
assert all(r['forced_isotropic_vectors']for r in probe['rows'][1:])
assert all(r['split_metric_original_B_commutator_rank']>0 and r['split_metric_original_Bt_commutator_rank']>0 for r in probe['rows'][1:])
assert sum(len(r['literal_subclause_probes'])for r in R)==3311
assert sum(len(q['all_historical_context_indices'])for q in Q)==5213
assert len(read(s['local_debt_lifecycle'])['completed_bindings'])==94
save('phase1-validation-v1.json',dict(schema='Theory394ContinuityPhase1Validation-v1',status='PASS-ADVISORY-PHASE1',counts=dict(parents=63,facets=556,bindings=2290,literal_subclauses=3311,active_contexts=5213,historical_contexts=5307,completed_inputs=94,current_candidates=73,inherited_candidates_consumed=72,current_contracts=188,new_contracts=2,exact_guard_groups=len(G),current_receiver_provenance_documents_checked=len(checked),new_metric_controls=4),literal_predicates_preserved=True,current_receivers_semantically_resolved=True,obsolete_missing_input_claims_not_reasserted=True,no_literal_payload_cast_to_service=True,independent_binding_experiments=0,whole_binding_closures=0,phase2_requires_actual_root_selected_and_runtime=True,script=pin(OUT/'validate_phase1_v1.py'),automatic_promotions=0))
print('PASS phase1: literal2290/3311 coverage; all63 fresh parent comparisons; current73 receiver provenance; exact190 contract declarations; new4 metric controls; no whole closure.')
