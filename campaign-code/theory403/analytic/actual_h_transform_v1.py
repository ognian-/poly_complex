"""Actual existing two-state killed kernel: h, state, closed domain and reference.
The original PB generator is a different operator on infinite paths.
"""
from sage.all import QQ, NumberField, PolynomialRing, AA, matrix, vector, identity_matrix
from pathlib import Path
import json
D=Path(__file__).parent;K=NumberField(PolynomialRing(QQ,'x').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
nu=vector(K,[QQ(9)/19,QQ(10)/19]);one=vector(K,[1,1]);lam=(67+r)/150;other=(67-r)/150
J=(Q-other*identity_matrix(K,2))/(lam-other);h=J*one
assert all(AA(x)>0 for x in h) and Q*h==lam*h
P=matrix(K,2,2,lambda i,j:Q[i,j]*h[j]/(lam*h[i]));assert P*one==one
norm2=sum(nu[i]*h[i]**2 for i in range(2));pi=vector(K,[nu[i]*h[i]**2/norm2 for i in range(2)])
assert pi*P==pi
H=matrix.diagonal(K,h);L=identity_matrix(K,2)-Q;LH=H.inverse()*(L-(1-lam)*identity_matrix(K,2))*H
assert LH==lam*(identity_matrix(K,2)-P)
Enu=matrix(K,2,2,lambda i,j:nu[j]);Epi=matrix(K,2,2,lambda i,j:pi[j]);Eh=matrix(K,2,2,lambda i,j:h[i]*nu[j]*h[j]/norm2)
assert Eh*H==H*Epi
defect=Enu*H-H*Epi;assert defect!=0 and defect.rank()==2
assert matrix.diagonal(K,nu)*Q==(matrix.diagonal(K,nu)*Q).transpose()
out=dict(schema='Theory403ActualKilledKernelGroundStateTransform-v1',
 Q=[[str(v)for v in row]for row in Q.rows()],reversible_reference=list(map(str,nu)),lambda_Perron=str(lam),positive_h=list(map(str,h)),
 actual_Doob_P=[[str(v)for v in row]for row in P.rows()],stationary_state=list(map(str,pi)),
 generator='H^-1[(I-Q)-(1-lambda)I]H=lambda(I-P); omittinglambda changes the physical continuous-time clock.',
 closed_domain='Both original finite weighted Hilbert spaces have full two-dimensional domain; the operators are bounded selfadjoint in their own displayed reversible states. This supplies a genuine finite source h-transform, not the infinite PB domain.',
 expectation_square='Ground-state projection Eh onto span(h) satisfies Eh H=H Epi. The old constant expectation Enu instead has rank2 defect Enu H-H Epi.',
 exact_expectation_defect=[[str(v)for v in row]for row in defect.rows()],
 normalization='U=H/sqrt(nu(h²)) is unitary L2(pi)->L2(nu), but U1=h/sqrt(nu(h²)), not1. Ground-state expectation and normalized algebra-state conditional expectation must not be conflated.',
 source='Actual Q from398/earlier; Q-process2609.22499 source mechanism now executed with actualh,lambda,state,domain and expectation comparison.',
 original_target_guard='The canonical Cantor PB cylinder generator, original H/E81 normal algebra map and Work2 physical clock are still different receivers. The exact M6/M81 channel or new ancillary retract must be compared with this actual state before composition.',
 automatic_promotions=0,native_ports=0)
(D/'actual-h-transform-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Actual positiveh, shifted-clock generator, reversible state and rank2 expectation defect')
