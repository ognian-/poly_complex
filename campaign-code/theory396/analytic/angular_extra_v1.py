"""Independent extra angular directions, preserving the actual pinching reference."""
from sage.all import QQ,AA,RealIntervalField,matrix
from pathlib import Path
import json,itertools,math
D=Path(__file__).parent;R=RealIntervalField(180)
sig=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]);x=[QQ(209024142080186)/10**16,QQ(243762201222295)/10**16,QQ(304703436195960)/10**16];V=matrix(QQ,[[0,x[0],x[1]],[x[0],0,x[2]],[x[1],x[2],0]]);A=sig+V;es=A.change_ring(AA).eigenvalues();Id=matrix.identity(AA,3);Ps=[]
for la in es:
 P=Id
 for eta in es:
  if eta!=la:P=P*(A.change_ring(AA)-eta*Id)/(la-eta)
 Ps.append(P.change_ring(R))
logs=[R(e).log()for e in es];L=sum((logs[i]*Ps[i]for i in range(3)),matrix(R,3,3));logsigma=matrix.diagonal(R,[R(z).log()for z in sig.diagonal()]);Lrel=L-logsigma;entropy=(A.change_ring(R)*Lrel).trace();I=(V.change_ring(R)*Lrel).trace()
def DL(H):return sum((((1/R(es[i]))if i==j else(logs[i]-logs[j])/(R(es[i])-R(es[j])))*Ps[i]*H*Ps[j]for i,j in itertools.product(range(3),repeat=2)),matrix(R,3,3))
# Reference-preserving imaginary perturbation i(E12-E21): imaginaryfirstderivatives vanish.
# Represent iK; secondderivatives carry minusK-products.
K=matrix(R,[[0,1,0],[-1,0,0],[0,0,0]])
def dd2(i,j,k):
 ids=[i,j,k]
 if len(set(ids))==1:return -1/(2*R(es[i])**2)
 if len(set(ids))==2:
  a=next(z for z in set(ids)if ids.count(z)==2);b=next(z for z in set(ids)if ids.count(z)==1);t=R(es[b])-R(es[a]);return(logs[b]-logs[a]-t/R(es[a]))/t**2
 return sum(logs[z]/math.prod(R(es[z])-R(es[y])for y in ids if y!=z)for z in ids)
D2=-(K*DL(K)).trace();DD=-2*sum((dd2(a,b,c)*Ps[a]*K*Ps[b]*K*Ps[c]for a,b,c in itertools.product(range(3),repeat=3)),matrix(R,3,3));I2=2*D2+(V.change_ring(R)*DD).trace();ratio2=(I2*entropy-I*D2)/entropy**2
# Changing diagonal changes E rho, so compute correct moving-reference derivative.
rows=[]
for H0 in [matrix.diagonal(QQ,[1,-1,0]),matrix.diagonal(QQ,[0,1,-1])]:
 H=H0.change_ring(R);Dls=matrix.diagonal(R,[H[i,i]/R(sig[i,i])for i in range(3)]);dD=(H*Lrel).trace();dI=(V.change_ring(R)*(DL(H)-Dls)).trace();grad=(dI*entropy-I*dD)/entropy**2
 rows.append({'diagonal_direction':list(map(str,H0.diagonal())),'moving_reference_ratio_gradient':[str(grad.lower().exact_rational()),str(grad.upper().exact_rational())]})
def enc(v):v=R(v);return[str(v.lower().exact_rational()),str(v.upper().exact_rational())]
out={'schema':'Theory396ExtraAngularDirections-v1','tests':[9,45],'reference_preserving_imaginary_direction':'i(E12-E21)','center_second_ratio_derivative':enc(ratio2),'positive_center':ratio2.lower()>0,'authority_guard':'Only the rationalcenter derivative iscertifiedhere; movingthefull395stationarycube andactualeps*g requires explicitcontinuitybounds below.','diagonal_rows':rows,'diagonal_reference_guard':'DiagonalvariationusesE(rho)=sigma+tH andY=offdiagV. Holdingoldsigmawouldmeasureadifferententropy. This createsanewreferencefamily, notafixedreferencecounterexample.','base_ratio':enc(I/entropy),'automatic_promotions':0,'native_composition':False}
(D/'extra-angular-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('imagsecond',ratio2,'diaggrad',rows)
