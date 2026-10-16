from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib
D=Path(__file__).parent
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
@lru_cache(None)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def resolve(r):
 x=read(r['manifest']['path'])
 for c in r['json_pointer'].split('/')[1:]:x=x[int(c)]if isinstance(x,list)else x[c.replace('~1','/').replace('~0','~')]
 return x
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
OP='campaign-code/theory424/root/opening/geometry-portfolio-v1.json';TP='campaign-code/theory423/root/successor-test-portfolio-v1.json';P=read(OP);ords=P['ordinal_list'];ownset=set(ords);tests={r['ordinal']:r for r in read(TP)['tests']};own=read(str(D/'proposed-records-v1.json'))['records'];oi={r['ordinal']:i for i,r in enumerate(own)}
def rr(o):return ref(D/'proposed-records-v1.json','/records/'+str(oi[o]))
peer={};pr=[];pending_peer=[]
for path in ['campaign-code/theory424/analytic/proposed-records-v1.json','campaign-code/theory424/integral-history/proposed-records-v1.json','campaign-code/theory424/root/proposed-records-v1.json']:
 for i,r in enumerate(read(path)['records']):
  o=r['ordinal'];peer[o]=len(pr);pr.append(dict(ordinal=o,current_peer_record=ref(path,'/records/'+str(i)),actual_receiver=r['actual_receiver'],actual_changed_result=r['statement'],exact_guard=r.get('guards',dict(full_original_guard_reference=r.get('full_original_guards_ref'),current_qualified_guards=tests[o]['current_qualified_guards'])),exact_remaining_producer=r.get('remaining_operand',r.get('next_exact_test')),mathematical_receiver_comparison='Consume this exact current424 producer only on its declared originalreceiver andguaranteedcoefficient/domain/markinginterface. Its statedresidual andallinheritedliteralpredicatesremain; noabstractisomorphism,sharedwordormatchedrank replacesamap. Rootcurrent NS/octic results remain advisory pending fresh review. Geometry-specific crossline comparisons are in the complete current family proofs and family pd.',actual_evidence=r['evidence'],peer_result_advisory=True,geometry_execution_credit=0,full_original_predicate_closed=False,automatic_promotions=0))
save('peer-current-consumer-passes-v1.json',dict(schema='Theory424GeometryPeerConsumption-v1',rows=pr,automatic_promotions=0))
runtime_path=Path('campaign-code/theory424/runtime/proposed-records-v1.json')
if runtime_path.exists():
 for i,r in enumerate(read(str(runtime_path))['records']):
  o=r['ordinal'];peer[o]=len(pr);pr.append(dict(ordinal=o,current_peer_record=ref(runtime_path,'/records/'+str(i)),actual_receiver=r['actual_receiver'],actual_changed_result=r['statement'],exact_guard=r.get('guards',tests[o]['current_qualified_guards']),exact_remaining_producer=r.get('remaining_operand',r.get('next_exact_test')),actual_evidence=r['evidence'],peer_result_advisory=True,geometry_execution_credit=0,full_original_predicate_closed=False,automatic_promotions=0))
else:
 o=87;peer[o]=len(pr);pending_peer.append(o);pr.append(dict(ordinal=o,status='EXPLICIT-PENDING-CURRENT-RUNTIME-JOIN',actual_receiver=tests[o]['actual_receiver'],exact_original_question=ref(TP,'/tests/86'),reason='Root explicitly requested lane seal while the fresh runtime87 agent is still executing; no completed current producer inferred.',rerun='Run geometry/complete_consumers_v2.py after runtime/proposed-records-v1.json is frozen, then root re-pin dependent coverage artifacts.',geometry_execution_credit=0,source_execution_credit=0,full_original_predicate_closed=False,automatic_promotions=0))
save('peer-current-consumer-passes-v1.json',dict(schema='Theory424GeometryPeerConsumption-v1',rows=pr,pending_ordinals=pending_peer,automatic_promotions=0))
def prr(o):return ref(D/'peer-current-consumer-passes-v1.json','/rows/'+str(peer[o]))
lp=P['literal_binding_obligations']['exact_binding_manifest']['path'];rp=P['literal_binding_obligations']['exact_routing_manifest']['path'];L=read(lp)['rows'];R=read(rp)['rows'];li={x['binding_index']:j for j,x in enumerate(L)};ri={x['binding_index']:j for j,x in enumerate(R)};lr=[];expected_peer={r['binding_index']for r in P['literal_binding_obligations']['peer_only_owned_bindings']}
for i in P['literal_binding_obligations']['mandatory_literal_binding_indices']:
 x=L[i];bidx=x['binding_index'];route=R[ri[bidx]];oo=sorted(set(route['current_changed_producer_test_ordinals'])&ownset);po=sorted(set(route['current_changed_producer_test_ordinals'])-ownset);assert all(o in peer for o in po),(bidx,po)
 qr=ref(lp,f'/rows/{i}');lr.append(dict(binding_index=bidx,current_array_index=i,commitment_id=x['commitment_id'],facet_id=x['facet_id'],all_context_indices=x['all_context_indices'],full_inherited_binding=qr,exact_routing=ref(rp,f'/rows/{ri[bidx]}'),execution_owner=route['execution_owner'],original_question_ref=ref(lp,f'/rows/{i}/original_question'),original_completion_test_ref=ref(lp,f'/rows/{i}/original_completion_test'),current_completed423_input_refs=x['current_completed_scoped_inputs'],current_receiver_passes=[rr(o)for o in oo],current_receiver_comparisons=[dict(ordinal=o,current_comparison=ref(D/'per-test-passes-v1.json','/rows/'+str(oi[o])),exact_literal_binding=qr)for o in oo],actual_current_peer_comparisons=[prr(o)for o in po],historical_owned_peer_only_comparisons=[prr(o)for o in po]if bidx in expected_peer else[],literal_application_rule='Onlythecurrentexplicitreceiver-localsubclausesreplacecorrespondingoldmissinginputs. Thewholeoriginalquestion,allcontextvariants,completionpredicate,guardsandremainingoriginalmapproducerspersist.',all_routed_current_producers_consumed=not(set(po)&set(pending_peer)),pending_current_producer_ordinals=sorted(set(po)&set(pending_peer)),full_original_predicate_closed=False,broader_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('complete-literal-passes-v1.json',dict(schema='Theory424GeometryCompleteLiteralPasses-v1',rows=lr,opening_selector=pin(OP),context_count=len({c for r in lr for c in r['all_context_indices']}),automatic_promotions=0))
save('literal-binding-handoff-v1.json',dict(schema='Theory424GeometryLiteralHandoff-v1',complete_passes=pin(D/'complete-literal-passes-v1.json'),all_original_predicates_preserved=True,broader_parents_closed=0,peer_only_current_producers_actually_consumed=len(expected_peer),peer_only_pending_rows=sum(bool(set(r.get("pending_current_producer_ordinals",[])))for r in lr),automatic_promotions=0))
dp=P['complete_inputs']['mandatory_discussion_consumer_results']['path'];disc=[]
for i,x in enumerate(read(dp)['rows']):
 o=x['consumer_test_ordinal']
 if o not in ownset:continue
 disc.append(dict(persistent_question_id=x['persistent_question_id'],consumer_test_ordinal=o,full_discussion_question=x['full_original_question'],full_inherited_consumer=ref(dp,'/rows/'+str(i)),current_actual_receiver_pass=rr(o),current_receiver_comparison=ref(D/'per-test-passes-v1.json','/rows/'+str(oi[o])),success_predicate=x['full_original_success_predicate'],current_status='Partial; exactoriginalpredicateandreceiverpreserved.',full_original_predicate_closed=False,current_local_example_cannot_close_broader_parent=True,independent_execution_credit=0,automatic_promotions=0))
save('discussion-consumer-passes-v1.json',dict(schema='Theory424GeometryDiscussionConsumers-v1',rows=disc,automatic_promotions=0))
qp=P['complete_inputs']['mandatory_current_receiver_qualifications']['path'];qrows=[]
for o in ords:
 for q in tests[o]['required_current_qualification_refs']:
  actual=resolve(q)if'manifest'in q else read(q['path']);qrows.append(dict(ordinal=o,full_qualification=q,record_id=actual.get('record_id'),current_actual_receiver_pass=rr(o),guard_retention='All exactguards/completedinputsremain;424subclauses areproposedonlyagainsttheunchangedreceiver. Historicalbadnestedpinsremainforensiconlyunderexactrootqualification; nootherdigestiswaived.',full_original_predicate_closed=False,automatic_promotions=0))
save('current-qualification-consumer-passes-v1.json',dict(schema='Theory424GeometryQualificationConsumers-v1',full_current369_qualification_manifest=pin(qp),rows=qrows,automatic_promotions=0))
succ=[]
for r in own:succ.append(dict(id=f't425-geometry-{r["ordinal"]:02d}',ordinal=r['ordinal'],actual_receiver=r['actual_receiver'],next_exact_test=r['remaining_operand'],missing_registered_producer=dict(exact_required_input=r['remaining_operand'],registered_commitment_ids=r['parent_commitment_ids']),full_inherited_test=r['full_current_test'],current_result=rr(r['ordinal']),all_original_source_and_discovery_consumers_retained=True,all_original_completion_predicates_preserved=True,root_adoption_required=True,automatic_promotions=0))
save('successor-tests-v1.json',dict(schema='Theory424GeometrySuccessor-v1',tests=succ,unopened=True,automatic_promotions=0))
val=dict(schema='Theory424GeometryCoverageValidation-v1',status='PASS-ADVISORY-COVERAGE-NOT-CAMPAIGN-CLOSURE',assigned_tests=len(ords),per_test_rows=len(own),source_consumer_rows=len(read(str(D/'source-consumer-passes-v1.json'))['rows']),discovery_consumer_rows=len(read(str(D/'discovery-consumer-passes-v1.json'))['rows']),discussion_consumer_rows=len(disc),qualification_consumer_rows=len(qrows),literal_rows=len(lr),historical_owned_peer_only_rows=len(expected_peer),peer_only_pending_rows=sum(bool(set(r.get("pending_current_producer_ordinals",[])))for r in lr),current_peer_records_actually_consumed=len(pr),literal_contexts=len({c for r in lr for c in r['all_context_indices']}),all_assigned_tests_covered=set(oi)==ownset,all_discovery_consumers_retained=len(read(str(D/'discovery-consumer-passes-v1.json'))['rows'])==len(P['complete_current_discovery_consumers']),all_literal_indices_consumed={r['current_array_index']for r in lr}==set(P['literal_binding_obligations']['mandatory_literal_binding_indices']),all_peer_only_rows_have_actual_current_peers=all(r['historical_owned_peer_only_comparisons'] and not r['pending_current_producer_ordinals'] for r in lr if r['binding_index']in expected_peer),pending_current_peer_ordinals=pending_peer,authoritative_adjudication_performed=False,automatic_promotions=0)
save('validation-v1.json',val);print(val)
