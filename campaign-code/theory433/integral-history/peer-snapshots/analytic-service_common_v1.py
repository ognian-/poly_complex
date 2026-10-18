from pathlib import Path
import json,sys,re,hashlib
D=Path(__file__).parent
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate key '+k)
  d[k]=v
 return d
def rational(x,QQ,lo,hi):
 if type(x)is not str or len(x)>100 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x)is None:raise ValueError('canonical rational string required')
 q=QQ(x)
 if str(q)!=x or not lo<=q<=hi:raise ValueError('canonical rational outside service bounds')
 return q
def check_inputs():
 p=D/'runtime-inputs-v1.json'
 if not p.exists():raise ValueError('runtime dependency manifest required')
 for r in json.loads(p.read_text())['dependencies']:
  if pin(r['path'])!=r:raise ValueError('changed pinned dependency: '+r['path'])
def run(f):
 try:
  if len(sys.argv)!=2:raise ValueError('exactly one JSON request path required')
  p=Path(sys.argv[1])
  if p.stat().st_size>32768:raise ValueError('request too large')
  z=json.loads(p.read_text(),object_pairs_hook=unique,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite JSON')))
  def numeric(x):
   if type(x).__module__.startswith('sage.rings.integer'):return int(x)
   raise TypeError('unserializable result '+type(x).__name__)
  check_inputs();out=f(z);check_inputs();print(json.dumps(out,indent=2,default=numeric))
 except(ValueError,TypeError,KeyError,ZeroDivisionError,OSError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
