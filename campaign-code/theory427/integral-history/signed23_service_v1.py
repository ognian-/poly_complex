"""Checked integral fillers on literal next degree23 strand only."""
from pathlib import Path
from fractions import Fraction
import json,gzip,sys,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory426/integral-history'));from unit_elimination_v1 import solve,matvec
PINS=json.loads((D/'signed23-service-pins-v1.json').read_text())
def read(name):
 b=(D/name).read_bytes()
 if hashlib.sha256(b).hexdigest()!=PINS[name]:raise ValueError('dependency drift')
 return json.loads(gzip.decompress(b))
def execute(q):
 if type(q)is not dict or set(q)!={'schema','receiver','homology_degree','cycle'}or q['schema']!='Theory427Signed23FillerRequest-v1'or q['receiver']!='original-signed-Moore-internal23':raise ValueError('exactschemaandreceiver')
 k=q['homology_degree'];v=q['cycle']
 if type(k)is not int or not 0<=k<=3:raise ValueError('degree0..3')
 m=read('signed23-matrices-v1.json.gz');a=m[f'd{k+1}']
 if type(v)is not list or len(v)!=a['shape'][0]or any(type(z)is not int or abs(z)>10**6 for z in v):raise ValueError('boundedactualintegervector')
 if k and any(matvec(m[f'd{k}'],v)):raise ValueError('notactualcycle')
 f=read(f'd{k+1}-unit-factors-v1.json.gz');x=solve(f,v)
 if any(z.denominator!=1 for z in x)or matvec(a,x)!=list(map(Fraction,v)):raise ValueError('actualboundarypostcheck')
 return dict(status='PASS',filler=list(map(int,x)),boundary_verified=True,uniform_module_linear_homotopy=False,automatic_promotions=0)
if __name__=='__main__':
 try:
  def pairs(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('duplicate')
    d[k]=v
   return d
  b=Path(sys.argv[1]).read_bytes()
  if len(b)>200000:raise ValueError('size')
  q=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(q)
 except (ValueError,TypeError,KeyError,OSError,IndexError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(out))
