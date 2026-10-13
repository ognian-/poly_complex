"""Interval Newton inclusion with resolvent derivative bounds on the true angular family."""
from sage.all import QQ,AA,RealIntervalField,matrix
from pathlib import Path
import json,itertools
Dpath=Path(__file__).parent;R=RealIntervalField(200);sig=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]);Hs=[]
for i,j in [(0,1),(0,2),(1,2)]:
 H=matrix(QQ,3,3);H[i,j]=H[j,i]=1;Hs.append(H)
x=[QQ(209024142080186)/10**16,QQ(243762201222295)/10**16,QQ(304703436195960)/10**16];V=sum((a*H for a,H in zip(x,Hs)),matrix(QQ,3,3));A=sig+V;es=A.change_ring(AA).eigenvalues();Id=matrix.identity(AA,3);Ps=[]
for la in es:
 P=Id
 for eta in es:
  if eta!=la:P=P*(A.change_ring(AA)-eta*Id)/(la-eta)
 Ps.append(P.change_ring(R))
Ls=[R(a).log()for a in es];L=sum((a*P for a,P in zip(Ls,Ps)),matrix(R,3,3))-matrix.diagonal(R,[R(t).log()for t in sig.diagonal()]);Vr=V.change_ring(R);H=[h.change_ring(R)for h in Hs]
def dd1(i,j):return 1/R(es[i])if i==j else(Ls[i]-Ls[j])/(R(es[i])-R(es[j]))
def dd2(i,j,k):
 inds=[i,j,k]
 if len(set(inds))==1:return -1/(2*R(es[i])**2)
 if len(set(inds))==2:
  a=next(z for z in set(inds)if inds.count(z)==2);b=next(z for z in set(inds)if inds.count(z)==1);t=R(es[b])-R(es[a]);return (Ls[b]-Ls[a]-t/R(es[a]))/t**2
 return sum(Ls[z]/math.prod(R(es[z])-R(es[y])for y in inds if y!=z)for z in inds)
import math
DL=[sum((dd1(i,j)*Ps[i]*h*Ps[j]for i in range(3)for j in range(3)),matrix(R,3,3))for h in H]
D=(A.change_ring(R)*L).trace();I=(Vr*L).trace();D1=[(h*L).trace()for h in H];I1=[D1[i]+(Vr*DL[i]).trace()for i in range(3)];D2=matrix(R,3,3,lambda i,j:(H[i]*DL[j]).trace());I2=matrix(R,3,3)
for i,j in itertools.product(range(3),repeat=2):
 DD=sum((dd2(a,b,c)*(Ps[a]*H[i]*Ps[b]*H[j]*Ps[c]+Ps[a]*H[j]*Ps[b]*H[i]*Ps[c])for a,b,c in itertools.product(range(3),repeat=3)),matrix(R,3,3));I2[i,j]=2*D2[i,j]+(Vr*DD).trace()
G=matrix(R,3,1,[I1[i]*D-I*D1[i]for i in range(3)]);J=matrix(R,3,3,lambda i,j:I2[i,j]*D+I1[i]*D1[j]-I1[j]*D1[i]-I*D2[i,j]);C=matrix(QQ,3,3,[t.center().exact_rational()for t in J.list()]).inverse().change_ring(R)
# Bound all state perturbations: three box coordinates plus fixed true eps*gE12.
radius=QQ(1)/10**7;eps=QQ(1)/10**12;m=QQ(1)/50;v=QQ(1)/10
assert min(es)-3*radius-eps>m and max(sum(abs(t)for t in row)for row in V.rows())+3*radius+eps<v
# Actual D1 bounds from center plus Lipschitz; same for I1 etc over box and g.
d1=max(abs(t).upper()for t in D1)+3*(3*radius+eps)/m
ib=abs(I).upper()+3*(3*radius+eps)*(10+v/m)+6*eps*10
db=abs(D).upper()+3*(3*radius+eps)*10
i1=max(abs(t).upper()for t in I1)+ (6/m+3*v/m**2)*(3*radius+eps)+6*eps/m
d2=3/m;d3=3/m**2;i2=6/m+3*v/m**2;i3=9/m**2+6*v/m**3
B3=i3*db+3*i2*d1+3*i1*d2+ib*d3
# G perturbation at center from epsilon g, Bg: ||state shift||<=eps,
# ||normalized generator shift||<=3eps and direction derivative generator remains Hi.
eD=3*eps*10;eI=9*eps*10+3*v*eps/m;ed1=3*eps/m;ei1=12*eps/m+3*v*eps/m**2
errG=max(abs(t).upper()for t in I1)*eD+ei1*(abs(D).upper()+eD)+abs(I).upper()*ed1+eI*(max(abs(t).upper()for t in D1)+ed1)
# Derivative of nonconstant G: conservative derivative of preceding eG bounds,
# using actual derivative norm1, D2<=3/m, I2<=6/m+3v/m².
ed2=3*eps/m**2;ei2=15*eps/m**2+6*v*eps/m**3
errJ=ei2*(db+eD)+i2*eD+2*(ei1*(d1+ed1)+i1*ed1)+eI*(d2+ed2)+ib*ed2
Jerr=3*radius*B3+errJ
Cn=max(sum(abs(t).upper()for t in row)for row in C.rows());res=max(abs(t).upper()for t in(C*G).list())+Cn*errG
IdR=matrix.identity(R,3);base=max(sum(abs(t).upper()for t in row)for row in(IdR-C*J).rows());contraction=base+3*Cn*Jerr
ok=res+contraction*radius<radius
Jbox=J.apply_map(lambda t:t+R(-Jerr,Jerr));positive=all(Jbox[:k,:k].det().lower()>0 for k in [1,2,3])
ratio_box=(I+R(-3*radius*i1-eI,3*radius*i1+eI))/(D+R(-3*radius*d1-eD,3*radius*d1+eD))
print('m',m,'Gerr',errG,'Cnorm',Cn,'B3',B3,'Jerr',Jerr,'res',res,'contr',contraction,'ok',ok,flush=True)
def enc(t):t=R(t);return[str(t.lower().exact_rational()),str(t.upper().exact_rational())]
out={'schema':'Theory395FullAngularStationary-v1','tests':[9],'center':list(map(str,x)),'radius':str(radius),'fixed_nonconstant_epsilon':str(eps),'reference':['1/18','1/9','1/6'],'base_ratio':enc(I/D),'full_stationary_ratio_interval':enc(ratio_box),'strict_local_minimum':bool(positive and ok),'G_center':[enc(t)for t in G.list()],'J_center':[[enc(t)for t in row]for row in J.rows()],'preconditioner':[[enc(t)for t in row]for row in C.rows()],'spectral_floor':str(m),'third_derivative_bound':enc(B3),'nonconstant_G_error':enc(errG),'nonconstant_J_error':enc(errJ),'preconditioned_residual_bound':enc(res),'contraction_bound':enc(contraction),'self_mapping_bound':enc(res+contraction*radius),'interval_newton_certified':bool(ok),'actual_g':'(1+B)^-1((cos u1-mu cos u1)/2), B=Psi(A+2973/200)-Psi(2973/200), ||g||<=1,||Bg||<=2','claim':'Unique zero in the declared cube if inclusion and contraction pass; full actual integrated three-amplitude gradient, not merely radial stationarity. No global optimality or map to finite entangled receiver.','automatic_promotions':0,'native_composition':False}
(Dpath/'angular-certificate-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
