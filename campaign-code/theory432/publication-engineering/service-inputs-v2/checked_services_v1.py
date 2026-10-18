"""Exact child-call normalizer; mathematical/root authority remains separate."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,tempfile
ROOT=Path(__file__).resolve().parents[4]
SPEC=Path(__file__).with_name('service-specifications.json')
SPEC_DIGEST='cb0d90360307b4856f07afb296edeaaa4b09a5cc604d2e29b7489b12de1136ae'
def need(v,reason):
 if not v:raise ValueError(reason)
def strict(raw):
 def pairs(rows):
  d={}
  for k,v in rows:need(k not in d,'Duplicate JSON key');d[k]=v
  return d
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:need(False,'Nonfinite JSON'))
def verify(p):
 target=ROOT/p['path'];need(target.resolve()==target and '..'not in Path(p['path']).parts,'Noncanonical dependency')
 b=target.read_bytes();need(len(b)==p['bytes']and sha256(b).hexdigest()==p['sha256'],'Changed dependency: '+p['path'])
def execute(ident,path):
 need(Path(path).stat().st_size<=10000000,'Input byte budget');raw=Path(path).read_bytes();need(len(raw)<=10000000,'Input byte budget');q=strict(raw);need(type(q)is dict,'Object request required')
 body=SPEC.read_bytes();need(sha256(body).hexdigest()==SPEC_DIGEST,'Changed service specification');spec=strict(body)
 need(ident in spec['services'],'Unknown exact service');row=spec['services'][ident]
 need(len(raw)<=row['max_input_bytes'],'Exact service byte budget')
 need(q.get('schema')==row['request_schema'],'Exact service request schema')
 if row['request_schema']is None:need('schema'not in q,'Native schemaless request must omit schema field')
 for key,value in row['request_guards'].items():need(q.get(key)==value,'Exact service '+key+' required')
 deps=[row['child'],*row['dependencies']]
 for p in deps:verify(p)
 with tempfile.TemporaryDirectory(prefix='t432-checked-')as d:
  frozen=Path(d)/'input.json';frozen.write_bytes(raw)
  prefix=['bash','campaign-code/theory361/run-python.sh']if row['environment']=='sage'else[sys.executable,'-B']
  args=[str(frozen)if a=='{input}'else a for a in row['arguments']]
  result=subprocess.run([*prefix,row['child']['path'],*args],cwd=ROOT,capture_output=True,timeout=row['timeout_seconds'])
  need(frozen.read_bytes()==raw,'Frozen caller input changed')
 need(SPEC.read_bytes()==body,'Specification changed during call')
 for p in deps:verify(p)
 value=strict(result.stdout);need(type(value)is dict and type(value.get('automatic_promotions'))is int and value['automatic_promotions']==0,'Missing child authority boundary')
 status=value.get('status');refused=status in ['REFUSED','REJECT','REJECTED','rejected','refused','GUARD_REJECTED','guard-rejected']
 need(result.returncode==0 or result.returncode==2 and refused,'Unexpected child failure')
 if not refused:need(status in row['allowed_success_statuses']and value.get('schema')==row['child_output_schema'],'Unknown child status or output schema')
 out=dict(schema='Theory432CheckedServiceResponse-v1',status='guard-rejected'if refused else'checked',service=ident,child_status=status,child_returncode=result.returncode,child_output=value,stderr=result.stderr.decode(),exact_dependency_checks='before-and-after',native_composable=False,automatic_promotions=0)
 return out,2 if refused else 0
if __name__=='__main__':
 try:
  need(len(sys.argv)==3,'Exact service ID and request path required');out,code=execute(sys.argv[1],sys.argv[2])
 except(subprocess.TimeoutExpired)as e:out=dict(schema='Theory432CheckedServiceResponse-v1',status='budget-stop',reason=str(e),automatic_promotions=0);code=3
 except(ValueError,KeyError,TypeError,OSError,RecursionError)as e:out=dict(schema='Theory432CheckedServiceResponse-v1',status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,ensure_ascii=False));raise SystemExit(code)
