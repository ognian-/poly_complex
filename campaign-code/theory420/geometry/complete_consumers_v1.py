"""Append final current-version joins; propagation has zero execution credit."""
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
OP='campaign-code/theory420/root/opening/geometry-portfolio-v1.json';P=read(OP);ords=P['ordinal_list'];ownset=set(ords)
TP='campaign-code/theory419/root/successor-test-portfolio-v1.json';tests={t['ordinal']:t for t in read(TP)['tests']}
own=read(D/'proposed-records-v2.json')['records'];oi={r['ordinal']:i for i,r in enumerate(own)}
def rr(o):return ref(D/'proposed-records-v2.json','/records/'+str(oi[o]))
def comp(o,qref):
 r=own[oi[o]]
 return dict(literal_receiver=tests[o]['actual_receiver'],exact_inherited_question_or_argument_ref=qref,current_actual_result=rr(o),current_addenda=r['current_addenda'],receiver_local_attempt=r['statement'],exact_remaining_producer=r['remaining_operand'],guards=r['guards'],completed419_operands_are_inputs=True,original_parent_closed=False,independent_execution_credit=0)

# Mathematical comparisons, not inferred execution from a historical owner label.
AN={
 'physical':'The constant-leading D(t) branch now rejects every quadratic mode, but the radially varying, fractional and nonpolynomial cases and original12 endpoints remain. No inference to existence or nonexistence of an algebraic geometric realization.',
 'observer':'The nonlinear estimate is uniform only in the retained r/16 parameter neighborhood with its raw-bias guard; observation Fisher does not identify a geometric period metric.',
 'mellin':'Integer-shape selected k1 complex Laplace construction strengthens that explicit law. It does not identify the original unselected k2 four-observer family or a geometric source.',
 'bits':'The fixed fair recorder and disjoint iid tape assumption support the actual selected-law adapter. Deterministic certified acceptance does not supply physical randomness, a clock, or geometric realization.',
 'npt':'The conditional entropy lower bound applies to the actual M27 directsum M27 fixed algebra and faithful states; the reference is not the different uniform-floor objective or Floer metric.',
 'quantum':'Finite entropy with infinite initial production blocks that sufficient regularity inference; it leaves positive-time smoothing and integral absolute continuity open, so it cannot be used as a general semigroup nonexistence result.',
 'cable':'The endpoint Wentzell operator belongs to the augmented domain. Nonclosability of the original E00 action on L2 excludes that original extension; it does not obstruct the separately constructed algebraic trace pairing or supply Floer data.',
 'clock':'The explicit RJ-cJR coupled defect survives the scalar tail repair and forces J=0 under the same coupling. Distinct geometric, nonproduct and state/domain comparisons remain.',
 'af':'Distinct central PF masses force all state-preserving automorphisms to fix the center; the source minimal/simple adapter fails, while phasewise F2 amenability remains a different question.',
 'boundary':'The common-cylinder full-word Gram construction supplies the actual boundary orbit. The original marked rank3 building and its coefficient, state and clock adapters remain separate.',
 'witt':'Positive-degree kernel includes nonzero dV^k(te9) at every length and de beyond the coefficient ideal. Smooth A5/J7 crystalline F,V and AS3 norm data cannot be substituted for this singular differential kernel; full PD/Nygaard/solid comparison remains.',
 'metric':'Holomorphic deck functoriality gives a genuine Hodge metric with orthogonal Haar/Prym summands on the matched NS tower. Its existence does not produce the explicit98-dimensional period operator or identify original K3/Work2 marking; the rational averaged form fails the complex-structure identity.',
 'period':'The exact Fermat norm ratio and degree64 transfer justify the octic Gram and four phase possibilities. Retain the corrected inverse, unresolved oriented signs and full24 integral normalization. The same-W algebraic branch connection is not a global Cech/Ext calculation.'}
IN={
 'work2':'The next certified saturated Work2 chamber is one actual one-parameter path; it neither completes the84-parameter fan nor identifies the geometric period/cochain marking.',
 'inverse':'Equal determinant and Cayley-Menger volume do not repair the original symplectic compatibility defect. The changed polar receiver and original marked receiver remain distinct.',
 'sample':AN['clock'], 'cable':AN['cable'], 'physical':AN['physical'], 'recorder':AN['bits'], 'boundary':AN['boundary'], 'witt':AN['witt'],
 'geometric':'Actual NS Cartier eta representatives and compact factor4 cups strengthen source inputs. Their pullbacks are principal; no nontrivial eta_h twist on49 follows. Original Work2/K3 cochains, periods and134/367/24 markings are not constructed.',
 'heisenberg':'The actual punctured NS49 braid group acts through Heis(Fp,J) on its integral regular label module with the full98 cup and factor4. This supplies a local system, not BM chains, tethers or the original V/K/L adapter; the nonequivariant bar cone fails the required equivariance.',
 'bogomolov':'The primitive122 CM central quotient has the stated degree8 kernel and E_(3i) algebraic model. Marked4-torsion root selection and original quotient-period maps remain; the new model does not identify an existing original geometric receiver.',
 'q8':'Actual relation disks now map to bar2 chains and four Bocksteins pull back, with integral2-multiple cup primitives. The3+ comparison, total H6 and geometric cup/de Rham map are still absent; rank120 induction is not a same-rank8 extension.',
 'signed':'The chosen unit-edge Morse order stalls despite residual Smith units, so it is a bounded strategy failure and does not contradict completed419 integral acyclicity. Uniform module contraction and original geometric comparison remain.',
 'as3':'The actual quotient norm gives whole-Z3 zero norm and a free rank3 O=Z3[zeta3] crystal. This excludes trivial torsionfree target actions exactly. Geometry special-fiber curve automorphisms exclude order3 only on the canonical curve/polarized target, leaving nonpolarized target O actions and coefficient correspondences open.',
 'integral-peer':'Adaptive original Cech precision is now a guarded callable service; it does not supply the AS3 nontrivial target action, actual map, positive Witt relations or PD/Nygaard comparison.'}
paths=['campaign-code/theory420/analytic/proposed-records-v1.json','campaign-code/theory420/integral-history/proposed-records-v1.json','campaign-code/theory420/root/proposed-records-v3.json']
peer={};pr=[]
for path in paths:
 for i,r in enumerate(read(path)['records']):
  fs=r.get('family_ids',r.get('semantic_family_ids',[]));lane='analytic'if '/analytic/'in path else'integral-history'if '/integral-history/'in path else'root'
  if lane=='root':
   comments=['Use current corrected phase-v2 and matched radical/Cartier donors with the exact original receiver. Four oriented sign choices remain, and explicit Cartier classes are not projective torsion ideals. The original fixed174/312 recipes are already complete; remaining moving-family scalar transitions and Chow comparisons are distinct. The completed root relative-field factorization gives different retained degree6 factors for g1 and g2; exact pair intersections remain required before any new I2 certificate.']
  else:
   table=AN if lane=='analytic'else IN;assert not set(fs)-set(table),(lane,set(fs)-set(table));comments=[table[k]for k in fs]
  row=dict(ordinal=r['ordinal'],lane=lane,current_peer_record=ref(path,'/records/'+str(i)),actual_receiver=r['actual_receiver'],actual_changed_result=r['statement'],exact_guard=r.get('guards',dict(full_original_guard_reference=r.get('full_original_guards_ref'),current_qualified_guards=tests[r['ordinal']]['current_qualified_guards'])),exact_remaining_producer=r.get('remaining_operand',r.get('next_exact_test')),mathematical_receiver_comparison=comments,actual_evidence=r.get('evidence',[]),peer_result_advisory=True,geometry_execution_credit=0,full_original_predicate_closed=False,automatic_promotions=0)
  peer[r['ordinal']]=len(pr);pr.append(row)
save('peer-current-consumer-passes-v1.json',dict(schema='Theory420GeometryPeerConsumption-v1',rows=pr,automatic_promotions=0))
def prr(o):return ref(D/'peer-current-consumer-passes-v1.json','/rows/'+str(peer[o]))
save('per-test-passes-v2.json',dict(schema='Theory420GeometryPerTestPasses-v2',rows=[dict(ordinal=o,opening_test=ref(TP,f'/tests/{o-1}'),record=rr(o),receiver_comparison=comp(o,ref(TP,f'/tests/{o-1}/next_exact_test')),all_original_completion_predicates_preserved=True)for o in ords],automatic_promotions=0))
lp=P['literal_binding_obligations']['exact_binding_manifest']['path'];rp=P['literal_binding_obligations']['exact_routing_manifest']['path'];L=read(lp)['rows'];R=read(rp)['rows'];li={x['binding_index']:j for j,x in enumerate(L)};ri={x['binding_index']:j for j,x in enumerate(R)};lr=[]
expected_peer={r['binding_index']for r in P['literal_binding_obligations']['peer_only_owned_bindings']}
for i in P['literal_binding_obligations']['mandatory_literal_binding_indices']:
 j=i;k=i;x=L[j];route=R[k];assert x['binding_index']==route['binding_index'];bidx=x['binding_index'];oo=sorted(set(route['current_changed_producer_test_ordinals'])&ownset);po=sorted(set(route['current_changed_producer_test_ordinals'])-ownset)
 assert all(o in peer for o in po),(i,po)
 qr=ref(lp,f'/rows/{j}')
 lr.append(dict(binding_index=bidx,current_array_index=j,commitment_id=x['commitment_id'],facet_id=x['facet_id'],all_context_indices=x['all_context_indices'],full_inherited_binding=qr,exact_routing=ref(rp,f'/rows/{k}'),execution_owner=route['execution_owner'],original_question_ref=ref(lp,f'/rows/{j}/original_question'),original_completion_test_ref=ref(lp,f'/rows/{j}/original_completion_test'),current_completed419_input_refs=x['current_completed_scoped_inputs'],current_receiver_passes=[rr(o)for o in oo],current_receiver_comparisons=[dict(ordinal=o,current_comparison=ref(D/'per-test-passes-v2.json','/rows/'+str(oi[o])),exact_literal_binding=qr)for o in oo],actual_current_peer_comparisons=[prr(o)for o in po],historical_owned_peer_only_comparisons=[prr(o)for o in po]if bidx in expected_peer else[],literal_application_rule='Apply only each referenced receiver-local construction to the unchanged literal question and completion predicate; retain its exact coefficient/domain/marking/variance guards and residual. A changed donor supplies its proved subclause, never the absent original adapter or a broad closure.',all_routed_current_producers_consumed=True,full_original_predicate_closed=False,broader_parent_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('per-test-passes-v2.json',dict(schema='Theory420GeometryPerTestPasses-v2',rows=[dict(ordinal=o,opening_test=ref(TP,f'/tests/{o-1}'),record=rr(o),receiver_comparison=comp(o,ref(TP,f'/tests/{o-1}/next_exact_test')),all_original_completion_predicates_preserved=True)for o in ords],automatic_promotions=0))
# Re-pin now that the referenced v2 per-test file exists.
for r in lr:
 for a in r['current_receiver_comparisons']:a['current_comparison']['manifest']=pin(D/'per-test-passes-v2.json')
save('complete-literal-passes-v1.json',dict(schema='Theory420GeometryCompleteLiteralPasses-v1',rows=lr,opening_selector=pin(OP),context_count=len({c for r in lr for c in r['all_context_indices']}),automatic_promotions=0))
save('literal-binding-handoff-v1.json',dict(schema='Theory420GeometryLiteralHandoff-v1',complete_passes=pin(D/'complete-literal-passes-v1.json'),all_original_predicates_preserved=True,broader_parents_closed=0,peer_only_current_producers_actually_consumed=len(expected_peer),peer_only_pending_rows=0,automatic_promotions=0))
dp=P['complete_inputs']['mandatory_discussion_consumer_results']['path'];disc=[]
for i,x in enumerate(read(dp)['rows']):
 o=x['consumer_test_ordinal']
 if o not in ownset:continue
 disc.append(dict(persistent_question_id=x['persistent_question_id'],consumer_test_ordinal=o,full_discussion_question=x['full_original_question'],full_inherited_consumer=ref(dp,'/rows/'+str(i)),receiver_comparison=comp(o,x['full_original_question']),current_actual_receiver_pass=rr(o),success_predicate=x['full_original_success_predicate'],current_status='Partial; exact original completion predicate and receiver retained.',full_original_predicate_closed=False,current_local_example_cannot_close_broader_parent=True,independent_execution_credit=0,automatic_promotions=0))
save('discussion-consumer-passes-v1.json',dict(schema='Theory420GeometryDiscussionConsumers-v1',rows=disc,automatic_promotions=0))
qp=P['complete_inputs']['mandatory_current_receiver_qualifications']['path'];qrows=[]
for o in ords:
 for q in tests[o]['required_current_qualification_refs']:
  actual=resolve(q) if "manifest" in q else read(q["path"])
  qrows.append(dict(ordinal=o,full_qualification=q,record_id=actual.get('record_id'),current_actual_receiver_pass=rr(o),guard_retention='All exact guards and completed operands retained. Current explicit subclause refinements are only the pinned420 records and post-donor addenda; old broad residuals remain with original receiver scope.',full_original_predicate_closed=False,automatic_promotions=0))
save('current-qualification-consumer-passes-v1.json',dict(schema='Theory420GeometryQualificationConsumers-v1',full_current280_qualification_manifest=pin(qp),rows=qrows,automatic_promotions=0))
# Existing source/discovery provenance is immutable; append current-version consumer refs.
for typ in ['source','discovery']:
 old=D/(typ+'-consumer-passes-v1.json');rows=[]
 for i,x in enumerate(read(old)['rows']):
  o=x['consumer_test_ordinal'];rows.append(dict(consumer_test_ordinal=o,**{k:x[k]for k in ['source_id','discovery_id']if k in x},full_prior_pass=ref(old,'/rows/'+str(i)),current_actual_receiver_pass=rr(o),current_comparison=ref(D/'per-test-passes-v2.json','/rows/'+str(oi[o])),original_predicate_closed=False,independent_execution_credit=0,automatic_promotions=0))
 save(typ+'-consumer-current-addenda-v1.json',dict(schema='Theory420GeometryCurrentConsumerAddenda-v1',rows=rows,automatic_promotions=0))
succ=read(D/'successor-tests-v1.json').copy();succ['schema']='Theory420GeometrySuccessor-v2';succ['previous_version']=pin(D/'successor-tests-v1.json');succ['tests']=[]
for r in own:
 succ['tests'].append(dict(id=f't421-geometry-{r["ordinal"]:02d}',ordinal=r['ordinal'],actual_receiver=r['actual_receiver'],next_exact_test=r['remaining_operand'],current_addenda=r['current_addenda'],missing_registered_producer=dict(exact_required_input=r['remaining_operand'],registered_commitment_ids=r['parent_commitment_ids']),full_inherited_test=r['full_current_test'],current_result=rr(r['ordinal']),all_original_source_and_discovery_consumers_retained=True,all_original_completion_predicates_preserved=True,root_adoption_required=True,automatic_promotions=0))
save('successor-tests-v2.json',succ)
val=dict(schema='Theory420GeometryCoverageValidation-v1',status='PASS-ADVISORY-COVERAGE-NOT-CAMPAIGN-CLOSURE',assigned_tests=len(ords),per_test_rows=len(own),source_consumer_rows=len(read(D/'source-consumer-passes-v1.json')['rows']),discovery_consumer_rows=len(read(D/'discovery-consumer-passes-v1.json')['rows']),discussion_consumer_rows=len(disc),qualification_consumer_rows=len(qrows),literal_rows=len(lr),historical_owned_peer_only_rows=len(expected_peer),peer_only_pending_rows=0,current_peer_records_actually_consumed=len(pr),literal_contexts=len({c for r in lr for c in r['all_context_indices']}),all_assigned_tests_covered=set(oi)==ownset,all_discovery_consumers_retained=len(read(D/'discovery-consumer-passes-v1.json')['rows'])==len(P['complete_current_discovery_consumers']),all_literal_indices_consumed={r['current_array_index']for r in lr}==set(P['literal_binding_obligations']['mandatory_literal_binding_indices']),all_peer_only_rows_have_actual_current_peers=all(r['historical_owned_peer_only_comparisons']for r in lr if r['binding_index']in expected_peer),authoritative_adjudication_performed=False,automatic_promotions=0)
save('validation-v1.json',val);print(json.dumps(val,indent=2))
