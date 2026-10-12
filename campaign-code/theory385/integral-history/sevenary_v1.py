"""Seventh ordered defect, actual six lower comparison inputs."""
from pathlib import Path
import runpy,json,sys,argparse,signal
from functools import lru_cache
O=runpy.run_path('campaign-code/theory384/integral-history/cubical_sixary_v1.py');plus,bd,boundary,diagonal,power,H,Q,R,V,W,dim,encode=[O[k]for k in('plus','bd','boundary','diagonal','power','H','Q','R','V','W','dim','encode')];fs={**O['fs'],6:W}
def defect(c,m):
 out={}
 for cs,v in W(c,m).items():
  for i in range(6):
   for ab,w in diagonal(cs[i]).items():out=plus((out,1),({cs[:i]+ab+cs[i+1:]:v*w},(-1)**i))
 for i in range(1,7):
  j=7-i
  for(l,r),v in diagonal(c).items():
   for a,w in fs[i](l,m).items():
    for b,z in fs[j](r,m).items():out=plus((out,1),({a+b:v*w*z},(-1)**(i+(j-1)*dim(l))))
 return out

def contract(p,base):
 out={}
 for cs,v in p.items():
  pos=[x for c in cs for x in c[0]];edges={4*j+i for j,c in enumerate(cs)for i in c[1]}
  for k,t in enumerate(pos):
   if any(i<k for i in edges):break
   if k in edges:continue
   for s in range(base[k],t):
    b=base[:k]+[s]+pos[k+1:];ee=edges|{k};z=tuple((tuple(b[4*j:4*j+4]),tuple(i for i in range(4)if 4*j+i in ee))for j in range(7));out[z]=out.get(z,0)+v
 return{z:v for z,v in out.items()if v}
@lru_cache(None)
def seventh(c,m):
 rhs=defect(c,m)
 for f,v in bd(c).items():rhs=plus((rhs,1),(seventh(f,m),v))
 assert not boundary(rhs)
 out=contract(rhs,list(tuple(m*x for x in c[0]))*7);assert boundary(out)==rhs;return out

def execute(z):
 if type(z)is not dict or set(z)!={'schema','power','axes'}or z['schema']!='SevenaryInput-v1':raise ValueError('Exact SevenaryInput-v1')
 m,I=z['power'],z['axes']
 if type(m)is not int or not 1<=m<=3 or type(I)is not list or len(I)>3 or any(type(i)is not int or not 0<=i<4 for i in I)or I!=sorted(set(I)):raise ValueError('power1..3 increasing axes degree<=3')
 c=((0,0,0,0),tuple(I));u=defect(c,m);z7=seventh(c,m)
 zdc={}
 for f,v in bd(c).items():zdc=plus((zdc,1),(seventh(f,m),v))
 assert plus((boundary(z7),1),(zdc,-1))==u
 return dict(status='checked',power=m,axes=I,defect_terms=len(u),seventh_terms=len(z7),defect=encode(u),seventh=encode(z7),identity='dZ-Zd=E6 W-FW+HV-QR+RQ-VH+WF',tensor_sign='(-1)^((j-1)*dim(l))',nonzero_witness=bool(u),all_arity_claim=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args();signal.signal(signal.SIGALRM,lambda *args:(_ for _ in()).throw(TimeoutError('180second exact sparse arithmetic bound')));signal.alarm(180)
 try:
  f=Path(a.input)
  if f.stat().st_size>5000:raise ValueError('5000byte bound')
  out=execute(json.loads(f.read_text()))
 except TimeoutError as e:print(json.dumps(dict(status='bounded-resource-stop',reason=str(e),no_zero_or_existence_claim=True)));return 3
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out));return 0
if __name__=='__main__':sys.exit(main())
