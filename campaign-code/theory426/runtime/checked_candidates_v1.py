"""Only normalize execution status; child mathematics and guards stay literal."""
from pathlib import Path
import json, hashlib, subprocess, sys, tempfile
R=Path(__file__).resolve().parents[3]; D=Path(__file__).resolve().parent
LOCK_SHA='5993f7c00dc674f1f19505673a9a0693a78b32ced8dce2b2d503fb537a2ae73c'
def strict(raw):
 def pairs(xs):
  d={}
  for k,v in xs:
   if k in d:raise ValueError('Duplicate JSON key')
   d[k]=v
  return d
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
def check(p):
 path=(R/p['path']).resolve()
 if Path(p['path']).is_absolute() or not path.is_relative_to(R):raise ValueError('Contained dependency required')
 b=path.read_bytes()
 if len(b)!=p['bytes'] or hashlib.sha256(b).hexdigest()!=p['sha256']:raise ValueError('Changed dependency: '+p['path'])
def execute(service,path):
 raw=(D/'dependency-lock-v1.json').read_bytes()
 if hashlib.sha256(raw).hexdigest()!=LOCK_SHA:raise ValueError('Changed dependency manifest')
 specs=strict(raw)['services']
 if service not in specs:raise ValueError('Unknown literal service')
 s=specs[service];path=Path(path);b=path.read_bytes()
 if len(b)>s['max_input_bytes']:raise ValueError('Input byte cap')
 req=strict(b)
 if type(req)is not dict or req.get('schema')!=s['input_schema']:raise ValueError('Wrong literal input schema')
 for p in s['dependencies']:check(p)
 with tempfile.TemporaryDirectory(prefix='t426-checked-')as tmp:
  child=Path(tmp)/'input.json'; child.write_bytes(b)
  command=([str(R/'campaign-code/theory361/run-python.sh')] if s['environment']=='sage' else [sys.executable])+[str(R/s['child']),str(child)]
  result=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=90)
  value=strict(result.stdout)
 for p in s['dependencies']:check(p)
 if path.read_bytes()!=b:raise ValueError('Caller bytes changed during execution')
 if type(value)is not dict or type(value.get('automatic_promotions'))is not int or value['automatic_promotions']!=0:raise ValueError('Child authority boundary changed')
 if result.returncode!=0 or value.get('status')not in ['PASS','CHECKED-INSTANCE','UNIQUE-CONDITIONAL-CANDIDATE']:
  return dict(schema='Theory426CheckedCandidateResponse-v1',status='guard-rejected',result=value,reason='Literal child refused; this is not a mathematical nonexistence proof.',automatic_promotions=0),2
 conditional=value['status']=='UNIQUE-CONDITIONAL-CANDIDATE'
 if conditional and value.get('result',{}).get('existence_certified')is not False:raise ValueError('Conditional inverse changed authority')
 return dict(schema='Theory426CheckedCandidateResponse-v1',status='CHECKED-CONDITIONAL-CANDIDATE'if conditional else 'CHECKED-INSTANCE',service=service,result=value,conditional=conditional,existence_certified=False if conditional else None,root_admission_pending=True,native_composable=False,automatic_promotions=0,scope=s['scope'],dependency_manifest_sha256=LOCK_SHA,input_sha256=hashlib.sha256(b).hexdigest()),0
if __name__=='__main__':
 try:
  if len(sys.argv)!=3:raise ValueError('Service and input file required')
  out,code=execute(sys.argv[1],sys.argv[2])
 except (ValueError,KeyError,TypeError,OSError,subprocess.SubprocessError)as e:
  out=dict(schema='Theory426CheckedCandidateResponse-v1',status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2));raise SystemExit(code)
