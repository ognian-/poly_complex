"""Exact iterated integrals on genuinely curved original-U rank8 paths."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
old=json.load(open(R/'campaign-code/theory429/integral-history/connection-induction-output-v1.json'));q8=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));Q=[matrix(QQ,r['linear'])for r in q8['rows']];reps=old['coset_representatives'];A=matrix(QQ,[[0,1],[0,0]]);B=A.T;Ds=[block_diagonal_matrix([Q[g][0,j]*A+Q[g][1,j]*B for g in reps])for j in range(4)];lifts=[matrix(QQ,r['lift'])for r in old['lift_rows']];P=PolynomialRing(QQ,'t');t=P.gen();N=8;I=identity_matrix(QQ,8);Z=zero_matrix(QQ,8)
def coeff(M0,M1):
 prev=identity_matrix(P,8);out=[I]
 for k in range(1,N+1):
  f=(M0.change_ring(P)+t*M1.change_ring(P))*prev;prev=matrix(P,8,8,lambda i,j:f[i,j].integral(t));out.append(matrix(QQ,8,8,lambda i,j:prev[i,j](1)))
 return out
rows=[]
for a,b in [(QQ(1)/17,QQ(1)/19),(QQ(2)/23,-QQ(1)/29),(QQ(1)/31,QQ(2)/37)]:
 M0=a*Ds[0];M1=2*b*Ds[1];full=coeff(M0,M1);straight=coeff(M0+M1/2,Z);area_defect=a*b*(Ds[1]*Ds[0]-Ds[0]*Ds[1])/6;assert full[2]-straight[2]==area_defect and area_defect!=0
 left=coeff(M0/2,M1/4);right=coeff(M0/2+M1/4,M1/4)
 for k in range(N+1):assert sum((right[j]*left[k-j]for j in range(k+1)),Z)==full[k]
 for g,L in enumerate(lifts):
  mapped=coeff(L*M0*L.inverse(),L*M1*L.inverse());assert all(mapped[k]==L*full[k]*L.inverse()for k in range(N+1))
 Ltot=max(sum(abs(x)for x in row)for row in M0.rows())+max(sum(abs(x)for x in row)for row in M1.rows())/2;tail=QQ(3)**ceil(Ltot)*Ltot**9/factorial(9)
 rows.append(dict(a=str(a),b=str(b),path='(a*t,b*t^2,0,0),0<=t<=1; inside actual puncture-free coordinate neighborhood',coefficients=[[[str(x)for x in row]for row in V]for V in full],same_endpoint_straight_order2_defect=[[str(x)for x in row]for row in area_defect],all8_gauge_squares=True,all9_subdivision_coefficients=True,integrated_operator_norm_bound=str(Ltot),degree8_error_bound=str(tail)))
 print('path',a,b,flush=True)
out=dict(schema='Theory431OriginalCurvedPathTransport-v1',status='PASS',rows=rows,source='1607.03654v2 Theorem1.3 iterated integrals, extended by an explicit receiver-local matrix ODE recursion',proof='V0=I and Vk(t)=integral_0^t M(s)V_(k-1)(s)ds. Picard iteration gives the exact homogeneous series; integrated operator norm L bounds ||Vk||<=L^k/k!. Ordered convolution proves subdivision. Gauge conjugacy follows termwise. Error<=3^ceil(L)L^9/9!.',remaining='Operator-norm estimate is separately proved; source23831 whole-fibre supremum metric remains infinite, so no direct general-sewing invocation. No flat pi1, original V/Floer/period/PF or physical-clock map.',automatic_promotions=0)
(D/'curved-path-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
