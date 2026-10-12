"""Ordered higher comparisons: sparse accumulation and translation-orbit cache."""
from pathlib import Path
from functools import lru_cache
import runpy,json,gzip,time,signal
O=runpy.run_path('campaign-code/theory381/integral-history/cubical_ternary_v1.py');bd,diag,power,H,encode=[O[k]for k in('bd','diagonal','power','H','encode')];D=Path(__file__).resolve().parent

def acc(out,k,v):
 w=out.get(k,0)+v
 if w:out[k]=w
 elif k in out:del out[k]
def boundary(p):
 out={}
 for cs,v in p.items():
  before=0
  for i,c in enumerate(cs):
   for b,w in bd(c).items():acc(out,cs[:i]+(b,)+cs[i+1:],v*w*(-1)**before)
   before+=len(c[1])
 return out
def shift(p,a,m):
 return {tuple((tuple(t+m*x for t,x in zip(v,a)),I)for v,I in cs):c for cs,c in p.items()}
def F(n,c,m):
 a,I=c;p=baseF(n,I,m)
 return p if a==(0,0,0,0)else shift(p,a,m)
def defect(n,c,m):
 out={}
 for cs,v in F(n-1,c,m).items():
  for i in range(n-1):
   for ab,w in diag(cs[i]).items():acc(out,cs[:i]+ab+cs[i+1:],v*w*(-1)**i)
 for i in range(1,n):
  j=n-i
  for(l,r),v in diag(c).items():
   for a,w in F(i,l,m).items():
    for b,z in F(j,r,m).items():acc(out,a+b,v*w*z*(-1)**(i+(j-1)*len(l[1])))
 return out
def contract(p,n):
 out={}
 for cs,v in p.items():
  pos=[x for c in cs for x in c[0]];edges={4*j+i for j,c in enumerate(cs)for i in c[1]}
  first=min(edges,default=4*n)
  for k in range(first):
   for s in range(pos[k]):
    b=[0]*k+[s]+pos[k+1:];ee=edges|{k};z=tuple((tuple(b[4*j:4*j+4]),tuple(i for i in range(4)if 4*j+i in ee))for j in range(n));acc(out,z,v)
 return out
@lru_cache(None)
def baseF(n,I,m):
 c=((0,0,0,0),I)
 if n==1:return {(x,):v for x,v in power(c,m).items()}
 if n==2:return H(c,m)
 rhs=defect(n,c,m)
 for f,v in bd(c).items():
  for cs,w in F(n,f,m).items():acc(rhs,cs,w*v*(-1)**(n-1))
 assert not boundary(rhs)
 z=contract(rhs,n);assert boundary(z)==rhs
 return z
if __name__=='__main__':
 signal.signal(signal.SIGALRM,lambda *a:(_ for _ in()).throw(TimeoutError('600second sparse orbit bound')));signal.alarm(600);t=time.monotonic()
 try:
  c=((0,0,0,0),(0,1,2));m=3;u=defect(7,c,m);z=F(7,c,m);lhs=boundary(z)
  for f,v in bd(c).items():
   for cs,w in F(7,f,m).items():acc(lhs,cs,-v*w)
  assert lhs==u
  out=dict(schema='Theory386SevenarySparse-v1',power=m,axes=list(c[1]),defect_terms=len(u),filler_terms=len(z),nonzero=bool(u),defect=encode(u),filler=encode(z),seconds=time.monotonic()-t,all_signs_retained=True,identity='dF7-F7d=U7',automatic_promotions=0)
  (D/'sevenary-sparse-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('success',len(u),len(z),time.monotonic()-t,flush=True)
 except TimeoutError as e:
  (D/'sevenary-resource-stop-v1.json').write_text(json.dumps(dict(status='bounded-resource-stop',reason=str(e),seconds=time.monotonic()-t,cache=str(baseF.cache_info()),no_nonexistence_claim=True)));raise
