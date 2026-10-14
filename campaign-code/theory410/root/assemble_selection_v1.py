"""Root selection of all 89 reviewed Theory410 receiver-local records."""
import hashlib, json
from pathlib import Path
R=Path(__file__).resolve().parents[3]; D='campaign-code/theory410/'; H=D+'root/'
def read(p): return json.loads((R/p).read_text())
def pin(p):
 p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p)
 b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,i): return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode(); f=R/p
 if f.exists(): assert f.read_bytes()==b, 'Frozen '+p
 else: f.write_bytes(b)
oldpath='campaign-code/theory409/root/selected-records-input-v2.json'
old=read(oldpath)['records']; tests=read(H+'execution-test-portfolio-v1.json')['tests']
paths={'integral-history':'integral-history/proposed-records-v1.json','analytic':'analytic/proposed-records-v1.json','geometry':'geometry/proposed-records-v1.json','root-marking':'root/marking/proposed-records-v1.json','root-runtime':'runtime/proposed-records-v2.json'}
reviews={'integral-history':'review-breadth/advisory-packet-v1.json','analytic':'review-breadth/advisory-packet-v1.json','geometry':'review-geometry/advisory-packet-v1.json','root-marking':'review-geometry/advisory-packet-v1.json','root-runtime':'review-publication/independent-runtime-review-v1.json'}
qpaths={'integral-history':'review-breadth/per-record-review-v1.json','analytic':'review-breadth/per-record-review-v1.json','geometry':'review-geometry/per-record-review-v1.json','root-marking':'review-geometry/per-record-review-v1.json','root-runtime':'review-publication/runtime-per-record-review-v1.json'}
qs={k:{r.get('ordinal',r.get('test_ordinals',[None])[0]):r for r in read(D+p)['records']} for k,p in qpaths.items()}
bridgepath=H+'marking/elliptic-bridge-supplement-v2.json'; bridge=read(bridgepath)
services={}
for ns,sid in [([23,29,39,76,78,83,88,89],'t410-fixed-catalog-Chow-equality'),([8,13,14,41,49,64],'t410-original-clock-density'),([40,44,56,63,72,75],'t410-uniform-literal-seven-rule')]:
 for n in ns: services.setdefault(n,[]).append(sid)
boundary='Written arguments, exact computations, interval certificates, independently reconstructed kernels and callable checked instances retain distinct authority. No native composition, formal Lean proof or compound parent closure is inferred.'
rows=[]
for lane,tail in paths.items():
 p=D+tail
 for i,c in enumerate(read(p)['records']):
  n=c['ordinal']; prev=old[n-1]; t=tests[n-1]; q=qs[lane][n]
  title=q.get('qualified_title',c.get('title',t['id']))
  statement=q.get('qualified_statement',q.get('accepted_statement'))
  debt=q.get('current_residual',c.get('remaining_operand',c.get('new_remaining_operand')))
  receiver=c.get('actual_receiver',c.get('receiver')); guards=list(c.get('guards',[]))+q.get('qualifications',q.get('guards',[]))
  ev=[pin(x['path']) for x in c.get('evidence',[])]+[pin(D+reviews[lane]),pin(D+qpaths[lane]),pin(H+'mathematical-adjudication-v1.md')]+[pin(x['path']) for x in q.get('evidence',[])]
  # Current next questions derive from reviewed residuals; preserve original next text below.
  nxt='Advance the current receiver under its retained guards: '+debt
  if n in bridge['affected_consumer_ordinals']:
   guards.append(bridge['qualification']); ev += [pin(bridgepath)]+[pin(x['path']) for x in bridge['evidence']]
   # Fresh geometry records already incorporate the late producer. Other lanes retain
   # their exact source text as provenance and receive an explicit current override.
   if lane not in ['geometry','root-marking']:
    statement += ' '+bridge['qualification']
    debt += ' Current precedence: '+bridge['qualification']
    nxt='Use the completed explicit degree-six Eomega maps and compiler normalization; compute their particular P-marked integral Betti comparison, image indices, cups and family transport. Other current obligations: '+debt
  if n in [8,11,13,14,41,49,64]:
   guards.append('The original GEM clock and all-a selected TV/channel theorem of Theory365 are completed under the frozen hypotheses. This does not identify a different Poisson-perpetuity or finite Gamma-sum coupling, bound infinite entropy, or compute arbitrary-a normalization.')
   ev += [pin(D+'review-breadth/historical-TV-current-qualification-v1.json')]
  if n==87:
   debt='General current-qualified residual inference, compatible family and particular P/integral marking comparisons, original physical force/clock, arbitrary CH2 and principal-function output, unbounded arithmetic/general DPP, native composition, atomic live multi-file snapshots, complete mutation history and generic cache equivalence remain. The fresh independent runtime and mathematical reviews are complete. Root service activation and public checks are campaign closure obligations, not a request to repeat these reviews.'
   nxt='After the campaign closes, use the three admitted bounded services under their exact contracts. Extend atomic read-set or qualified residual interpretation only with explicit receiver/dependency mutation controls; pursue the preserved mathematical residuals.'
   guards.append(q['required_current_qualification']); ev += [pin(D+'runtime/current-producer-qualification-v2.json')]
  assert all(isinstance(x,str) and x for x in [title,statement,receiver,debt,nxt]),n
  sourceids=list(c.get('source_action_ordinals',c.get('source_ids',prev['source_action_ordinals'])))
  rows.append(dict(schema='Theory410RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=title,campaign='Theory410',lane=lane,integration_lane=lane,statement=statement,actual_receiver=receiver,inherited_receiver_description=c.get('actual_receiver',c.get('receiver')),guards=list(dict.fromkeys(guards+[boundary])),remaining_operand=debt,next_exact_test=nxt,original_candidate_next_exact_test=c['next_exact_test'],parents=c.get('parents',c.get('parent_commitment_ids',prev['parents'])),test_ordinals=[n],source_action_ordinals=list(dict.fromkeys(sourceids)),consumes_record_ids=[prev['id']],evidence=list({x['path']:x for x in ev}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],opening_test_ref=dict(manifest=pin(H+'execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),current_receiver_ref=ref(oldpath,n-1),authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,independent_review_depth=q.get('independent_review_depth',q.get('authority','Fresh scoped independent mathematical review; no blanket replay or global formal proof.')),callable_services=services.get(n,[]),callable_service_admission='Exact root registry admission and actual postactivation invocation are distinct from written result admission.',continuity_association_boundary='All literal compound predicates remain. Completed local producers are inputs; a watched edge does not discharge a consumer.'))
rows.sort(key=lambda x:x['ordinal']); assert [r['ordinal'] for r in rows]==list(range(1,90))
freeze(H+'selected-records-input-v1.json',dict(schema='Theory410RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=[pin(D+p) for p in sorted(set(qpaths.values()))]+[pin(bridgepath)],fresh_reviews=[pin(D+p) for p in sorted(set(reviews.values()))]))
print('Selected 89 current reviewed scoped records')
