"""Two separate checked constructors; no global Source registration or promotion."""
from pathlib import Path
from hashlib import sha256
import json,sys
D=Path(__file__).resolve().parent;R=D.parents[2];PIN_SHA='f0251457e5c2f2ace19b1b00f41dee64b977620d405d7724ba1eac986060bedd'
def verify():
 raw=(D/'service-pins-v1.json').read_bytes()
 if sha256(raw).hexdigest()!=PIN_SHA:raise ValueError('dependency manifest changed')
 for p in json.loads(raw)['pins']:
  b=(R/p['path']).read_bytes()
  if len(b)!=p['bytes']or sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed dependency '+p['path'])
def execute(z):
 if type(z)is not dict or set(z)!={'schema','operation','receiver','input','claim'}or z['schema']!='Theory431IntegralServiceRequest-v1'or z['claim']!='scoped-checked-instance':raise ValueError('exact schema/claim')
 if z['operation']=='twisted-frame-cupi':
  if z['receiver']!='original-puncture-module-mod2-frames'or type(z['input'])is not dict or set(z['input'])!={'frames','seed'}:raise ValueError('twisted receiver/input')
  from twisted_descent_core_v1 import compute
  out=compute(**z['input'])
 elif z['operation']=='joint-seven-rule-recorder':
  if z['receiver']!='original411-joint-finite-machine':raise ValueError('joint receiver')
  from recorder_v2 import execute as recorder
  out=recorder(z['input'])
 else:raise ValueError('unknown operation')
 return dict(schema='Theory431IntegralServiceResponse-v1',status='PASS',operation=z['operation'],receiver=z['receiver'],result=out,native_Source_composition=False,physical_clock=False,root_adjudicated=False,automatic_promotions=0)
def unique(items):
 d={}
 for k,v in items:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d
def main():
 try:
  raw=Path(sys.argv[1]).read_bytes()
  if len(raw)>32768:raise ValueError('request bound32768')
  z=json.loads(raw,object_pairs_hook=unique,parse_constant=lambda v:(_ for _ in()).throw(ValueError('nonfinite JSON')));verify();out=execute(z);verify()
  if Path(sys.argv[1]).read_bytes()!=raw:raise ValueError('request changed during execution')
 except Exception as e:
  print(json.dumps(dict(schema='Theory431IntegralServiceResponse-v1',status='GUARD_REJECTED',error=str(e),automatic_promotions=0)));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
