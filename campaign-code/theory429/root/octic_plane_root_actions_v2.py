"""Actual algebraic root-cover monodromy on moving plane cycle classes."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
inp=ROOT/'campaign-code/theory429/geometry/octic-moving-planes-output-v1.json';data=json.loads(inp.read_bytes())
labels=list(product(range(8),repeat=3));idx={x:i for i,x in enumerate(labels)}
G=matrix(QQ,512,512,lambda i,j:(1-(-7)**sum(a==b for a,b in zip(labels[i],labels[j])))//8)
W=zero_matrix(QQ,6,512)
for k,row in enumerate(data['basis']):
 for a in row['plane_weights']:W[k,a['index']]=QQ(a['coefficient'])
def perm(e,f,mode):
 # e=(rotation by i power, inversion exponent) on r; f similarly on q.
 def a(k,g):
  if mode=='fiber-automorphism':return (k+2*g[0])%8 if g[1]==0 else (-k-1+2*g[0])%8
  z=k
  if g[1]:z=(z-1)%8 if z%2==0 else (z+1)%8
  return (z+2*g[0])%8 if z%2==0 else (z-2*g[0])%8
 return [idx[(a(x,e),a(y,f),z)] for x,y,z in labels]
ds=list(product(range(4),range(2)))
def move(M,p):
 out=zero_matrix(QQ,M.nrows(),512)
 for i,k in enumerate(p):out.set_column(k,M.column(i))
 return out
results=[]
for mode in ['fiber-automorphism','parameter-monodromy']:
 orbit=[];acted=[]
 for e,f in product(ds,repeat=2):
  p=perm(e,f,mode)
  assert len(set(p))==512
  assert G.matrix_from_rows_and_columns(p,p)==G
  ww=move(W,p);orbit.extend(ww.rows());acted.append(dict(first=list(e),second=list(f)))
 O=matrix(QQ,orbit);V=O*G;rank=V.rank();B=V.row_space().basis_matrix()
 gens=[]
 for e,f in [((1,0),(0,0)),((0,1),(0,0)),((0,0),(1,0)),((0,0),(0,1))]:
  p=perm(e,f,mode);C=move(B,p);A=B.solve_left(C)
  assert A*B==C
  gens.append(dict(first=list(e),second=list(f),matrix=[[str(x)for x in r]for r in A.rows()]))
 assert matrix(QQ,gens[0]['matrix'])**4==identity_matrix(QQ,rank)
 assert matrix(QQ,gens[1]['matrix'])**2==identity_matrix(QQ,rank)
 results.append(dict(mode=mode,rank=int(rank),generators=gens,closure_basis_pairings=[[str(x)for x in r]for r in B.rows()]))
# Left and right actions commute on the eight roots, hence on planes.
for e in ds:
 for f in ds:
  p=perm(e,(0,0),'fiber-automorphism');q=perm(f,(0,0),'parameter-monodromy')
  assert [p[q[i]] for i in range(512)]==[q[p[i]] for i in range(512)]
out=dict(schema='Theory429OcticPlaneRootActions-v2',status='PASS-PENDING-INDEPENDENT-REVIEW',input=dict(path=str(inp.relative_to(ROOT)),sha256=hashlib.sha256(inp.read_bytes()).hexdigest()),
 cover='s=−r^4−r^(−4), t=−q^4−q^(−4); r->i*r,r->1/r and independently q; eta constant',
 complex_base='(C minus {−2,2})² with roots nonzero and locally marked at0',
 exact_group='D4 x D4, order64',original_six_class_rank=6,actions=results,
 all64_preserve_exact_geometric_intersection=True,left_and_right_actions_commute=True,
 distinction='This is the genuine moving-plane local system. It is not an original24/Pham basis or the whole primitive H4 monodromy.',
 guards=['Fiber coordinate automorphisms act on root labels on the left. Root-field Galois/parameter monodromy acts on the right; these are separately computed. A chosen based loop requires a path-to-permutation convention.','Basis is rational row-echelon coordinates of pairings with all512planes, not a saturated integral H4 basis.','The full arbitrary octic parameter space has larger monodromy; only this two-parameter family is addressed.'],automatic_promotions=0,root_adjudicated=False)
(D/'octic-plane-root-actions-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],ranks=[(x['mode'],x['rank'])for x in results],group=64)))
