"""Capture repository code/data reads in a fresh service process."""
from pathlib import Path
import argparse,hashlib,json,sys,importlib.util
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--service',required=True);p.add_argument('--input',required=True);p.add_argument('--output',required=True);a=p.parse_args()
seen=set()
def norm(p):
 try:
  q=Path(p).resolve()
  if q.suffix=='.pyc':
   try:q=Path(importlib.util.source_from_cache(str(q)))
   except ValueError:q=q.with_suffix('.py')
  if q.is_relative_to(R) and q.suffix in ('.py','.json','.sh') and q.is_file():return str(q.relative_to(R))
 except (TypeError,ValueError,OSError):pass
 return None
active=False
def audit(event,args):
 global active
 if active or event!='open' or not args:return
 active=True
 try:
  q=norm(args[0])
  if q:seen.add(q)
 finally:active=False
sys.addaudithook(audit)
from checked_adapter_v1 import run
raw=(R/a.input).read_bytes();out=run(a.service,raw)
for m in list(sys.modules.values()):
 q=norm(getattr(m,'__file__',None))
 if q:seen.add(q)
seen.discard(a.input);seen.discard(str(Path(__file__).relative_to(R)))
refs=[]
for q in sorted(seen):
 b=(R/q).read_bytes();refs.append(dict(path=q,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
Path(a.output).write_text(json.dumps(dict(service=a.service,files=refs,result_status=out.get('status'),automatic_promotions=0),indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(service=a.service,status=out.get('status'),dependencies=len(refs))))
