from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib,datetime
D=Path('campaign-code/theory419/geometry')
@lru_cache(None)
def read(p):
 p=Path(p); return json.load(gzip.open(p,'rt') if p.suffix=='.gz' else open(p))
@lru_cache(None)
def pin(p):
 p=Path(p); b=p.read_bytes(); return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,ptr):return dict(manifest=pin(p),json_pointer=ptr,full_record_preserved=True)
def resolve(r):
 o=read(r['manifest']['path'])
 for a in r['json_pointer'].split('/')[1:]:o=o[int(a)] if isinstance(o,list) else o[a.replace('~1','/').replace('~0','~')]
 return o
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
TP='campaign-code/theory418/root/successor-test-portfolio-v1.json';OP='campaign-code/theory419/root/opening/geometry-portfolio-v1.json';P=read(OP);ords=P['ordinal_list'];tests={t['ordinal']:t for t in read(TP)['tests']};X=read(str(D/'family-results-v1.json'));M=X['test_families'];F=X['families']
discussion_path=P['complete_inputs']['mandatory_discussion_consumer_results']['path']
P['mandatory_discussion_consumers']=[dict(persistent_question_id=x['persistent_question_id'],consumer_test_ordinal=x['consumer_test_ordinal'],question=x['full_original_question'])for x in read(discussion_path)['rows']if x['consumer_test_ordinal']in ords]
def fr(k):return ref(D/'family-results-v1.json','/families/'+k)
records=[]
for o in ords:
 t=tests[o];fs=M[str(o)];records.append(dict(id=f't419-geometry-{o:02d}',ordinal=o,lane='geometry',record_kind='scoped-result',actual_receiver=t['actual_receiver'],statement=' '.join(F[k]['result'] for k in fs),construction=' '.join(F[k]['result'] for k in fs),family_ids=fs,evidence=list({p['path']:p for k in fs for p in F[k]['evidence']}.values()),proof=pin(D/'geometry-derivations-v1.md'),authority_class='written-proof-and-exact-computation-advisory',authority='written-proof-and-exact-computation-advisory',guards=t['current_qualified_guards']+[F[k]['falsifier'] for k in fs],remaining_operand=' '.join(F[k]['remaining'] for k in fs),next_exact_test=' '.join(F[k]['remaining'] for k in fs),source_ids=t['source_action_ordinals'],parent_commitment_ids=t['missing_registered_producer']['registered_commitment_ids'],full_current_test=ref(TP,f'/tests/{o-1}'),full_inherited_test=t.get('full_inherited_question_and_guards_ref'),completed_results_are_inputs=True,full_parent_closed=False,broader_parent_closed=False,full_original_predicate_closed=False,native_ports=0,native_composable=False,semantic_executable=False,root_adjudicated=False,automatic_promotions=0,root_adoption_required=True))
save('proposed-records-v1.json',dict(schema='Theory419GeometryProposedRecords-v1',records=records,automatic_promotions=0));rindex={r['ordinal']:i for i,r in enumerate(records)}
def rr(o):return ref(D/'proposed-records-v1.json',f'/records/{rindex[o]}')
def comp(o,qref):return dict(literal_receiver=tests[o]['actual_receiver'],exact_inherited_question_or_argument_ref=qref,current_family_probes=[fr(k) for k in M[str(o)]],comparison_rule='Apply only the explicitly constructed subclauses in each referenced family to this unchanged literal receiver. The family residual and falsifier retain the exact missing producer; no broad predicate closes. Completed418 operands are inputs and current419 proposed subclauses supersede stale missing-input prose only after root review.',parent_commitment_ids=tests[o]['missing_registered_producer']['registered_commitment_ids'],exact_missing_registered_producer=dict(commitment_ids=tests[o]['missing_registered_producer']['registered_commitment_ids'],inputs=[F[k]['remaining']for k in M[str(o)]]),receiver_local_attempt=[dict(family=k,construction_or_rejection=F[k]['result'],exact_guard=F[k]['falsifier'])for k in M[str(o)]],original_parent_closed=False,independent_execution_credit=0)
save('per-test-passes-v1.json',dict(schema='Theory419GeometryPerTestPasses-v1',rows=[dict(ordinal=o,opening_test=ref(TP,f'/tests/{o-1}'),record=rr(o),receiver_comparison=comp(o,ref(TP,f'/tests/{o-1}/next_exact_test')),all_original_completion_predicates_preserved=True) for o in ords],automatic_promotions=0))
# Pin the exact literal source/discovery arguments and a current receiver-local comparison;
# never copy their 18MB parent ontology or count propagation as research.
sp=P['complete_inputs']['source_consumer_probes']['path'];sr=[]
for i,x in enumerate(read(sp)['rows']):
 o=x['consumer_test_ordinal']
 if o not in ords:continue
 qr=ref(sp,f'/rows/{i}');sr.append(dict(source_id=x['source_id'],consumer_test_ordinal=o,full_source_consumer_record=qr,all_primary_source_consumer_views=x.get('all_primary_source_consumer_views',[qr]),receiver_comparison=comp(o,qr),current_actual_receiver_pass=rr(o),full_original_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('source-consumer-passes-v1.json',dict(schema='Theory419GeometrySourceConsumers-v1',rows=sr,automatic_promotions=0))
dr=[]
for x in P['complete_current_discovery_consumers']:
 o=x['consumer_test_ordinal'];arg=resolve(x['complete_current_question']);dr.append(dict(discovery_id=x['discovery_id'],consumer_test_ordinal=o,complete_current_question=x['complete_current_question'],inherited_argument_sha256=hashlib.sha256(json.dumps(arg,sort_keys=True).encode()).hexdigest(),receiver_comparison=comp(o,x['complete_current_question']),current_actual_receiver_pass=rr(o),full_original_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('discovery-consumer-passes-v1.json',dict(schema='Theory419GeometryDiscoveryConsumers-v1',rows=dr,automatic_promotions=0))
lp=P['literal_binding_obligations']['exact_binding_manifest']['path'];rp=P['literal_binding_obligations']['exact_routing_manifest']['path'];L=read(lp)['rows'];R=read(rp)['rows'];lr=[]
peer={}
for path in ['campaign-code/theory419/integral-history/proposed-records-v1.json','campaign-code/theory419/analytic/proposed-records-v1.json','campaign-code/theory419/root/proposed-records-v2.json']:
 if not Path(path).exists():continue
 for i,r in enumerate(read(path)['records']):peer[r['ordinal']]=(r,ref(path,f'/records/{i}'))
peeroperand=[pin(p) for p in ['campaign-code/theory419/integral-history/as3-deck-v1.json','campaign-code/theory419/root/octic/exceptional-characters-output-v1.json','campaign-code/theory419/root/marking/ns-cellular-prym-output-v1.json']]
for i in P['literal_binding_obligations']['mandatory_literal_binding_indices']:
 x=L[i];route=R[i];os=sorted(set(route['current_changed_producer_test_ordinals'])&set(ords));prs=[]
 if not os:
  for o in route['current_changed_producer_test_ordinals']:
   if o in peer:
    r,pr=peer[o];prs.append(dict(ordinal=o,current_peer_record=pr,actual_receiver=r.get('actual_receiver'),changed_result=r.get('statement',r.get('construction')),guard=r.get('guards'),next_exact_test=r.get('next_exact_test',r.get('remaining_operand'))))
   elif o in [77,88,89]:
    ks=['octic']if o==77 else ['conic']if o==89 else ['conic','octic','conductor']
    prs.append(dict(ordinal=o,current_exact_test=ref(TP,f'/tests/{o-1}'),current_peer_operand_pins=list({e['path']:e for k in ks for e in F[k]['evidence']}.values()),receiver_comparison=dict(actual_receiver=tests[o]['actual_receiver'],changed_results=[F[k]['result']for k in ks],exact_missing_producer=tests[o]['next_exact_test'],original_marking_guard='For77 the new exceptional-sector inverse and actual deRham map remain conditional on independent admission and do not identify the selected source cycle. For89 the compact NS cellular/Prym/Haar candidate strengthens geometric inputs but not original4/18/84/134 markings. For88 the current specific pencil pass must be supplied separately before final seal; octic and NS dimensions do not replace it.',guards=[F[k]['falsifier']for k in ks]),root_authoritative_adoption_pending=True,original_predicate_closed=False,geometry_execution_credit=0))
   else:prs.append(dict(ordinal=o,current_exact_test=ref(TP,f'/tests/{o-1}'),current_opening_routing=ref(rp,f'/rows/{i}'),current_peer_operand_pins=peeroperand if o in [26,27,42,48,67] else [],status='Current producer execution belongs to peer/root; final packet comparison pending root integration.',original_predicate_closed=False,geometry_execution_credit=0))
 lr.append(dict(binding_index=i,current_array_index=i,commitment_id=x['commitment_id'],facet_id=x['facet_id'],all_context_indices=x['all_context_indices'],full_inherited_binding=ref(lp,f'/rows/{i}'),exact_routing=ref(rp,f'/rows/{i}'),execution_owner=route['execution_owner'],original_question_ref=ref(lp,f'/rows/{i}/original_question'),original_completion_test_ref=ref(lp,f'/rows/{i}/original_completion_test'),current_receiver_passes=[rr(o) for o in os],current_receiver_comparisons=[comp(o,ref(lp,f'/rows/{i}')) for o in os],historical_owned_peer_only_comparisons=prs,full_original_predicate_closed=False,broader_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('complete-literal-passes-v1.json',dict(schema='Theory419GeometryCompleteLiteralPasses-v1',rows=lr,opening_selector=pin(OP),context_count=len(set(c for r in lr for c in r['all_context_indices'])),automatic_promotions=0))
save('literal-binding-handoff-v1.json',dict(schema='Theory419GeometryLiteralHandoff-v1',complete_passes=pin(D/'complete-literal-passes-v1.json'),all_original_predicates_preserved=True,broader_parents_closed=0,peer_only_current_producer_adoption_pending=True,automatic_promotions=0))
succ=[]
for r in records:succ.append(dict(id=f"t420-geometry-{r['ordinal']:02d}",ordinal=r['ordinal'],actual_receiver=r['actual_receiver'],next_exact_test=r['next_exact_test'],missing_registered_producer=dict(exact_required_input=r['remaining_operand'],registered_commitment_ids=r['parent_commitment_ids']),full_inherited_test=ref(TP,f"/tests/{r['ordinal']-1}"),current_result=rr(r['ordinal']),all_original_source_and_discovery_consumers_retained=True,all_original_completion_predicates_preserved=True,root_adoption_required=True,automatic_promotions=0))
save('successor-tests-v1.json',dict(schema='Theory419GeometrySuccessor-v1',tests=succ,unopened=True,automatic_promotions=0))
new=[]
for k in F:
 if F[k]['peer_only']:continue
 consumers=[o for o in ords if k in M[str(o)]];new.append(dict(id=f't419-geometry-{k}-successor',question=F[k]['remaining'],proposal=F[k]['result'],guard=F[k]['falsifier'],falsifier=F[k]['falsifier'],consumer_test_ordinals=consumers,declared_primary_next_questions_by_consumer={str(o):dict(question=F[k]['remaining'],actual_receiver=tests[o]['actual_receiver'],current_result=rr(o)) for o in consumers},parents=sorted({p for o in consumers for p in tests[o]['missing_registered_producer']['registered_commitment_ids']}),evidence=F[k]['evidence'],authority='written/exact advisory; unfinished residual',peer_only=F[k]['peer_only'],root_adoption_required=True,automatic_promotions=0))
save('new-discoveries-v1.json',dict(schema='Theory419GeometryDiscoveries-v1',discoveries=new,automatic_promotions=0))
save('validation-v1.json',dict(schema='Theory419GeometryCoverageValidation-v1',status='PASS-ADVISORY-COVERAGE-NOT-CAMPAIGN-CLOSURE',assigned_tests=len(ords),per_test_rows=len(records),source_consumer_rows=len(sr),discovery_consumer_rows=len(dr),literal_rows=len(lr),historical_owned_peer_only_rows=sum(bool(r['historical_owned_peer_only_comparisons']) for r in lr),peer_only_pending_rows=sum(any('status' in x for x in r['historical_owned_peer_only_comparisons'])for r in lr),literal_contexts=len(set(c for r in lr for c in r['all_context_indices'])),all_assigned_tests_covered=set(rindex)==set(ords),all_discovery_consumers_retained=len(dr)==len(P['complete_current_discovery_consumers']),all_literal_indices_consumed={r['binding_index']for r in lr}==set(P['literal_binding_obligations']['mandatory_literal_binding_indices']),authoritative_adjudication_performed=False,automatic_promotions=0))
print('Assembled',len(records),'tests',len(sr),'source',len(dr),'discovery',len(lr),'literal; peer-only',sum(bool(r['historical_owned_peer_only_comparisons'])for r in lr))

# Mandatory independent discussion question/consumer pairs, retained under existingparents.
disc=[]
for x in P['mandatory_discussion_consumers']:
 o=x['consumer_test_ordinal'];q=resolve(x['question']);disc.append(dict(persistent_question_id=x['persistent_question_id'],consumer_test_ordinal=o,full_discussion_question=x['question'],receiver_comparison=comp(o,x['question']),current_actual_receiver_pass=rr(o),success_predicate=q['success_predicate'],current_status='partial; exactoriginalmarkingandreceiverproducersretained',full_original_predicate_closed=False,current_local_example_cannot_close_broader_parent=True,Picard0_Brauer_and_original_marking_preserved=True,independent_execution_credit=0,automatic_promotions=0))
save('discussion-consumer-passes-v1.json',dict(schema='Theory419GeometryDiscussionConsumers-v1',rows=disc,mandatory_pair_count=len(P['mandatory_discussion_consumers']),automatic_promotions=0))
print('discussion',len(disc))
