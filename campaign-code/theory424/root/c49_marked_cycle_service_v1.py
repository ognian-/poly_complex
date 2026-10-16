"""Exact integral cycles in the certified C49 basis; separately callable candidate."""
import json,sys,hashlib,math,pathlib
D=pathlib.Path(__file__).resolve().parent
DATA_SHA='79c0ba6a67489c17116607a85ff045e8a56dae4cf6610ea728b0c3fdc3db5dee'
def pairs(value):
 if type(value)is not list or len(value)>98:raise ValueError('At most98 sparse cycle coordinates required')
 out=[0]*98;last=-1
 for row in value:
  if type(row)is not list or len(row)!=2:raise ValueError('Coordinate pairs required')
  i,a=row
  if type(i)is not int or type(a)is not int or not last<i<98 or not 0<abs(a)<=1000000:raise ValueError('Sorted unique indices0..97 and nonzero bounded integral coefficients required')
  out[i]=a;last=i
 return out
def sparse(v):return[[i,a]for i,a in enumerate(v)if a]
def acted(v,M):return[sum(a*M[i][j]for i,a in enumerate(v)if a)for j in range(98)]
def pair(v,w,J):return sum(a*sum(b*J[i][j]for j,b in enumerate(w)if b)for i,a in enumerate(v)if a)
def run(x):
 if type(x)is not dict or set(x)!={'schema','receiver','left','right','deck'}:raise ValueError('Exact request fields required')
 if x['schema']!='Theory424C49MarkedCycleRequest-v1' or x['receiver']!='actual-C49-geometric-basis-v2':raise ValueError('Wrong schema or actual geometric receiver')
 a=pairs(x['left']);b=pairs(x['right']);d=x['deck']
 if type(d)is not list or len(d)!=3 or any(type(t)is not int or not 0<=t<mod for t,mod in zip(d,[2,3,3])):raise ValueError('Canonical C2 x C3 x C3 deck exponents required')
 raw=(D/'ns-ribbon-homology-output-v2.json').read_bytes()
 if hashlib.sha256(raw).hexdigest()!=DATA_SHA:raise ValueError('Changed geometric basis data')
 data=json.loads(raw);J=data['basis_intersection'];aa=a;bb=b
 for exp,row in zip(d,data['deck_generators']):
  for _ in range(exp):aa=acted(aa,row['matrix']);bb=acted(bb,row['matrix'])
 value=pair(a,b,J)
 if pair(aa,bb,J)!=value:raise ValueError('Deck intersection identity failed')
 return dict(schema='Theory424C49MarkedCycleResponse-v1',status='checked-instance',receiver=x['receiver'],integral_intersection=value,left_lattice_content=math.gcd(*a),right_lattice_content=math.gcd(*b),deck_image_left=sparse(aa),deck_image_right=sparse(bb),basis_rank=98,basis_sha256=DATA_SHA,automatic_promotions=0,native_composable=False,authority='Exact integer operations in a pinned geometric cellular basis; receiver proof and admission required',guards=['No full49x98 period matrix or original18/84/134 marking comparison.','Deck action only the actual order18 subgroup, not all144 actions.','Lattice content is homological divisibility in H1, not cycle effectivity or a Hodge class certificate.'])
def unique_pairs(pairs):
 out={}
 for k,v in pairs:
  if k in out:raise ValueError('Duplicate JSON field')
  out[k]=v
 return out
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('One request path required')
  p=pathlib.Path(sys.argv[1]);raw=p.read_bytes()
  if len(raw)>100000:raise ValueError('Input cap')
  x=json.loads(raw,object_pairs_hook=unique_pairs,parse_constant=lambda s:(_ for _ in ()).throw(ValueError('Nonfinite JSON constant')))
  result=run(x);code=0
 except (ValueError,TypeError,KeyError,IndexError,OSError)as e:result=dict(status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(result,sort_keys=True));sys.exit(code)
