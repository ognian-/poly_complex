"""Root's reviewed bounded-service admission; never adds native Source ports."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory380/'
def read(p):return json.loads((R/p).read_bytes())
def raw(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p;b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def norm(ref):
 x=pin(ref['path']);assert x['bytes']==ref['bytes'] and x['sha256']==ref['sha256'];return x
def freeze(p,x):
 b=raw(x);f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
review_paths=[D+'review-'+lane+'/review-v1.json' for lane in ['geometry','integral','analytic']]
for p in review_paths:
 assert (R/p).is_file(),p
 assert read(p)['automatic_promotions']==0,p
assert read(D+'root/service-review-decision-v1.json')['root_adjudicated'] is True
old=read('atlas-deltas/theory379/checked-source-services-v1.json')['services'];rows=copy.deepcopy(old)
def add(s,proof,review,guards=()):
 s=copy.deepcopy(s)
 for k in ('implementation','positive_example','changed_example'):s[k]=norm(s[k])
 s['dependencies']=[norm(x) for x in s.get('dependencies',[])]
 if s['environment']=='sage':s['dependencies'] +=[pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
 s['evidence']=[norm(x) for x in s.get('evidence',[])]+[pin(proof),pin(review),pin(D+'root/service-review-decision-v1.json'),pin(D+'root/'+('sage' if s['environment']=='sage' else 'python')+'-environment-v1.json')]
 s['evidence']=list({x['path']:x for x in s['evidence']}.values());s['guards']+=list(guards)
 s.update(capability='checked-instance',native_source_port=False,automatic_promotions=0,command='python3 apoly/checked_source_service.py execute '+s['id']+' --input PATH.json')
 for k in ['root_adjudicated','publication_status','proposed_record_ids','hostile_example']:s.pop(k,None)
 rows.append(s)
for s in read(D+'geometry/proposed-checked-services-v1.json')['services']:
 if s['id']=='toric-response-Floer':s['implementation']=pin(D+'review-geometry/toric_response_floer_v2.py')
 add(s,D+'geometry/primary-proofs-v1.md',review_paths[0],['Retain the published exact receiver and coordinate conventions; geometric theorem imports are distinct from the finite computation.'])
intguards={
 'integral-cubical-power-homotopy':['Bounded original cubical cells and retained16 integral character systems; the degree-minus-one product correction is not full higher coherence.'],
 'EML-real-Henon-recorder':['Retain both ordered real coordinates and nonzero integer coefficient. Strict literal rational and state/derived-bit budgets; partial orbit preserves inverse evidence.','Global polynomial transition and metric only; no initialized-tag conjugacy, original forcing or heat/state intertwiner.'],
 'integral-exterior-power-resolution':['Integral exterior augmentation family only; bounded finite segment with exact Smith saturation and semilinear power map. General exterior modules and X3 comparison are separate.']}
for q in read(D+'integral-history/proposed-service-specs-v1.json'):
 s=dict(id=q['id'],name=q['id'],implementation=q['implementation'],environment='sage' if q['launcher']!='python3' else 'python',arguments=q['command'],input_schema=q['input_schema'],output_schema=q['output_schema'],max_input_bytes=q['input_bytes_limit'],timeout_seconds=q['timeout_seconds'],positive_example=q['positive'],changed_example=q['changed'],dependencies=q['dependencies'],evidence=[],guards=intguards[q['id']],source_mechanisms=['Pinned literal source and independently reconstructed receiver; see primary proof and review.'])
 if s['id']=='EML-real-Henon-recorder':s['implementation']=pin(D+'review-integral/eml_henon_recorder_v3.py')
 add(s,q['source_mechanism']['proof']['path'],review_paths[1])
for q in read(D+'analytic/callable-contracts-v1.json')['services']:
 name='gamma_fixed_bits_v2.py' if q['service_id']=='fixed-bit-rational-Gamma' else 'integer_gamma_bridge_v2.py'
 s=dict(id=q['service_id'],name=q['service_id'],implementation=pin(D+'review-analytic/'+name),environment='sage' if q['launcher']!='python3' else 'python',arguments=['--input','{input}'],input_schema=q['input_schema'],output_schema=q['output_schema'],max_input_bytes=q['max_input_bytes'],timeout_seconds=q['max_seconds'],positive_example=q['positive_input'],changed_example=q['changed_input'],dependencies=[],evidence=[],guards=[q['authority'],'Strict bounded literal rationals; seeded PRNG is reproducibility, probability interpretation requires independent fair-bit coupling.'],source_mechanisms=['2609.27752 Gamma/simplex mechanism; finite envelope and retained conditional receiver reconstructed independently.'])
 add(s,q['proof']['path'],review_paths[2])
def rootservice(ident,impl,ins,outs,pos,changed,guards):
 add(dict(id=ident,name=ident,implementation=pin(D+'root/retained-lift/'+impl),environment='sage',arguments=['--input','{input}'],input_schema=ins,output_schema=outs,max_input_bytes=1000000,timeout_seconds=120,positive_example=pin(D+'root/retained-lift/'+pos),changed_example=pin(D+'root/retained-lift/'+changed),dependencies=[],evidence=[],guards=guards,source_mechanisms=['2610.05892 finite-free representative and retained splitting; lifting/Smith theorems independently reconstructed, not attributed to the source.']),D+'root/retained-lift/proof-v1.md',review_paths[1])
rootservice('retained-filtered-homotopy-lift','retained_homotopy_lift_v1.py','RetainedFilteredHomotopyLiftInput-v1','RetainedFilteredHomotopyLiftResult-v1','positive-input-v1.json','changed-positive-input-v1.json',['Literal bounded finite free cochain complexes, supplied map and retained lower nullhomotopy over consecutive prime-power rings.','Optional one marked diagonal submodule and its multiples, supplied linear cochain operators; no general Nygaard or inferred geometric/semilinear Frobenius.'])
rootservice('integer-presented-padic-lift','padic_linear_v1.py','IntegralPresentedPadicLinearInput-v1','IntegralPresentedPadicLinearResult-v1','padic-positive-input-v1.json','padic-changed-positive-input-v2.json',['Bounded integer-presented linear equations with supplied prime, valuation and retained residue. Exact rational Z_(p) witness and affine kernel or finite congruence obstruction.','The ordinary compatible finite-rank tower conclusion does not infer cochain origin, geometric Frobenius, integral cycles, varying ranks or solid exchange.'])
assert len(rows)==24 and rows[:15]==old and len({r['id'] for r in rows})==24
registry=freeze('atlas-deltas/theory380/checked-source-services-v1.json',dict(schema='CheckedSourceServiceRegistry-v1',services=rows,previous_registry=pin('atlas-deltas/theory379/checked-source-services-v1.json'),inherited_services=15,new_services=9,automatic_promotions=0))
admission=freeze(D+'root/checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',status='ADMITTED-CHECKED-INSTANCES',automatic_promotions=0,root_mathematics=pin(D+'root/service-review-decision-v1.json'),independent_reviews=[pin(p) for p in review_paths],previous_admission=pin('campaign-code/theory379/root/checked-service-admission-v1.json'),dispatcher=pin('apoly/checked_source_service.py'),decisions=[dict(id=r['id'],record_sha256=sha256(canonical(r)).hexdigest(),authority='Inherited checked instance unchanged' if i<15 else 'Root-adjudicated bounded checked instance on supplied receiver',native_ports=0,full_parent_closed=False) for i,r in enumerate(rows)]))
cfg=read('theory379-search-current-v1.json');cfg['checked_source_services']=dict(manifest=registry,admission=admission,entrypoint=pin('apoly/checked_source_service.py'),automatic_promotions=0,native_composition=False,root_admission_required=True)
freeze(D+'root/checked-service-test-config-v1.json',cfg)
print(json.dumps(dict(status='ADMITTED-CHECKED-INSTANCES',total_services=24,new_services=9,old15_unchanged=True)))
