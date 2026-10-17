from pathlib import Path
import json,sys,re,hashlib
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate key '+k)
  d[k]=v
 return d
def rational(x,QQ,lo,hi):
 if type(x)is not str or len(x)>48 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x)is None:raise ValueError('canonical rational string required')
 q=QQ(x)
 if str(q)!=x or not lo<=q<=hi or q.denominator()>1000000:raise ValueError('canonical rational outside service bounds')
 return q
def check_inputs():
 p=Path(__file__).parent/"runtime-inputs-v2.json"
 if not p.is_file():raise ValueError("runtime dependency manifest required")
 z=json.loads(p.read_text())
 for r in z["dependencies"]:
  q=Path(r["path"]);b=q.read_bytes()
  if len(b)!=r["bytes"]or hashlib.sha256(b).hexdigest()!=r["sha256"]:raise ValueError("changed pinned dependency: "+r["path"])
def run(f):
 try:
  if len(sys.argv)!=2:raise ValueError('exactly one JSON request path required')
  p=Path(sys.argv[1])
  if p.stat().st_size>32768:raise ValueError('request exceeds32768bytes')
  z=json.loads(p.read_text(),object_pairs_hook=unique,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite JSON')))
  check_inputs()
  result=f(z)
  check_inputs()
  print(json.dumps(result,indent=2))
 except(ValueError,TypeError,KeyError,ZeroDivisionError,OSError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
