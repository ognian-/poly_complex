"""Bounded literal checked instances; preserve child guards and conditionality."""
from pathlib import Path
import json,hashlib,subprocess,sys,tempfile
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
LOCK_SHA='6a4099e20675cbdfab7edcacbb27008b8e02ef3f7f3ca2ab2df7e4c767857b29'
LOCK=D/'dependency-lock-v2.json'
def strict(raw):
 def pairs(xs):
  out={}
  for k,v in xs:
   if k in out:raise ValueError('Duplicate JSON key')
   out[k]=v
  return out
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
def check(p):
 if type(p)is not dict or type(p.get('path'))is not str or type(p.get('bytes'))is not int:raise ValueError('Exact dependency pin required')
 path=(R/p['path']).resolve()
 if Path(p['path']).is_absolute()or not path.is_relative_to(R):raise ValueError('Contained dependency required')
 b=path.read_bytes()
 if len(b)!=p['bytes']or hashlib.sha256(b).hexdigest()!=p['sha256']:raise ValueError('Changed dependency: '+p['path'])
def execute(service,path):
 lock=LOCK.read_bytes()
 if hashlib.sha256(lock).hexdigest()!=LOCK_SHA:raise ValueError('Changed dependency manifest')
 specs=strict(lock)['services']
 if service not in specs:raise ValueError('Unknown literal service')
 s=specs[service];path=Path(path);raw=path.read_bytes()
 if len(raw)>s['max_input_bytes']:raise ValueError('Input byte cap')
 req=strict(raw)
 if type(req)is not dict or req.get('schema')!=s['input_schema']or req.get('receiver')!=s['receiver']:raise ValueError('Wrong literal input schema or receiver')
 for p in s['dependencies']:check(p)
 try:
  with tempfile.TemporaryDirectory(prefix='t427-checked-')as tmp:
   child=Path(tmp)/'input.json';child.write_bytes(raw)
   prefix=[str(R/'campaign-code/theory361/run-python.sh')]if s['environment']=='sage'else[sys.executable,'-B']
   process=subprocess.run(prefix+[str(R/s['child']),str(child)],cwd=R,capture_output=True,text=True,timeout=s['child_timeout_seconds'])
   if child.read_bytes()!=raw:raise ValueError('Child input changed')
   value=strict(process.stdout)
 finally:
  for p in s['dependencies']:check(p)
  if LOCK.read_bytes()!=lock:raise ValueError('Dependency manifest changed during execution')
  if path.read_bytes()!=raw:raise ValueError('Caller bytes changed during execution')
 if type(value)is not dict or type(value.get('automatic_promotions'))is not int or value['automatic_promotions']!=0:raise ValueError('Child authority boundary changed')
 if value.get('native_composable',False)is not False or value.get('native_source_port',False)is not False:raise ValueError('Child native authority boundary changed')
 common=dict(schema='Theory427CheckedCandidateResponse-v2',service=service,result=value,root_admission_pending=True,native_composable=False,automatic_promotions=0,scope=s['scope'],dependency_manifest_sha256=LOCK_SHA,input_sha256=hashlib.sha256(raw).hexdigest())
 status=value.get('status')
 if process.returncode!=0 or status not in s['accepted_child_statuses']:
  return dict(common,status='guard-rejected',reason='Literal child refused or returned an unadmitted outcome; no mathematical nonexistence proof.'),2
 if service=='expanded-c49-observer'and status!=('UNIQUE-CONDITIONAL-CANDIDATE'if req.get('mode')=='inverse'else'CHECKED-INSTANCE'):raise ValueError('Observer mode/authority mismatch')
 if s['child_output_schema']is not None and value.get('schema')!=s['child_output_schema']:raise ValueError('Child output schema changed')
 if status=='REFINE':
  if service!='gamma-prefix-cost'or value.get('accepted')is not None:raise ValueError('Unexpected partial refinement output')
  return dict(common,status='budget-stop-prefix-refinement-required',conditional=False,existence_certified=None,mathematical_obstruction_claimed=False,useful_partial=True,remaining_input='Additional literal fair-bit prefix; source-bit expectation is not arithmetic or physical runtime.'),0
 conditional=status in ['UNIQUE-CONDITIONAL-CANDIDATE','CHECKED-CONDITIONAL-COMPOSITION']
 if conditional:
  condition=value['result']if status=='UNIQUE-CONDITIONAL-CANDIDATE'else value
  if condition.get('existence_certified')is not False or type(condition.get('conditional_statement'))is not str or not condition['conditional_statement'].strip():raise ValueError('Conditional inverse changed authority')
  if status=='CHECKED-CONDITIONAL-COMPOSITION'and(not condition.get('retained_guards')or condition.get('generic_composition')is not False):raise ValueError('Composition guard missing')
 return dict(common,status='CHECKED-CONDITIONAL-CANDIDATE'if conditional else'CHECKED-INSTANCE',conditional=conditional,existence_certified=False if conditional else None),0
if __name__=='__main__':
 try:
  if len(sys.argv)!=3:raise ValueError('Service and input file required')
  out,code=execute(sys.argv[1],sys.argv[2])
 except subprocess.TimeoutExpired as e:
  out=dict(schema='Theory427CheckedCandidateResponse-v2',status='budget-stop',reason=str(e),mathematical_obstruction_claimed=False,automatic_promotions=0);code=3
 except (ValueError,KeyError,TypeError,OSError,RecursionError,subprocess.SubprocessError)as e:
  out=dict(schema='Theory427CheckedCandidateResponse-v2',status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2,allow_nan=False));raise SystemExit(code)
