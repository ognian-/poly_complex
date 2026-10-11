"""Root admission of eight reviewed bounded checkers; native ports unchanged."""
from pathlib import Path
from hashlib import sha256
import json, copy

R=Path(__file__).resolve().parents[3]; D='campaign-code/theory381/'
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
    b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def norm(x):
    if isinstance(x,dict):
        if {'path','bytes','sha256'}<=x.keys():
            q=pin(x['path']); assert q['bytes']==x['bytes'] and q['sha256']==x['sha256']; return dict(x,**q)
        return {k:norm(v) for k,v in x.items()}
    if isinstance(x,list): return [norm(v) for v in x]
    return x
def freeze(p,x):
    f=R/p; f.parent.mkdir(parents=True,exist_ok=True)
    b=(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
    if f.exists(): assert f.read_bytes()==b,p
    else: f.write_bytes(b)
    return pin(p)
def canonical(x): return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()

reviews={k:D+'review-'+k+'/review-v1.json' for k in ['geometry','integral','analytic']}
for p in reviews.values(): assert read(p)['automatic_promotions']==0
decision=read(D+'root/service-review-decision-v1.json')
assert decision['root_adjudicated'] is True
old=read('atlas-deltas/theory380/checked-source-services-v1.json')['services']
assert len(old)==24
rows=copy.deepcopy(old)
def add(s,proof,lane,guards=()):
    s=norm(copy.deepcopy(s)); s.setdefault('guards',[]); s['guards']+=list(guards)
    s.setdefault('dependencies',[]); s.setdefault('evidence',[])
    if s['environment']=='sage':
        s['dependencies'] += [pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
    s['evidence'] += [pin(proof),pin(reviews[lane]),pin(D+'root/service-review-decision-v1.json'),pin(D+'root/'+('sage' if s['environment']=='sage' else 'python')+'-environment-v1.json')]
    for key in ['dependencies','evidence']:
        s[key]=list({q['path']:q for q in s[key]}.values())
    s.update(capability='checked-instance',native_source_port=False,automatic_promotions=0,command='python3 apoly/checked_source_service.py execute '+s['id']+' --input PATH.json')
    for key in ['root_adjudicated','root_adjudication_required','hostile_example','publication_status','proposed_record_ids']:
        s.pop(key,None)
    rows.append(s)

for s in read(D+'review-geometry/proposed-checked-services-v2.json')['services']:
    kind='lattice' if s['id']=='CM11-divisor-lattice' else 'bar'
    stem='cm11_divisor_lattice' if kind=='lattice' else 'cm11_bar_cochains'
    s['dependencies'] += [s['implementation'],pin(D+'root/service-adapters/cm11_dispatch_v3.py')]
    s['implementation']=pin(D+'root/service-adapters/'+stem+'_v3.py')
    s['positive_example']=pin(D+'root/service-adapters/cm11-'+kind+'-positive-input-v3.json')
    s['changed_example']=pin(D+'root/service-adapters/cm11-'+kind+'-changed-input-v3.json')
    s['reviewed_entrypoint_version']=3
    s['guards']=['Typed v3 dispatcher adapter of the independently reconstructed v2 kernel; exact input/output schemas and recognized rejection status.']
    add(s,D+'geometry/primary-proofs-v1.md','geometry',s.get('entrypoint_guards',[]))
for q in read(D+'integral-history/public-services-v1.json')['services']:
    deps=[pin('campaign-code/theory380/integral-history/cubical_power_homotopy_v1.py')] if q['id']=='t381-cubical-ternary' else []
    s=dict(id=q['id'],name=q['id'],implementation=q['script_pin'],environment='python' if q['runner']=='python' else 'sage',arguments=['--input','{input}'],input_schema=q['input_schema'],output_schema=q['result_schema'],max_input_bytes=10000,timeout_seconds=120,positive_example=q['positive_pin'],changed_example=q['changed_pin'],dependencies=deps,evidence=[],guards=[q['bounds'],q['scope']],source_mechanisms=['Literal source application and independently reconstructed integral receiver; see primary proof and review.'])
    add(s,D+'integral-history/primary-proofs-v1.md','integral')

# The fresh analytic reviewer supplies the exact versioned wrapper/dependency contracts.
for s in read(D+'review-analytic/reviewed-service-contracts-v1.json')['services']:
    add(s,D+'analytic/primary-proofs-v1.md','analytic')
add(read(D+'root/nygaard/candidate-service-v1.json'),D+'root/nygaard/proof-v1.md','integral')
assert len(rows)==len({r['id'] for r in rows})==32 and rows[:24]==old
assert set(decision['service_ids'])=={r['id'] for r in rows[24:]}
registry=freeze('atlas-deltas/theory381/checked-source-services-v1.json',dict(schema='CheckedSourceServiceRegistry-v1',services=rows,previous_registry=pin('atlas-deltas/theory380/checked-source-services-v1.json'),inherited_services=24,new_services=8,automatic_promotions=0))
admission=freeze(D+'root/checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',automatic_promotions=0,root_mathematics=pin(D+'root/service-review-decision-v1.json'),independent_reviews=[pin(p) for p in reviews.values()],previous_admission=pin('campaign-code/theory380/root/checked-service-admission-v1.json'),dispatcher=pin('apoly/checked_source_service.py'),decisions=[dict(id=r['id'],record_sha256=sha256(canonical(r)).hexdigest(),authority='Inherited checked instance unchanged' if i<24 else 'Root-adjudicated bounded checked instance on supplied receiver',native_ports=0,full_parent_closed=False) for i,r in enumerate(rows)]))
cfg=read('theory380-search-current-v1.json')
cfg['checked_source_services']=dict(manifest=registry,admission=admission,entrypoint=pin('apoly/checked_source_service.py'),automatic_promotions=0,native_composition=False,root_admission_required=True)
freeze(D+'root/checked-service-test-config-v1.json',cfg)
print(json.dumps(dict(status='ADMITTED-CHECKED-INSTANCES',total_services=32,new_services=8,old24_unchanged=True)))
