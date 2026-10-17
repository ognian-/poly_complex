"""Literal integral Q8 splitting of the retained original rank-84 action."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
p=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));vs=list(product(range(3),repeat=4));rows=p['rows'];Q=[matrix(ZZ,r['linear'])for r in rows];C=[matrix(ZZ,r['compact'])for r in rows];B=[matrix(ZZ,r['residue_extension'])for r in rows];F=[matrix(ZZ,r['full84'])for r in rows];perms=[r['puncture_permutation']for r in rows];P=[f[4:,4:]for f in F];orbits=[];seen={0}
for j in range(1,81):
 if j not in seen:
  orb=[perm[j]for perm in perms];assert len(set(orb))==8;orbits.append(orb);seen.update(orb)
assert len(orbits)==10 and len(seen)==81
out=[]
for choice in [0,3]:
 reps=[orb[choice]for orb in orbits];K=zero_matrix(ZZ,80,4)
 for rep in reps:
  for g in range(8):
   j=perms[g][rep];K[j-1]=B[g].row(j-1)*C[g].inverse()
 S=block_matrix([[identity_matrix(ZZ,4),zero_matrix(ZZ,4,80)],[K,identity_matrix(ZZ,80)]]);Sinv=block_matrix([[identity_matrix(ZZ,4),zero_matrix(ZZ,4,80)],[-K,identity_matrix(ZZ,80)]]);assert S*Sinv==1 and S.det()==1
 for g in range(8):assert B[g]+P[g]*K==K*C[g] and Sinv*F[g]*S==block_diagonal_matrix(C[g],P[g])
 # A compact cohomology product annihilates puncture spheres, hence the dual
 # projection to compact degree3 remains unchanged under this shear.
 projection=block_matrix([[identity_matrix(ZZ,4),zero_matrix(ZZ,4,80)]]);assert projection*S==projection
 out.append(dict(choice=choice,orbit_representatives=reps,section_shear=[list(map(int,r))for r in K],unimodular=True,all_eight_equivariance_squares=True,compact_projection_unchanged=True))
K0=matrix(ZZ,out[0]['section_shear']);K1=matrix(ZZ,out[1]['section_shear']);delta=K1-K0;assert delta!=0 and all(P[g]*delta==delta*C[g]for g in range(8))
Kavg=sum((B[g]*C[g].inverse()for g in range(8)),zero_matrix(QQ,80,4))/8
# A hostile zero shear fails on the actual recorded matrices.
hostile=[i for i in range(8)if B[i]!=0];assert len(hostile)==7
ans=dict(schema='Theory429OriginalQ8IntegralSplitting-v1',status='PASS',receiver='Original H3(U,Z), compact hyperplanes and 80 puncture spheres, declared centered affine Q8 action',orbits=orbits,residue_module='Z[Q8]^10',rows=out,choice_difference_nonzero_entries=len(delta.dict()),average_section_denominator=int(Kavg.denominator()),hostile_zero_shear_fails=hostile,original_basis_matrices_retained=True,guard='An explicit integral Q8-module splitting with retained orbit representatives. Not a canonical, mixed-Hodge, geometric cycle, cup-diagonal, metric-isometric or original arithmetic/V splitting.',automatic_promotions=0)
(D/'q8-splitting-output-v1.json').write_text(json.dumps(ans,indent=2,default=int)+'\n');print('PASS tenregularorbits choices2 average denominator',Kavg.denominator(),'difference',len(delta.dict()),flush=True)
