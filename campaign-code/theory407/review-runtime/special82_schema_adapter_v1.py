#!/usr/bin/env python3
from pathlib import Path
import hashlib,importlib.util,json,sys,tempfile
R=Path(__file__).resolve().parents[3]
M=R/'campaign-code/theory407/review-runtime/special-dependencies-v1.json'
SHA='dcd872c163607f005d56b97326bdb39b4fb21652e3608e3b8767964a799f061a'
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d
def run(path):
 raw=Path(path).read_bytes()
 if len(raw)>65536:raise ValueError('input byte bound')
 q=json.loads(raw,object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in()).throw(ValueError('nonfinite JSON')))
 if type(q)is not dict or set(q)!={'schema','receiver','coordinates'} or q['schema']!='Theory407Special82Request-v1':raise ValueError('exact dispatcher schema/keys required')
 b=M.read_bytes()
 if hashlib.sha256(b).hexdigest()!=SHA:raise ValueError('changed dependency manifest')
 for p in json.loads(b)['dependencies']:
  b=(R/p['path']).read_bytes()
  if len(b)!=p['bytes'] or hashlib.sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed dependency '+p['path'])
 p=R/'campaign-code/theory407/review-geometry/special82_reviewed_service_v1.py'
 s=importlib.util.spec_from_file_location('reviewed_special407',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
 with tempfile.TemporaryDirectory(prefix='t407-special-envelope-')as td:
  f=Path(td)/'input.json';f.write_text(json.dumps({k:v for k,v in q.items()if k!='schema'}));return m.run_file(f)
if __name__=='__main__':
 try:
  if len(sys.argv)!=3 or sys.argv[1]!='--input':raise ValueError('usage --input PATH')
  out=run(sys.argv[2]);code=0
 except(ValueError,TypeError,KeyError,OSError,OverflowError,RecursionError,ZeroDivisionError)as e:out={'status':'rejected','reason':str(e),'automatic_promotions':0};code=2
 print(json.dumps(out,sort_keys=True));raise SystemExit(code)
