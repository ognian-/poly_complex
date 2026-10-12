"""Reconstruct the actual normalized degree-three image, stopping at weight10."""
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import lcm
import json,gzip,time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def load(p):
 b=(ROOT/p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
def decode(p):return {tuple(r['word']):Q(r['coefficient'])for r in p}
def add(a,b,f=1):
 out=a.copy()
 for w,c in b.items():out[w]=out.get(w,0)+f*c
 return {w:c for w,c in out.items()if c}
def multiply(a,b):
 out={}
 for u,x in a.items():
  for v,y in b.items():out[u+v]=out.get(u+v,0)+x*y
 return {w:c for w,c in out.items()if c}
def substitute(p,f):
 out={}
 for w,c in p.items():
  a={():c}
  for x in w:a=multiply(a,f[x])
  out=add(out,a)
 return out
def Lyndon(w):return all(w<w[k:]for k in range(1,len(w)))
@lru_cache(None)
def bracket(w):
 if len(w)==1:return {w:1}
 k=next(k for k in range(1,len(w))if Lyndon(w[k:]));a,b=bracket(w[:k]),bracket(w[k:]);return add(multiply(a,b),multiply(b,a),-1)
def words(weight,alphabet,weights,prefix=()):
 if weight==0:yield prefix
 for g in alphabet:
  if weights[g]<=weight:yield from words(weight-weights[g],alphabet,weights,prefix+(g,))
old=load(Path('campaign-code/theory380/integral-history/heisenberg-all-weight7-v1.json'))
faces=[{g:decode(p)for g,p in f.items()}for f in old['degree3_faces']]
deg=[{g:decode(p)for g,p in f.items()}for f in old['degree2_degeneracies_unchanged']]
g3=list(old['degree3_generators']);w3={g:(1 if g in ('x','y')else 3 if g[0]in('R','S')else 4 if g[0]=='T'else 7)for g in g3};cleared=[]
for file,prefix,weight in [('theory381/integral-history/heisenberg-weight8-v1.json','V',8),('theory382/integral-history/heisenberg-weight9-v1.json','W',9),('theory383/integral-history/lie-weight10-after-gate-v1.json','Z',10)]:
 for i,z in enumerate(load(Path('campaign-code')/file)['new_filler_cycles']):
  g=prefix+str(i);g3.append(g);w3[g]=weight;p=decode(z);den=lcm(*(q.denominator for q in p.values()));p={w:int(q*den)for w,q in p.items()};cleared.append([g,den])
  for d in range(4):faces[d][g]=p if d==0 else{}
assert all(q.denominator==1 for f in faces for p in f.values()for q in p.values()if isinstance(q,Q))
# Expand the linear Moore projection with its actual ordered compositions.
maps=[]
for take in product((0,1),repeat=3):
 f={g:{(g,):1}for g in g3}
 for index,yes in zip((2,1,0),take):
  if yes:f={g:substitute(substitute(p,faces[index+1]),deg[index])for g,p in f.items()}
 maps.append(({g:substitute(p,faces[0])for g,p in f.items()},(-1)**sum(take)))
g2=old['degree2_generators'];w2={g:(1 if g in('x','y')else 4 if g=='T'else 3)for g in g2};target=sorted(w for w in words(10,sorted(g2),w2)if Lyndon(w));index={w:i for i,w in enumerate(target)}
saved=load(Path('campaign-code/theory385/integral-history/lie-full-weight10-v1.json.gz'));lookup={tuple(w):{int(i):int(v)for i,v in p}for w,p in zip(saved['column_labels'],saved['full_boundary_columns'])}
full=0;nonzero=0;zero=0;start=time.monotonic()
lower=[{g:decode(p)for g,p in f.items()}for f in old['degree2_faces']]
for w in words(10,sorted(g3),w3):
 if not Lyndon(w):continue
 full+=1;p={}
 for phi,sgn in maps:p=add(p,substitute(bracket(w),phi),sgn)
 if not p:zero+=1;assert w not in lookup;continue
 assert all(not substitute(p,f)for f in lower)
 out={}
 while p:
  u=min(p);a=p[u];assert a.denominator==1 if isinstance(a,Q)else True
  out[index[u]]=int(a);p=add(p,bracket(u),-a)
 assert out==lookup.pop(w);nonzero+=1
assert not lookup and nonzero==720
(D/'lie-boundary-reconstruction-v1.json').write_text(json.dumps(dict(status='checked',weight=10,full_Lyndon_generators_examined=full,zero_boundaries=zero,nonzero_boundaries=nonzero,all_three_lower_faces_zero=True,all_720_saved_columns_reconstructed=True,cleared_attachment_denominators=cleared,elapsed_seconds=round(time.monotonic()-start,3),weight11_attempted=False,automatic_promotions=0),indent=2))
print('Reconstructed',full,'Lyndon inputs;',nonzero,'nonzero boundaries',flush=True)
