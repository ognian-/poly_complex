from pathlib import Path
from hashlib import sha256
import copy,json,subprocess
D=Path(__file__).resolve().parent;ROOT=D.parents[2];G=D/'guards';G.mkdir(exist_ok=True)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(p,x):p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
services=json.loads((D/'candidate-service-contract-proposals-v1.json').read_bytes())['services'];rows=[]
for s in services:
 for mode in ['entrypoint','manifest']:
  manifest=json.loads((ROOT/s['dependency_manifest']['path']).read_bytes())
  if mode=='entrypoint':manifest['dependencies'][0]['sha256']='0'*64
  p=G/(s['family']+'-'+mode+'-dependencies-v1.json');dump(p,manifest);h=pin(p)['sha256']if mode=='entrypoint'else'0'*64
  wrapper=G/(s['family']+'-'+mode+'-guard-v1.py');wrapper.write_text('import sys\nsys.path.insert(0,"campaign-code/theory411/runtime")\nfrom strict_adapter_v1 import main\nraise SystemExit(main('+repr(str(p.relative_to(ROOT)))+','+repr(h)+'))\n')
  cmd=['python3','-B',str(wrapper.relative_to(ROOT)),'--input',str((D/'requests'/(s['family']+'-positive-v1.json')).relative_to(ROOT))];r=subprocess.run(cmd,cwd=ROOT,capture_output=True);out=json.loads(r.stdout);assert r.returncode==2 and out['status']=='GUARD_REJECTED';rows.append(dict(family=s['family'],changed=mode,command=cmd,exit_code=r.returncode,output=out,fixture=pin(p),wrapper=pin(wrapper),entrypoint_executed=False))
dump(D/'additional-runtime-audit-v1.json',dict(schema='Theory411ChangedDependencyRuntimeAudit-v1',status='PASS',automatic_promotions=0,changed_dependency_controls=rows,controls=len(rows),scope='Own-directory fixtures alter claimed digest, never original source files. Each rejection precedes entrypoint execution.',atomic_snapshot_guarantee=False))
print('PASS',len(rows),'changed-digest guards')
