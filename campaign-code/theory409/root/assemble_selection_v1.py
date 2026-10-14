"""Root selection from fresh409 proofs, independent reviews and literal inputs."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory409/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def rel(p):return str(Path(p).relative_to(R))if Path(p).is_absolute()else str(p)
def pin(p):
 p=rel(p);b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen '+p
 else:f.write_bytes(b)
oldpath='campaign-code/theory408/root/selected-records-input-v1.json';old=read(oldpath)['records'];tests=read(H+'execution-test-portfolio-v1.json')['tests']
paths={'integral-history':'integral-history/proposed-records-v1.json','analytic':'analytic/proposed-records-v1.json','geometry':'geometry/proposed-records-v1.json','root-marking':'root/marking/proposed-records-v1.json','root-runtime':'review-runtime/proposed-records-v1.json'}
reviews={'integral-history':'review-breadth/advisory-packet-v1.json','analytic':'review-breadth/advisory-packet-v1.json','geometry':'review-geometry/advisory-packet-v1.json','root-marking':'review-geometry/advisory-packet-v1.json','root-runtime':'review-runtime/router-independent-review-v1.json'}
qpaths={'integral-history':'review-breadth/per-record-review-v1.json','analytic':'review-breadth/per-record-review-v1.json','geometry':'review-geometry/per-record-review-v1.json','root-marking':'review-geometry/per-record-review-v1.json'}
qs={k:{r['ordinal']:r for r in read(D+p)['records']}for k,p in qpaths.items()}
services={}
for ns,sid in [([40,44,56,63,75],'t409-allpair-literal-seven-rule'),([40,44,56,63,72,75],'t409-conditional-kernel-literal-seven-rule'),([13,14,41,49,64],'t409-original-complex-Mellin'),([23,29,39,76,78,83,88,89],'t409-full-integral-hodge40-cycle-equations')]:
 for n in ns:services.setdefault(n,[]).append(sid)
boundary='Written arguments, exact computations, interval certificates, independently reconstructed kernels and callable checked instances retain distinct authority. No native composition, formal Lean proof or compound parent closure is inferred.'
completed='The actual174-divisor equation lattice now has primitive NS18 index1 and, with the two raw graph corrections, generates the full fixed integralHodge40. The old index4 service keeps its historical domain. Supplied geometric marking is mandatory; actual Work2/deRham/cup map P, family/monodromy and two named individual conic ideals remain separate.'
rows=[]
for lane,tail in paths.items():
 p=D+tail
 for i,c in enumerate(read(p)['records']):
  n=c['ordinal'];prev=old[n-1];t=tests[n-1]
  statement=c.get('statement',c.get('construction'));receiver=c.get('actual_receiver',c.get('receiver'))
  debt=c.get('remaining_operand',c.get('new_remaining_operand'));nxt=c['next_exact_test'];guards=list(c.get('guards',[]))
  ev=[pin(x['path'])for x in c.get('evidence',[])]+[pin(D+reviews[lane]),pin(H+'mathematical-adjudication-v1.md')]
  if lane in qs:
   q=qs[lane][n];guards += q['qualifications'];ev += [pin(D+qpaths[lane])]+[pin(x['path'])for x in q.get('evidence',[])]
  if n in [40,44,56,63,75]:
   statement=statement.replace('A uniformly bounded finite-control machine','A uniformly bounded family of finite-control machines, specialized to the partition and history,')
   guards += ['The finite control is independent of count values after partition/history specialization. This is not one request-independent control set or tape width: K=82+number_of_blocks and history transitions are compiled.']
   nxt+=' Construct one uniform dispatcher with partition/history on input tape, retaining canonical outputs and inverse/radix guards.'
   debt+=' A single request-independent finite-control dispatcher and tape format remain.'
  if 'nontracial Lindblad generator' in statement:
   statement=statement.replace('full nontracial Lindblad generator','full nontracial quantum Markov semigroup e^(-tQ), with standard GKSL generator -Q,')
   guards+=['Q is the positive generator of e^(-tQ); -Q is the standard GKSL generator. Q itself is not asserted completely positive.']
  oldconditional='With inherited primitive transverse index1, root NS equationsindex1 would imply full integralHodge40 equation generation.'
  if oldconditional in statement:statement=statement.replace(oldconditional,'The independently reconstructed primitive NS equationsindex1 and integral transverse index1 now give full fixed integralHodge40 equation generation.')
  if n in [23,24,29,39,76,78,82,83,88,89]:
   guards.append(completed);ev += [pin(H+'marking/integral40-coordinate-output-v1.json'),pin(D+'review-geometry/conic-lattice-reconstruction-output-v1.json')]
  if n in [83,88,89]:
   nxt=nxt.replace('actual curve→compactWork2 map','actual nonequivariant curve→original OPEN Work2 map, its compact deck chain homotopy')
   guards+=['The actual curve-to-original-open3skeleton map is a completed nonequivariant H1-surjective construction. The strict-equivariance obstruction concerns the specified puncture-preserving affine action, not every open map.']
   ev += [pin(D+'integral-history/curve-work2-output-v1.json')] if (R/D/'integral-history/curve-work2-output-v1.json').exists() else [pin(D+'integral-history/derivations-v1.md')]
  if n in [8,13,14,41,49,64]:
   guards += ['Theory365 finite ordinary Fox-H/Gamma-quotient exclusion for original k1,r2 remains a completed input under its exact Mellin/scaling/prefactor guards. Preserve K AND epsilon observer dependence and fixed bounded Laplace-window inverse scope.']
   ev += [pin(D+'analytic/historical-foxh-qualification-v1.json')]
  if n==19:guards += ['All planes were already excluded in402; no other-hyperplane route is reopened. The new quadrics exclusion is restricted to reduced irreducible degree2 surfaces.']
  if n==87:guards += ['Same-campaign409 postactivation checks are closure obligations. Five broad top4 visibility misses are bounded observations, not global search recall. No ranking improvement or native promotion follows.']
  assert all(isinstance(x,str)and x for x in [statement,receiver,debt,nxt]),(n,c)
  sourceids=list(c.get('source_action_ordinals',c.get('source_ids',prev['source_action_ordinals'])))
  row=dict(schema='Theory409RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=c.get('title',t['id']),campaign='Theory409',lane=lane,integration_lane=lane,statement=statement,actual_receiver=receiver,inherited_receiver_description=c.get('actual_receiver',c.get('receiver')),guards=list(dict.fromkeys(guards+[boundary])),remaining_operand=debt,next_exact_test=nxt,parents=c.get('parents',c.get('parent_commitment_ids',prev['parents'])),test_ordinals=[n],source_action_ordinals=list(dict.fromkeys(sourceids)),consumes_record_ids=[prev['id']],evidence=list({x['path']:x for x in ev}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],opening_test_ref=dict(manifest=pin(H+'execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),current_receiver_ref=ref(oldpath,n-1),authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,independent_review_depth='Fresh reviewer packets distinguish reconstructed kernels, source/proof scrutiny and bounded runtime checks; no blanket replay or global formal proof.',callable_services=services.get(n,[]),callable_service_admission='Exact root registry admission and actual postactivation invocation are distinct from written result admission.',continuity_association_boundary='All literal compound predicates remain. Completed local producers are inputs; a watched edge does not discharge a consumer.')
  rows.append(row)
rows.sort(key=lambda x:x['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90))
freeze(H+'selected-records-input-v1.json',dict(schema='Theory409RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=[pin(D+p)for p in sorted(set(qpaths.values()))],fresh_reviews=[pin(D+p)for p in sorted(set(reviews.values()))]))
print('Selected89 current reviewed scoped records')
