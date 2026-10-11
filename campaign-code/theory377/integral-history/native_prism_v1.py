from pathlib import Path
from itertools import product,permutations,combinations
from collections import Counter
import json,gzip
P=Path(__file__).resolve().parent
V=list(product(range(3),repeat=4))
def add(a,j):b=list(a);b[j]+=1;return tuple(b)
def clean(c):return Counter({x:n for x,n in c.items()if n})
def perm_sign(p):return (-1)**sum(x>y for i,x in enumerate(p)for y in p[i+1:])
def triang(a,I):
 r=Counter()
 for pp in permutations(I):
  vs=[a]
  for j in pp:vs.append(add(vs[-1],j))
  r[tuple(vs)]+=perm_sign(pp)
 return clean(r)
def bd_simplex(vs):
 r=Counter()
 for i in range(len(vs)):r[vs[:i]+vs[i+1:]]+=(-1)**i
 return clean(r)
def bd_cell(a,I):
 r=[]
 for p,j in enumerate(I):
  J=I[:p]+I[p+1:];r.extend([((add(a,j),J),(-1)**p),((a,J),-(-1)**p)])
 return r
def addto(r,s,k=1):
 for x,n in s.items():r[x]+=k*n
 return clean(r)
def prism(vs):
 return Counter({tuple((x,0)for x in vs[:i+1])+tuple((x,1)for x in vs[i:]):(-1)**i for i in range(len(vs))})
counts=[];sample=None
for k in range(4):
 native=0;terms=0;pt=0
 for a in V:
  for I in combinations(range(4),k):
   t=triang(a,I);left=Counter();right=Counter()
   if k:
    for vs,n in t.items():left=addto(left,bd_simplex(vs),n)
    for (b,J),n in bd_cell(a,I):right=addto(right,triang(b,J),n)
    assert clean(left)==clean(right)
   p=Counter()
   for vs,n in t.items():p=addto(p,prism(vs),n)
   native+=1;terms+=len(t);pt+=len(p)
   if a==(0,0,0,0) and I==(0,1,2):sample=[dict(coefficient=n,vertices=[dict(source=list(x),time=t)for x,t in vs])for vs,n in p.items()]
 counts.append(dict(degree=k,native_cells=native,triangulation_terms=terms,prism_terms=pt))
r=dict(schema='Theory377ActualNativeSingularPrism-v1',counts=counts,homotopy_formula='H_s(x)=r((1-s)(x0+1/6,x0,x0,x0)+s*q(x0))',prism_coefficient='permutation sign times(−1)^i',source_maps='standard affine simplex into the addressed sourcecube, then actualH; target actualsingularsimplex map, not vertexinterpolation',shared_face_identity=True,cellular_homotopy_matrices_claimed=False,one_3cell_prism=sample,automatic_promotions=0)
(P/'native-prism-receipt-v1.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(counts))
