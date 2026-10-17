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
def perm(e,f):
 # e=(rotation by i power, inversion exponent) on r; f similarly on q.
 def a(k,g):return (k+2*g[0])%8 if g[1]==0 else (-k-1+2*g[0])%8
 return [idx[(a(x,e),a(y,f),z)] for x,y,z in labels]
ds=list(product(range(4),range(2)))
def move(M,p):
 out=zero_matrix(QQ,M.nrows(),512)
 for i,k in enumerate(p):out.set_column(k,M.column(i))
 return out
orbit=[];acted=[]
for e,f in product(ds,repeat=2):
 p=perm(e,f)
 assert len(set(p))==512
 assert G.matrix_from_rows_and_columns(p,p)==G
 ww=move(W,p);orbit.extend(ww.rows());acted.append(dict(first=list(e),second=list(f)))
O=matrix(QQ,orbit);V=O*G;rank=V.rank();B=V.row_space().basis_matrix()
gens=[]
for e,f in [((1,0),(0,0)),((0,1),(0,0)),((0,0),(1,0)),((0,0),(0,1))]:
 p=perm(e,f);C=move(B,p);A=B.solve_left(C)
 assert A*B==C
 gens.append(dict(first=list(e),second=list(f),matrix=[[str(x)for x in r]for r in A.rows()]))
assert matrix(QQ,gens[0]['matrix'])**4==identity_matrix(QQ,rank)
assert matrix(QQ,gens[1]['matrix'])**2==identity_matrix(QQ,rank)
out=dict(schema='Theory429OcticPlaneRootMonodromy-v1',status='PASS-PENDING-INDEPENDENT-REVIEW',input=dict(path=str(inp.relative_to(ROOT)),sha256=hashlib.sha256(inp.read_bytes()).hexdigest()),
 cover='s=−r^4−r^(−4), t=−q^4−q^(−4); r->i*r,r->1/r and independently q; eta constant',
 complex_base='(C minus {−2,2})² with roots nonzero and locally marked at0',
 exact_group='D4 x D4, order64',original_six_class_rank=6,monodromy_closed_class_rank=int(rank),
 all64_preserve_exact_geometric_intersection=True,generators=gens,
 closure_basis_pairings=[[str(x)for x in r]for r in B.rows()],
 distinction='This is the genuine moving-plane local system. It is not an original24/Pham basis or the whole primitive H4 monodromy.',
 guards=['The two displayed involutions generate algebraic root-cover deck transformations; a chosen based loop requires a separate path-to-permutation convention.','Basis is rational row-echelon coordinates of pairings with all512planes, not a saturated integral H4 basis.','The full arbitrary octic parameter space has larger monodromy; only this two-parameter family is addressed.'],automatic_promotions=0,root_adjudicated=False)
(D/'octic-plane-monodromy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],rank=rank,group=64)))
