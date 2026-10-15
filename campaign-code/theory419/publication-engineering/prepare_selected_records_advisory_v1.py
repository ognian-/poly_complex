"""Normalize current419 candidates for root review, preserving all original bytes by pin."""
from pathlib import Path
from hashlib import sha256
import argparse,json,copy
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;D='campaign-code/theory419/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;p=p.resolve();b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def norm(ref):
 p=Path(ref['path']);p=p if p.is_absolute()else R/p;b=p.read_bytes();assert len(b)==ref['bytes']and sha256(b).hexdigest()==ref['sha256'],ref
 path=str(p.resolve().relative_to(R))if p.resolve().is_relative_to(R)else ref['path'];return dict(path=path,bytes=ref['bytes'],sha256=ref['sha256'])
def uniq(rows):
 out=[]
 for r in rows:
  if r not in out:out.append(r)
 return out
def save(n,x):
 p=E/n;b=(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert len(b)<100_000_000;assert not p.exists()or p.read_bytes()==b,'Immutable advisory differs; increment revision';p.write_bytes(b);return pin(p)
def origin(p,i):return dict(manifest=pin(p),json_pointer='/records/'+str(i),full_record_preserved=True)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--revision',type=int,default=1);ap.add_argument('--mathematics');ap.add_argument('--root-qualification',action='append',default=[]);a=ap.parse_args();assert a.revision>0
 oldpath='campaign-code/theory418/root/selected-records-input-v1.json';old={r['ordinal']:r for r in read(oldpath)['records']};testpath=D+'root/execution-test-portfolio-v1.json';tests={r['ordinal']:r for r in read(testpath)['tests']}
 inputs=[('analytic','analytic/proposed-records-v1.json'),('integral-history','integral-history/proposed-records-v1.json'),('geometry','geometry/proposed-records-v1.json'),('root','root/proposed-records-v5.json'),('runtime','runtime/proposed-records-v1.json')]
 reviews=[pin(D+p)for p in ['review-math-a/advisory-v1.json','review-math-b/advisory-v2.json','review-runtime/advisory-review-v1.json']]
 oqpath=D+'analytic/observer-noise-qualification-v3.json';oq=read(oqpath);oqrefs=[pin(oqpath)]+[norm(oq[k])for k in ['current_output','current_code','full_derivation','independent_check']]
 observer_old='Two declared anisotropic Gaussian measurement experiments on the actual four original Laplace observers have certified positive Fisher matrices J^T Sigma^-1 J and explicit inverse noise bounds within the nonlinear chart.'
 observer_new=oq['preserved_claim']+' '+oq['operative_same_receiver_claim']
 oguards=[oq[k]for k in ['explicit_rejection','separate_changed_receiver','center_guard','probability_guard']]
 rows=[];changes=[];qualifications=[]
 generic=['Exact coefficient, domain, branch, orientation, grading, variance, state, clock, effectivity, functoriality and original-marking guards remain binding.','Completed named local operands become inputs; original compound completion predicates and all broad parents remain pending.','Shared arguments propagated to several consumers remain one mathematical family, not separate experiments.','This engineering proposal has no root admission or native execution authority. Named independent reviews retain their actual bounded depths; no Lean proof is inferred.']
 for default,path in inputs:
  path=D+path
  for i,c in enumerate(read(path)['records']):
   n=c['ordinal'];previous=old[n];t=tests[n];ref=origin(path,i);lane=c.get('lane',default);lane=default if default!='root'else lane
   statement=c['statement'];evidence=uniq([norm(x)for x in c.get('evidence',[])]);forensic=[];guards=uniq(generic+c.get('guards',[]));remaining=c['remaining_operand'];nxt=c['next_exact_test']
   if n in oq['affected_test_ordinals']:
    statement=statement.replace(observer_old,observer_new)
    if observer_new not in statement:statement+=' '+observer_new
    for x in evidence[:]:
     if '/analytic/'in x['path']and ('observer-fisher-guard-output-v1' in x['path']or'observer-fisher-guard-output-v2'in x['path']or 'observer_fisher_guard_v1' in x['path']):evidence.remove(x);forensic.append(x)
    guards=uniq(guards+oguards);evidence=uniq(evidence+oqrefs)
   if 'conditional'in statement.lower()and('entropy'in statement.lower()or'quotient'in statement.lower()):
    guards.append('Numerical conditional ratios here are P/D_E. Source2609.15902 defines its MLSI constant by P/(2 D_E); apply the explicit factor1/2 when comparing. Fixed-uniform entropy and its positive invariant-marginal floor remain separate.')
   if default=='root':statement=statement.replace('These are written proof candidates with exact finite companions pending independent review.','These written arguments have exact finite companions and the named independent review; no global formal verification or original integral marking is inferred.')
   if a.mathematics:evidence.append(pin(a.mathematics))
   for qp in a.root_qualification:
    q=read(qp)
    if n in q['consumer_test_ordinals']:
     completed=q.get('statement',q.get('completed_input'));assert completed;statement+=(' '+completed if completed not in statement else '');guards+=q.get('guards',[]);boundary=q.get('remaining_boundary','The original Work2/K3/octic marking, positive period metric, explicit quotient and torsion equations, integral gluing/descent and named broader completion predicates remain separate.');remaining+=' '+boundary;nxt+=' '+q.get('next_exact_test',boundary);evidence+=uniq([pin(qp)]+[norm(e)for e in q.get('evidence',[])]);c=dict(c,source_action_ordinals=uniq(c.get('source_action_ordinals',c.get('source_ids',[]))+[q['source_identity']]))
   r=dict(schema='Theory419SelectedScopedRecordAdvisory-v1',campaign='Theory419',id=c['id'],ordinal=n,test_ordinals=[n],lane=lane,integration_lane=lane,record_kind='scoped-result',title=c.get('title',t.get('title',previous['title'])),actual_receiver=c['actual_receiver'],inherited_receiver_description=previous['actual_receiver'],statement=statement,remaining_operand=remaining,next_exact_test=nxt,original_candidate_remaining_operand=c['remaining_operand'],original_candidate_next_exact_test=c['next_exact_test'],guards=uniq(guards),parents=uniq(previous.get('parents',[])+c.get('parents',[])+c.get('parent_commitment_ids',[])),source_action_ordinals=uniq(c.get('source_action_ordinals',c.get('source_ids',[]))),evidence=uniq(evidence),forensic_non_authoritative_evidence=forensic,original_candidate=ref,full_original_record_refs=[ref],full_original_guards_ref=ref,current_receiver_ref=origin(oldpath,n-1),opening_test_ref=dict(manifest=pin(testpath),json_pointer='/tests/'+str(n-1),full_record_preserved=True),consumes_record_ids=[previous['id']],original_completion_tests_pending=True,full_parent_closed=False,full_original_predicate_closed=False,root_adjudicated=False,root_adjudication_required=True,adjudicated_by=None,independent_review_required=True,authority_class='candidate-scoped-written-result-with-named-review-depth',original_candidate_authority_class=c.get('authority_class'),status='ADVISORY-ROOT-ADOPTION-REQUIRED',reviewed_verdict='proposed-with-explicit-receiver-qualifications',automatic_promotions=0,native_ports=0,native_composable=False,semantic_executable=False,no_global_formal_proof_inferred=True,callable_services=c.get('callable_services',[]),callable_service_admission='Separate exact root registry admission is required; written metadata is not callable/native admission.',continuity_association_boundary='Every original compound predicate remains pending absent a separate exact whole-binding completion.',independent_review_depth='MathA: independently reconstructed NS face-cone cup, four Prym kernels, alternate-prime151 mixed ideal and octic character companion; named written arguments reviewed. MathB: exact Work2/CM/fillers/cable/Ind/cup and conditional entropy reconstructions, source-local Mellin/observer/recorder checks; all unreviewed/global interfaces remain distinct.',review_depth_inputs=reviews,semantic_family_ids=c.get('semantic_family_ids',c.get('family_ids',[])))
   rows.append(r)
   for field in ['statement','remaining_operand','next_exact_test']:
    if r[field]!=c[field]:changes.append(dict(ordinal=n,field=field,original=c[field],current=r[field],original_candidate=ref))
 rows.sort(key=lambda r:r['ordinal']);assert[r['ordinal']for r in rows]==list(range(1,90))and len({r['id']for r in rows})==89
 for r in rows:qualifications.append(dict(id='t419-current-record-'+str(r['ordinal']),consumer_test_ordinals=[r['ordinal']],qualification=r['statement'],completed_input=r['statement'],remaining_boundary=r['remaining_operand'],evidence=r['evidence'],original_candidate=r['original_candidate'],full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0))
 qualifications.append(dict(id='t419-corrected-observer-preconditioned-event',consumer_test_ordinals=oq['affected_test_ordinals'],qualification=observer_new,completed_input=observer_new,remaining_boundary='; '.join(oq['unchanged_residuals']),evidence=oqrefs,full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0))
 version=a.revision;header=dict(schema='Theory419SelectedRecordsAdvisory-v1',campaign='Theory419',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,record_count=89,producer_inputs=[pin(D+p)for _,p in inputs],fresh_independent_reviews=reviews,previous_selected=pin(oldpath),opening_tests=pin(testpath),literal_wording_updates=changes,whole_binding_closures_proposed=0,whole_parent_closures_proposed=0,new_native_rules=0,new_native_interfaces=0,registered_services_after_root_admission=289,root_mathematics=None if not a.mathematics else pin(a.mathematics),root_qualifications=[pin(p)for p in a.root_qualification],records=rows)
 selected=save(f'selected-records-advisory-v{version}.json',header)
 precedence=save(f'current-producer-precedence-advisory-v{version}.json',dict(schema='Theory419ProducerPrecedenceAdvisory-v1',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,selected_records=selected,original_predicates_preserved=True,qualifications=qualifications))
 for r in rows:
  for e in r['evidence']:assert norm(e)==e,e
 save(f'selected-records-advisory-validation-v{version}.json',dict(schema='Theory419SelectedRecordsAdvisoryValidation-v1',status='PASS-ADVISORY',selected=selected,precedence=precedence,record_count=89,all_exact_pins_valid=True,all_original_candidate_and_test_refs_preserved=True,whole_binding_closures=0,original418_observer_not_disqualified=True,current_observer_qualification=pin(oqpath),root_adjudicated=False,automatic_promotions=0))
 print(json.dumps(dict(selected=selected,precedence=precedence),indent=2))
if __name__=='__main__':main()
