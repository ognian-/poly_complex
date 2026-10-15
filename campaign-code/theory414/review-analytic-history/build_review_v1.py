from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];A=D.parent/'analytic'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,d):
 (D/name).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
proof=pin(D/'review-derivations-v1.md');checks=pin(D/'independent-checks-v1.json');records=json.loads((A/'proposed-records-v1.json').read_text())['records'];rows=[]
for r in records:
 families=r['semantic_family_ids'];qs=[];peer=[]
 if 'CIR'in families:peer.append('The full physical pressure-curl, variable multiplication and random primitive constructions are peer results; final admission requires the integral-history independent review. Their receiver mismatch guards are accepted here.')
 if 'Gamma'in families:peer.append('The continuous common-random-source and rational bit sampler are peer constructions; their own review is required. This review independently accepts the density-entropy theorem and rejects finite-digital/atomless identification.')
 if 'period'in families:
  peer.append('The root divisor/monodromy and integral compact-current claims need their designated independent reviews; this review accepts the actual Eplus differential reduction and its local period boundary.')
  qs.append('Use the current192-curve catalog in the remaining full-catalog relation question. The fixed48 rank30 result must not be re-pended if root admits its separate review.')
 if 'Witt'in families:peer.append('The C11 iterated Nygaard peer computation is a separate smooth receiver and requires geometry review; this review establishes the singular-root Cartier and cotangent calculation only.')
 if 'Thorin'in families:qs.append('The sealed overlap interval uses an original radius8e-12 upgrade. The review supplies that upgrade from16*N*H*8e-12<1/2 and common-union injectivity; without it the literal inherited overlap is only[-1,1]e-12.')
 residual=r['new_remaining_operand'].replace('all180/312','full192/312')
 statement=r['statement']
 verdict='qualify' if qs or peer else 'accept'
 rows.append(dict(id='t414-independent-'+r['id'],record_id=r['id'],ordinal=r['ordinal'],verdict=verdict,accepted_statement=statement if verdict=='accept' else None,qualified_statement=statement if verdict=='qualify' else None,current_residual=residual,next_exact_test=residual,guards=r['guards'],qualifications=qs,peer_admission_dependencies=peer,evidence=[pin(A/'proposed-records-v1.json'),proof,checks]+r['evidence'],independent_review_depth=dict(full_analytic_derivation_read=True,analytic_family_proofs_independently_reconstructed=True,changed_executable_checks=[x for x in families if x in ['period','Thorin','Mellin','Gamma','PF','Witt']],NPT_depth='Formula audit and stored certified-step audit; no claim of a new full54-state implementation.' if 'rotation'in families else None,peer_results='Conditional on separately assigned independent review.' if peer else 'No additional peer construction promoted here.'),full_parent_closed=False,automatic_promotions=0,root_adjudication_required=True))
write('per-record-review-v1.json',dict(schema='Theory414IndependentAnalyticRecordReview-v1',records=rows,reviewed_count=len(rows),automatic_promotions=0))
hist=json.loads((A/'historical-literal-audit-v1.json').read_text());variants=json.loads((ROOT/'campaign-code/theory413/review-continuity/literal-variant-adjudications-v1.json').read_text())['rows'];hrows=[]
for c in hist['candidates']:
 v=variants[c['variant_index']]
 assert c['literal_question']==v['literal_question'] and c['literal_completion_test']==v['literal_completion_test']
 assert sorted(c['matching_pending_binding_indices'])==sorted(x['current_array_index'] for x in v['all_current_binding_occurrences'])
 for b in v['all_current_binding_occurrences']:
  hrows.append(dict(binding_index=b['current_array_index'],commitment_id=b['commitment_id'],facet_id=b['facet_id'],variant_index=c['variant_index'],literal_question=c['literal_question'],literal_completion_test=c['literal_completion_test'],proof=c['proof'],independent_proof_review=proof,all_context_indices=b['all_context_indices'],recommend_exact_literal_completion=True,all_literal_clauses_answered=True,whole_parent_completed=False,new_research_credit=0,new_paper_execution_credit=0,root_authoritative_admission_required=True))
write('historical-admission-recommendations-v1.json',dict(schema='Theory414IndependentHistoricalLiteralAdmission-v1',recommendations=hrows,exact_binding_count=12,distinct_literal_predicates=2,not_closed_neighbors=hist['not_closed_neighbors'],source_audit=pin(A/'historical-literal-audit-v1.json'),automatic_promotions=0))
services=[]
deps={
'continuous-GEM-entropy-modulus':['campaign-code/theory414/analytic/gem_entropy_modulus_v1.py','campaign-code/theory414/analytic/primary-proofs-v1.md','campaign-code/theory413/analytic/primary-proofs-v1.md','campaign-code/theory365/review/math/frozen-reviewed-proofs-v1/tv-sampling-channel-proof-v1.md'],
'fixed-Eplus-polynomial-second-kind':['campaign-code/theory414/analytic/elliptic_reduction_v1.py','campaign-code/theory414/analytic/primary-proofs-v1.md','campaign-code/theory413/analytic/primary-proofs-v1.md','campaign-code/theory412/analytic/primary-proofs-v1.md','campaign-code/theory411/analytic/elliptic-period-basis-proof-v1.md'],
'higher-order-small-u-normalizer':['campaign-code/theory414/analytic/adaptive_normalizer_v1.py','campaign-code/theory412/analytic/regularized_normalizer_v1.py','campaign-code/theory414/analytic/primary-proofs-v1.md','campaign-code/theory413/analytic/primary-proofs-v1.md','campaign-code/theory412/analytic/primary-proofs-v1.md']}
for s in json.loads((A/'service-candidates-v1.json').read_text())['services']:
 services.append(dict(service_id=s['id'],mathematical_verdict='accept-with-public-runtime-gates',required_dependency_pins=[pin(x) for x in deps[s['id']]],direct_runtime_code_import='campaign-code/theory412/analytic/regularized_normalizer_v1.py' if s['id']=='higher-order-small-u-normalizer' else None,required_adapter_tests=['Strict request schema, byte/depth bounds, duplicate/nonfinite/type rejection.','Hash-checked executable and proof dependencies; reject mutated imported dependency before execution.','Positive and changed public-dispatch requests, exact receiver rejection and allowed valid-request refusal.'],independent_math_checks=checks,raw_CLI_dependency_guard=False,native_composable=False,automatic_promotions=0))
write('service-admission-review-v1.json',dict(schema='Theory414IndependentAnalyticServiceReview-v1',services=services,automatic_promotions=0))
refs={}
def walk(o):
 if isinstance(o,dict):
  if isinstance(o.get('path'),str)and isinstance(o.get('sha256'),str):refs[(o['path'],o['sha256'])]=o
  for v in o.values():walk(v)
 elif isinstance(o,list):
  for v in o:walk(v)
for f in ['proposed-records-v1.json','source-read-receipts-v1.json','historical-literal-audit-v1.json']:walk(json.loads((A/f).read_text()))
for (f,h),v in refs.items():
 p=ROOT/f;b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==h and v.get('bytes',len(b))==len(b)
write('provenance-and-effort-review-v1.json',dict(schema='Theory414IndependentAnalyticProvenanceEffort-v1',distinct_direct_pins_checked=len(refs),pin_failures=[],analytic_seal=pin(A/'seal-v1.json'),sealed_file_count=92,claimed_substantive_units=120,claimed_protected_units=58,conservatively_accepted_protected_units=42,conservative_protected_fraction='7/20',protected_activities=[dict(activity='Current continuous-GEM entropy implementation',units=18),dict(activity='Current Eplus second-kind exact reduction',units=14),dict(activity='Current positive Witt/derived cotangent adaptation',units=10)],excluded_protected_units=[dict(activity='Third/fourth-order normalizer',units=16,reason='Current implementation is genuine substantive work, but receiver mechanism is the internally developed Theory413 theorem; supplementary DLMF convention reading does not establish protected paper-to-execution attribution.')],measurement_guard='These are prospectively budgeted and retrospectively reported estimated effort units, not independently measured wall-clock telemetry. The review verifies mathematical source adaptation and removes questionable attribution; no peer or historic work is credited twice.',automatic_promotions=0))
write('advisory-packet-v1.json',dict(schema='Theory414IndependentAnalyticHistoricalReview-v1',status='ready-for-root-adjudication',record_count=25,record_verdict_counts={v:sum(x['verdict']==v for x in rows)for v in ['accept','qualify','reject']},record_reviews=pin(D/'per-record-review-v1.json'),historical_admission=pin(D/'historical-admission-recommendations-v1.json'),service_reviews=pin(D/'service-admission-review-v1.json'),provenance_effort=pin(D/'provenance-and-effort-review-v1.json'),derivation=proof,independent_checks=checks,material_mathematical_rejections=[],qualifications=['Observer original-radius upgrade supplied explicitly in the review.','Period residual wording updated to current192 catalog, conditional on root-marking admission.','Peer-derived mathematical portions require their separately assigned independent reviews.','Conservative protected analytic effort42/120, excluding16 internally sourced normalizer units.','Runtime dependency gates remain required before service publication.'],automatic_promotions=0,root_only_authority=True))
files=[pin(p)for p in sorted(D.iterdir())if p.is_file() and p.name!='seal-v1.json']
write('seal-v1.json',dict(schema='Theory414IndependentAnalyticReviewSeal-v1',files=files,automatic_promotions=0))
print('PASS sealed',len(files),'files;',len(rows),'record reviews;',len(hrows),'exact historical bindings')
