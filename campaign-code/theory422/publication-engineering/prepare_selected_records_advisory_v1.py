"""Current422 candidate serialization only; root alone grants admission."""
from pathlib import Path
from hashlib import sha256
import argparse,json,copy
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;D='campaign-code/theory422/'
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
def current_review_records():
 result={}
 for rel in ['review-geometry/per-record-verdicts-v1.json','review-integral-analytic/per-record-verdicts-v1.json']:
  path=D+rel;packet=read(path);ref=pin(path)
  for i,row in enumerate(packet['records']):
   result.setdefault(row['ordinal'],[]).append(dict(manifest=ref,json_pointer='/records/'+str(i),actual_review_depth_preserved=True,record_id=row['record_id']))
 path=D+'review-root-math/advisory-packet-v1.json';packet=read(path);ref=pin(path)
 candidates=read(D+'root/proposed-records-v2.json')['records'];ordinal_by_id={r['id']:r['ordinal']for r in candidates}
 for i,row in enumerate(packet['record_verdicts']):
  result.setdefault(ordinal_by_id[row['record_id']],[]).append(dict(manifest=ref,json_pointer='/record_verdicts/'+str(i),actual_review_depth_preserved=True,record_id=row['record_id']))
 return result

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--revision',type=int,default=1);ap.add_argument('--runtime-review');ap.add_argument('--runtime-registry',default=D+'runtime/proposed-service-registry-v3.json');a=ap.parse_args()
 pointer=read(D+'root/predecessor-current-pointer-v1.json');rolesref=pointer['root_input_versions'];assert pin(rolesref['path'])==rolesref;oldref=read(rolesref['path'])['inputs']['selected_records'];oldpath=oldref['path'];assert pin(oldpath)==oldref;oldrows=read(oldpath)['records'];old={r['ordinal']:(i,r)for i,r in enumerate(oldrows)};testpath=D+'root/execution-test-portfolio-v1.json';tests={r['ordinal']:(i,r)for i,r in enumerate(read(testpath)['tests'])}
 inputs=[('analytic','analytic/proposed-records-v1.json'),('integral-history','integral-history/proposed-records-v1.json'),('geometry','geometry/proposed-records-v1.json'),('root','root/proposed-records-v2.json'),('runtime','runtime/proposed-records-v2.json')]
 reviews=[pin(D+p)for p in ['review-root-math/advisory-packet-v1.json','review-geometry/advisory-packet-v1.json','review-integral-analytic/advisory-packet-v1.json']]
 if a.runtime_review:reviews.append(pin(a.runtime_review))
 review_records=current_review_records()
 if a.runtime_review:review_records[87]=[dict(manifest=pin(a.runtime_review),json_pointer='',actual_review_depth_preserved=True)]
 expected_ordinals=set(tests)
 qp=D+'root/receiver-qualifications-v1.json';qpacket=read(qp);op=D+'root/current-record-overrides-v1.json';over=read(op);assert over['root_adjudicated']is True and type(over['automatic_promotions'])is int and over['automatic_promotions']==0;overrows={x['ordinal']:x for x in over['rows']};assert len(overrows)==len(over['rows']);overrides={n:x['overrides']for n,x in overrows.items()};assert all(type(n)is int and n in expected_ordinals for n in overrides);assert all(set(x)<={'id','statement','remaining_operand','next_exact_test','actual_receiver','guards','evidence'}for x in overrides.values());math=D+'root/mathematical-adjudication-v1.md';rows=[];changes=[];qualifications=[]
 generic=['Exact coefficient, domain, branch, orientation, grading, variance, state, clock, effectivity, functoriality and original-marking guards remain binding.','Completed named local operands become inputs; original compound completion predicates and broad parents remain pending unless separately adjudicated.','Shared arguments propagated to several consumers remain one mathematical family, not separate experiments.','This engineering proposal has no root admission or native execution authority. Named independent reviews retain their actual bounded depths; no Lean proof is inferred.']
 for default,path in inputs:
  path=D+path
  for i,c in enumerate(read(path)['records']):
   n=c['ordinal'];oi,previous=old[n];ti,t=tests[n];ref=origin(path,i);lane=c.get('lane',default)if default=='root'else default
   statement=c['statement'];evidence=uniq([norm(x)for x in c.get('evidence',[])]);guards=uniq(generic+c.get('guards',[]));remaining=c['remaining_operand'];nxt=c['next_exact_test'];applied=[]
   assert qpacket['root_adjudicated']is True and type(qpacket['automatic_promotions'])is int and qpacket['automatic_promotions']==0
   for q in qpacket['qualifications']:
    if n not in q['consumer_test_ordinals']:continue
    applied.append(q['id'])
    for change in q.get('replacements',[]):statement=statement.replace(change['old'],change['new'])
    if q['statement']not in statement:statement+=' '+q['statement']
    guards=uniq(guards+q.get('guards',[]));evidence=uniq(evidence+[pin(qp)]+[norm(e)for e in q.get('evidence',[])])
   override=overrides.get(n,{})
   if n in overrows:assert overrows[n]['original_candidate']==ref,('Root override candidate differs',n)
   original=copy.deepcopy(c)
   # Explicit root current projections replace only named fields. Sealed candidate
   # text and pins remain in original_candidate; the engineer invents no wording.
   current_id=override.get('id',c['id']);assert current_id.startswith('t422-'),('Current identity requires explicit root override',n,current_id)
   for field in ('id','statement','remaining_operand','next_exact_test','actual_receiver'):
    if field in override:assert type(override[field])is str and override[field],('Invalid root override',n,field)
   statement=override.get('statement',statement);remaining=override.get('remaining_operand',remaining);nxt=override.get('next_exact_test',nxt)
   # Root override is the base wording; every applicable qualification remains explicit.
   for q in qpacket['qualifications']:
    if n in q['consumer_test_ordinals'] and q['statement']not in statement:statement+=' '+q['statement']
   if 'guards'in override:guards=uniq(generic+override['guards']+[g for q in qpacket['qualifications'] if n in q['consumer_test_ordinals'] for g in q.get('guards',[])])
   evidence=uniq(evidence+[pin(math),pin(op)]+[norm(x)for x in override.get('evidence',[])])
   r=dict(schema='Theory422SelectedScopedRecordAdvisory-v1',campaign='Theory422',id=current_id,ordinal=n,test_ordinals=[n],lane=lane,integration_lane=lane,record_kind='scoped-result',title=c.get('title',t.get('title',previous['title'])),actual_receiver=override.get('actual_receiver',c['actual_receiver']),inherited_receiver_description=previous['actual_receiver'],statement=statement,remaining_operand=remaining,next_exact_test=nxt,original_candidate_id=c['id'],original_candidate_statement=c['statement'],original_candidate_actual_receiver=c['actual_receiver'],original_candidate_guards=c.get('guards',[]),current_override=pin(op)if override else None,original_candidate_remaining_operand=c['remaining_operand'],original_candidate_next_exact_test=c['next_exact_test'],guards=guards,parents=uniq(previous.get('parents',[])+c.get('parents',[])+c.get('parent_commitment_ids',[])),source_action_ordinals=uniq(c.get('source_action_ordinals',c.get('source_ids',[]))),evidence=evidence,forensic_non_authoritative_evidence=[],original_candidate=ref,full_original_record_refs=[ref],full_original_guards_ref=ref,current_receiver_ref=origin(oldpath,oi),opening_test_ref=dict(manifest=pin(testpath),json_pointer='/tests/'+str(ti),full_record_preserved=True),consumes_record_ids=[previous['id']],original_completion_tests_pending=True,full_parent_closed=False,full_original_predicate_closed=False,root_adjudicated=False,root_adjudication_required=True,adjudicated_by=None,independent_review_required=True,authority_class='candidate-scoped-written-result-with-named-review-depth',original_candidate_authority_class=c.get('authority_class'),status='ADVISORY-ROOT-ADOPTION-REQUIRED',reviewed_verdict='proposed-with-explicit-receiver-qualifications',automatic_promotions=0,native_ports=0,native_composable=False,semantic_executable=False,no_global_formal_proof_inferred=True,callable_services=c.get('callable_services',[]),callable_service_admission='Separate exact root registry admission is required; written metadata is not callable/native admission.',continuity_association_boundary='Every original compound predicate remains pending absent a separate exact whole-binding completion.',independent_review_depth='The named fresh math reviews retain per-record reconstruction and written-review bounds. Runtime review is separate; no stronger authority follows from this serializer.',review_depth_inputs=reviews,semantic_family_ids=c.get('semantic_family_ids',c.get('family_ids',[])),applied_root_qualification_ids=applied)
   r['independent_review_records']=review_records.get(n,[])
   r['operative_qualification_statements']=[q['statement']for q in qpacket['qualifications']if n in q['consumer_test_ordinals']]
   assert all(text in r['statement']for text in r['operative_qualification_statements']),('Lost current qualification',n)
   assert r['independent_review_records']or(n==87 and not a.runtime_review),('Missing named per-record review depth',n)
   rows.append(r)
   for field in ['id','statement','remaining_operand','next_exact_test','actual_receiver']:
    if r[field]!=c[field]:changes.append(dict(ordinal=n,field=field,original=c[field],current=r[field],original_candidate=ref))
 rows.sort(key=lambda r:r['ordinal']);assert[r['ordinal']for r in rows]==sorted(expected_ordinals)and len({r['id']for r in rows})==len(expected_ordinals)
 for r in rows:qualifications.append(dict(id='t422-current-record-'+str(r['ordinal']),consumer_test_ordinals=[r['ordinal']],qualification=r['statement'],completed_input=r['statement'],remaining_boundary=r['remaining_operand'],evidence=r['evidence'],original_candidate=r['original_candidate'],full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0))
 header=dict(schema='Theory422SelectedRecordsAdvisory-v1',campaign='Theory422',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,record_count=len(rows),producer_inputs=[pin(D+p)for _,p in inputs],fresh_independent_reviews=reviews,runtime_independent_review_pending=a.runtime_review is None,previous_selected=pin(oldpath),opening_tests=pin(testpath),literal_wording_updates=changes,whole_binding_closures_proposed=0,whole_parent_closures_proposed=0,new_native_rules=0,new_native_interfaces=0,registered_services_after_root_admission=len(read(a.runtime_registry)['services']),root_mathematics=pin(math),root_qualifications=[pin(qp)],explicit_current_overrides=pin(op),records=rows)
 selected=save(f'selected-records-advisory-v{a.revision}.json',header)
 precedence=save(f'current-producer-precedence-advisory-v{a.revision}.json',dict(schema='Theory422ProducerPrecedenceAdvisory-v1',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,selected_records=selected,original_predicates_preserved=True,qualifications=qualifications))
 for r in rows:
  for e in r['evidence']:assert norm(e)==e,e
  for q in qpacket['qualifications']:
   if r['ordinal']in q['consumer_test_ordinals']:assert q['id']in r['applied_root_qualification_ids'] and q['statement']in r['statement'],('Current receiver qualifier dropped',r['ordinal'],q['id'])
 save(f'selected-records-advisory-validation-v{a.revision}.json',dict(schema='Theory422SelectedRecordsAdvisoryValidation-v1',status='PASS-ADVISORY',selected=selected,precedence=precedence,record_count=len(rows),all_exact_pins_valid=True,all_original_candidate_and_test_refs_preserved=True,whole_binding_closures=0,root_adjudicated=False,automatic_promotions=0))
 print(json.dumps(dict(selected=selected,precedence=precedence),indent=2))
if __name__=='__main__':main()
