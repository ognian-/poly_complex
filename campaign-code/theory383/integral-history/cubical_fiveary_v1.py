"""Fifth ordered integral coalgebra comparison on actual lifted cube carriers."""
from pathlib import Path
from functools import lru_cache
import runpy,json,argparse,sys
O=runpy.run_path('campaign-code/theory382/integral-history/cubical_fourary_v1.py');plus,bd,boundary,diagonal,power,H,Q,R,dim,encode=[O[k]for k in('plus','bd','boundary','diagonal','power','H','Q','R','dim','encode')]
fs={1:lambda c,m:{(x,):z for x,z in power(c,m).items()},2:H,3:Q,4:R}
def S(c,m,hostile=False):
 out={}
 for cs,v in R(c,m).items():
  for i in range(4):
   for ab,w in diagonal(cs[i]).items():out=plus((out,1),({cs[:i]+ab+cs[i+1:]:v*w},(-1)**i))
 for i,sign in enumerate([-1,1,-1,1],1):
  j=5-i
  for(l,r),v in diagonal(c).items():
   for a,w in fs[i](l,m).items():
    for b,z in fs[j](r,m).items():out=plus((out,1),({a+b:v*w*z},sign*((-1)**((j-1)*dim(l))if not hostile else 1)))
 return out
def contract(p,base):
 out={}
 for cs,v in p.items():
  pos=[x for c in cs for x in c[0]];edges={4*j+i for j,c in enumerate(cs)for i in c[1]}
  for k,t in enumerate(pos):
   if any(i<k for i in edges):break
   if k in edges:continue
   for s in range(base[k],t):
    b=base[:k]+[s]+pos[k+1:];ee=edges|{k};z=tuple((tuple(b[4*j:4*j+4]),tuple(i for i in range(4)if 4*j+i in ee))for j in range(5));out[z]=out.get(z,0)+v
 return{z:v for z,v in out.items()if v}
@lru_cache(None)
def V(c,m):
 rhs=S(c,m)
 for f,v in bd(c).items():rhs=plus((rhs,1),(V(f,m),v))
 assert not boundary(rhs),'Fifth defect not closed'
 r=contract(rhs,list(tuple(m*x for x in c[0]))*5);assert boundary(r)==rhs;return r
def execute(d):
 if type(d)is not dict or set(d)!={'schema','power','axes'}or d['schema']!='CubicalFivearyInput-v1':raise ValueError('Exact schema required')
 m,I=d['power'],d['axes']
 if type(m)is not int or not 1<=m<=3:raise ValueError('Literal power1..3')
 if type(I)is not list or len(I)>2 or any(type(x)is not int or not 0<=x<4 for x in I)or I!=sorted(set(I)):raise ValueError('Increasing distinct axes, degree<=2')
 c=((0,0,0,0),tuple(I));s=S(c,m);v=V(c,m);vdc={}
 for f,z in bd(c).items():vdc=plus((vdc,1),(V(f,m),z))
 assert plus((boundary(v),1),(vdc,-1))==s
 return dict(schema='CubicalFivearyResult-v1',status='checked',power=m,axes=I,defect=encode(s),fifth=encode(v),identity='dV−Vd=E4 R−(F tensor R)Delta+(H tensor Q)Delta−(Q tensor H)Delta+(R tensor F)Delta',tensor_rule='(A tensor B)(l tensor r)=(-1)^(degree(B)*dim(l)) A(l) tensor B(r)',coefficient_ring='Z',entire_A_infinity_morphism=False,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit10000')
  z=execute(json.loads(f.read_text()))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(z,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
