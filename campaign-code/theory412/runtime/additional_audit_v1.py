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
dump('additional-runtime-audit-v1.json',dict(schema='Theory412ChangedDigestAudit-v1',status='PASS',automatic_promotions=0,controls=len(rows),rows=rows,primary_files_mutated=False,scope='Wrong copied dependency digests and wrong copied manifest hashes reject before mathematical execution. These are mismatch controls, not an atomic race test.'))
plan=json.loads((ROOT/'campaign-code/theory411/runtime/native/frozen-probe-v1.json').read_text());plan.update(schema='Theory412FreshNativeGuardProbePlan-v1',frozen_configuration=pin('theory411-search-current-v1.json'),frozen_manual=pin('theory411-search-manual-v1.md'));plan['command']=[x.replace('theory410-search-current-v3.json','theory411-search-current-v1.json').replace('Theory411-runtime','Theory412-runtime')for x in plan['command']];dump('native/frozen-probe-v1.json',plan)
t=time.monotonic();p=subprocess.run(plan['command'],cwd=ROOT,capture_output=True,timeout=60);(D/'native/zero-budget-stdout-v1.json.gz').write_bytes(gzip.compress(p.stdout,mtime=0));(D/'native/zero-budget-stderr-v1.txt').write_bytes(p.stderr);out=json.loads(p.stdout);assert p.returncode==0,(p.returncode,p.stderr[:1000]);dump('native/zero-budget-receipt-v1.json',dict(schema='Theory412NativeProcessReceipt-v1',automatic_promotions=0,command=plan['command'],exit_code=p.returncode,elapsed_seconds=time.monotonic()-t,stdout=pin(D/'native/zero-budget-stdout-v1.json.gz'),stderr=pin(D/'native/zero-budget-stderr-v1.txt')))
old=json.loads((ROOT/'campaign-code/theory411/runtime/native-api-review-v2.json').read_text());old.update(schema='Theory412NativeAPIReview-v1',frozen_configuration=pin('theory411-search-current-v1.json'),frozen_manual=pin('theory411-search-manual-v1.md'),frozen_suite=pin(D/'native/frozen-probe-v1.json'),native_execution_probes=[dict(actual_checker_calls=0,budget=0,expected_exit_code=0,passed=True,receipt=pin(D/'native/zero-budget-receipt-v1.json'))],inherited_count_receipt=pin('campaign-code/theory411/runtime/native-api-review-v2.json'),current_receiver_scope='Three detached proposals add no native action; fresh zero-budget current native API call does not promote services.',previous_revision=None);dump('native-api-review-v1.json',old);print('native PASS',flush=True)
