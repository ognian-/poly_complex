"""Fourth integral coalgebra comparison; retained ternary component is input."""
from pathlib import Path
from functools import lru_cache
import runpy,json,argparse,sys
O=runpy.run_path('campaign-code/theory381/integral-history/cubical_ternary_v1.py')
plus,bd,boundary,diagonal,power,H,Q,dim,encode=(O[k]for k in('plus','bd','boundary','diagonal','power','H','Q','dim','encode'))
def S(c,m):
 out={}
 for cs,v in Q(c,m).items():
  for i in range(3):
   for ab,w in diagonal(cs[i]).items():out=plus((out,1),({cs[:i]+ab+cs[i+1:]:v*w},(-1)**i))
 for (l,r),v in diagonal(c).items():
  for aa,w in Q(l,m).items():
   for b,z in power(r,m).items():out=plus((out,1),({aa+(b,):v*w*z},-1))
  for a,w in power(l,m).items():
   for bb,z in Q(r,m).items():out=plus((out,1),({(a,)+bb:v*w*z},-1))
  for aa,w in H(l,m).items():
   for bb,z in H(r,m).items():out=plus((out,1),({aa+bb:v*w*z},(-1)**dim(l)))
 return out
def contract(p,base):
 out={}
 for cs,v in p.items():
  pos=[x for c in cs for x in c[0]];edges={4*j+i for j,c in enumerate(cs)for i in c[1]}
  for k,t in enumerate(pos):
   if any(i<k for i in edges):break
   if k in edges:continue
   for s in range(base[k],t):
    b=base[:k]+[s]+pos[k+1:];ee=edges|{k}
    z=tuple((tuple(b[4*j:4*j+4]),tuple(i for i in range(4)if 4*j+i in ee))for j in range(4))
    out[z]=out.get(z,0)+v
 return{z:v for z,v in out.items()if v}
@lru_cache(None)
def R(c,m):
 rhs=S(c,m)
 for f,v in bd(c).items():rhs=plus((rhs,1),(R(f,m),-v))
 assert not boundary(rhs),'Fourary defect not closed'
 r=contract(rhs,list(tuple(m*x for x in c[0]))*4);assert boundary(r)==rhs
 return r
def execute(d):
 if type(d)is not dict or set(d)!={'schema','power','axes'}or d['schema']!='CubicalFouraryInput-v1':raise ValueError('Exact schema and fields')
 m=d['power'];I=d['axes']
 if type(m)is not int or not 1<=m<=3:raise ValueError('Literal power 1..3')
 if type(I)is not list or len(I)>2 or any(type(x)is not int or not 0<=x<4 for x in I)or I!=sorted(set(I)):raise ValueError('At most two increasing distinct original axes')
 c=((0,0,0,0),tuple(I));s=S(c,m);r=R(c,m);rd={}
 for f,v in bd(c).items():rd=plus((rd,1),(R(f,m),v))
 assert plus((boundary(r),1),(rd,1))==s
 return dict(schema='CubicalFouraryResult-v1',status='checked',power=m,axes=I,S=encode(s),R=encode(r),identity='dR+Rd=E3Q-(Q tensor F+F tensor Q)Delta+(H tensor H)Delta',coefficient_ring='Z',full_A_infinity=False,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit')
  z=execute(json.loads(f.read_text()))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(z,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
