"""Retain only distinct gauge branches by honest finite subgroup induction."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];p=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));Q=[matrix(QQ,r['linear'])for r in p['rows']];tab=p['group_multiplication'];z=Q.index(-identity_matrix(QQ,4));A=matrix(QQ,[[0,1],[0,0]]);B=A.T;J=diagonal_matrix(QQ,[1,-1]);assert J*A*J==-A and J*B*J==-B
reps=[];seen=set()
for g in range(8):
 if g not in seen:reps.append(g);seen.update([g,tab[z][g]])
assert len(reps)==4
coeff=lambda g,j:Q[g][0,j]*A+Q[g][1,j]*B
Ds=[block_diagonal_matrix([coeff(g,j)for g in reps])for j in range(4)];lifts=[];checks=[]
for h in range(8):
 P=zero_matrix(ZZ,8)
 for a,g in enumerate(reps):
  gh=tab[g][h];b=next(b for b,r in enumerate(reps)if gh in[r,tab[z][r]]);eps=int(gh!=reps[b]);P[2*a:2*a+2,2*b:2*b+2]=J**eps
 assert P.det()in[-1,1]
 for j in range(4):assert sum((Q[h][k,j]*Ds[k]for k in range(4)),zero_matrix(QQ,8))==P*Ds[j]*P.inverse()
 lifts.append(P);checks.append(dict(group=h,lift=[list(map(int,row))for row in P],all_four_connection_squares=True))
assert all(lifts[g]*lifts[h]==lifts[tab[g][h]]for g in range(8)for h in range(8))
# The central subgroup is the entire gauge stabilizer, by six curvature-zero-pair controls.
other=[]
for g in range(8):
 w=Q[g][0,2]*Q[g][1,3]-Q[g][0,3]*Q[g][1,2]
 if g not in[0,z]:assert w!=0;other.append(dict(group=g,curvature_on_23=str(w)))
# A central character twist is another valid retained equivariance choice.
char=[(-1)**int(g in[reps[1],tab[z][reps[1]],reps[3],tab[z][reps[3]]])for g in range(8)]
# Find all exact sign characters rather than assume the representative order.
from itertools import product
chars=[v for v in product([-1,1],repeat=8)if v[0]==1 and all(v[g]*v[h]==v[tab[g][h]]for g in range(8)for h in range(8))];assert len(chars)==4
changed=[chars[0][g]*lifts[g]for g in range(8)];assert all(changed[g]*changed[h]==changed[tab[g][h]]for g in range(8)for h in range(8))
out=dict(schema='Theory429ReducedInducedConnection-v1',status='PASS',rank=8,old_rank=16,subgroup=[0,z],coset_representatives=reps,central_gauge=[list(map(int,r))for r in J],lift_rows=checks,group_product_squares=64,changed_character=list(chars[0]),curvature_hostiles=other,original_summand_retained=True,branch_minimality='Four distinct gauge classes in the pullback orbit; rank8 is minimal among direct sums retaining each rank2 orbit branch. No unrestricted minimal-rank theorem.',guard='Actual curved original-U bundle and literal affine Q8 action only. Not flat, no original arithmetic/V map, no geometric period or Floer realization. Equivariance choices and central character retained.',automatic_promotions=0)
(D/'connection-induction-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS rank8 fourgaugebranches all64products',flush=True)
