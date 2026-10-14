#!/usr/bin/env python3
"""Serialize explicit root-reviewed Theory404 records; no automatic admission."""
import hashlib,json,re
from pathlib import Path
from record_language_v1 import TITLES,STATEMENTS
R=Path(__file__).resolve().parents[3];D='campaign-code/theory404/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=str(Path(p).relative_to(R))if Path(p).is_absolute()else p
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,j):
 b=(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen output differs: '+p
 else:f.write_bytes(b)
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
oldpath='campaign-code/theory403/root/selected-records-input-v1.json'
old=read(oldpath)['records'];tests=read(D+'root/execution-test-portfolio-v1.json')['tests']
review={'analytic':'review-analytic/advisory-packet-v1.json','integral-history':'review-integral/advisory-packet-v1.json','geometry':'review-geometry/advisory-packet-v1.json','root-marking':'review-analytic/advisory-packet-v1.json','root-runtime':'review-runtime/review-v1.json'}
paths={'analytic':'analytic/proposed-records-v1.json','integral-history':'integral-history/proposed-records-v1.json','geometry':'geometry/proposed-records-v1.json','root-marking':'root/marking/proposed-records-v1.json','root-runtime':'review-runtime/proposed-records-v1.json'}
gqp=D+'review-geometry/reviewed-qualifications-v1.json';gq={r['ordinal']:r for r in read(gqp)['records']}
services={n:['t404-k3-full40-signed-projective-ideal-constructor']for n in [23,29,76,78,88]}
services.update({n:['t404-actual-af-resolvent']for n in [62,64,71,74]})
services.update({n:['t404-shared-signed-rational-machine']for n in [6,36,40,44,49,53,63]})
services[89]=['t404-original-pham-period']
contracts=read(D+'review-runtime/candidate-service-contract-proposals-v1.json')['services'];known={s['id']for s in contracts}
assert set(x for xs in services.values()for x in xs)<=known,(known,services)
boundary='Written derivations, exact computations, selectively independent reconstruction and separately callable services have distinct authority; no native composition, Lean proof, whole binding or broad-parent closure is inferred.'
rows=[]
for lane,tail in paths.items():
 p=D+tail
 for i,c in enumerate(read(p)['records']):
  n=c['ordinal']
  if lane=='geometry'and n==89:continue
  t=tests[n-1];previous=old[n-1]if n<=87 else None
  receiver=c.get('actual_receiver',c.get('receiver'));statement=STATEMENTS.get(n,c.get('statement',c.get('new_result')))
  guards=list(c.get('guards',[]));remaining=c.get('remaining_operand',c.get('remaining_exact_operand',c.get('new_remaining_operand')))
  if not guards:guards=[remaining]
  nxt=c['next_exact_test'];ev=[pin(e['path'])for e in c['evidence']]+[pin(D+review[lane]),pin(D+'root/mathematical-adjudication-v1.md')]
  if lane=='geometry':
   q=gq[n];remaining=q['remaining_exact_operand'];guards += [q['review_status']];ev.append(pin(gqp))
  if n in [23,29,76,78,88]:
   guards+=['Use the reviewer-corrected full40 service with an explicit graph coefficient binding; retain both named Poincare sign conventions and reject the old unspecified marking. The original Pham adapter and general inverse construction remain pending.']
  if n in [77,79,82]:guards+=['The degree64 resolution has not supplied its full24 class columns. Push/pull multiplicities use the actual generic degree of each cycle; the source blanket finite-map degree formula is not admitted. Moving isogeny jets are admitted through order8 only; their om satisfies om^2=-2 and is distinct from the K3 cube root of unity omega.']
  if n in [28,58,66]:guards+=['The current GKSL extension restricts to the original classical Work2 generator, while the earlier Hamiltonian commutator was a distinct receiver. The original source range remains noninvariant with exact defect1299/625.']
  if n in [52,84,85]:guards+=['Adjacent geometric interval periods use the same deck-closing factor and different branch phases. Their rank2 system is not the original rank4 Pham path. Adaptive comparison uses equal final64-cell count, not equal computational cost.']
  if n in [26,27]:guards+=['The explicit Frobenius-semilinear positive-Tor transition vanishes on this direct-perfection receiver; inverse Witt/Galois and solid completion cannot be inferred.']
  if n in [34,35,71,74]:guards+=['Full-stage AF expectations exhaust L2. For bounded limiting rates, include the residual identity-semigroup term. Integrated entropy production is almost everywhere in positive time, with no finite initial-production guarantee.']
  if n==89:
   statement='The exact rank-four Gauss Manin connection on the original moving-root path, signed Beta endpoint normalization and certified 512-step ball transport now give original marked periods. One original integral complement cycle has a nonzero period and a checked image-period square for the same correspondence. A strict bounded integer-vector service evaluates period rectangles. The conics also yield a primitive nef square-zero class and an actual genus-one pencil with seven root decompositions.'
   remaining='Determine the old closed product cycle in original integral Pham coordinates and the exact rational 4-by-16 correspondence, its twelve-dimensional algebraic kernel and invariant blocks; then integral 2/3-primary saturation and monodromy. Construct a rational pencil function, section or compared Jacobian, and eligible cubic model.'
   nxt='Use original certified periods with exact divisor pairings or intersection chains to determine one integer product-cycle vector and its correspondence image; construct the pencil from the seven conic-pair decompositions and test the source section and nonisotriviality hypotheses.'
   guards+=['Full transport was code/proof reviewed and one changed local step independently reconstructed, not independently rerun in full. Use the corrected numeric radius in the comparison receipt. Target period uses the exact transpose identity, not independent target integration.']
   ev += [pin(D+'review-geometry/advisory-packet-v1.json'),pin(gqp)]
  assert receiver and statement and remaining and nxt,(n,c)
  title=TITLES.get(n,c.get('title')or t['id'].replace('t403-','').replace('t404-','').replace('-',' '))
  row=dict(schema='Theory404RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=title,campaign='Theory404',lane=lane,integration_lane=lane,statement=statement,actual_receiver=receiver,inherited_receiver_description=c.get('actual_receiver',c.get('receiver')),guards=list(dict.fromkeys(guards+[boundary])),remaining_operand=remaining,next_exact_test=nxt,parents=c.get('parents',previous['parents']if previous else t['parent_ids']),test_ordinals=[n],source_action_ordinals=c.get('source_action_ordinals',previous['source_action_ordinals']if previous else []),consumes_record_ids=[previous['id']]if previous else [],evidence=list({x['path']:x for x in ev}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],opening_test_ref=dict(manifest=pin(D+'root/execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,independent_review_depth='Fresh packets identify independently reconstructed kernels and proof/code scrutiny. No blanket independent replay or formal verification is claimed.',callable_services=services.get(n,[]),callable_service_admission='Root registry admission and public invocation remain distinct from written result selection.',continuity_association_boundary='A producer association does not discharge a compound literal binding. Complete receiver-local predicates and missing interfaces persist.')
  if previous:row['current_receiver_ref']=ref(oldpath,n-1)
  if n==89:row['full_original_record_refs'].append(ref(D+'geometry/proposed-records-v1.json',28))
  rows.append(row)
rows.sort(key=lambda r:r['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90))
write(D+'root/selected-records-input-v1.json',dict(schema='Theory404RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=pin(gqp),fresh_reviews=[pin(D+p)for p in sorted(set(review.values()))]))
print('Serialized 89 manually reviewed scoped records')
