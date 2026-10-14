"""Root-selected Theory407 claims with exact independent review qualifications."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory407/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p)
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
def freeze(p,d):
 b=(json.dumps(d,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen '+p
 else:f.write_bytes(b)
oldpath='campaign-code/theory406/root/selected-records-input-v1.json';old=read(oldpath)['records'];tests=read(H+'execution-test-portfolio-v1.json')['tests']
paths={'integral-history':'integral-history/proposed-records-v1.json','analytic':'analytic/proposed-records-v1.json','geometry':'geometry/proposed-records-v1.json','root-marking':'root/marking/proposed-records-v1.json','root-runtime':'review-runtime/proposed-records-v1.json'}
reviews={'integral-history':'review-integral/advisory-packet-v1.json','analytic':'review-analytic/advisory-packet-v1.json','geometry':'review-geometry/advisory-packet-v1.json','root-marking':'review-geometry/advisory-packet-v1.json','root-runtime':'review-runtime/review-v1.json'}
iqp=D+'review-integral/per-ordinal-reviewed-qualifications-v1.json';iq={r['ordinal']:r for r in read(iqp)['records']}
aqp=D+'review-analytic/per-ordinal-review-v1.json';aq={r['ordinal']:r for r in read(aqp)['rows']}
gqp=D+'review-geometry/reviewed-qualifications-v1.json';gd=read(gqp);gq={r['ordinal']:r for r in gd['rows']}
titles={}
services={}
for ns,sid in [([40,44,56,63,75],'t407-original-rational-pair-seven-rule-recorder'),([10,62,64,70],'t407-original-L81-geometric-jump'),([23,29,76,78,83,88,89],'t407-original134-rational-cycle-constructor'),([82],'t407-special82-signed-cycle-constructor')]:
 for n in ns:services.setdefault(n,[]).append(sid)
boundary='Written arguments, exact computations, certified numerical transport, independently reconstructed kernels and callable checked instances retain different authority. No native composition, Lean proof or compound parent closure is inferred.'
anti='Both distinct formerly missing rank4 sectors now have actual original integral generators. Original20 Pham plus two oriented boundary classes provide a declared rational compact22 marking; the full134 rational Hodge40 constructor emits actual signed codimension-two polynomial ideals with exact class reconstruction.'
remaining='The fixed rational full134 constructor is completed. Compact integral gluing index5, primitive NS overlattice columns for the actual18-divisor index720, algebraic integral splitting, compatible family transport, historical common eight-conic embeddings, special84 and octic24 original-marking comparisons remain distinct unfinished receivers.'
rows=[]
for lane,tail in paths.items():
 p=D+tail
 for i,c in enumerate(read(p)['records']):
  n=c['ordinal'];prev=old[n-1];t=tests[n-1]
  statement=c.get('statement',c.get('construction'));receiver=c.get('actual_receiver',c.get('receiver'))
  debt=c.get('remaining_operand',c.get('new_remaining_operand'));nxt=c['next_exact_test'];guards=list(c.get('guards',[]))
  ev=[pin(x['path'])for x in c.get('evidence',[])]+[pin(D+reviews[lane]),pin(H+'mathematical-adjudication-v1.md')]
  if lane=='integral-history':
   q=iq[n];guards += [q['mathematical_qualification'],q['source_application_boundary']];ev += [pin(iqp),pin(q['review_evidence']['path'])]
  if lane=='analytic':
   q=aq[n];guards += [x['scope_guard'] for x in q['family_qualifications']]+q['new_required_qualifications'];ev.append(pin(aqp))
  if lane in ('geometry','root-marking'):
   q=gq[n];guards += q['inherited_guards']+[x['guard'] for x in q['family_qualifications']];ev.append(pin(gqp))
  if n in [23,29,76,78]:
   statement+=' '+anti;debt+=' '+remaining;nxt='Consume the completed full134 rational equation constructor and both actual rank4 markings. Compute compact integral gluing and compatible family comparisons while advancing the attached pencil, special-fibre and octic original receiver clauses.'
   ev += [pin(H+'marking/proposed-records-v1.json'),pin(D+'review-geometry/advisory-packet-v1.json')]
   guards += ['The new conic catalog declares exact complex embeddings. It is not silently identified with the old joint Hensel embedding.',remaining]
  if n in [83,88,89]:
   guards += [remaining,'The actual18-divisor basis has index720 in full integral NS; the compact transcendental lattice and absoluteNSdiscriminant are2304. Explicit primitive overlattice columns remain.']
   ev += [pin(D+'review-geometry/NS-index720-addendum-v1.json')]
  if n==87:guards += ['The same-campaign407 postactivation public checks are required closure work, not a deferred408 research claim. No primitive-budget ranking improvement or automatic receiver inference is established.']
  assert all(isinstance(x,str) and x for x in [statement,receiver,debt,nxt]),(n,c)
  sourceids=list(c.get('source_action_ordinals',prev['source_action_ordinals']))
  if n in [23,29,76,78,83,88,89]:sourceids.append('villaflor-loyola-1812.03964v5-conic-periods')
  row=dict(schema='Theory407RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=titles.get(n,c.get('title',t['id'])),campaign='Theory407',lane=lane,integration_lane=lane,statement=statement,actual_receiver=receiver,inherited_receiver_description=c.get('actual_receiver',c.get('receiver')),guards=list(dict.fromkeys(guards+[boundary])),remaining_operand=debt,next_exact_test=nxt,parents=c.get('parents',prev['parents']),test_ordinals=[n],source_action_ordinals=list(dict.fromkeys(sourceids)),consumes_record_ids=[prev['id']],evidence=list({x['path']:x for x in ev}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],opening_test_ref=dict(manifest=pin(H+'execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),current_receiver_ref=ref(oldpath,n-1),authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,independent_review_depth='Fresh independent packets state reconstructed kernels, source review and code/proof scrutiny separately; no blanket replay or formal proof.',callable_services=services.get(n,[]),callable_service_admission='Root registry admission and actual postactivation invocation remain separate from written result admission.',continuity_association_boundary='All original literal clauses remain. Completed local producers are inputs; a watched edge or shared construction does not discharge its compound consumer.')
  rows.append(row)
rows.sort(key=lambda x:x['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90))
freeze(H+'selected-records-input-v1.json',dict(schema='Theory407RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=[pin(iqp),pin(aqp),pin(gqp)],fresh_reviews=[pin(D+p) for p in reviews.values()]))
print('Selected89 reviewed scoped records')
