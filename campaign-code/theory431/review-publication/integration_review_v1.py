"""Independent bounded integrity and authority review; no publication mutation."""
from pathlib import Path
from hashlib import sha256
import argparse,collections,gzip,json
ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent
pins={};checks=[]
def need(v,label):
 if not v:raise AssertionError(label)
 checks.append(label)
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();r=dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest());pins[r['path']]=r;return r
def read(path):
 p=pin(path);b=(ROOT/p['path']).read_bytes();return json.loads(gzip.decompress(b)if p['path'].endswith('.gz')else b)
def checked(p):need(pin(p['path'])==p,'pin '+p['path']);return read(p['path'])
def resolve(ref):
 x=checked(ref['manifest'])
 for k in ref['json_pointer'].strip('/').split('/')if ref['json_pointer']else[]:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 return x
def write(name,x):
 p=OWN/name;p.write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n');return pin(p)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--assembly');ap.add_argument('--version',type=int,default=1);a=ap.parse_args()
 pref='campaign-code/theory431/';scope=read(pref+'opening-engineering/scope-v1.json');sel=read(pref+'publication-engineering/root-inputs-v2/selected-records-input.json');rs=sel['records'];byid={r['id']:r for r in rs};adm=read(pref+'root/normalization-admission-v1.json');math=read(pref+'root/mathematical-adjudication-v1.json');quals=read(pref+'root/receiver-qualifications-v1.json')
 need(len(rs)==len(byid)==39,'39 unique scoped records');need(set(byid)=={r['id']for r in math['records']}==set(adm['record_families']),'root decisions cover every exact record')
 fam=collections.defaultdict(list)
 for r in rs:
  for k in ['actual_receiver','statement','remaining_operand','next_exact_test']:need(isinstance(r[k],str)and bool(r[k].strip()),r['id']+' concrete '+k)
  need(r['semantic_executable']is False and r['native_composable']is False and r['native_ports']==0 and r['automatic_promotions']==0 and r['full_parent_closed']is False,r['id']+' bounded authority')
  original=resolve(r['historical_candidate_record']);need(set(original.get('guards',[]))<=set(r['guards']),r['id']+' candidate guards retained')
  need(r['canonical_family_id']==adm['record_families'][r['id']]['id'],r['id']+' explicit family')
  fam[r['canonical_family_id']].append(r['id'])
  for q in quals['decisions']:
   if r['id']in q.get('record_ids',[]):need(q['decision']in r['guards'],r['id']+' qualification '+q['id'])
 need(len(fam)==36 and sum(r['family_kind']=='software'for r in rs)==1,'36 families 35 mathematics 1 software')
 services=read(pref+'publication-engineering/service-inputs-v3/candidate-service-contracts.json')['services'];sid={r['id']for r in services}
 calls=[s for r in rs for s in r.get('callable_services',[])]
 need(set(calls)==sid and len(calls)==14,'exact 14 service-to-record links; no extra checker claims')
 need(all(r['timeout_seconds']<=300 for r in services),'all new outer execution budgets satisfy actual qualified loader')
 need(next(r for r in services if'theta'in r['id'])['input_schema']is None,'theta native request absent schema')
 tests=read(pref+'publication-engineering/root-inputs-v2/current-test-decisions.json')['tests'];need([r['ordinal']for r in tests]==list(range(1,90)),'all 89 exact test handoffs')
 oldtests=read('campaign-code/theory430/publication-engineering/root-inputs-v4/current-test-decisions.json')['tests']
 for old,new in zip(oldtests,tests):need(old['inherited_original_test_record']==new['inherited_original_test_record'],'original test identity '+str(new['ordinal']))
 oldcomp=checked(scope['completed_scoped_operand_metadata'])['rows'];newcomp=read(pref+'publication-engineering/root-inputs-v2/completed-scoped-operands.json')['rows'];need(len(oldcomp)==184 and newcomp[:184]==oldcomp and len(newcomp)==223,'184 completed operands exact prefix plus 39 scoped operands')
 oldq=checked(scope['complete_current_inputs']['current_qualifications'])['qualifications'];newq=read(pref+'publication-engineering/root-inputs-v2/reviewed-record-receiver-qualifications.json')['qualifications'];need(len(oldq)==988 and len(newq)==1027,'988 historical qualifications plus39')
 for old,new in zip(oldq,newq):need(old['record_id']==new['record_id']and set(old.get('current_guards',[]))<=set(new.get('current_guards',[])),'qualification preserved '+old['record_id'])
 source=read(pref+'publication-engineering/source-inputs-v2/source-application-updates.json')['rows'];need(len(source)==31 and sum(r['new_execution']for r in source)==28,'31 source applications 28 execution and3 comparison-only')
 need(len({r['source_id']for r in source})==27 and len({r['source_id']for r in source if r['new_execution']})==25,'27 canonical sources 25 executed identities')
 for r in source:
  need(set(r['record_ids'])<=set(byid),r['application_id']+' exact source receivers')
  expected=sorted({n for rid in r['record_ids']for n in byid[rid]['consumer_test_ordinals']})
  need(r['consumer_test_ordinals']==expected and r['per_consumer_execution_credit']==r['new_paper_body_credit_from_this_transport']==r['reading_admin_peer_credit']==0,r['application_id']+' no propagation credit')
  need(r['canonical_receiver_families']==sorted({byid[rid]['canonical_family_id']for rid in r['record_ids']}),r['application_id']+' canonical receiver families')
 for r in source:
  if r['source_id']in ['biroth-integrable-moduli-2019','Direct-group-laws-2610.00029']:need(r['new_execution']is False,r['application_id']+' comparison-only boundary')
 details={}
 if a.assembly:
  assembly=read(a.assembly);out=assembly['outputs'];details['counts']=assembly['counts'];need(not assembly['blockers'],'assembled continuity no missing root admission')
  cov=checked(out['complete-receiver-coverage'])['rows'];need(len(cov)==2272,'2272 literal bindings')
  oldb=checked(scope['complete_current_inputs']['complete_binding_handoff'])['rows']
  for old,new in zip(oldb,cov):need((old['commitment_id'],old['facet_id'],old['exact_original_question'],old['exact_original_completion'])==(new['commitment_id'],new['facet_id'],new['exact_original_question'],new['exact_original_completion'])and new['facet_closed']is False and new['successor_pending']is True,'literal identity and open completion '+str(new['binding_index']))
  context=checked(scope['current_context_projection']['original_complete_context_inventory'])['contexts'];need(len(context)==5353 and sum(len(r['all_context_indices'])for r in cov)==5067,'5353 contexts 5067 active 286 completed')
  dh=checked(out['complete-discovery-handoff']);qmap={q['id']:q for q in dh['questions']};oldqh=checked(scope['complete_current_inputs']['new_discovery_handoff'])['questions']
  for q in oldqh:need(qmap[q['id']]['tests']==q['tests']and qmap[q['id']]['question_closed']==q.get('question_closed',False),'question state/consumers '+q['id'])
  closed={q['id']:q['tests']for q in dh['questions']if q['question_closed']};need(len(closed)==3 and sum(map(len,closed.values()))==8,'exact three completed questions/eight consumers retained')
  cm='t430-original-doubled-carrier-CM15-direction';need(qmap[cm]['tests']==[17,38,60,68,83,88,89]and qmap[cm]['question_closed']is False,'full seven-consumer original doubled CM15 direction')
  need(checked(out['inherited-discovery-consumer-results'])['total_executed_consumers']==8953,'all8953 inherited discovery consumer passes')
  details.update(discovery_lifecycle=dh['discovery_lifecycle'],new_questions=dh['new_discovery_ids'],completed_questions=closed)
 for p in list(pins.values()):need(pin(p['path'])==p,'final immutable evidence '+p['path'])
 out=write(f'integration-review-v{a.version}.json',dict(schema='Theory431IndependentPublicationIntegrationReview-v1',status='PASS-WITH-PUBLIC-RUNTIME-AND-CLOSURE-PENDING',checks=len(checks),assertions=checks,family_groups=dict(fam),records=39,canonical_families=36,services=14,source_applications=31,executed_source_applications=28,source_identity_count=27,executed_source_identity_count=25,mathematical_reviews_consumed_not_reproved=True,completed_operands_before=184,completed_operands_after=223,details=details,inputs=list(pins.values()),automatic_promotions=0))
 print(json.dumps(out))
if __name__=='__main__':main()
