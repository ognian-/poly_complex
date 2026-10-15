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
 for kind in ['entrypoint-digest','proof-digest','manifest-digest','copied-data-mutation']:
  m=json.loads((ROOT/s['dependency_manifest']['path']).read_text());name=s['family']+'-'+kind;mp=D/'requests'/(name+'-dependencies-v1.json')
  if kind=='copied-data-mutation':
   target=min(m['dependencies'],key=lambda d:d['bytes']);copied=D/'requests'/(name+'-operand.txt');raw=(ROOT/target['path']).read_bytes();copied.write_bytes(bytes([raw[0]^1])+raw[1:]);target['path']=str(copied.relative_to(ROOT))
  elif kind!='manifest-digest':
   target=next(d for d in m['dependencies']if d['path']==s['entrypoint'])if kind=='entrypoint-digest'else next(d for d in m['dependencies']if d['path'].endswith('.md'))
   target['sha256']='0'*64
  mp.write_text(json.dumps(m,sort_keys=True)+'\n');mh=sha256(mp.read_bytes()).hexdigest()if kind!='manifest-digest'else'0'*64
  code='import sys;sys.path.insert(0,'+repr(str(D))+');from strict_adapter_v1 import main;raise SystemExit(main('+repr(str(mp.relative_to(ROOT)))+','+repr(mh)+'))'
  cmd=([str(ROOT/'campaign-code/theory361/run-python.sh'),'-B']if s['environment']=='sage'else['python3','-B'])+['-c',code,'--input',s['positive']['path']]
  p=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=60);out=json.loads(p.stdout);assert p.returncode==2 and out['status']=='GUARD_REJECTED'and'changed dependency'in out['reason'],(name,p.stdout,p.stderr)
  rows.append(dict(case=name,manifest=pin(mp),command=cmd,exit_code=p.returncode,output=out,actual_primary_files_mutated=False));print(name,'PASS',flush=True)
dump('additional-runtime-audit-v1.json',dict(schema='Theory414ChangedDigestAudit-v1',status='PASS',automatic_promotions=0,controls=len(rows),rows=rows,primary_files_mutated=False,scope='Wrong copied dependency digests, wrong manifest hashes and changed bytes in eight copied operands reject before mathematical execution. Primary files are untouched; these are deterministic mutation controls, not an atomic race test.'))
