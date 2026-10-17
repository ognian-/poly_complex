"""Strict finite plane-class action and cup checker; no atlas mutation."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json,re,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
RECEIVER='native-octic-plane512-primitive'
def pairs(xs):
 out={}
 for k,v in xs:
  if k in out:raise ValueError('duplicate key')
  out[k]=v
 return out
def rat(x):
 if type(x)is not str or len(x)>128 or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x):raise ValueError('bounded canonical rational')
 z=Q(x)
 if str(z)!=x:raise ValueError('canonical rational required')
 return z
def guard():
 out={}
 for p in json.loads((D/'octic-actions-service-pins-v1.json').read_bytes())['dependencies']:
  f=(ROOT/p['path']).resolve()
  if not f.is_relative_to(ROOT):raise ValueError('outside dependency')
  b=f.read_bytes()
  if len(b)!=p['bytes'] or sha256(b).hexdigest()!=p['sha256']:raise ValueError('changed evidence')
  out[p['path']]=b
 return out
def cup(v):
 z=v[:]
 for stride in [64,8,1]:
  new=[Q(0)]*512
  for i in range(512):
   base=i-((i//stride)%8)*stride
   new[i]=sum((z[base+a*stride]for a in range(8)),Q(0))-8*z[i]
  z=new
 total=sum(v)
 return [(total-x)/8 for x in z]
def execute(x):
 before=guard()
 if type(x)is not dict or set(x)!={'schema','receiver','weights','kind','word','claim'}:raise ValueError('exact request')
 if x['schema']!='Theory429OcticActionsRequest-v1' or x['receiver']!=RECEIVER or x['claim']!='evaluate-plane-class-action-and-cup':raise ValueError('literal receiver and claim')
 if type(x['weights'])is not list or len(x['weights'])!=512:raise ValueError('512 plane weights')
 v=list(map(rat,x['weights']))
 if sum(v):raise ValueError('primitive degree-zero plane cycle required')
 kind=x['kind'];word=x['word']
 if kind not in ['fiber-automorphism','root-field-monodromy'] or type(kind)is not str:raise ValueError('literal action kind')
 if type(word)is not list or len(word)>8 or any(type(g)is not str or g not in ['r-i','r-invert','q-i','q-invert']for g in word):raise ValueError('bounded literal word')
 oldcup=cup(v);oldnorm=sum(a*b for a,b in zip(v,oldcup))
 for g in word:
  axis=0 if g.startswith('r')else 1;invert=g.endswith('invert');z=[Q(0)]*512
  for i,a in enumerate(v):
   lab=[i//64,(i//8)%8,i%8];k=lab[axis]
   if kind=='fiber-automorphism':k=(-k-1)%8 if invert else (k+2)%8
   elif invert:k=(k-1)%8 if k%2==0 else (k+1)%8
   else:k=(k+2)%8 if k%2==0 else (k-2)%8
   lab[axis]=k;z[64*lab[0]+8*lab[1]+lab[2]]=a
  v=z
 p=cup(v);norm=sum(a*b for a,b in zip(v,p))
 if norm!=oldnorm or sum(v):raise ValueError('internal cup invariance')
 if guard()!=before:raise ValueError('changed evidence during call')
 return dict(schema='Theory429OcticActionsOutput-v1',status='PASS',receiver=RECEIVER,weights=list(map(str,v)),plane_pairings=list(map(str,p)),self_intersection=str(norm),kind=kind,word=word,degree=0,geometric_support='same512 degree1 reduced planes with the retained root labels',integral_H4_membership_certified=False,original24_Pham_marking=False,full_parameter_path_certified=False,native_execution=False,automatic_promotions=0)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one request path')
  b=Path(sys.argv[1]).read_bytes()
  if len(b)>100000:raise ValueError('request size')
  x=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(x)
 except (ValueError,TypeError,KeyError,OSError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(out,sort_keys=True))
