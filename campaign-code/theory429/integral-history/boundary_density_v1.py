"""Exact moving-boundary Radon--Nikodym coefficients for actual original generators."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent
I=identity_matrix(QQ,3);g=diagonal_matrix(QQ,[2,1,1]);h=matrix(QQ,[[1,1,0],[0,1,0],[0,0,1]]);l=h.T

def primitive(v):
 a=min(z.valuation(2)for z in v if z);return v*QQ(2)**(-a)
def density(A,v):
 v=primitive(v);z=A.inverse()*v;k=min(t.valuation(2)for t in z if t);return QQ(2)**(-A.inverse().det().valuation(2)+3*k)
rows=[]
for n in range(1,6):
 q=2**n;points=[]
 for first in range(3):
  choices=[range(0,q,2)if j<first else[1]if j==first else range(q)for j in range(3)]
  points.extend(vector(QQ,v)for v in product(*choices))
 vals=[density(g**n,v)for v in points];assert sum(vals)==len(points);A=[k for k,v in enumerate(points)if v[0]==0];mass=QQ(len(A))/len(points);pushed=sum(vals[k]for k in A)/len(points);assert mass==QQ(6)/(7*2**n) and pushed==QQ(6)/7
 rows.append(dict(n=n,projective_modulus=q,cells=len(points),density_distribution=[[str(x),vals.count(x)]for x in sorted(set(vals))],integral_density='1',concentration_event='primitive v0=0 mod2^n',reference_mass=str(mass),pushed_mass=str(pushed)))
matrices=[g,h,l,g.inverse(),h.inverse(),l.inverse()];points=[vector(QQ,v)for v in product(range(3),repeat=3)if any(v)];count=0
for A in matrices:
 for B in matrices:
  for v in points:assert density(A*B,v)==density(A,v)*density(B,A.inverse()*v);count+=1
# Nonconstant density disproves unweighted same-reference unitarity for g.
assert density(g,vector(QQ,[1,0,0]))==QQ(1)/4 and density(g,vector(QQ,[0,1,0]))==2
out=dict(schema='Theory429OriginalBoundaryDensity-v1',status='PASS',receiver='P2(Q2), GL3(Z2)-invariant probability, actual g/h/l matrices and moving lattice vertices',formula='D_A([v])=|det A^-1|_2 / ||A^-1 v||_2^3 for primitive v',finite_level_rows=rows,exact_cocycle_checks=count,unitary_operator='U_A f([v])=sqrt(D_A([v])) f([A^-1 v])',normality_obstruction='A_n has reference measure6/(7*2^n) but (g^n_*mu)(A_n)=6/7, so these densities are not uniformly integrable.',guard='Actual boundary quasi-regular representation. Not the separate suspended373 operator/core, original PF state, graph Cstar identity, normal invariant limiting state or physical clock.',automatic_promotions=0);(D/'boundary-density-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS boundary densities5levels cocycle',count,flush=True)
