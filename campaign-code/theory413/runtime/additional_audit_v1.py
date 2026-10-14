from pathlib import Path
from hashlib import sha256
import copy,gzip,json,subprocess,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):
 p=D/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
cs=json.loads((D/'candidate-service-contract-proposals-v1.json').read_text())['services'];rows=[]
for s in cs:
 for kind in ['entrypoint-digest','proof-digest','manifest-digest']:
  m=json.loads((ROOT/s['dependency_manifest']['path']).read_text());name=s['family']+'-'+kind;mp=D/'requests'/(name+'-dependencies-v1.json')
  if kind!='manifest-digest':m['dependencies'][0 if kind=='entrypoint-digest'else -1]['sha256']='0'*64
  mp.write_text(json.dumps(m,sort_keys=True)+'\n');mh=sha256(mp.read_bytes()).hexdigest()if kind!='manifest-digest'else'0'*64
  code='import sys;sys.path.insert(0,'+repr(str(D))+');from strict_adapter_v1 import main;raise SystemExit(main('+repr(str(mp.relative_to(ROOT)))+','+repr(mh)+'))'
  cmd=([str(ROOT/'campaign-code/theory361/run-python.sh'),'-B']if s['environment']=='sage'else['python3','-B'])+['-c',code,'--input',s['positive']['path']]
  p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=60);out=json.loads(p.stdout);assert p.returncode==2 and out['status']=='GUARD_REJECTED'and'changed dependency'in out['reason'],(name,p.stdout,p.stderr)
  rows.append(dict(case=name,manifest=pin(mp),command=cmd,exit_code=p.returncode,output=out,actual_primary_files_mutated=False));print(name,'PASS',flush=True)
dump('additional-runtime-audit-v1.json',dict(schema='Theory413ChangedDigestAudit-v1',status='PASS',automatic_promotions=0,controls=len(rows),rows=rows,primary_files_mutated=False,scope='Wrong copied dependency digests and wrong copied manifest hashes reject before mathematical execution. These are mismatch controls, not an atomic race test.'))
plans=[]
for case in ['native-positive','native-changed','native-hostile-source-sort','native-zero-budget']:
 old=json.loads((ROOT/('campaign-code/theory408/review-runtime/native/outputs/'+case+'-receipt-v1.json')).read_text());cmd=[x.replace('theory407-search-current-v2.json','theory412-search-current-v1.json').replace('Theory408-native-runtime-review','Theory413-current-config-Euler-regression')for x in old['command']]
 plans.append(dict(case=case,command=cmd,expected_exit_code=old['exit_code'],expected_calls=3 if case in['native-positive','native-changed']else 0,reason='Changed current configuration and checked-service prefix; inherited Euler integration receiver regression only, no new native credit.'))
dump('native/frozen-probes-v1.json',dict(schema='Theory413FreshNativeGuardProbePlan-v1',before_execution=True,automatic_promotions=0,plans=plans,configuration=pin('theory412-search-current-v1.json'),manual=pin('theory412-search-manual-v1.md')))
probes=[]
for plan in plans:
 t=time.monotonic();p=subprocess.run(plan['command'],cwd=ROOT,capture_output=True,timeout=120)
 op=D/'native'/(plan['case']+'-stdout-v1.json.gz');op.write_bytes(gzip.compress(p.stdout,mtime=0));ep=D/'native'/(plan['case']+'-stderr-v1.txt');ep.write_bytes(p.stderr)
 assert p.returncode==plan['expected_exit_code'],(plan,p.returncode,p.stderr[:1000])
 out=json.loads(p.stdout)if p.stdout else {};calls=out.get('result',{}).get('result',{}).get('checker_calls',0);assert calls==plan['expected_calls'],(plan['case'],calls)
 receipt=dump('native/'+plan['case']+'-receipt-v1.json',dict(schema='Theory413NativeProcessReceipt-v1',automatic_promotions=0,command=plan['command'],exit_code=p.returncode,elapsed_seconds=time.monotonic()-t,stdout=pin(op),stderr=pin(ep),actual_checker_calls=calls))
 probes.append(dict(case=plan['case'],passed=True,expected_exit_code=plan['expected_exit_code'],receipt=receipt,actual_checker_calls=calls,budget=int(plan['command'][plan['command'].index('--checker-budget')+1])))
 print(plan['case'],'PASS',calls,flush=True)
old=json.loads((ROOT/'campaign-code/theory412/runtime/native-api-review-v1.json').read_text());old.update(schema='Theory413NativeAPIReview-v1',frozen_configuration=pin('theory412-search-current-v1.json'),frozen_manual=pin('theory412-search-manual-v1.md'),frozen_suite=pin(D/'native/frozen-probes-v1.json'),native_execution_probes=probes,inherited_count_receipt=pin('campaign-code/theory412/runtime/native-api-review-v1.json'),current_receiver_scope='Four detached candidates add no native action. Four actual current-config Euler API calls verify positive, changed, wrong-source-sort and zero-budget boundaries.',actual_native_checker_calls=sum(x['actual_checker_calls']for x in probes),primitive_budget_limitation='Six inherited Euler callbacks are fresh regression executions; zero new native rules/interfaces and no detached-service lowering.',previous_revision=None,retained_source_status='Frozen native counts unchanged; fresh current-config inherited Euler regression preserves original Source receiver limits.')
dump('native-api-review-v1.json',old)
