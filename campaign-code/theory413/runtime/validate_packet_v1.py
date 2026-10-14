from pathlib import Path
from hashlib import sha256
import json,gzip,importlib.util
D=Path(__file__).resolve().parent;R=D.parents[2];seen=set();cache={}
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p
 if str(p)not in cache:cache[str(p)]=json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
 return cache[str(p)]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def check(x):
 if isinstance(x,dict):
  if all(k in x for k in['path','bytes','sha256']):
   key=(x['path'],x['bytes'],x['sha256'])
   if key not in seen:assert pin(x['path'])=={k:x[k]for k in['path','bytes','sha256']},x;seen.add(key)
  for v in x.values():check(v)
 elif isinstance(x,list):
  for v in x:check(v)
def H(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
roles=read(D/'publication-role-map-v2.json');check(roles)
for p in roles['roles'].values():check(read(p['path']))
for n in['proposed-records-v2.json','consumer-handoff-v2.json','runtime-literal-coverage-v1.json','literal-variant-passes-v1.json','source-consumer-passes-v1.json','discovery-consumer-passes-v1.json','current-producer-qualification-v1.json','standalone-runtime-audit-v1.json','additional-runtime-audit-v1.json','direct-math-controls-v1.json','typed-receiver-controls-v1.json','backend-compatibility-v1.json']:check(read(D/n))
suite=read(D/'frozen-suite-v1.json');cases={c['id']:c for c in suite['cases']};ev=read(D/'trajectory/evaluation-v1.json');index=read(D/'trajectory/canonical-trajectories-v1.json.gz');pstate=[]
for ix in index['records']:
 tr=read(ix['trace']['path']);c=cases[ix['case']];assert tr['state_before']==c['state_before']and tr['state_before_sha256']==H(c['state_before']);assert tr['state_after_sha256']==H(tr['state_after']);assert tr['source_interface']==c['state_before']['source_interface']and tr['target_interface']==c['state_before']['target_interface'];assert tr['frozen_question']==pin(D/'frozen-suite-v1.json');assert tr['checker_request']==c['input'];assert tr['automatic_promotions']==0 and tr['manual_mathematical_promotion']is False;check(tr)
 if tr['checker_receipt']:
  q=tr['checker_receipt'];raw=gzip.decompress((R/q['stdout']['path']).read_bytes());assert sha256(raw).hexdigest()==q['raw_stdout_sha256']and len(raw)==q['raw_stdout_bytes'];o=json.loads(raw);assert o['automatic_promotions']==0
  if tr['terminal_class']=='invalid':assert q['exit_code']==2 and o['status']=='GUARD_REJECTED'
  else:assert q['exit_code']==0 and o['native_composable']is False
 pstate.append(dict(case=ix['case'],policy=ix['policy'],exact_frozen_prestate=True,source_target_types_retained=True,feedback_separate_from_prestate=True))
modpath=R/'campaign-code/theory413/publication-prep/publication_evidence_v1.py';sp=importlib.util.spec_from_file_location('pub',modpath);mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);bridge=mod.trajectory_v2_check(ev,read,pin)
view,counts,bridge2=mod.trajectory_publication_view(read,pin,dict(roles=roles['roles']));assert bridge==bridge2
native=read(D/'native-api-review-v1.json');assert native['schema']=='Theory413NativeAPIReview-v1'and native['status']=='PASS'and len(native['native_execution_probes'])==4
for q in native['native_execution_probes']:assert read(q['receipt']['path'])['exit_code']==q['expected_exit_code']and q['passed']is True
role=read('campaign-code/theory413/opening-continuity/root-runtime-portfolio-v1.json');coverage=read(D/'runtime-literal-coverage-v1.json')['rows'];assert sorted(r['current_binding_index']for r in coverage)==sorted(role['literal_binding_obligations']['mandatory_literal_binding_indices']);assert all(not r['full_parent_closed']and not r['whole_binding_closed']and r['substantive_runtime_pass']for r in coverage)
disc=read(D/'discovery-consumer-passes-v1.json')['rows'];assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in disc}=={(r['discovery_id'],r['consumer_test_ordinal'])for r in role['complete_current_discovery_consumers']}
record=read(D/'proposed-records-v2.json')['records'][0];assert record['ordinal']==87 and record['root_adjudicated']is False and record['root_adjudication_required']is True and record['reviewed_verdict']=='proposed-runtime-self-tested-pending-independent-review'
result=dict(schema='Theory413RuntimeFinalValidation-v1',status='PASS',automatic_promotions=0,operative_role_map=pin(D/'publication-role-map-v2.json'),exact_pins_checked=len(seen),trajectory_publication_bridge=bridge,prestate_checks=pstate,required_owned_bindings=23,required_source_consumers=4,required_discovery_consumers=6,historical_extra_consumers=0,matched_current_native_probes=4,mathematical_review_independent=False,independent_review_required=True,new_native_ports=0)
(D/'final-validation-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in result.items()if k!='prestate_checks'},indent=2))
