from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory391/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,x):(R/p).write_text(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
def flat(x):return sum([flat(y)for y in x],[])if isinstance(x,list)else[x]
cat=read(D+'continuity-review/candidate-catalogue-v1.json')['records']
ar=read(D+'review-analytic-integral/advisory-review-v1.json');a={r['ordinal']:r for r in ar['rows']};g={r['ordinal']:r for r in read(D+'review-geometry-root/per-test-review-v1.json')['records']}
assert set(a)|set(g)==set(range(1,70))and not(set(a)&set(g))
services={2:['theory391-addressed-conduche-subdivision'],67:['theory391-addressed-conduche-subdivision'],60:['t391-adjacent-cube-scale-gluing'],62:['t391-analytic-canonical-pb-checker'],8:['t391-analytic-joint-gamma-checker'],14:['t391-analytic-joint-gamma-checker'],49:['t391-analytic-joint-gamma-checker'],69:['t391-relative-product-chow-projector-degree-check']}
proof={'analytic':'primary-proofs-v1.md','integral-history':'integral-derivations-v1.md','geometry':'geometry-derivations-v1.md','root':'root-derivations-v1.md'}
rows=[]
for c in cat:
 r=copy.deepcopy(c);n=r['ordinal'];lane=r['lane'];review=a.get(n,g.get(n));rp=D+('review-analytic-integral/advisory-review-v1.json'if n in a else'review-geometry-root/per-test-review-v1.json')
 q=review.get('qualification',review.get('required_qualification_or_residual'));depth=review.get('review_depth',review.get('method_and_evidence'))
 r.update(schema='ReviewedTypedMathematics-v1',record_kind='scoped-result',campaign='Theory391',integration_lane=lane,root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,independent_review_required=False,authority_class='reviewed-written-and-selectively-reconstructed-exact-result',semantic_executable=False,native_ports=0,native_input_inferred=False,full_parent_closed=False,automatic_promotions=0,status='admitted-scoped-with-receiver-guards',original_completion_tests_pending=True,callable_services=services.get(n,[]),reviewed_verdict=q,independent_review_depth=depth)
 r['guards']=list(dict.fromkeys(flat(r.get('guards',[])+[q,r['remaining_operand']])))
 if n in[3,16]:
  r['statement']='The changed signed addressed rectangles admit an exact algebraic graded-chain coherence requiring the additional generator u; omitting it leaves nonzero boundary. The wrapped local-system observer has defect2. No geometric CW attaching map is established.'
  r['remaining_operand']='Supply explicit spherical attaching maps or a relative-prism realization for the algebraic3/4cell coherence on this signed addressed receiver; retain the original G/sevenary obligations.'
  r['next_exact_test']='Construct or obstruct explicit spherical/relative-prism attaching maps realizing the new algebraic coherence; then test the unchanged original signed observer and full G boundary.'
 if n==68:
  r['historical_guards_superseded_locally']=r['guards'];r['guards']=[q,'Actual C13 has two inverse-pair arithmetic orbits; the old transitivity hypothesis belongs to an earlier lemma, not this receiver.','Actual signed cycle degree3 and sharp ideal3Z; full NS marking, effectivity and original CM15/CM19 producers remain separate.']
 if n==69:
  r['historical_guards_superseded_locally']=r['guards'];r['guards']=[q,'Relative S=Spec Z[1/154]: off-diagonal middle codimension9 terms vanish by CH1(S)=0. No arbitrary-base theorem.','Actual relative integral Chow/Lefschetz construction and nonproduct degree2 quotient are supplied; original CM15 H1 and specified cycle remain missing.','Signed retained choice t; quotient transported half-projector fails integral cohomology, without excluding different projectors.']
  r['statement']+=' The transported half-projector is primitive and nonintegral even in cohomology; relative four-projector orthogonality uses CH1(S)=0.'
 if n==63:r['guards'].append('Unequal-state central Watatani index of a nonfactor; not a scalar subfactor Jones index. Quasi-basis square roots use complex extension.')
 if n==66:r['guards'].append('Full geometric CM11 NS with F3 arithmetic action; regular trace-preserving splitting does not split augmentation. Its kernel decomposes as Phi(I) direct-sum ker(R).')
 evidence=r.get('evidence',[]);evidence=evidence if isinstance(evidence,list)else[evidence]
 r['evidence']=[]
 for x in evidence+[pin(D+lane+'/'+proof[lane]),pin(rp),pin(H+'mathematical-adjudication-v1.md')]:
  ref=pin(x['path'] if isinstance(x,dict)else x)
  if ref not in r['evidence']:r['evidence'].append(ref)
 if n==69:r['evidence'] +=[pin(D+'geometry/quotient-primitivity-proof-v1.md'),pin(D+'geometry/quotient-primitivity-addendum-v1.json')]
 r['written_proof']=pin(D+lane+'/'+proof[lane]);r['original_candidate']=r['full_original_record_refs'][0]
 rows.append(r)
q=ar['extra_discoveries'][0];assert q['verdict']=='eligible-as-separate-scoped-record-with-guards'
extra=dict(schema='ReviewedTypedMathematics-v1',id='t391-qprocess-canonical-cantor-state-transform',ordinal=70,test_ordinals=[70],title='Survival-conditioned Markov state and canonical Cantor geometry frontier',statement='The exact positive soft-killed kernel has a computed Perron/Doob Q-process, distinct endpoint quasi-stationary and bulk stationary states, and a finite-survival-six transition. This executes source2609.22499 on a declared finite receiver.',record_kind='scoped-result',campaign='Theory391',lane='analytic',integration_lane='analytic',authority_class='reviewed-written-and-independently-reconstructed-exact-result',root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,automatic_promotions=0,full_parent_closed=False,semantic_executable=False,native_composable=False,native_ports=0,native_input_inferred=False,callable_services=[],status='admitted-scoped-with-receiver-guards',original_completion_tests_pending=True,guards=q['guards']+['The new PB geometry must retain the changed state and event; the original physical event is not identified with killing.'],remaining_operand=q['successor_required'],next_exact_test=q['successor_required'],consumes_record_ids=[],parents=['376-rdic-smooth-core','foxh-positive-heat-producer','gamma-diffuse-torus-subordination','rdic-normalized-diffuse-gamma','ricci-normalized-spectral-trace-choice','object-jacobian-metric-gamma-rdic'],source_action_ordinals=[],source_ids=['qprocess-2609.22499v1'],evidence=[pin(D+'analytic/discovery-addendum-v1.json'),pin(D+'analytic/surprise-output-v1.json'),pin(D+'analytic/source-read-pins-v1.json'),pin(D+'analytic/primary-proofs-v1.md'),pin(D+'review-analytic-integral/advisory-review-v1.json'),pin(H+'mathematical-adjudication-v1.md')],written_proof=pin(D+'analytic/primary-proofs-v1.md'),independent_review_depth=q['review_depth'],reviewed_verdict=q['verdict'],actual_receiver={'killed_kernel':q['killed_kernel'],'finite_survival_horizon':6,'event':'soft cemetery survival'},full_original_record_refs=[dict(manifest=pin(D+'analytic/discovery-addendum-v1.json'),json_pointer='',full_record_preserved=True)])
rows.append(extra);assert len(rows)==len({r['id']for r in rows})==70
write(H+'selected-records-input-v1.json',dict(schema='Theory391RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,fresh_reviews=[pin(D+'review-analytic-integral/seal-v1.json'),pin(D+'review-geometry-root/advisory-packet-v1.json')]))
print('Root selected70 scoped records; exact69 inherited clauses consumed,1fresh executed discovery.')
