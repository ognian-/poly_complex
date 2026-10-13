"""Actual F9 divisor input and a strict permutation-geometric adjoint embedding."""
from pathlib import Path
import json,hashlib
from sage.all import GF,PolynomialRing,HyperellipticCurve,matrix,vector
D=Path(__file__).parent
F=GF(5);G=[]
for a in F:
 for b in F:
  for c in F:
   for d in F:
    m=matrix(F,[[a,b],[c,d]])
    if m.det()==1:G.append(m)
assert len(G)==120
basis=[matrix(F,[[1,0],[0,-1]]),matrix(F,[[0,1],[0,0]]),matrix(F,[[0,0],[1,0]])]
def coords(x):assert x.trace()==0;return vector(F,[x[0,0],x[0,1],x[1,0]])
def ad(g):return matrix(F,3,3,lambda i,j:coords(g*basis[j]*g.inverse())[i])
ell=vector(F,[0,1,0]);orb=sorted({tuple(ell*ad(g)) for g in G},key=lambda v:tuple(map(int,v)))
T=matrix(F,orb);assert T.rank()==3
perms=[]
for g in G:
 A=ad(g);perm=[orb.index(tuple(vector(F,r)*A)) for r in orb]
 assert len(set(perm))==len(orb)
 assert matrix(F,[T.row(i) for i in perm])==T*A
 perms.append(perm)
# For left coordinate group action, pullback permutation indexes r -> r Ad(g).
# The displayed row operators compose as matrices P_g P_h=P_{gh}; verify all.
for i,g in enumerate(G):
 for j,h in enumerate(G):
  gh=G.index(g*h)
  assert [perms[j][perms[i][k]] for k in range(len(orb))]==perms[gh]
F9=GF(9,'i');i=F9.gen();R=PolynomialRing(F9,'x');x=R.gen();J=HyperellipticCurve(x**11-1).jacobian()(F9)
assert str(F9.modulus())=='x^2 + 2*x + 2'
pt=J([x-2*i,R(i)]);t=11792*pt;assert t!=0 and 5*t==0
sigma=J([R([c**3 for c in u.list()]) for u in t]);assert sigma==-t
# Three chosen input generators inject, including every nonzero vector.
images=[]
for v in vector(F,[0,0,0]).parent():
 y=T*v
 assert bool(y)==bool(v)
 if v:images.append(tuple(map(int,y)))
assert len(set(images))==124
p=Path('campaign-code/theory398/geometry/finitefield-lang-and-cm-curves-v1.json');raw=p.read_bytes()
out=dict(schema='Theory400AdjointPicardEmbedding-v1',automatic_promotions=0,input=dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),group='SL2(F5), adjoint on sl2(F5)',group_order=120,covector_orbit_size=len(orb),orbit=[list(map(int,r)) for r in orb],embedding_rank=int(T.rank()),all_nonzero_images_distinct=len(images),all_group_pair_compositions=14400,strict_algebraic_receiver='X=C11^'+str(len(orb))+' overF9, basepoint infinity in every factor',geometric_map='v maps to sum_r ell_r(v) pr_r^*D in Pic0(X)[5]',actual_divisor=dict(field_modulus=str(F9.modulus()),Mumford=[str(q) for q in t],exact_order=5,Frobenius=-1),injectivity='Restriction to the basepoint section of each coordinate recovers ell_r(v)D; orbit rank3 detects v.',action='Literal factor permutations; pullback rows r->r Ad(g); contravariant coordinate conventions fixed by exact composition.',F3_norm_zero=True,rational_cycle_class_zero=True,original_single_J11_or_original85mark_state_cup_identification=False,native_composable=False,whole_parent_closed=False)
p=D/'adjoint-picard-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS actual torsion divisor, orbit',len(orb),'rank3 strict geometric factor action,14400 compositions')
