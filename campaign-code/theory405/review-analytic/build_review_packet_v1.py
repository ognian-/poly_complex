"""Freeze explicit advisory dispositions; never alter authoritative records."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib
D=Path(__file__).parent;A=Path('campaign-code/theory405/analytic');M=Path('campaign-code/theory405/root/marking')
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,o):
 p=D/name;assert not p.exists();p.write_text(json.dumps(o,indent=2,sort_keys=True)+'\n')
def checkpin(x):
 b=Path(x['path']).read_bytes();assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256']

family={
 'AF':dict(disposition='ACCEPT-BOUNDED-COUNTEREXAMPLE',basis='Independent first central overlap; trace-duality proof; all18 stored witnesses read.',guard='Specific canonical matching only; algebra embedding refinement remains valid.'),
 'entropy':dict(disposition='ACCEPT-WRITTEN-THEOREM-WITH-CONTROLS',basis='Independent monotonicity, lower-semicontinuity and right-derivative argument.',guard='Nested tracial expectations, scalar E0 and finite initial entropy; no nonnested PF transfer.'),
 'CIR':dict(disposition='ACCEPT-BVP-AND-CERTIFIED-SERVICE',basis='Independent substitution, changed numerical ODE, boundary and primary DLMF verification.',guard='Positive ordered endpoints, same stopped conditioned path; zero endpoint is a limit.',qualification='Endpoint JSON phrase h(a) grows must mean unnormalized F(a); h(a)=1.'),
 'Thorin':dict(disposition='ACCEPT-EXACT-TRANSFORM-LOCAL-CHART',basis='Independent derivative/zero-limit proof and numerical integral of the original expectation.',guard='Real positive branch, fixed k1/r2 and local alpha,b chart; not full Fisher/global/Fox-H theorem.'),
 'event':dict(disposition='ACCEPT-MEASURABLE-STATE-ADAPTER',basis='Inverse-CDF interval algorithm reviewed; four Beta endpoint brackets reconstructed exactly.',guard='Transformed event only, retain prefix labels and tails; no force/generator/native instruction identity.'),
 'state':dict(disposition='ACCEPT-SMOOTH-LINEAR-MAP-AND-OBSTRUCTIONS',basis='All81 Gram eigenvalues independently recovered by Fourier convolution.',guard='Positive unital linear injection, not multiplicative/normal retract/generator equality.',qualification='Algebra impossibility applies to injective embeddings; constant character maps exist.'),
 'phase':dict(disposition='ACCEPT-ALL-AMPLITUDE-RESTRICTED-FAMILY',basis='Independent 2x2 Jeffreys identity and actual coefficient positivity; local-unitary proof.',guard='Specified phase orbit only; population and general unitary directions remain.'),
 'root':dict(disposition='ACCEPT-FLAT-ROOT-EXTENSION-THEOREM',basis='All-level monomial proof and new level5 independent check; inverse-limit/cotangent proof read.',guard='Declared semiperfect coefficient extension, not original-ring roots or Witt/solid/Galois comparison.'),
 'spin':dict(disposition='ACCEPT-SOURCE-SPECTRUM-AND-TAIL-BOUND',basis='Source Theorem3.1 parameter substitution, multiplicities and each tail inequality reviewed.',guard='Full pulled-back metric Dirac-square Hilbert heat; no scalar-heat or normalized-algebra identification.'),
 'period':dict(disposition='ACCEPT-EIGHT-BOUNDED-COST-COMPARISONS',basis='Independent interval evaluation on every frozen leaf and exact cache-tree cost identity.',guard='Primitive integrand count only; symmetric rank-two family, no new marking or algebraicity.'),
}
records=read(A/'proposed-records-v1.json')['records'];qual=[]
for i,r in enumerate(records):
 for p in r['evidence']:checkpin(p)
 assert not r['full_parent_closed'] and not r['authority']['native_composable']
 qual.append(dict(ordinal=r['ordinal'],record_id=r['id'],record_source=pin(A/'proposed-records-v1.json'),json_pointer=f'/records/{i}',
  disposition='ADVISORY-ACCEPT-WITH-EXPLICIT-GUARDS',semantic_families=r['semantic_family_ids'],
  family_qualifications={k:family[k]for k in r['semantic_family_ids']},severity='LOW-WORDING'if any('qualification'in family[k]for k in r['semantic_family_ids'])else'NONE',
  full_parent_closed=False,native_composable=False,automatic_promotions=0))
root=read(M/'proposed-records-v2.json')['records'][0]
qual.append(dict(ordinal=root['ordinal'],record_id=root['id'],record_source=pin(M/'proposed-records-v2.json'),json_pointer='/records/0',
 disposition='ADVISORY-ACCEPT-ACTUAL-ORIGINAL-PROJECTOR-AND-C',severity='NONE',
 independently_reconstructed=['Integral tau and g action','Certified integer isolation','Primitive kernel12 and T4','Discriminants2304 and T Smith4,4,12,12','Projector denominator4','Integral C4x16 and Ct16x4 by reversed bounded enumeration','C Ct=12I, Ct C=12Pi and polarization','Ct image index3'],
 geometric_review=pin(M/'correspondence-derivations-v1.md'),
 service=pin(M/'service-candidate-v2.json'),
 guards=['Actual integral action and integral correspondence existence are independent premises, not numerically inferred.','Legendre cycles are explicit primitive transported cycles with fixed phases.','Named divisor-to-Pham matrix, full compact gluing and family marking remain pending.','Selective Lean proves logical implications, not these geometric premises or computed matrices.'],
 full_parent_closed=False,native_composable=False,automatic_promotions=0))

# Review all13 archived v2 controls arithmetically; fresh runtime execution is a
# separately owned role. No blanket rerun is claimed.
tests=read(M/'decomposition-service-validation-v2.json');data=read(M/'decomposition-data-v2.json');service=[]
for case in tests['cases']:
 checkpin(case['input']);checkpin(case['output']);out=read(case['output']['path'])
 if case['exit_code']==0:
  inp=read(case['input']['path']);v=inp['coefficients']
  cp=[sum(Q(a)*b for a,b in zip(row,v))for row in data['C']]
  assert list(map(Q,out['correspondence_image_elliptic_Betti']))==cp
  alg=list(map(Q,out['algebraic_part_original16']));trans=list(map(Q,out['transcendental_part_original16']))
  assert [a+b for a,b in zip(alg,trans)]==list(map(Q,v))
 else:assert out['status']=='rejected'
 service.append(dict(case=case['case'],stored_status=case['status'],input_pin_checked=True,output_pin_checked=True,arithmetic_or_rejection_checked=True))
write('service-v2-review-v1.json',dict(schema='Theory405ServiceV2MathematicalReview-v1',automatic_promotions=0,cases=service,fresh_process_replay=False,operative_service=pin(M/'decomposition_service_v2.py'),data=pin(M/'decomposition-data-v2.json')))

sa=read(A/'source-action-results-v1.json');sr=[]
ordinals={r['ordinal']for r in records}
for i,p in enumerate(sa['consumer_pairs']):
 assert p['consumer_test_ordinal']in ordinals and not p['original_source_predicate_closed'] and p['independent_experiment_credit']==0
 for e in p['evidence']:checkpin(e)
 sr.append(dict(source_id=p['source_id'],source_kind=p['source_kind'],consumer_test_ordinal=p['consumer_test_ordinal'],source_consumer_row_index=p['source_consumer_row_index'],
   source=pin(A/'source-action-results-v1.json'),json_pointer=f'/consumer_pairs/{i}',disposition='ACCEPT-GUARDED-CONSUMER-PASS',
   exact_source_question_ref=p['exact_source_question_ref'],remaining_operand_retained=p['exact_new_remaining_operand'],original_source_predicate_closed=False,
   independent_experiment_credit=0,automatic_promotions=0))
write('source-consumer-review-v1.json',dict(schema='Theory405SourceConsumerReview-v1',source_actions=42,consumer_pairs=92,receipts=sr,
  qualification='Source guards and actual receiver probes reviewed; this is not a fresh proof of every historical source theorem. Failed DLMF TeX downloads are not treated as evidence; fresh HTML verification is recorded in review notes.',automatic_promotions=0))
write('reviewed-qualifications-v1.json',dict(schema='Theory405IndependentReviewedQualifications-v1',automatic_promotions=0,
  authority='Fresh skeptical advisory; root sole adjudicator',analytic_records=25,analytic_semantic_families=10,root_marking_records=1,qualifications=qual,
  substantive_errors=0,wording_qualifications=2,root_matrix_missing_operand_resolved=True))
write('advisory-packet-v1.json',dict(schema='Theory405SkepticalMarkingAnalyticAdvisory-v1',automatic_promotions=0,status='COMPLETE',
  authority='Independent exact/interval reconstruction plus written mathematical review; root adjudication required',
  files=[pin(D/f)for f in ['marking-reconstruction-v1.json','correspondence-reconstruction-v1.json','analytic-reconstruction-v1.json','review-notes-v1.md','service-v2-review-v1.json','source-consumer-review-v1.json','reviewed-qualifications-v1.json']],
  analytic_records=25,analytic_families=10,source_actions=42,source_consumer_pairs=92,root_marking_records=1,substantive_rejections=0,
  low_severity_qualifications=['CIR endpoint h(a) must mean F(a).','Connected-carrier algebra impossibility concerns injective embeddings, not all character maps.'],
  recommended_admission='Guarded statements and operative v2 original marking service; no broad parent closure or native admission',
  remaining=['Named divisor-to-Pham matrix','Full compact gluing','Compatible family marking','All recorded broader analytic receiver obligations'],
  fresh_Lean_run=False,producer_files_edited=False,atlas_or_ledger_edited=False))
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json']
write('seal-v1.json',dict(schema='Theory405SkepticalReviewSeal-v1',automatic_promotions=0,files=files,count=len(files),status='SEALED'))
print(json.dumps(dict(status='PASS',files=len(files),analytic_records=25,root_marking_records=1,source_pairs=92,service_cases=len(service))))
