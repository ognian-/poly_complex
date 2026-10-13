from sage.all import QQ,AA,RealIntervalField,matrix
from pathlib import Path
import json,itertools,math
Dpath=Path(__file__).parent;R=RealIntervalField(220);sig=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]);xs=[QQ(209024142080186)/10**16,QQ(243762201222295)/10**16,QQ(304703436195960)/10**16];pairs=[(0,1),(0,2),(1,2)];Hs=[];Ks=[]
for i,j in pairs:
 H=matrix(QQ,3);K=matrix(QQ,3);H[i,j]=H[j,i]=1;K[i,j]=1;K[j,i]=-1;Hs.append(H);Ks.append(K)
V=sum((x*H for x,H in zip(xs,Hs)),matrix(QQ,3));A=sig+V;es=A.change_ring(AA).eigenvalues();Id=matrix.identity(AA,3);Ps=[]
for lam in es:
 pp=Id
 for eta in es:
  if eta!=lam:pp=pp*(A.change_ring(AA)-eta*Id)/(lam-eta)
 Ps.append(pp.change_ring(R))
logs=[R(e).log()for e in es];L=sum((logs[i]*Ps[i]for i in range(3)),matrix(R,3))-matrix.diagonal(R,[R(z).log()for z in sig.diagonal()]);Ent=(A.change_ring(R)*L).trace();I=(V.change_ring(R)*L).trace()
def dl(H):return sum((((1/R(es[i]))if i==j else(logs[i]-logs[j])/(R(es[i])-R(es[j])))*Ps[i]*H*Ps[j]for i,j in itertools.product(range(3),repeat=2)),matrix(R,3))
def dd(i,j,k):
 ids=[i,j,k]
 if len(set(ids))==1:return -1/(2*R(es[i])**2)
 if len(set(ids))==2:
  a=next(z for z in set(ids)if ids.count(z)==2);b=next(z for z in set(ids)if ids.count(z)==1);t=R(es[b])-R(es[a]);return(logs[b]-logs[a]-t/R(es[a]))/t**2
 return sum(logs[z]/math.prod(R(es[z])-R(es[y])for y in ids if y!=z)for z in ids)
def d2(H,K):return sum((dd(i,j,k)*(Ps[i]*H*Ps[j]*K*Ps[k]+Ps[i]*K*Ps[j]*H*Ps[k])for i,j,k in itertools.product(range(3),repeat=3)),matrix(R,3))
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
H,K=Hs[0],Ks[0];qH=(H*dl(H)).trace();qK=-(K*dl(K)).trace();vH=(V*d2(H,H)).trace();vK=-(V*d2(K,K)).trace();diff=qK-qH;Cb=2*diff/Ent;Cm=((2-I/Ent)*diff+vK-vH)/Ent
# Actual spatial diagonal phase on constant positive matrix; use Hdiag(0,1,0).
T=matrix.diagonal(QQ,[0,1,0]);C=T*A-A*T;LC=T*L-L*T;cost=-(C*LC).trace();assert cost.lower()>0

# New full amplitude-cube and relative-epsilon remainder, after retainingeta=g+Bg/lambda.
r=QQ(1)/10**7;eps=QQ(1)/10**12;e=3*r;m=QQ(1)/25;v=QQ(3)/50;ell=QQ(2)
assert min(es)-e-eps>m
# Each trace is bounded by3 timesoperatornorm. Differenceq=qK-qH.
qd=3*e/m**2*2
# vK-vH changes underV andA;D3log norm<=2/m³.
vd=2*(3*e/m**2+6*v*e/m**3)
De=3*e*ell;Ie=3*e*ell+3*v*e/m
Di=Ent+R(-De,De);Ii=I+R(-Ie,Ie)
qint=diff+R(-qd,qd);vdiff=vK-vH+R(-vd,vd)
cm=((2-Ii/Di)*qint+vdiff)/Di;cb=2*qint/Di
assert cm.upper()<0 and cb.upper()<0
# Uniform bounds factorM=integral g², using |g|<=1, |eta|<=3.
D2rem=QQ(9)/(2*m*m)
I2rem=QQ(81)/(2*m*m)+9*v/m**3
Dchange=QQ(3)/(2*m)
Ichange=9/m+QQ(3)*v/(2*m*m)
# Fullnumerator/epsilon²M error. Direct leadingI'' andD'' bounds suffice
# for multiplying the epsilon²M denominatorchanges; no lower boundM needed.
leadI=6*abs(qint).upper()+abs(vdiff).upper();leadD=abs(qint).upper()
numrem=eps*(I2rem*abs(Di).upper()+D2rem*abs(Ii).upper())+eps**2*(Dchange*(leadI+eps*I2rem)+Ichange*(leadD+eps*D2rem))
negative_margin=-cm.upper()*Di.lower()**2
assert numrem<negative_margin
out={'schema':'Theory399FixedRealPhaseFullRemainder-v1','tests':[9],'epsilon':str(eps),'amplitude_radius':str(r),'actual_eta':'eta=g+Bg/lambda, lambda=Psi(2973/200)>0, B=Psi(A+2973/200)-Psi(2973/200).','corrected_leading':'epsilon²[Cm integralg² + Cb/lambda integralgBg], Cm andCb uniformnegative onentire amplitude cube. The398display omitted1/lambda for unnormalizedB; signunchanged.','Cm_full_cube':enc(cm),'Cb_full_cube':enc(cb),'D_interval':enc(Di),'I_interval':enc(Ii),'spectral_floor':str(m),'remainder_coefficients':{'Dsecond_after_leading_per_epsilon3M':str(D2rem),'Isecond_after_leading_per_epsilon3M':str(I2rem),'D_change_per_epsilon2M':str(Dchange),'I_change_per_epsilon2M':str(Ichange),'numerator_remainder_per_epsilon2M':str(numrem),'negative_margin':str(negative_margin)},'proof':'Mean g=meaneta=0 kills linearterms. Resolvent derivativebounds throughorder3 and |g|<=1, |eta|<=3 bound every omitted term byepsilon³M whereM=integralg²>0. E=integralgBg>=0; theCbE/lambda term is nonpositive. The savedstrict numerator margin provesnegative actualcurvature atall amplitudes inthecube. Firstphasederivativeiszero byreal/imaginary symmetry. Thus theamplitudecriticalpoint is a saddle inthefixed-real enlargedfamily.','spatial_phase':'For actualnonconstantprofile rho=A+epsilon gH andconstantdiagonalT, the spatialphase variation adds jumpintegrals involving[ T,rho(x)] and[ T,logrho(y)]. Their constant-profilepositiveleadingcoefficient and thefixed-realnegativecurvature are different variations; no full infinite-dimensionalphase classification.', 'remaining':'Actualnonconstant spatialphase mixed jumpterm classification and globaloptimum remainpending.','automatic_promotions':0,'native_composition':False}
(Dpath/'fixed-real-phase-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('fullcubeCm',cm,'Cb',cb,'remainder',numrem,'margin',negative_margin)
