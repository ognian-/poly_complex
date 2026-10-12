"""Root admission of independently reviewed finite contracts; activation needs runtime review."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory385/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p)
 if p.is_absolute():
  try:p=p.relative_to(R)
  except ValueError:pass
 b=(R/p).read_bytes()
 return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def norm(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   q=pin(x['path']);assert (q['bytes'],q['sha256'])==(x['bytes'],x['sha256']),x['path'];return dict(x,**q)
  return {k:norm(v) for k,v in x.items()}
 if isinstance(x,list):return [norm(v) for v in x]
 return x
def freeze(p,x):
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
reviews={k:D+'review-'+k+'/review-v1.json' for k in ['geometry','integral','analytic','prismatic']}
for p in reviews.values():assert read(p)['automatic_promotions']==0
decision=read(D+'root/service-review-decision-v1.json')
assert decision['root_adjudicated'] is True and decision['automatic_promotions']==0
old=read('atlas-deltas/theory384/checked-source-services-v1.json')['services'];assert len(old)==70
rows=copy.deepcopy(old)
def add(s,proof,lane):
 s=norm(copy.deepcopy(s));s.setdefault('guards',[])
 s['guards'] += ['The public dispatcher parses and canonicalizes JSON: duplicate keys are last-key-wins and excessive nesting may fail without a structured rejection. Direct parser tests give no stronger public transport guarantee.',
 'Only supplied typed receiver data are checked; geometric imports, written theorems, physical randomness and native composition retain separate authority.']
 s.setdefault('dependencies',[]);s.setdefault('evidence',[])
 s['environment_requirements']=[q for q in s['dependencies'] if 'path' not in q]
 s['dependencies']=[q for q in s['dependencies'] if 'path' in q]
 if s.get('review_qualification'):s['guards'].append(s['review_qualification'])
 if s['environment']=='sage':s['dependencies'] += [pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
 s['evidence'] += [pin(proof),pin(reviews[lane]),pin(D+'root/service-review-decision-v1.json'),pin(D+'root/'+('sage' if s['environment']=='sage' else 'python')+'-environment-v1.json')]
 for key in ['dependencies','evidence']:
  assert all('path' in q for q in s[key]),(s['id'],key)
  s[key]=list({q['path']:q for q in s[key]}.values())
 s.update(capability='checked-instance',native_source_port=False,automatic_promotions=0,
  command='python3 apoly/checked_source_service.py execute '+s['id']+' --input PATH.json')
 s['authority']='Root-adjudicated bounded checked instance; written geometric and law-provenance premises remain separate. Public activation requires fresh dispatcher review.'
 for key in ['root_adjudicated','root_adjudication_required','hostile_example','publication_status','proposed_record_ids','registered','review_recommendation']:s.pop(key,None)
 rows.append(s)
for s in read(D+'review-geometry/proposed-checked-services-reviewed-v1.json')['services']:
 add(s,D+'geometry/primary-proofs-v1.md','geometry')
def reviewed_contract(q):
 return dict(id=q['service_id'],name=q['service_id'],implementation=q['implementation'],environment='sage',
  arguments=['--input','{input}'],input_schema=q['input_schema'],output_schema=q['output_schema'],
  max_input_bytes=q['max_input_bytes'],timeout_seconds=q['max_seconds'],positive_example=q['positive_input'],
  changed_example=q['changed_input'],dependencies=q['dependencies'],evidence=[q['source_provenance'],q['review_proof'],q['dependency_closure_manifest']],
  guards=[q['mandatory_qualification'],q['composition_scope']],authority=q['authority'],native_composable=False,native_ports=0)
for s in read(D+'root/integral-candidate-services-v1.json')['services']:
 add(s,D+'integral-history/primary-proofs-v1.md','integral')
for q in read(D+'review-analytic/reviewed-service-contracts-v1.json')['services']:
 add(reviewed_contract(q),D+'analytic/primary-proofs-v1.md','analytic')
assert read(D+'review-prismatic/review-v1.json')['service_review']['decision']=='ADMIT-AS-CHECKED-INSTANCE'
add(read(D+'root/prismatic/candidate-service-v2.json'),D+'root/prismatic/solid-roos-proof-v1.md','prismatic')
new=rows[len(old):]
assert len(rows)==len({s['id'] for s in rows}) and rows[:len(old)]==old
assert {s['id'] for s in new}==set(decision['service_ids'])
registry=freeze('atlas-deltas/theory385/checked-source-services-v1.json',dict(schema='CheckedSourceServiceRegistry-v1',
 services=rows,previous_registry=pin('atlas-deltas/theory384/checked-source-services-v1.json'),inherited_services=len(old),new_services=len(new),automatic_promotions=0))
admission=freeze(D+'root/checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',
 status='ADMITTED-CHECKED-INSTANCES',automatic_promotions=0,root_mathematics=pin(D+'root/service-review-decision-v1.json'),
 independent_reviews=[pin(p) for p in reviews.values()],previous_admission=pin('campaign-code/theory384/root/checked-service-admission-v1.json'),
 dispatcher=pin('apoly/checked_source_service.py'),decisions=[dict(id=s['id'],record_sha256=sha256(canonical(s)).hexdigest(),
 authority='Inherited checked instance unchanged' if i<len(old) else 'Root-adjudicated bounded checked instance on supplied receiver',native_ports=0,full_parent_closed=False) for i,s in enumerate(rows)]))
cfg=read('theory384-search-current-v1.json');cfg['checked_source_services']=dict(manifest=registry,admission=admission,
 entrypoint=pin('apoly/checked_source_service.py'),automatic_promotions=0,native_composition=False,root_admission_required=True)
freeze(D+'root/checked-service-test-config-v1.json',cfg)
print(json.dumps(dict(status='ADMITTED-CHECKED-INSTANCES',total_services=len(rows),new_services=len(new),old70_unchanged=True)))
