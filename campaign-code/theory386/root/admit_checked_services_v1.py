"""Serialize root's explicit reviewed finite-service decisions, without activating aliases."""
from pathlib import Path
from hashlib import sha256
import copy,json,platform,sys
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/';O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p.relative_to(R) if p.is_absolute() else p;b=(R/p).read_bytes()
 return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def norm(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   q=pin(x['path']);assert (q['bytes'],q['sha256'])==(x['bytes'],x['sha256']),x['path'];return dict(x,**q)
  return {k:norm(v)for k,v in x.items()}
 if isinstance(x,list):return [norm(v)for v in x]
 return x
def freeze(p,x):
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True);b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 assert len(b)<100000000
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
reviews={k:D+'review-'+k+'/review-v1.json'for k in ['geometry','integral','analytic','prismatic']}
for p in reviews.values():assert read(p)['automatic_promotions']==0
assert read(O+'service-review-decision-v1.json')['root_adjudicated'] is True
old=read('atlas-deltas/theory385/checked-source-services-v1.json')['services'];assert len(old)==88
rows=copy.deepcopy(old)
def add(s,proof,lane):
 s=norm(copy.deepcopy(s));s.setdefault('guards',[])
 s['guards'] += ['Current V2 transport rejects duplicate keys, non-JSON NaN/Infinity and excessive nesting before canonicalization; supplied original byte bound remains operative.', 'Checked supplied instances do not construct missing geometric inputs, physical randomness or native Source composition.']
 s.setdefault('dependencies',[]);s.setdefault('evidence',[])
 s['environment_requirements']=[q for q in s['dependencies'] if 'path'not in q]
 s['dependencies']=[q for q in s['dependencies'] if 'path'in q]
 if s['environment']=='sage':s['dependencies'] += [pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
 s['evidence'] += [pin(proof),pin(reviews[lane]),pin(O+'service-review-decision-v1.json')]
 s['evidence'] += [s[k]for k in ['positive_example','changed_example','hostile_example']]
 for k in ['dependencies','evidence']:
  assert all('path'in q and not q['path'].endswith('.pyc')for q in s[k]),(s['id'],k)
  s[k]=list({q['path']:q for q in s[k]}.values())
 s.update(capability='checked-instance',native_source_port=False,automatic_promotions=0,native_composable=False,
  command='python3 apoly/checked_source_service_qualified.py execute '+s['id']+' --input PATH.json',
  authority='Root-adjudicated bounded checked instance on supplied receiver. Source premises and written mathematics retain separate authority; activation requires fresh public runtime review.')
 for k in ['root_adjudicated','root_adjudication_required','publication_status','registered','review_recommendation']:s.pop(k,None)
 rows.append(s)
g=read(D+'review-geometry/proposed-checked-services-reviewed-v1.json')['services'][0]
add(dict(id=g['service_id'],name='Marked derived ghost with exact term maps',implementation=pin(O+'marked_ghost_adapter_v1.py'),environment='python',arguments=['--input','{input}'],input_schema='MarkedDerivedGhostInput-v1',output_schema='MarkedDerivedGhostOutput-v1',max_input_bytes=4096,timeout_seconds=10,
 dependencies=[pin(D+'geometry/marked_ghost_v1.py'),pin('apoly/checked_source_service_qualified.py'),pin('apoly/checked_source_service.py')],evidence=[g['primary_contract'],g['independent_transport_review']],guards=[g['qualification']],**{k+'_example':pin(O+'ghost-'+k+'-input-v1.json')for k in ['positive','changed','hostile']}),D+'geometry/primary-proofs-v1.md','geometry')
ip=D+'review-integral/public-services-reviewed-v1.json'
for s in read(ip)['services']:
 name=s['id'].removeprefix('t386-');out=read(D+'review-integral/'+name+'-fresh-raw-output-v1.json')
 add(dict(id=s['id'],name=s['id'],implementation=s['code'],environment='sage',arguments=['--input','{input}'],input_schema=s['schema'],output_schema=out['schema'],max_input_bytes=s['finite_input_bytes'],timeout_seconds=s['dispatcher_seconds'],dependencies=s['source_dependency_closure'],evidence=[pin(ip),s['dependency_audit'],s['independent_review_evidence'],*s['source_authority_pins']],guards=[s['checked_scope_qualification'],s['inner_bound_note'],'Outer timeout190 exits bounded-resource-stop; raw composition TimeoutError may give execution-failed before that. No mathematical obstruction follows.'],positive_example=pin(D+'integral-history/'+name+'-positive-input-v1.json'),changed_example=pin(D+'review-integral/'+name+'-fresh-input-v1.json'),hostile_example=pin(D+'review-integral/'+name+'-hostile-schema-type-input-v1.json')),D+'integral-history/primary-proofs-v1.md','integral')
for q in read(D+'review-analytic/reviewed-service-contracts-v1.json')['services']:
 add(dict(id=q['service_id'],name=q['service_id'],implementation=q['implementation'],environment='sage',arguments=['--input','{input}'],input_schema=q['input_schema'],output_schema=q['output_schema'],max_input_bytes=q['max_input_bytes'],timeout_seconds=q['max_seconds'],dependencies=q['dependencies'],evidence=[q['source_provenance'],q['review_proof'],q['dependency_closure_manifest'],q['independent_service_checks']],guards=[q['mandatory_qualification'],q['composition_scope']],**{k+'_example':q[k+'_input']for k in ['positive','changed','hostile']}),D+'analytic/primary-proofs-v1.md','analytic')
for s in read(O+'prismatic/candidate-services-v2.json')['services']:
 add(s,D+'review-prismatic/fullmathreview.md','prismatic')
new=rows[len(old):];assert len(new)==21 and len(rows)==len({s['id']for s in rows})and rows[:len(old)]==old
assert {s['id']for s in new}==set(read(O+'service-review-decision-v1.json')['service_ids'])
qp=O+'checked-service-receiver-qualifications-v1.json';q=read(qp)
registry=freeze('atlas-deltas/theory386/checked-source-services-v1.json',dict(schema='CheckedSourceServiceRegistry-v2',services=rows,previous_registry=pin('atlas-deltas/theory385/checked-source-services-v1.json'),inherited_services=len(old),new_services=len(new),receiver_qualifications=pin(qp),required_qualification_service_ids=[r['service_id']for r in q['qualifications']],automatic_promotions=0))
admission=freeze(O+'checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',automatic_promotions=0,root_mathematics=pin(O+'service-review-decision-v1.json'),independent_reviews=[pin(p)for p in reviews.values()],previous_admission=pin('campaign-code/theory385/root/checked-service-admission-v1.json'),dispatcher=pin('apoly/checked_source_service_qualified.py'),decisions=[dict(id=s['id'],record_sha256=sha256(canonical(s)).hexdigest(),authority='Inherited arithmetic with mandatory current receiver qualification' if i<len(old)else'Root-adjudicated bounded checked instance',native_ports=0,full_parent_closed=False)for i,s in enumerate(rows)]))
cfg=read('theory385-search-current-v1.json');cfg['checked_source_services']=dict(manifest=registry,admission=admission,entrypoint='apoly/checked_source_service_qualified.py',dispatcher=pin('apoly/checked_source_service_qualified.py'),automatic_promotions=0,native_composition=False,root_admission_required=True,mandatory_receiver_qualifications=True)
freeze(O+'checked-service-test-config-v1.json',cfg)
print(json.dumps(dict(status='ADMITTED-CHECKED-INSTANCES',total_services=len(rows),new_services=len(new),old88_unchanged=True)))
