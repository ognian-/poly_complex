"""Actual global curved original-U connection, Q8 obstruction and induced repair."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];p=json.load(open(D/'affine-q8-full-output-v1.json'));qs=[matrix(QQ,z['linear'])for z in p['rows']];table=p['group_multiplication'];A=matrix(QQ,[[0,1],[0,0]]);B=A.T;J=A*B-B*A
# alpha=A dx0+B dx1 is a global connection on a trivial real rank2 bundle overU.
def coeff(Q):return [Q[0,j]*A+Q[1,j]*B for j in range(4)]
blocks=[coeff(Q)for Q in qs];failure=[]
for g,Q in enumerate(qs):
 omega=(Q[0,2]*Q[1,3]-Q[0,3]*Q[1,2])*J
 if omega:failure.append(dict(group=g,zero_original_pair=[2,3],pulled_curvature=[list(map(str,r))for r in omega]))
assert failure
# Induced rank16: all eight pullbacks, right regular permutation records every branch.
Ds=[block_diagonal_matrix([blocks[g][j]for g in range(8)])for j in range(4)];checks=[]
for h,Q in enumerate(qs):
 # h*alpha_g=alpha_(g h). Permutation conjugation identifies directsum.
 P=matrix.zero(QQ,16)
 for g in range(8):
  gh=table[g][h]
  for a in range(2):P[2*g+a,2*gh+a]=1
 assert P.det()in[-1,1]
 for j in range(4):
  pulled=sum((Q[k,j]*Ds[k]for k in range(4)),zero_matrix(QQ,16));assert pulled==P*Ds[j]*P.T
 checks.append(dict(group=h,all4_global_connection_squares=True,permutation_matrix=[list(map(int,r))for r in P]))
# A loop inoriginalaxes has nilpotent exponential factors, which are exact.
rows=[]
for a,b in [(QQ(1)/12,QQ(1)/18),(QQ(1)/24,QQ(1)/30)]:
 H=(1+a*A)*(1+b*B)*(1-a*A)*(1-b*B);assert H.det()==1 and H!=1
 rows.append(dict(a=str(a),b=str(b),original_holonomy=[list(map(str,r))for r in H],original_periods_zero=True,trace=str(H.trace())))
out=dict(schema='Theory428ActualInducedConnection-v1',status='PASS',connection='Globalalpha=E12 dx0+E21 dx1 ontrivial rank2realbundle overactualU; beta=P*alpha onT8 andF_c*beta=alpha.',actual_Q8_gauge_obstruction=failure,obstruction_proof='Gauge equivalence conjugates curvature pointwise. Originalcurvature onthepair(partial2,partial3)iszero; displayedpullbackcurvatureisnonzero. No rank2gauge transformation canidentifytheseconnections forthoseQ8elements.',induced_repair='E=directsum_g f_g*R2 withconnection directsum_g f_g*alpha; rank16. Rightregularpermutation givesliteralQ8equivariance and preserves distinguishedoriginalsummand asretainedchoice, not fixed equivariantsummand.',all8_induced_squares=checks,changed_exact_loops=rows,guard='A newactualglobalconnection andinducedbundle, not originalV/arithmeticconnection, flattransport, Floercategory or geometricC49/deRham comparison. Forgettingseven summands losesQ8equivariance; forgettingcurvature losesorderedholonomy.',source='2609.23831v1 thinversusflattransport andconnectionpullback, nowadapted toactualglobalU/Q8action rather thanlocalrectanglealone.',automatic_promotions=0)
(D/'connection-transport-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Q8curvatureobstruction',len(failure),'rank16equivariantrepair',flush=True)
