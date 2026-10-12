"""Six-input integral carrier comparison; ordinary coefficients only."""
from pathlib import Path
from functools import lru_cache
import runpy,json,argparse,sys
O=runpy.run_path('campaign-code/theory383/integral-history/cubical_fiveary_v1.py');plus,bd,boundary,diagonal,power,H,Q,R,V,dim,encode=[O[k]for k in('plus','bd','boundary','diagonal','power','H','Q','R','V','dim','encode')]
fs={**O['fs'],5:V}
def defect(c,m,hostile=False):
 out={}
 for cs,v in V(c,m).items():
  for i in range(5):
   for ab,w in diagonal(cs[i]).items():out=plus((out,1),({cs[:i]+ab+cs[i+1:]:v*w},(-1)**i))
 for i in range(1,6):
  j=6-i
  for(l,r),v in diagonal(c).items():
   for a,w in fs[i](l,m).items():
    for b,z in fs[j](r,m).items():out=plus((out,1),({a+b:v*w*z},(-1)**i*((-1)**((j-1)*dim(l))if not hostile else 1)))
 return out
def contract(p,base):
 out={}
 for cs,v in p.items():
  pos=[x for c in cs for x in c[0]];edges={4*j+i for j,c in enumerate(cs)for i in c[1]}
  for k,t in enumerate(pos):
   if any(i<k for i in edges):break
   if k in edges:continue
   for s in range(base[k],t):
    b=base[:k]+[s]+pos[k+1:];ee=edges|{k};z=tuple((tuple(b[4*j:4*j+4]),tuple(i for i in range(4)if 4*j+i in ee))for j in range(6));out[z]=out.get(z,0)+v
 return{z:v for z,v in out.items()if v}
@lru_cache(None)
def W(c,m):
 rhs=defect(c,m)
 for f,v in bd(c).items():rhs=plus((rhs,1),(W(f,m),-v))
 assert not boundary(rhs),'Sixth defect not closed'
 r=contract(rhs,list(tuple(m*x for x in c[0]))*6);assert boundary(r)==rhs;return r
def execute(d):
 if type(d)is not dict or set(d)!={'schema','power','axes'}or d['schema']!='CubicalSixaryInput-v1':raise ValueError('Exact schema')
 m,I=d['power'],d['axes']
 if type(m)is not int or not 1<=m<=3 or type(I)is not list or len(I)>2 or any(type(x)is not int or not 0<=x<4 for x in I)or I!=sorted(set(I)):raise ValueError('power1..3 increasing distinct axes degree<=2')
 c=((0,0,0,0),tuple(I));s=defect(c,m);w=W(c,m);wd={}
 for f,z in bd(c).items():wd=plus((wd,1),(W(f,m),z))
 assert plus((boundary(w),1),(wd,1))==s
 return dict(schema='CubicalSixaryResult-v1',status='checked',power=m,axes=I,defect=encode(s),sixth=encode(w),identity='dW+Wd=E5 V-FV+HR-QQ+RH-VF',coefficient_ring='Z',all_arity_theorem=False,twisted_descent=False,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:out=execute(json.load(open(a.input)))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out));return 0
if __name__=='__main__':sys.exit(main())
