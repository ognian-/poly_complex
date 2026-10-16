"""Root-only current mathematical admission with exact historical candidates kept."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]; D=R/'campaign-code/theory421'; H=D/'root'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(R)) if p.is_relative_to(R)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def verify(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   q=pin(x['path']);assert q['bytes']==x['bytes']and q['sha256']==x['sha256'],x['path']
  for v in x.values():verify(v)
 elif isinstance(x,list):
  for v in x:verify(v)
def save(n,x):
 p=H/n;b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
 assert len(b)<100000000 and(not p.exists()or p.read_bytes()==b);p.write_bytes(b);return pin(p)
review=D/'review-continuity-independent/ns-addendum-review-v1.json'
rv=json.loads(review.read_bytes());verify(rv);assert rv['status']=='PASS-ADVISORY'and rv['independent_of_primary']
evidence=[pin(H/n)for n in ['ns_order_three_v1.py','ns-order-three-output-v1.json','ns-order-three-derivation-v1.md']]+[pin(review)]
admission=save('ns-order-three-admission-v1.json',dict(schema='Theory421RootNSOrderThreeAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WRITTEN-AND-EXACT',evidence=evidence,reason='Actual defining equations, compact fixed points, fixed-field degrees and Hodge projectors agree with independent reconstruction. The top lift fixes its actual square radicand. The six odd invariant dimensions do not supply explicit odd forms.',source='Only faithful cyclic character ranks and Hodge idempotents from the pinned Gale source; inverse-pullback labels are distinguished.',whole_binding_closures=0,new_native_admissions=0,new_services=0))
evidence.append(admission)
extra=(' The actual order-three automorphism p->zeta3*p, t_j->t_(j+2) fixes r,y,h. Its quotient curves have genera4,7,13, with invariant equation y^4+6b*y^2+16b*y-3b^2=0, b=s^6/(s^3+1), and successive r^2=s^3+1,h^2=r/y. The exact25-form direct-pullback action has dimensions(7,10,8), seven explicit invariants and faithful H1 ranks18. The genus49 quotient isolates six top h-odd invariant dimensions; explicit odd forms and actual marked periods remain missing.')
nextstep=('Use the actual genus13 quotient to construct its six h-odd forms, then the remaining18 h-odd forms on C49 and all49-form periods on actual98 geometric cycles. Preserve rational-projector denominators, branch labels, cups/Prym gluing and original Work2/K3/18/84/134/octic comparisons; retain component ideals,174/312 transitions and Chow descent.')
p=D/'publication-engineering/selected-records-advisory-v2.json';j=json.loads(p.read_bytes());verify(j)
assert [r['ordinal']for r in j['records']]==list(range(1,90)) and not j['runtime_independent_review_pending']
j.update(schema='Theory421RootSelectedScopedRecords-v1',root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',engineering_proposal=pin(p),ns_addendum_admission=admission,authority='Scoped written mathematics and exact computations under the named independent review depths. Runtime registration and native admission are separate.')
j['fresh_independent_reviews'].append(pin(review))
for r in j['records']:
 assert not r['full_parent_closed']and not r['full_original_predicate_closed']and not r['native_composable']and r['native_ports']==0
 r.update(root_adjudicated=True,root_adjudication_required=False,root_adoption_required=False,adjudicated_by='root',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-and-authority-guards',authority_class='root-adjudicated-scoped-written-result-with-exact-computational-evidence',independent_review_required=False)
 r['guards']=[g.replace('This engineering proposal has no root admission or native execution authority.','This scoped written admission grants no service registry or native execution authority.').replace('Candidate awaiting independent receiver-local proof review and root adjudication.','Independent receiver-local review and root admission are pinned; their actual bounded depths remain binding.').replace('Geometry sealed IDs still say t420 and require an explicit current421 identity overlay before publication.','Geometry sealed IDs retain historical t420 spelling; the explicit current421 identity overlay is root-admitted.')for g in r['guards']]
 if r['ordinal']==87:
  r['authority_class']='root-reviewed-scoped-runtime-observations-with-independent-execution-review'
  r['guards'].append('Fresh independent runtime review is complete; exact service registry admission and public activation are separate.')
 if r['ordinal']in [83,89]:
  r['statement']+=extra;r['remaining_operand']=nextstep;r['next_exact_test']=nextstep;r['evidence']+=evidence
  r['semantic_family_ids'].append('actual-NS-order-three-quotient-Hodge-projectors')
  r['review_depth_inputs'].append(pin(review))
  r['guards']+=['Direct-pullback H10 labels(7,10,8) become(7,8,10) for source inverse pullbacks.','Quotient equations mean smooth projective normalization; no integral splitting or original Q8 comparison is inferred.']
selected=save('selected-records-input-v1.json',j)
p=D/'publication-engineering/current-producer-precedence-advisory-v2.json';q=json.loads(p.read_bytes());verify(q)
q.update(schema='Theory421RootCurrentProducerPrecedence-v1',root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',engineering_proposal=pin(p),selected_records=selected)
for row in q['qualifications']:
 row.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root')
 if set(row.get('consumer_test_ordinals',[]))&{83,89}:
  row['completed_input']+=extra;row.setdefault('evidence',[]).extend(evidence)
precedence=save('current-producer-precedence-v1.json',q)
save('selection-adoption-v1.json',dict(schema='Theory421RootSelectionAdoption-v1',selected=selected,precedence=precedence,records=89,all_original_candidate_pins_valid=True,all_original_predicates_preserved=True,whole_binding_closures=0,new_native_ports=0,service_registry_admission=False,automatic_promotions=0))
ns=[83,89,88,17,18,23,24,29,35,70,76,78,80,82,84,85]
question=dict(id='t421-ns-order-three-quotients-six-odd-forms-and-period-comparison',question='Exploit the actual genus13 quotient and its six h-odd holomorphic dimensions to construct explicit forms, then full C49 periods and original marking comparisons.',next_exact_test=nextstep,consumer_test_ordinals=ns,completed_scoped_input=extra.strip(),question_status='pending',completion_test='Construct compact-regular independent forms and actual marked periods with integral cup/polarization comparison; a dimension count or a geometric deck group alone does not supply these maps.',guards=['No integral projector splitting.','No original arithmetic Q8 comparison.','No explicit six or24 top odd forms yet.'],evidence=evidence,full_parent_closed=False,automatic_promotions=0)
save('ns-order-three-discovery-followup-v1.json',dict(schema='Theory421RootNSCyclicDiscovery-v1',root_adjudicated=True,adjudicated_by='root',questions=[question],automatic_promotions=0))
save('ns-order-three-source-followup-v1.json',dict(schema='Theory421RootNSCyclicSourceApplication-v1',root_adjudicated=True,adjudicated_by='root',source_id='openai-math:032:Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026',consumer_test_ordinals=ns,source_first_appearance_credit=0,source_mechanism='Faithful cyclic H1 rank and Hodge idempotents applied to actual order3 NS quotient tower; direct/inverse variance explicit.',actual_execution=evidence,next_exact_test=nextstep,full_parent_closed=False,automatic_promotions=0))
print(json.dumps(dict(selected=selected,precedence=precedence,ns_admission=admission)))
