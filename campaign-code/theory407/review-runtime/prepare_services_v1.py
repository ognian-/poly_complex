"""Detached strict registry from current independent reviewed producers."""
from support_v1 import *
import copy
C='campaign-code/theory407/'
g=read(R/(C+'review-geometry/reviewed-service-candidates-v1.json'))['services']
a=read(R/(C+'review-analytic/reviewed-service-v1.json'))
i=read(R/(C+'review-integral/reviewed-recorder-service-v1.json'))
# The special receiver originally has no schema. The finite adapter adds a
# dispatcher envelope, strips only its schema, and calls the reviewed checker.
special=g[1]
deps=[special['implementation'],*special['dependencies']]
manifest=save('special-dependencies-v1.json',dict(schema='Theory407SpecialRuntimeDependencies-v1',dependencies=deps))
code='''#!/usr/bin/env python3
from pathlib import Path
import hashlib,importlib.util,json,sys,tempfile
R=Path(__file__).resolve().parents[3]
M=R/'campaign-code/theory407/review-runtime/special-dependencies-v1.json'
SHA='MANIFEST_SHA'
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d
def run(path):
 raw=Path(path).read_bytes()
 if len(raw)>65536:raise ValueError('input byte bound')
 q=json.loads(raw,object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in()).throw(ValueError('nonfinite JSON')))
 if type(q)is not dict or set(q)!={'schema','receiver','coordinates'} or q['schema']!='Theory407Special82Request-v1':raise ValueError('exact dispatcher schema/keys required')
 b=M.read_bytes()
 if hashlib.sha256(b).hexdigest()!=SHA:raise ValueError('changed dependency manifest')
 for p in json.loads(b)['dependencies']:
  b=(R/p['path']).read_bytes()
  if len(b)!=p['bytes'] or hashlib.sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed dependency '+p['path'])
 p=R/'campaign-code/theory407/review-geometry/special82_reviewed_service_v1.py'
 s=importlib.util.spec_from_file_location('reviewed_special407',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
 with tempfile.TemporaryDirectory(prefix='t407-special-envelope-')as td:
  f=Path(td)/'input.json';f.write_text(json.dumps({k:v for k,v in q.items()if k!='schema'}));return m.run_file(f)
if __name__=='__main__':
 try:
  if len(sys.argv)!=3 or sys.argv[1]!='--input':raise ValueError('usage --input PATH')
  out=run(sys.argv[2]);code=0
 except(ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError,ZeroDivisionError)as e:out={'status':'rejected','reason':str(e),'automatic_promotions':0};code=2
 print(json.dumps(out,sort_keys=True));raise SystemExit(code)
'''.replace('MANIFEST_SHA',manifest['sha256'])
rawsave('special82_schema_adapter_v1.py',code.encode())
special=copy.deepcopy(special);special.update(implementation=pin(D/'special82_schema_adapter_v1.py'),input_schema='Theory407Special82Request-v1',dependencies=[manifest,*deps])
for kind in('positive','changed','hostile'):
 q=read(R/special[kind+'_example']['path']);q['schema']=special['input_schema'];special[kind+'_example']=save('service-inputs/special-'+kind+'.json',q)
jump=dict(id=a['service_id'],name='Actual original L81 geometric jump operator restriction',implementation=a['entrypoint'],arguments=['--input','{input}'],environment='python',input_schema='Theory407GeometricJumpRequest-v1',output_schema='Theory407GeometricJumpResponse-v1',max_input_bytes=65536,timeout_seconds=30,dependencies=a['data_dependencies'],evidence=[pin(C+'review-analytic/advisory-packet-v1.json'),pin(C+'review-analytic/reviewed-service-v1.json'),a['proof'],a['validation']],guards=['Actual L81 geometric Rosenblatt equal81 cell and equal half-cell receiver; canonical rational pairs <=10^12.','kappa at least maximum exit rate; bounded whole-L2 operator theorem, executable finite162 restriction. Smooth diffusion, original force/clock and native composition remain.'],**{k+'_example':a[k]for k in('positive','changed','hostile')})
rec=dict(id=i['id'],name='Literal seven-rule rational pair tape recorder',implementation=i['entrypoint'],arguments=['--input','{input}'],environment='python',input_schema=i['input_schema'],output_schema='Theory407RationalSevenRuleResponse-v1',max_input_bytes=16384,timeout_seconds=120,dependencies=[i['dependency_manifest'],*i['dependencies']],evidence=[pin(C+'review-integral/advisory-packet-v1.json'),pin(C+'review-integral/reviewed-recorder-service-v1.json'),i['review_controls'],i['review_evidence']],guards=['81 bounded integer counts, positive mass, exact nonempty disjoint partition and history1..8.','Actual tape positive-denominator pairs remain unreduced. Canonical gcd, analytic EML operations, original physical force/clock and native composition remain.'])
for kind in('positive','changed'):
 rec[kind+'_example']=pin(C+'review-integral/recorder-review-'+kind+'-input-v1.json')
q=read(R/rec['positive_example']['path']);q['counts'][0]=True
rec['hostile_example']=save('service-inputs/recorder-hostile.json',q)
rows=[rec,jump,g[0],special];families=['recorder','jump','compact','special']
for row in rows:
 row.update(capability='checked-instance',automatic_promotions=0,native_source_port=False,native_composable=False)
 row.setdefault('authority','Separately callable independently reviewed instance; root admission pending')
 row['command']='python3 -B apoly/checked_source_service_qualified.py execute '+row['id']+' --input PATH.json'
 for p in[row['implementation'],*row['dependencies'],*row['evidence']]:need(pin(p['path'])==p,'Changed current review dependency '+p['path'])
# Check actual response schema from source, not descriptor prose.
rec_source=(R/i['dependencies'][0]['path']).read_text()
need(rec['output_schema']in rec_source,'Recorder output schema must match source')
save('candidate-service-contract-proposals-v1.json',dict(schema='Theory407CandidateServiceContractProposals-v1',automatic_promotions=0,root_adjudicated=False,root_admission_pending=True,mathematics_changed=False,services=rows))
cfg=read(R/CFG);old=json.loads(core.read_pin(cfg['checked_source_services']['manifest']));need(len(old['services'])==229,'Inherited229')
save('proposed-service-registry-v1.json',dict(old,services=old['services']+rows))
adm=json.loads(core.read_pin(cfg['checked_source_services']['admission']));decisions=list(adm['decisions'])
decisions.extend(dict(id=r['id'],record_sha256=sha256(core.canonical(r)).hexdigest(),authority='ISOLATED TEST FIXTURE; no mathematical admission')for r in rows)
ad=save('fixture-admission-v1.json',dict(adm,decisions=decisions,test_fixture_only=True,mathematical_admission=False))
save('fixture-search-config-v1.json',dict(cfg,checked_source_services=dict(cfg['checked_source_services'],manifest=pin(D/'proposed-service-registry-v1.json'),admission=ad)))
save('frozen-runtime-suite-v1.json',dict(schema='Theory407FrozenRuntimeSuite-v1',before_execution=True,families=families,contracts=pin(D/'candidate-service-contract-proposals-v1.json'),cases=['positive','changed','hostile','wrong-schema','unknown-key','missing-key','duplicate','nonfinite','bool','float','overflow','non-dict','truncated','deep','oversize','wrong-receiver'],partial_case_qualification='No service output failure is relabeled partial. Broader-target partials belong to trajectory targets; fixed compact134 rational Hodge40 constructor is complete on its supplied class.',copy_only_dependency_mutation=True,live_mutations=0,automatic_promotions=0))
save('input-pins-v1.json',dict(schema='Theory407RuntimeInputPins-v1',automatic_promotions=0,candidate_count=4,inherited_service_count=229,pins=[pin(CFG),pin(MANUAL),pin('apoly/checked_source_service.py'),pin('apoly/checked_source_service_qualified.py'),pin(__file__)]))
print('PREPARED strict233 detached service fixture')
