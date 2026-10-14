#!/usr/bin/env python3
"""Root serialization of explicitly reviewed Theory403 decisions; no promotion heuristic."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory403/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,j):
 b=(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b, 'Refuse to overwrite frozen '+p
 else:f.write_bytes(b)
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
old=read('campaign-code/theory402/root/selected-records-input-v2.json')['records']
tests=read(D+'root/execution-test-portfolio-v1.json')['tests']
gq={r['ordinal']:r for r in read(D+'review-geometry/current-receiver-qualifications-v1.json')['records']}
paths={'analytic':'proposed-records','integral-history':'proposed-records','geometry':'per-test-results','root-cantor':'candidate-results'}
review={'analytic':'review-analytic/review-v1.json','integral-history':'review-integral/review-v1.json','geometry':'review-geometry/advisory-packet-v1.json','root-cantor':'review-analytic/review-v1.json'}
services={56:['t403-original-work2-integer-filter'],63:['t403-original-work2-integer-filter'],72:['t403-original-work2-integer-filter'],75:['t403-original-work2-integer-filter'],76:['t403-rho18-marked-class-reconstruction'],78:['t403-rho18-marked-class-reconstruction'],79:['t403-octic-signed-cycle-alternatives']}
rows=[]
boundary='Written derivations, exact computations, independently reconstructed subsets and separately callable services have distinct authority; no native composition, formal geometric proof or whole-parent closure is inferred.'
for lane,stem in paths.items():
 p=D+lane+'/'+stem+'-v1.json'
 for i,c in enumerate(read(p)['records']):
  n=c['ordinal'];t=tests[n-1];previous=old[n-1]if n<=75 else None
  guards=list(c['guards'])if'guards'in c else [c['remaining_operand']]
  statement=c.get('statement',c.get('new_result'))
  receiver=c.get('actual_receiver',c.get('receiver'))
  remaining=c.get('remaining_operand',c.get('remaining_exact_operand',c.get('new_remaining_operand')))
  next_test=c['next_exact_test'];evidence=[pin(e['path'])for e in c['evidence']]
  evidence += [pin(D+review[lane])]
  if n in gq:
   q=gq[n];receiver=q['current_qualified_receiver'];guards += [x['correction']for x in q['qualifications']]
   evidence += [pin(D+'review-geometry/current-receiver-qualifications-v1.json')]
  if n in [28,58,67]:guards+=['The commutator ad(L81 tensor I2) is a declared Hamiltonian, distinct from the original classical Work2 Markov semigroup.']
  if n in [10,59]:guards+=['The oscillator spectrum requires nonzero central charge. At charge zero the fixed trivial-spin lattice has the separate torus family -1/4 +/-2pi sqrt(p²+q²), including two constant spinors.']
  if n in [84,85]:guards+=['On D:v²=1-r6 the chosen branch is the positive square root. The factor four is from the marked closed cycle, not a fourth-root branch.']
  if n==83:guards+=['For the original torus (R/3Z)^4, y=x/3 and dy have unit primitive periods; raw dx does not. Smooth de Rham comparison is not an algebraic de Rham or K3 marking adapter.']
  if n==79:
   statement+=' An exact signed-cycle constructor now returns two actual ideal portfolios for any rational a h²+b[W+], preserving the full two-coordinate marking: (a,H)+(b,W+) and (a+4b,H)+(-b,W−). Wrong-sign, dropped ambient class and K-class output are rejected.'
   remaining='Carry these signed rational cycle alternatives through actual composition, saturation, exceptional corrections and descent while preserving the full requested class and construction data; general reconstruction and independent geometric marking remain.'
   next_test='Compose the signed ideal alternatives with one actual octic resolution or K3 correspondence, retaining scheme/pushforward multiplicities and every exceptional and ambient class; compare full marked classes.'
   guards+=['The output is a rational cycle, not a K-class: inherited integrated ch4 distinguishes Kold from 2K0. General composition clause of discussion79 remains pending.']
   evidence += [pin(D+'root-cantor/'+f)for f in ['signed_cycle_constructor_v1.py','signed-cycle-probe-v1.json']]+[pin(D+'review-integral/signed-constructor-addendum-v1.json')]
  if n==87:
   guards+=['The frozen before-probes demonstrate a bounded retrieval gap. Actual post-publication recipes must be checked separately before claiming repaired retrieval.']
  title=c.get('title') or (t['id'].replace('t403-','',1).replace('-',' '))
  if n==87:title='Theory294 Theory296 octic period reconstruction annihilator quartic ambiguity, relative cycle existence and effective inverse equations'
  guards=list(dict.fromkeys(guards+[boundary]))
  row=dict(schema='Theory403RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=title,campaign='Theory403',lane=lane,integration_lane=lane,statement=statement,actual_receiver=receiver,inherited_receiver_description=c.get('actual_receiver',c.get('receiver')),guards=guards,remaining_operand=remaining,next_exact_test=next_test,parents=c.get('parents',previous['parents']if previous else t['parent_ids']),test_ordinals=[n],source_action_ordinals=c.get('source_action_ordinals',previous['source_action_ordinals']if previous else []),consumes_record_ids=[previous['id']]if previous else [],evidence=list({x['path']:x for x in evidence}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],opening_test_ref=dict(manifest=pin(D+'root/execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,independent_review_depth='Fresh packets identify independently reconstructed families and read-only scrutiny; no blanket independent replay is claimed.',callable_services=services.get(n,[]),callable_service_admission='Root registry admission and public invocation remain distinct from written result selection.',continuity_association_boundary='Association with a producer does not discharge a literal binding. Full receiver-local coverage and missing interfaces are retained separately.')
  if previous:row['current_receiver_ref']=ref('campaign-code/theory402/root/selected-records-input-v2.json',n-1)
  rows.append(row)
rows.sort(key=lambda r:r['ordinal']);assert[n['ordinal']for n in rows]==list(range(1,88))
write(D+'root/selected-records-input-v1.json',dict(schema='Theory403RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=pin(D+'review-geometry/current-receiver-qualifications-v1.json'),fresh_reviews=[pin(D+p)for p in sorted(set(review.values()))]))
print('Serialized 87 explicitly root-reviewed scoped records')
