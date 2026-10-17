from sage.all import *
from pathlib import Path
from collections import defaultdict,Counter
import json,gzip,time
D=Path(__file__).parent;start=time.time();P=PolynomialRing(QQ,'z');z=P.gen();F=NumberField(z*z+z+1,'z');P=PolynomialRing(F,'c');c=P.gen();K=F.extension(c**3-3,'c');
with gzip.open('campaign-code/theory423/geometry/mixed-degree5-exact-kernel-v2.jsonl.gz','rt')as f:old=[x for line in f if (x:=json.loads(line))['block'] in range(128)]
from functools import lru_cache
@lru_cache(None)
def coeff(s):return K(s)
relations=[(b['block'],i,r)for b in old for i,r in enumerate(b['kernel_basis'])];cols=[];parent=[];seen={}
def find(i):
 while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
 return i
def join(i,j):
 i,j=find(i),find(j)
 if i!=j:parent[j]=i
for rr,(bi,ri,r) in enumerate(relations):
 if rr%1000==0:print('generators',rr,'seconds',time.time()-start,flush=True)
 for var in range(16):
  terms={}
  for term in r:
   key=(term['relation_index'],tuple(sorted([var,term['multiplier_variable']])));terms[key]=terms.get(key,K(0))+coeff(term['coefficient'])
  terms={key:a for key,a in terms.items()if a};i=len(cols);parent.append(i);cols.append(terms)
  for key in terms:
   if key in seen:join(i,seen[key])
   else:seen[key]=i
blocks=defaultdict(list)
for i in range(len(cols)):blocks[find(i)].append(i)
print('components',Counter(len(v)for v in blocks.values()),time.time()-start,flush=True)
(D/'mixed-full-component-preview-v1.json').write_text(json.dumps(dict(generators=len(relations),multiples=len(cols),components=sorted([len(v)for v in blocks.values()]),largest=max(map(len,blocks.values())),automatic_promotions=0),indent=2)+'\n')
