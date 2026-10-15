"""Produce an explicitly non-authoritative complete selection for root review."""
from pathlib import Path
import json,hashlib,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory418/';O=R/D/'publication-engineering'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;p=p.resolve();p.relative_to(R);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,i):return dict(manifest=pin(p),json_pointer='/records/'+str(i),full_record_preserved=True)
def norm(p):
 assert isinstance(p,dict) and {'path','bytes','sha256'}<=p.keys(),p
 q=pin(p['path']);assert all(q[k]==p[k] for k in ['bytes','sha256']),p;return q
def uniq(xs):
 out=[];seen=set()
 for x in xs:
  s=json.dumps(x,sort_keys=True)
  if s not in seen:seen.add(s);out.append(x)
 return out
def save(name,x):
 p=O/name;b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert len(b)<100000000
 if p.exists():assert p.read_bytes()==b,'immutable draft exists; use next version'
 else:p.write_bytes(b)
 return pin(p)
oldpath='campaign-code/theory417/root/selected-records-input-v1.json';old={r['ordinal']:r for r in read(oldpath)['records']}
testpath=D+'root/execution-test-portfolio-v1.json';tests={r['ordinal']:r for r in read(testpath)['tests']}
inputs=[('analytic','analytic/proposed-records-v1.json'),('integral','integral/proposed-records-v1.json'),('geometry','geometry/proposed-records-v1.json'),('root-octic','root/octic/proposed-records-v1.json'),('root-marking','root/marking/proposed-records-v1.json'),('runtime','runtime/proposed-records-v2.json')]
reviews=[pin(D+'review-math-a/advisory-packet-v1.json'),pin(D+'review-math-b/advisory-v1.json')]
qualpath=D+'root/research-qualification-v2.json';rq=read(qualpath)
mellin=[8,13,14,41,49,64];cm11=[31,43,50,51,57,68,69]
oldmellin='The actual original selectedGamma law now executes rational noninteger offsets1/2,3/2 at integerselectionshapes1,2. PositiveGamma/Tonelli reduces thekernel to finitepowers; explicit positive tails certify requestederror1e-8. Exactstrip boundary anddivergentrequests reject.'
newmellin='The Gamma/Tonelli identity and positive tail derivation remain valid. Every original v1 noninteger Mellin numerical certificate is disqualified because the analytic callback crossed its holomorphic branch domain. The independently corrected v2 implementation enforces that branch-domain contract and supplies the reviewed requested-error enclosures for its tested real offsets 1/2 and 3/2 at integer selection shapes 1 and 2; strip boundaries and divergent requests reject. Only corrected v2 outputs carry current numerical certificate authority.'
cmtext='The proper compact Gysin maps have domain H1_et(C11 x C11, Z/8(1)) and codomain H7_et(J11, Z/8(4)); relative codimension is three. Their dual functionals use H3_et(J11, Z/8(1)) with trace from H10_et(J11, Z/8(5)). No untwisted H1-to-H7(4) map is asserted. The open Kummer/Bockstein-to-compact localization comparison and detector value remain unconstructed.'
baseguards=['Actual coefficient, domain, branch, orientation, grading, variance, state, clock, effectivity, functoriality and original marking guards remain binding. Exact original candidate and opening predicates are pinned.', 'This is a publication engineering proposal only. Root admission and exact independent review remain required. No automatic mathematical promotion, whole-parent closure or native composition is inferred.', 'Inherited completed operands remain inputs; current precedence supersedes only specifically named obsolete subclauses. Unchanged broader and original interface obligations remain pending.', 'Shared argument propagation to several consumers is one mathematical family; 89 consumer records are not 89 independent experiments.']
qualifications=[]
def q(qid,ns,text,remaining,evidence):
 row=dict(id=qid,consumer_test_ordinals=ns,qualification=text,completed_input=text,remaining_boundary=remaining,evidence=[pin(D+p)for p in evidence],full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0)
 qualifications.append(row);return row
mq=q('t418-corrected-mellin-only',mellin+[87],newmellin,'General noninteger selection shape, complex Mellin, full density/score, native analytic primitives and physical iid/controller interfaces remain pending. Old numerical certificates are forensic evidence only.',['runtime/mellin-correction-adoption-v1.json','review-math-a/mellin-correction-validation-v1.json','review-math-a/corrected_noninteger_mellin_v2.py'])
cq=q('t418-cm11-explicit-tate-twists',cm11,cmtext,'No D value, no open-to-proper comparison and no integral preimage detector follow from these compact mod8 matrices.',['geometry/CM11-Tate-twist-qualification-v1.json','geometry/CM11-compact-Gysin-output-v1.json'])
for z in rq['qualifications']:
 if z['field']=='actual_receiver':q('t418-current-receiver-'+str(z['ordinal']),[z['ordinal']],z['replacement'],'Every original marking, cochain, cup, de Rham and prescribed-class obligation remains governed by the current candidate and full original predicates.',['root/research-qualification-v2.json'])
rows=[];changes=[]
for lane,path in inputs:
 path=D+path;data=read(path)
 for i,c in enumerate(data['records']):
  n=c['ordinal'];p=old[n];t=tests[n];origin=ref(path,i);evidence=[norm(x)for x in c.get('evidence',[])];statement=c['statement'];guards=uniq(baseguards+c.get('guards',[]));forensic=[]
  # Original inherited guards are preserved by pointers. Current qualifications have precedence.
  if n in mellin:
   assert oldmellin in statement,(n,'missing exact Mellin statement')
   statement=statement.replace(oldmellin,newmellin)
   for x in evidence[:]:
    if '/analytic/' in x['path'] and 'mellin' in Path(x['path']).name.lower():forensic.append(x);evidence.remove(x)
   evidence+=mq['evidence'];guards += [newmellin,mq['remaining_boundary']]
  if n in cm11:
   statement=statement.replace('from compact H1(C11 squared) to H7(J11)(4)','from compact H1_et(C11 x C11, Z/8(1)) to H7_et(J11, Z/8(4))')
   statement += ' '+cmtext;evidence+=cq['evidence'];guards+=[cmtext]
  receiver=c['actual_receiver']
  for z in rq['qualifications']:
   if z['ordinal']==n:
    if z['field']=='actual_receiver':receiver=z['replacement']
    evidence.append(pin(qualpath))
    if z['field']=='source_provenance':evidence.append(norm(z['replacement']))
  # Explicit candidate status supersedes inherited root fields, never conversely.
  x=dict(schema='Theory418SelectedScopedRecordAdvisory-v1',campaign='Theory418',id=c['id'],ordinal=n,test_ordinals=[n],lane=lane,integration_lane=lane,record_kind='scoped-result',title=c.get('title',t.get('title',p['title'])),actual_receiver=receiver,inherited_receiver_description=p['actual_receiver'],statement=statement,remaining_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],original_candidate_remaining_operand=c['remaining_operand'],original_candidate_next_exact_test=c['next_exact_test'],guards=uniq(guards),parents=uniq(p.get('parents',[])+c.get('parents',[])+c.get('parent_commitment_ids',[])),source_action_ordinals=uniq(c.get('source_action_ordinals',c.get('source_ids',[]))),evidence=uniq(evidence),forensic_non_authoritative_evidence=forensic,original_candidate=origin,full_original_record_refs=[origin],full_original_guards_ref=origin,current_receiver_ref=ref(oldpath,n-1),opening_test_ref=dict(manifest=pin(testpath),json_pointer='/tests/'+str(n-1),full_record_preserved=True),consumes_record_ids=[p['id']],original_completion_tests_pending=True,full_parent_closed=False,root_adjudicated=False,root_adjudication_required=True,adjudicated_by=None,independent_review_required=True,authority_class='candidate-scoped-written-result-with-named-exact-reviews',status='ADVISORY-ROOT-ADOPTION-REQUIRED',reviewed_verdict='proposed-with-explicit-receiver-qualifications',automatic_promotions=0,native_ports=0,native_composable=False,native_input_inferred=False,semantic_executable=False,no_global_formal_proof_inferred=True,callable_services=c.get('callable_services',[]),callable_service_admission='Separate reviewed root registry admission is required; written row alone grants no callable or native authority.',continuity_association_boundary='Completed local producers become inputs; original compound predicates remain pending unless a separate exact literal closure is admitted.',independent_review_depth='Named reviews state actual depth; shared consumers do not create independent reproofs.')
  if n==77:x['source_action_ordinals']=uniq(x['source_action_ordinals']+['2609.09509v2-stable-kernel-twist'])
  rows.append(x)
  for fld in ['statement','actual_receiver']:
   if c[fld]!=x[fld]:changes.append(dict(ordinal=n,field=fld,original=c[fld],current=x[fld],original_candidate=origin))
rows.sort(key=lambda x:x['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90));assert len({r['id']for r in rows})==89
# Every current row states a receiver-scoped precedence proposal, never whole-binding closure.
for r in rows:
 qualifications.append(dict(id='t418-current-record-'+str(r['ordinal']),consumer_test_ordinals=[r['ordinal']],qualification=r['statement'],completed_input=r['statement'],remaining_boundary=r['remaining_operand'],evidence=r['evidence'],original_candidate=r['original_candidate'],full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0))
header=dict(schema='Theory418SelectedRecordsAdvisory-v1',campaign='Theory418',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,record_count=89,producer_inputs=[pin(D+p)for _,p in inputs],fresh_independent_reviews=reviews,current_receiver_qualification=pin(qualpath),previous_selected=pin(oldpath),opening_tests=pin(testpath),literal_wording_updates=changes,whole_binding_closures_proposed=0,whole_parent_closures_proposed=0,new_native_rules=0,new_native_interfaces=0,late_NS_addendum_pending=True,late_NS_adoption_instruction='Root may append the independently reviewed NS Kummer degree16 nonabelian cover, normalized boundary models and central etale double-cover results using its final qualification. Canonical source reuse is fonollosa-2609.33491-Kummer-valuation-marking; this is not a new source identity. Keep the standalone boundary checker outside the two-service/283 registry scope.',independent_surprise_question=pin(D+'review-continuity-independent/new-discovery-questions-v2.json'),records=rows)
s=save('selected-records-advisory-v1.json',header)
p=save('current-producer-precedence-advisory-v1.json',dict(schema='Theory418ProducerPrecedenceAdvisory-v1',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,original_predicates_preserved=True,selected_records=s,qualifications=qualifications,late_NS_addendum_pending=True))
v=save('selected-records-advisory-validation-v1.json',dict(schema='Theory418SelectedRecordsAdvisoryValidation-v1',status='PASS-ADVISORY',selected=s,precedence=p,exact_ordinals=list(range(1,90)),six_current_producer_packets=True,all_current_evidence_pins_verified=True,all_original_candidates_preserved=True,current_mellin_ordinals=mellin,cm11_twist_ordinals=cm11,whole_binding_closures=0,root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(selected=s,precedence=p,validation=v)))
