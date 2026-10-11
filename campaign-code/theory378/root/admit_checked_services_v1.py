"""Publish the eight literal root-reviewed checked-instance decisions."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory378/'
def raw(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def compact(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
    b=raw(x);f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
    if f.exists():assert f.read_bytes()==b,p
    else:f.write_bytes(b)
    return pin(p)
reviews=[D+'review-geometry/review-v1.json',D+'review-integral/advisory-v1.json',
         D+'review-analytic/review-v1.json',D+'review-runtime/review-v2.json']
for p in reviews:
    x=read(p);assert 'PASS' in x.get('status',''),(p,x.get('status'))
specs=read(D+'root/service-portfolio-draft-v1.json')['services'];rows=[]
for old in specs:
    implementation=D+old['implementation']
    if old['id']=='positive-rational-Gamma-Beta-enclosure':
        implementation=D+'review-analytic/gamma_beta_enclosure_v2.py'
    environment='sage' if old['id'] in ['marked-rational-Hodge-fourcup','changed-cusp-clipped-CDF'] else old['environment']
    dependencies=[]
    if environment=='sage':dependencies += [pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
    if old['id']=='positive-rational-Gamma-Beta-enclosure':dependencies.append(pin(D+'analytic/analytic_receivers_v1.py'))
    lane='geometry' if old['id'] in ['marked-rational-Hodge-fourcup','supplied-cycle-Gram'] else (
          'integral-history' if old['id'] in ['finite-integral-cochain-correction','finite-rational-exterior-kernel','finite-horizontal-specialization'] else 'analytic')
    proof=D+lane+('/primary-proofs-v1.md' if lane!='integral-history' else '/proofs-v1.md')
    review=reviews[0 if lane=='geometry' else 1 if lane=='integral-history' else 2]
    r=dict(id=old['id'],name=old['name'],capability='checked-instance',native_source_port=False,
           implementation=pin(implementation),arguments=old['arguments'],environment=environment,
           input_schema=old['input_schema'],output_schema=old['output_schema'],
           max_input_bytes=4000000,timeout_seconds=120,source_mechanisms=old['sources'],
           guards=old['guards'],dependencies=dependencies,
           evidence=[pin(proof),pin(review),pin(D+'root/service-adjudication-v1.md'),pin(D+'root/service-environment-v1.json')],
           positive_example=pin(D+old['positive']),changed_example=pin(D+old['changed']),
           command='python apoly/checked_source_service.py execute '+old['id']+' --input PATH.json',
           automatic_promotions=0)
    if old['id']=='finite-horizontal-specialization':r['max_input_bytes']=65536;r['evidence'].append(pin(D+'integral-history/finite-specialization/proof-v1.md'))
    rows.append(r)
assert len(rows)==8
manifest=freeze('atlas-deltas/theory378/checked-source-services-v1.json',dict(schema='CheckedSourceServiceRegistry-v1',services=rows,automatic_promotions=0))
admission=freeze(D+'root/checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',
    adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',automatic_promotions=0,
    root_mathematics=pin(D+'root/service-adjudication-v1.md'),independent_reviews=[pin(p) for p in reviews],
    dispatcher=pin('apoly/checked_source_service.py'),decisions=[dict(id=r['id'],record_sha256=sha256(compact(r)).hexdigest(),
        authority='Separately callable finite checked instance with supplied receiver',native_ports=0,full_parent_closed=False) for r in rows]))
cfg=read('theory377-search-current-v1.json')
cfg['checked_source_services']=dict(manifest=manifest,admission=admission,entrypoint=pin('apoly/checked_source_service.py'),
    automatic_promotions=0,native_composition=False,root_admission_required=True)
freeze(D+'root/checked-service-test-config-v1.json',cfg)
print(json.dumps(dict(status='ADMITTED-CHECKED-INSTANCES',services=8,manifest=manifest,admission=admission)))
