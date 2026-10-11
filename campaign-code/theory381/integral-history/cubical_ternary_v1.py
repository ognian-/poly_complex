"""Integral third subdivision comparison from an explicit acyclic carrier.

Internal chain constructor; public CLI prints bounded exact chain certificates.
Target is three ordered copies of the infinite cubical cover of original X3.
"""
from itertools import product,combinations
from functools import lru_cache
from pathlib import Path
import runpy,json,argparse,sys
OLD=runpy.run_path('campaign-code/theory380/integral-history/cubical_power_homotopy_v1.py')
ZERO=(0,0,0,0)
def plus(*terms):
 out={}
 for p,c in terms:
  for z,v in p.items():out[z]=out.get(z,0)+c*v
 return {z:v for z,v in out.items()if v}
def dim(c):return len(c[1])
def bd(c):
 a,I=c;out={}
 for k,i in enumerate(I):
  J=I[:k]+I[k+1:];b=list(a);b[i]+=1
  out[tuple(b),J]=(-1)**k;out[a,J]=-(-1)**k
 return out
def boundary(p):
 out={}
 for cs,v in p.items():
  before=0
  for i,c in enumerate(cs):
   for b,w in bd(c).items():out=plus((out,1),({cs[:i]+(b,)+cs[i+1:]:v*w},(-1)**before))
   before+=dim(c)
 return out
def diagonal(c):
 a,I=c;out={}
 for n in range(len(I)+1):
  for J in combinations(I,n):
   K=tuple(i for i in I if i not in J);b=tuple(x+int(i in J)for i,x in enumerate(a))
   out[((a,J),(b,K))]=(-1)**sum(j>k for j in J for k in K)
 return out
def power(c,m):
 a,I=c
 return {(tuple(m*x+sum(e for j,e in zip(I,eps)if i==j)for i,x in enumerate(a)),I):1 for eps in product(range(m),repeat=len(I))}
def H(c,m):
 a,I=c;out={}
 for pivot in I:
  opts=[OLD['local'](a[i],i in I,m,'B'if i<pivot else'H'if i==pivot else'A')for i in range(4)]
  for term in product(*opts):
   J=tuple(i for i,t in enumerate(term)if t[1]);K=tuple(i for i,t in enumerate(term)if t[3])
   sg=(-1)**(sum(i<pivot for i in I)+sum(term[i][3]*term[j][1]for i in range(4)for j in range(i+1,4)))
   cs=((tuple(t[0]for t in term),J),(tuple(t[2]for t in term),K));out[cs]=out.get(cs,0)+sg
 return {z:v for z,v in out.items()if v}
def T(c,m):
 out={}
 for (l,r),v in H(c,m).items():
  for (a,b),w in diagonal(l).items():out[(a,b,r)]=out.get((a,b,r),0)+v*w
  for (a,b),w in diagonal(r).items():out[(l,a,b)]=out.get((l,a,b),0)-v*w
 for (l,r),v in diagonal(c).items():
  for (a,b),w in H(l,m).items():
   for z,u in power(r,m).items():out[(a,b,z)]=out.get((a,b,z),0)+v*w*u
  for a,w in power(l,m).items():
   for (b,z),u in H(r,m).items():out[(a,b,z)]=out.get((a,b,z),0)-(-1)**dim(l)*v*w*u
 return {z:v for z,v in out.items()if v}
def contract(p,base):
 # Tensor contraction sum P_1...P_(i-1) k_i id_(i+1)...id_12.
 out={}
 for cs,v in p.items():
  pos=[x for c in cs for x in c[0]];edges={4*j+i for j,c in enumerate(cs)for i in c[1]}
  for k,t in enumerate(pos):
   if any(i<k for i in edges):break
   if k in edges:continue
   for s in range(base[k],t):
    b=base[:k]+[s]+pos[k+1:];ee=edges|{k}
    z=tuple((tuple(b[4*j:4*j+4]),tuple(i for i in range(4)if 4*j+i in ee))for j in range(3))
    out[z]=out.get(z,0)+v
 return {z:v for z,v in out.items()if v}
@lru_cache(None)
def Q(c,m):
 rhs=T(c,m)
 for f,v in bd(c).items():rhs=plus((rhs,1),(Q(f,m),v))
 assert not boundary(rhs),'T is not a Hom-complex cycle'
 base=list(tuple(m*x for x in c[0]))*3
 q=contract(rhs,base)
 assert boundary(q)==rhs,'Carrier contraction failed'
 return q
def encode(p):return [dict(cells=[[list(a),list(I)]for a,I in cs],coefficient=v)for cs,v in sorted(p.items())]
def execute(d):
 if type(d)is not dict or set(d)!={'schema','power','axes'}or d['schema']!='CubicalTernaryInput-v1':raise ValueError('Exact schema and fields required')
 m=d['power'];I=d['axes']
 if type(m)is not int or not 1<=m<=3:raise ValueError('Literal power1..3 required')
 if type(I)is not list or len(I)>2 or any(type(x)is not int or not 0<=x<4 for x in I)or I!=sorted(set(I)):raise ValueError('At most two distinct increasing original axes required')
 c=(ZERO,tuple(I));t=T(c,m);q=Q(c,m);qd={}
 for f,v in bd(c).items():qd=plus((qd,1),(Q(f,m),v))
 assert plus((boundary(q),1),(qd,-1))==t
 return dict(schema='CubicalTernaryResult-v1',status='checked',power=m,axes=I,T=encode(t),Q=encode(q),identity='dQ-Qd=(Delta tensor1)H-(1 tensorDelta)H+(H tensorF)Delta-(F tensorH)Delta',coefficient_ring='Z',translation_rule='Translate each target base by m times the source base; signs evaluated in each of the three retained local systems.',original_receiver='Addressed cubical X3, lifted to Z4, source degrees0..2, all16 sign characters per factor',full_A_infinity=False,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit')
  z=execute(json.loads(f.read_text()))
 except (ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(z,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
