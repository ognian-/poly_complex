"""Root-selected Theory406 claims with exact independent review qualifications."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory406/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p)
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
def freeze(p,d):
 b=(json.dumps(d,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen '+p
 else:f.write_bytes(b)
oldpath='campaign-code/theory405/root/selected-records-input-v3.json';old=read(oldpath)['records'];tests=read(H+'execution-test-portfolio-v1.json')['tests']
paths={'integral-history':'integral-history/proposed-records-v1.json','analytic':'analytic/proposed-records-v1.json','geometry':'geometry/proposed-records-v1.json','root-marking':'root/marking/proposed-records-v1.json','root-runtime':'review-runtime/proposed-records-v1.json'}
reviews={lane:'review-'+({'integral-history':'integral','root-marking':'marking','root-runtime':'runtime'}.get(lane,lane))+'/advisory-packet-v1.json' for lane in paths}
reviews['root-runtime']='review-runtime/review-v1.json'
iqp=D+'review-integral/per-ordinal-reviewed-qualifications-v1.json';iq={r['ordinal']:r for r in read(iqp)['records']}
aqp=D+'review-analytic/per-ordinal-review-v1.json';aq={r['ordinal']:r for r in read(aqp)['rows']}
gqp=D+'review-geometry/reviewed-qualifications-v1.json';gd=read(gqp);gq={r['ordinal']:r for r in gd['rows']}
titles={}
for ns,title in [([15,22,31,51],'Actual A5 Cech de Rham Frobenius and Verschiebung'),([17,68],'CM15 multiplication bundles retain the divisor-algebra obstruction'),([18],'Quadratic CM19 donor excluded at both embeddings'),([19],'No planes in the changed cubic hyperplane'),([20,33],'Nonzero flux obstructs the literal moment translations'),([21,86],'Conductor matrix factorization and proper curve Ext groups'),([23,29,76,78],'Conic Jacobian and original anti8 equation construction'),([24,32,80,81],'Norm-kernel torsion twists retain the full rational Chow class'),([43,47,69],'Actual odd-degree J7 isogenies and a norm63 delta-annihilating map'),([50,57],'CM11 base-extension detector and rational four-torsion lift'),([77],'Localized refined octic excess at the residual corner'),([82],'Thirty-six special-fibre lines generate rank fourteen'),([8,11,30,65],'Same-path conditioned CIR clocks and BES3 realization'),([9,45],'Six strict NPT improvements under actual block rotations'),([10,34,62,64,71,74],'Cyclic colour permutation repairs the actual AF expectation square'),([12,59],'Moving Heisenberg metrics retain the common spinor core'),([13,14,41,49],'Thorin full-law identification and the exact original Mellin strip'),([26,27],'Semiperfect root colimit retains Witt torsion and negative cotangent'),([35],'Sharp initial entropy-production criterion outside every Lp'),([52,84,85],'Certified endpoint periods with retained intervalwise branches'),([70],'Nonnested conditional generators preserve the source Doob state')]:
 for n in ns:titles[n]=title
services={}
for ns,sid in [([40,44,56,63,75],'t406-original-seven-rule-count-recorder'),([10,34,62,64,71,74],'t406-actual-AF-cyclic-expectation-repair'),([23,29,76,78,83,88,89],'t406-original-anti8-signed-divisor-constructor'),([43,47,69],'t406-hermitian-triple-v1')]:
 for n in ns:services.setdefault(n,[]).append(sid)
boundary='Written arguments, exact computations, certified numerical transport, independently reconstructed kernels and callable checked instances retain different authority. No native composition, Lean proof or compound parent closure is inferred.'
anti='The96 explicitly embedded conics generate the entire original anti8 lattice with Smith factors all1. An integer right inverse constructs signed divisor ideals R and the exact hyperplane correction for any anti8 class.'
remaining='The tau-plus algebraic4 inside the sigma-noninvariant originalK16 still needs actual divisor producers; the sigma-invariant compactNS6 outsideK16 needs a separate affine4/boundary2 comparison. Branch lines address only the latter. Full original134 product marking, compact integral gluing, family marking, and old joint eight-conic embedding remain.'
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
  if lane=='geometry':
   q=gq[n];guards += q['inherited_guards']+[x['guard'] for x in q['family_qualifications']];ev.append(pin(gqp))
  if n in [23,29,76,78]:
   statement+=' '+anti;debt+=' '+remaining;nxt='Consume the actual anti8 divisor constructor in the original product marking; develop the two distinct remaining divisor comparisons, while completing the attached conic, special-fibre, octic and family clauses.'
   ev += [pin(H+'marking/proposed-records-v1.json'),pin(D+'review-marking/advisory-packet-v1.json')]
   guards += ['The new conic catalog declares exact complex embeddings. It is not silently identified with the old joint Hensel embedding.',remaining]
  if n==42:
   statement=statement.replace('q0starq0push','q_E0^* q_E0,*')
   guards += ['q_E0 is the trace-zero quotient w^2=r^3-r, oldTheory401 row a=2,c=0. It is not the old a=0 quotient of trace-3.']
  if n in [4,73]:guards += ['E2 collapse is an associated-graded cohomological result. The first nonzero differential is absent in this restriction; ring, additive extensions, section chains and the full group remain separate.']
  if n in [83,89]:ev += [pin(H+'historical-qualification-admission-v1.json'),pin(D+'review-integral/elliptic-periods-corrected-v1.json')]
  if n in [83,88,89]:guards += [remaining]
  if n==87:guards += ['The same-campaign406 postactivation public checks are required closure work, not a deferred407 research claim. No primitive-budget ranking improvement or automatic receiver inference is established.']
  assert all(isinstance(x,str) and x for x in [statement,receiver,debt,nxt]),(n,c)
  sourceids=list(c.get('source_action_ordinals',prev['source_action_ordinals']))
  if n in [23,29,76,78,83,88,89]:sourceids.append('villaflor-loyola-1812.03964v5-conic-periods')
  row=dict(schema='Theory406RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=titles.get(n,c.get('title',t['id'])),campaign='Theory406',lane=lane,integration_lane=lane,statement=statement,actual_receiver=receiver,inherited_receiver_description=c.get('actual_receiver',c.get('receiver')),guards=list(dict.fromkeys(guards+[boundary])),remaining_operand=debt,next_exact_test=nxt,parents=c.get('parents',prev['parents']),test_ordinals=[n],source_action_ordinals=list(dict.fromkeys(sourceids)),consumes_record_ids=[prev['id']],evidence=list({x['path']:x for x in ev}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],opening_test_ref=dict(manifest=pin(H+'execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),current_receiver_ref=ref(oldpath,n-1),authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,independent_review_depth='Fresh independent packets state reconstructed kernels, source review and code/proof scrutiny separately; no blanket replay or formal proof.',callable_services=services.get(n,[]),callable_service_admission='Root registry admission and actual postactivation invocation remain separate from written result admission.',continuity_association_boundary='All original literal clauses remain. Completed local producers are inputs; a watched edge or shared construction does not discharge its compound consumer.')
  rows.append(row)
rows.sort(key=lambda x:x['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90))
freeze(H+'selected-records-input-v1.json',dict(schema='Theory406RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=[pin(iqp),pin(aqp),pin(gqp)],fresh_reviews=[pin(D+p) for p in reviews.values()]))
print('Selected89 reviewed scoped records')
