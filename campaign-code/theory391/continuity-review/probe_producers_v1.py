from common_v1 import *
from parent_boundaries_v1 import P
import collections
s=read('campaign-code/theory391/execution-scope-v1.json');Q=read(OUT/'literal-producer-questions-v1.json.gz')['rows'];C=read(OUT/'candidate-catalogue-v1.json')['records'];B=read(s['complete_inputs']['current_coverage'])['rows']
assert set(P)==set(s['carried_commitment_ids'])
regp='campaign-code/theory391/root/proposed-service-registry-v2.json';reg=read(regp);old=read(reg['previous_registry'])['services'];assert len(old)==177 and reg['services'][:177]==old and len(reg['services'])==182
freeze=save('candidate-freeze-v2.json',dict(schema='Theory391ExactProducerCandidateFreeze-v2',utc=utc(),previous=pin(OUT/'candidate-freeze-v1.json'),question_freeze=pin(OUT/'question-freeze-v1.json'),catalogue=pin(OUT/'candidate-catalogue-v1.json'),registry=pin(regp),existing_service_prefix_exact=True,counts=dict(candidates=69,current_services=177,new_candidate_contracts=5),proposal_feedback='The initial five contracts lacked uniform strict public envelopes. Root v2 retains the same mathematics with corrected input/output schemas. Only v2 is inspected in this probe; no v1 executable acceptance is inferred.',search_has_run=False,automatic_promotions=0))
service_rules=[]
for i,r in enumerate(reg['services']):
 service_rules.append(dict(index=i,id=r['id'],input_schema=r.get('input_schema'),output_schema=r.get('output_schema'),native_composable=r.get('native_composable',False),current_or_proposed='current-prefix'if i<177 else'new-candidate',actual_contract=ptr(regp,'/services/'+str(i))))
sp=save('typed-service-catalogue-v1.json',dict(schema='Theory391TypedServiceProbeCatalogue-v1',services=service_rules,independent_execution_claimed=False,automatic_promotions=0))
donors=[]
for c in C:
 donors.append(dict(id=c['id'],ordinal=c['ordinal'],actual_scoped_statement=c['statement'],exact_donor_guards=c['guards'],manual_receiver_boundary=c['remaining_operand'],new_producer_or_guard_change=c['statement'],precise_next_probe=c['next_exact_test'],actual_evidence=c['evidence'],whole_binding_completion_recommended=False,automatic_promotions=0))
dp=save('reviewed-donor-guard-decisions-v1.json',dict(schema='Theory391ManualDonorBoundaryDecisions-v1',records=donors,authority='Fresh manual derivation/receiver inspection; advisory to root, not automatic promotion.',automatic_promotions=0))
parents=[]
for q in s['questions']:
 cid=q['commitment_id'];watch,argument=P[cid];watch=sorted(set(watch)|{c['ordinal']for c in C if cid in c['parents']})
 parents.append(dict(commitment_id=cid,original_parent_question=q['question'],original_completion_test=q['completion_test'],full_question_ref=q['full_question_ref'],all_binding_indices=[z['binding_index']for z in Q if z['commitment_id']==cid],reviewed_changed_candidate_ordinals=watch,receiver_local_argument=argument,watch_lines=q['watch_lines'],watch_inputs=q['watch_inputs'],status='pending-after-fresh-exact-producer-investigation',broader_parent_closed=False,automatic_promotions=0))
pidx={r['commitment_id']:i for i,r in enumerate(parents)};pp=save('parent-substantive-passes-v1.json',dict(schema='Theory391FreshParentInvestigations-v1',parents=parents,count=63,authority='Each argument is a manually reviewed donor/receiver boundary; per-binding original predicates remain pinned. A shared argument does not claim independent execution per binding.',automatic_promotions=0))
rows=[];groups={};pair_counts=collections.Counter()
for q,b in zip(Q,B):
 i=q['binding_index'];assert b['binding_index']==i;cid=q['commitment_id'];par=parents[pidx[cid]];watch=par['reviewed_changed_candidate_ordinals'];oldinputs=set(b['current_completed_clause_inputs'])
 direct=[c['ordinal']for c in C if oldinputs.intersection(c['consumes_record_ids'])]
 decisions=[]
 for c in C:
  n=c['ordinal'];classification='exact-consumed-clause-successor'if n in direct else'manual-receiver-producer-watch'if n in watch else'outside-this-bounded-receiver-investigation'
  pair_counts[classification]+=1
  decisions.append([n,classification])
 # Literal payloads retain tests/falsifiers; none is a typed public executable input.
 payload=q['original_registered_test_payload'];supplied_schema=payload.get('schema')if isinstance(payload,dict)else None
 contracts=[r['index']for r in service_rules if supplied_schema is not None and supplied_schema==r['input_schema']]
 assert contracts==[]
 tup={k:q[k]for k in ['literal_facet_question','literal_completion_test','original_parent_question','original_parent_completion_test','guards','incoming_current_residual']};g=digest(tup);groups.setdefault(g,dict(exact_receiver_predicate_tuple=tup,binding_indices=[]))['binding_indices'].append(i)
 rows.append(dict(binding_index=i,commitment_id=cid,facet_id=q['facet_id'],literal_question=ptr(OUT/'literal-producer-questions-v1.json.gz','/rows/'+str(i)),question_sha256=q['query_sha256'],exact_guard_group=g,current_direct_candidate_ordinals=direct,manual_watch_candidate_ordinals=watch,bounded_all69_candidate_incidence=decisions,exact_parent_investigation=ptr(OUT/'parent-substantive-passes-v1.json','/parents/'+str(pidx[cid])),actual_applicability_decision='The explicitly consumed current clause is a valid scoped sub-input subject to its full donor boundary; no listed donor supplies this full original completion predicate.'if direct else'The current inspected producers change the prospective construction options, but no receiver-local transport satisfying this exact literal predicate is supplied.',precise_remaining_original_operand=q['incoming_current_residual'],current_scoped_missing_operands=[dict(ordinal=n,donor_boundary_ref=ptr(OUT/'reviewed-donor-guard-decisions-v1.json','/records/'+str(n-1)+'/manual_receiver_boundary'))for n in sorted(set(direct+watch))],service_probe=dict(catalogue=sp,inspected_contract_indices=list(range(182)),supplied_typed_input_schema=supplied_schema,matching_typed_input_contracts=contracts,result='No literal registered payload supplies a typed mathematical service input. Textual predicates do not authorize manufacture of one; proposed receiver constructions remain explicit next actions.',executed_mathematical_services=0),reopening='Supply the exact original operand under its pinned guards, or execute the current donor next probe plus an actual map into this receiver. New scoped facts replace their old missing subclauses only, never the full parent.',whole_binding_closed=False,automatic_promotions=0))
rp=save('producer-probe-results-v1.json.gz',dict(schema='Theory391ExactProducerInvestigation-v1',question_freeze=pin(OUT/'question-freeze-v1.json'),candidate_freeze=freeze,rows=rows,counts=dict(bindings=2290,candidate_pairs=len(rows)*69,service_contract_inspections=len(rows)*182,exact_guard_groups=len(groups),candidate_decisions=dict(pair_counts)),probe_kind='Exact incidence plus manually reviewed mathematical receiver guards. No lexical rank, automatic schema cast or theorem promotion.',independent_mathematical_experiments_per_binding=0,whole_binding_closures=0,automatic_promotions=0))
save('exact-shared-guard-groups-v1.json.gz',dict(schema='Theory391ExactSharedGuards-v1',groups=groups,grouping_rule='Canonical equality of complete literal receiver tuple only.',automatic_promotions=0))
save('producer-probe-validation-v1.json',dict(status='PASS-ADVISORY',counts=dict(bindings=len(rows),parents=len(parents),facets=len({r['facet_id']for r in rows}),candidate_pairs=2290*69,current_services=177,new_proposed_services=5),complete_order=True,all_parent_arguments_current=True,literal_predicates_rewritten=False,typed_input_schema_matches=0,automatic_promotions=0,probe=rp))
print('Probed',len(rows),'literal bindings against69 current scoped donors and182 typed contract declarations. No original receiver execution or whole closure inferred.')
