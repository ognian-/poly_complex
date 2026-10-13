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
out={'schema':'Theory398AngularPhaseCovariance-v1','tests':[9],'amplitude':'Original395 rational center; same original actualB=Psi(Ageom+c)-Psi(c).','constant_real_profile_leading_curvature':'For the formerly gauge direction, conjugate constants back and rotate only eps*g*H01. Mean g=0 kills the linear term. Ratio second derivative=eps²(Cm*integral g² + Cb*integral g B g)+O(eps³), at this exact center. The actual stationary amplitude cube and remainder still require separate certification.','Cm':enc(Cm),'Cb':enc(Cb),'qK_minus_qH':enc(diff),'spectral_rayleigh_threshold':enc(-Cm/Cb),'sign_guard':'Actual moments integral g² and integral gBg are required. Do not substitute ||g|| or ||Bg|| into a signed cancellation. This isolates a real geometric spectral operand rather than declaring another gauge.','spatial_phase':'For actual U_t(x)=exp(i t f(x) diag(0,1,0)), fixedreference entropy and pinchingproduction are invariant, while constant-matrix spatial-production curvature equals2*c*E_B(f,f), c=-Tr([T,A][T,logA])>0. The exact original Bernstein jump/Dirichlet form supplies the commutator; nonconstant original eps*g adds explicit mixed terms pending evaluation.','spatial_cost_coefficient':enc(cost),'exact_nonconstant_test_function':'f=g=(1+B)^-1((cosu1-mu cosu1)/2), meanzero, nonconstant, hence E_B(g,g)>0 on the connected original scalar carrier.','full_entry_vs_fixed_real':'Two constant gauges exist only when phases rotate both constant and spatial entries. In the fixed-real correction family exactly one survives; the missing curvature is the displayed actual spectral-Rayleigh test.','automatic_promotions':0,'native_composition':False}
(Dpath/'phase-covariance-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('Cm',Cm,'Cb',Cb,'threshold',-Cm/Cb,'cost',cost)
