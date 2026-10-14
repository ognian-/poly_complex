#!/usr/bin/env python3
"""Serialize explicit Theory405 root admissions; never promote by search."""
import hashlib,json
from pathlib import Path
from record_language_v1 import TITLES,STATEMENTS,REMAINING,NEXT,MARKING_REMAINING
R=Path(__file__).resolve().parents[3];D='campaign-code/theory405/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen output differs: '+p
 else:f.write_bytes(b)
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
oldpath='campaign-code/theory404/root/selected-records-input-v2.json'
old=read(oldpath)['records'];tests=read(D+'root/execution-test-portfolio-v1.json')['tests']
reviews={'analytic':'review-analytic/advisory-packet-v3.json','integral-history':'review-integral/advisory-packet-v1.json','geometry':'review-geometry/advisory-packet-v1.json','root-marking':'review-analytic/advisory-packet-v3.json','root-runtime':'review-runtime/review-v1.json'}
paths={'analytic':'analytic/proposed-records-v1.json','integral-history':'integral-history/proposed-records-v1.json','geometry':'geometry/proposed-records-v2.json','root-marking':'root/marking/proposed-records-v3.json','root-runtime':'review-runtime/proposed-records-v1.json'}
gqp=D+'review-geometry/reviewed-qualifications-v1.json'
gq={r['ordinal']:r for r in read(gqp)['records']}
aqp=D+'review-analytic/reviewed-qualifications-v2.json'
aq={r['ordinal']:r for r in read(aqp)['qualifications']}
iqp=D+'review-integral/per-ordinal-reviewed-qualifications-v1.json'
iq={r['ordinal']:r for r in read(iqp)['reviews']}
contracts=read(D+'review-runtime/candidate-service-contract-proposals-v1.json')['services']
known={s['id']for s in contracts}
service_ids={}
for s in contracts:
 sid=s['id']
 if 'cir' in sid.lower():service_ids['cir']=sid
 elif 'hermitian' in sid.lower():service_ids['hermitian']=sid
 elif 'machine' in sid.lower():service_ids['machine']=sid
 elif 'decomposition' in sid.lower():service_ids['decomposition']=sid
 elif 'transcendental' in sid.lower():service_ids['tensor']=sid
assert len(service_ids)==5,(known,service_ids)
services={}
def use(ns,key):
 for n in ns:services.setdefault(n,[]).append(service_ids[key])
use([8,11,12,30,65],'cir');use([43,47,68,69],'hermitian')
use([40,44,56,63,75],'machine');use([23,29,76,78,83,89],'decomposition');use([23,29,76,78,89],'tensor')
boundary='Written proofs, exact or interval computations, independent reconstruction and separately callable services retain distinct authority. No native composition, general formal proof or broad-parent closure is inferred.'
rows=[]
for lane,tail in paths.items():
 p=D+tail
 for i,c in enumerate(read(p)['records']):
  n=c['ordinal']
  if lane=='geometry' and n==89:continue
  t=tests[n-1];previous=old[n-1]
  statement=STATEMENTS.get(n,c.get('statement',c.get('new_result')))
  receiver=c.get('actual_receiver',c.get('receiver'))
  remaining=REMAINING.get(n,c.get('remaining_operand',c.get('remaining_exact_operand',c.get('new_remaining_operand'))))
  nxt=NEXT.get(n,c['next_exact_test']);guards=list(c.get('guards',[]))
  ev=[pin(e['path'])for e in c.get('evidence',[])]+[pin(D+reviews[lane]),pin(D+'root/mathematical-adjudication-v1.md')]
  if lane=='geometry':
   q=gq[n];nxt=q['next_exact_test_qualification'];remaining=nxt;ev.append(pin(gqp))
   guards += [x['guard']for x in q['reviewed_qualifications']]
  if lane=='analytic':
   q=aq[n];ev.append(pin(aqp))
   for v in q['family_qualifications'].values():
    guards.append(v['guard'])
    if v.get('qualification'):guards.append(v['qualification'])
  if lane=='integral-history':
   q=iq[n];guards+=q['qualifications'];ev.append(pin(iqp))
   ev += [pin(e['path'])for e in q['evidence']]
  if n in [4,73]:
   guards += ['The literal module is homology H_2. The cohomological LHS adapter uses its integral dual and UCT with odd torsion, only in positive group-cohomology degrees; H^0 and actual differentials remain.']
  if n in [40,44,56,63,75]:
   guards += ['Use review-integral source-compliant machine v2. Rational normalization is host reporting; the tape executes integer count arithmetic. The preinstalled negative sentinel in primary v1 is not source-compliant.']
  if n in [23,29,76,78]:
   statement+=' The reviewed actual integral C4x16 and its adjoint now compose original64 tensor inputs with the signed projective ideal constructor, verifying every original class residual.'
   remaining=MARKING_REMAINING
   nxt='Identify named divisor columns by actual geometric intersection or bounded functionals and extend the completed original64 constructor to the full compact marking; retain the complete attached conic, special-fibre and octic residuals.'
   ev += [pin(D+'root/marking/proposed-records-v3.json'),pin(D+'root/marking/correspondence-integral-images-v1.json'),pin(D+'review-analytic/advisory-packet-v3.json')]
  if n==83:
   guards += ['The completed original C uses the explicitly declared Legendre marking. Other elliptic bases require their determinant-one comparison; no arbitrary lattice identification is allowed.']
   ev += [pin(D+'root/marking/proposed-records-v3.json'),pin(D+'root/marking/elliptic-period-source-pins-v1.json')]
  if n==87:
   remaining='Extend the three caller-supplied receiver/operand/residual contracts to reviewed typed mechanisms. General receiver recognition, full134 original marking, native composition and meaningful whole-family holdouts remain. Compare equal instrumented primitive budgets before any ranking or speedup claim. The immutable byte-vector consumer covers its declared closure; it is not a generic execution cache, atomic live snapshot or mutation-history oracle.'
   nxt='After consuming the required same-campaign405 public validation receipt, add one reviewed action/operand contract under a separately versioned policy and compare equal instrumented primitive budgets with temporal and whole-family holdouts; preserve marking, rank40/rank84 and written/callable/native guards.'
   guards+=['Publishing the five contracts and repeating the literal public query are required Theory405 closure checks. They are same-campaign dependencies, not deferred Theory406 research. Their completion requires fresh postactivation receipts.']
  if n==89:
   pencil=read(D+'geometry/proposed-records-v2.json')['records'][-1]
   assert pencil['ordinal']==89
   statement+=' The conic-pair rational function gives the actual primitive genus-one pencil. Exact image Smith factors are C(K):(1,3,3,3), C(T):(4,12,12,12), and C-transpose(W) in T:(1,1,1,3).'
   remaining=MARKING_REMAINING+' Closed historical product-cycle coordinates remain where independently requested.'
   ev += [pin(D+'root/marking/correspondence-integral-images-v1.json'),pin(D+'review-integral/advisory-packet-v1.json'),pin(D+'review-geometry/advisory-packet-v1.json')]
   guards += ['Saved image basis matrices use columns. Matrix Smith reconstruction is conditional on the separately reviewed actual geometric correspondence.', 'At the special CM fibre the rational Hodge subspace changes; the fixed nonisogenous original64 adapter cannot be reused without a new receiver.']
  assert receiver and statement and remaining and nxt,(n,c)
  row=dict(schema='Theory405RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=TITLES.get(n,c.get('title',t['id'])),campaign='Theory405',lane=lane,integration_lane=lane,statement=statement,actual_receiver=receiver,inherited_receiver_description=c.get('actual_receiver',c.get('receiver')),guards=list(dict.fromkeys(guards+[boundary])),remaining_operand=remaining,next_exact_test=nxt,parents=c.get('parents',previous['parents']),test_ordinals=[n],source_action_ordinals=list(c.get('source_action_ordinals',previous['source_action_ordinals'])),consumes_record_ids=[previous['id']],evidence=list({x['path']:x for x in ev}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],opening_test_ref=dict(manifest=pin(D+'root/execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),current_receiver_ref=ref(oldpath,n-1),authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,independent_review_depth='Fresh packets distinguish reconstructed kernels from code/proof scrutiny. No blanket independent replay or formal verification is claimed.',callable_services=services.get(n,[]),callable_service_admission='Root registry admission and public invocation remain separate from written result admission.',continuity_association_boundary='A producer edge does not discharge a compound literal binding. All unfinished receiver-local predicates and missing interfaces persist.')
  if n in [83,89]:row['source_action_ordinals'].append('dlmf-23.6-elliptic-periods-1.2.8')
  if n==89:row['full_original_record_refs'].append(ref(D+'geometry/proposed-records-v2.json',28))
  rows.append(row)
rows.sort(key=lambda r:r['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90))
freeze(D+'root/selected-records-input-v1.json',dict(schema='Theory405RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=[pin(gqp),pin(aqp),pin(iqp)],fresh_reviews=[pin(D+p)for p in sorted(set(reviews.values()))]))
print('Serialized 89 manually adjudicated scoped records')
