from pathlib import Path
from hashlib import sha256
import json,gzip,importlib.util
D=Path(__file__).resolve().parent;R=D.parents[2]
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def tree(x):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():assert pin(x['path'])=={k:x[k]for k in ['path','bytes','sha256']},x['path']
  for v in x.values():tree(v)
 elif type(x)is list:
  for v in x:tree(v)
role=read('campaign-code/theory414/root/opening/root-runtime-portfolio-v1.json');contracts=read(D/'candidate-service-contract-proposals-v1.json');registry=read(D/'proposed-service-registry-v1.json');cfg=read('theory413-search-current-v1.json');old=read(cfg['checked_source_services']['manifest']['path']);assert registry['services'][:255]==old['services']and len(registry['services'])==263 and len({s['id']for s in registry['services']})==263
for s in contracts['services']:
 tree(s);m=read(s['dependency_manifest']['path']);tree(m);assert m['entrypoint']==s['entrypoint'];assert any(d['path']==s['entrypoint']for d in m['dependencies'])
coverage=read(D/'runtime-literal-coverage-v1.json');assert [x['current_binding_index']for x in coverage['rows']]==role['literal_binding_obligations']['mandatory_literal_binding_indices'];assert coverage['bindings']==23 and coverage['closures_claimed']==0
sources=read(D/'source-consumer-passes-v1.json')['rows'];test=read('campaign-code/theory414/root/execution-test-portfolio-v1.json')['tests'][86];assert {(s['source_id'],s['consumer_test_ordinal'])for s in sources}=={(s['source_id'],87)for s in test['source_specific_consumer_followups']}
disc=read(D/'discovery-consumer-passes-v1.json')['rows'];assert {(s['discovery_id'],s['consumer_test_ordinal'])for s in disc}=={(s['discovery_id'],s['consumer_test_ordinal'])for s in role['complete_current_discovery_consumers']}
roles=read(D/'publication-role-map-v1.json');tree(roles);suite=read(D/'frozen-suite-v1.json');tree(suite);indexed={c['id']:c for c in suite['cases']};index=read(D/'trajectory/canonical-trajectories-v1.json.gz');tree(index)
for rr in index['records']:
 t=read(rr['trace']['path']);tree(t);assert t['state_before']==indexed[t['case']]['state_before']
 canonical=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()
 assert sha256(canonical(t['state_before'])).hexdigest()==t['state_before_sha256'];assert sha256(canonical(t['state_after'])).hexdigest()==t['state_after_sha256']
for n in ['standalone-runtime-audit-v1.json','additional-runtime-audit-v1.json','direct-math-controls-v1.json','backend-compatibility-v1.json','native-api-review-v1.json','trajectory/coarse-ancestry-evaluation-v1.json']:
 x=read(D/n);assert x['status']=='PASS';tree(x)
assert read(D/'additional-runtime-audit-v1.json')['controls']==32
mp=R/'campaign-code/theory414/publication-prep/publication_evidence_v1.py';sp=importlib.util.spec_from_file_location('pub',mp);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);shape=m.trajectory_v2_check(read(D/'trajectory/evaluation-v1.json'),read,pin)
large=[str(p)for p in D.rglob('*')if p.is_file()and p.stat().st_size>=100000000];assert not large
out=dict(schema='Theory414RuntimeFinalValidation-v1',status='PASS',automatic_promotions=0,contract_count=8,proposed_count=263,inherited_exact_prefix=255,owned_bindings=23,literal_variants=10,source_consumers=4,discovery_consumers=8,all_declared_local_dependencies_pinned=True,exact_trajectory_states_checked=True,trajectory=shape,large_files=large,independent_review=False,root_admission_required=True)
(D/'final-validation-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS',shape)
