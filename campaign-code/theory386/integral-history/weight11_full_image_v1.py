"""Full normalized degree-three boundary class; weighted Lyndon bases."""
from pathlib import Path
from functools import lru_cache
import json,gzip,time
from sage.all import matrix,ZZ,QQ,lcm
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory382/integral-history/heisenberg_weight9_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('ws=[w for w in words(9)')],ns)
basis,words,lyndon,sub,faces,add,br,var,dec=[ns[k]for k in('basis','words','lyndon','sub','faces','add','br','var','dec')];old=ns['old'];wt=dict(ns['wt']);G3=list(old['degree3_generators']);f3=[{g:dec(p)for g,p in f.items()}for f in old['degree3_faces']];sg=[{g:dec(p)for g,p in f.items()}for f in old['degree2_degeneracies_unchanged']]
w3={g:1 if g in('x','y')else(3 if g[0]in('R','S')else(4 if g[0]=='T'else 7))for g in G3}
for fn,prefix,weight in [('campaign-code/theory381/integral-history/heisenberg-weight8-v1.json','V',8),('campaign-code/theory382/integral-history/heisenberg-weight9-v1.json','W',9),('campaign-code/theory383/integral-history/lie-weight10-after-gate-v1.json','Z',10)]:
 j=json.load(open(fn))
 for i,z in enumerate(j['new_filler_cycles']):
  g=prefix+str(i);G3.append(g);w3[g]=weight;pol=dec(z);den=lcm([q.denominator()for q in pol.values()]);pol={w:ZZ(q*den)for w,q in pol.items()}
  for d in range(4):f3[d][g]=pol if d==0 else{}
# P3=(1-s0d1)(1-s1d2)(1-s2d3); expand its eight endomorphism terms before d0.
terms=[({g:var(g)for g in G3},1)]
for i in(2,1,0):
 extra=[]
 for phi,c in terms:extra.append(({g:sub(sub(p,f3[i+1]),sg[i])for g,p in phi.items()},-c))
 terms+=extra
maps=[({g:sub(p,f3[0])for g,p in phi.items()},c)for phi,c in terms]
def wds(n,p=()):
 if not n:yield p
 for g in sorted(G3):
  if w3[g]<=n:yield from wds(n-w3[g],p+(g,))
def enc(z):return[[int(i),int(v)]for i,v in sorted(z.items())if v]


t0=time.monotonic();ws=sorted(w for w in words(11)if lyndon(w));ix={w:i for i,w in enumerate(ws)}
def coord(z):
 z=z.copy();out={}
 while z:
  w=min(z);v=z[w];out[ix[w]]=int(v);z=add(z,basis(w),-v)
 return out
kernel=json.load(gzip.open(D/'weight11-integral-kernel-v1.json.gz','rt'));free=kernel['free_columns'];cols=[];labels=[];count=0
for w in wds(11):
 if not lyndon(w):continue
 count+=1;z={}
 for phi,c in maps:z=add(z,sub(basis(w),phi),c)
 if z:
  assert all(not sub(z,f)for f in faces);v=coord(z);x={i:v.get(c,0)for i,c in enumerate(free)if v.get(c,0)}
  reconstructed={}
  for k,a in x.items():
   for i,b in kernel['kernel_basis'][k]:reconstructed[i]=reconstructed.get(i,0)+a*b
  assert {i:a for i,a in reconstructed.items()if a}==v
  cols.append(x);labels.append(w)
 if count%500==0:print('inputs',count,'nonzero',len(cols),'sec',round(time.monotonic()-t0,1),flush=True)
 if time.monotonic()-t0>1200:raise TimeoutError('1200second complete boundary enumeration cap')
X=matrix(ZZ,len(free),len(cols),{(i,j):v for j,c in enumerate(cols)for i,v in c.items()},sparse=True)
print('all',count,len(cols),X.dimensions(),flush=True)
raw=dict(total_integral_Lyndon_inputs=count,nonzero_boundary_columns=len(cols),degree3_generators=G3,degree3_weights=w3,column_labels=[list(w)for w in labels],boundary_kernel_coordinates=[enc(c)for c in cols],full_kernel_rank=len(free))
(D/'weight11-all-boundaries-v1.json.gz').write_bytes(gzip.compress(json.dumps(raw,default=int).encode(),mtime=0));print('allcolumns saved',flush=True)
raise SystemExit(0)
out=dict(schema='Theory386Weight11FullImage-v1',total_integral_Lyndon_inputs=count,nonzero_boundary_columns=len(cols),degree3_generators=G3,degree3_weights=w3,column_labels=[list(w)for w in labels],boundary_kernel_coordinates=[enc(c)for c in cols],full_image_HNF=[list(r)for r in H.rows()],full_kernel_rank=len(free),full_image_rank=len(sm),Smith_in_full_kernel=sm,remaining_torsion=[v for v in sm if v!=1],free_quotient_rank=len(free)-len(sm),normalization='P3=(1-s0d1)(1-s1d2)(1-s2d3), full integral weighted Lyndon basis',automatic_promotions=0)
(D/'weight11-full-image-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('done image',len(sm),'torsion',out['remaining_torsion'],flush=True)
