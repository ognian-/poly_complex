from pathlib import Path
import json,math,itertools
from sage.all import QQ,AA,RealIntervalField,matrix
Dpath=Path(__file__).parent;R=RealIntervalField(180)
sig=matrix.diagonal(QQ,[QQ(1)/18,QQ(1)/9,QQ(1)/6]);xs=[QQ(209024142080186)/10**16,QQ(243762201222295)/10**16,QQ(304703436195960)/10**16];pairs=[(0,1),(0,2),(1,2)];Hs=[];Ks=[]
for i,j in pairs:
 H=matrix(QQ,3);K=matrix(QQ,3);H[i,j]=H[j,i]=1;K[i,j]=1;K[j,i]=-1;Hs.append(H);Ks.append(K)
V=sum((x*H for x,H in zip(xs,Hs)),matrix(R,3));A=sig+sum((x*H.change_ring(QQ)for x,H in zip(xs,Hs)),matrix(QQ,3));es=A.change_ring(AA).eigenvalues();Id=matrix.identity(AA,3);Ps=[]
for lam in es:
 pp=Id
 for eta in es:
  if eta!=lam:pp=pp*(A.change_ring(AA)-eta*Id)/(lam-eta)
 Ps.append(pp.change_ring(R))
logs=[R(e).log()for e in es];L=sum((logs[i]*Ps[i]for i in range(3)),matrix(R,3))-matrix.diagonal(R,[R(z).log()for z in sig.diagonal()]);Ent=(A.change_ring(R)*L).trace();I=(V*L).trace()
def dl(H):return sum((((1/R(es[i]))if i==j else(logs[i]-logs[j])/(R(es[i])-R(es[j])))*Ps[i]*H*Ps[j]for i,j in itertools.product(range(3),repeat=2)),matrix(R,3))
def dd(i,j,k):
 ids=[i,j,k]
 if len(set(ids))==1:return -1/(2*R(es[i])**2)
 if len(set(ids))==2:
  a=next(z for z in set(ids)if ids.count(z)==2);b=next(z for z in set(ids)if ids.count(z)==1);t=R(es[b])-R(es[a]);return(logs[b]-logs[a]-t/R(es[a]))/t**2
 return sum(logs[z]/math.prod(R(es[z])-R(es[y])for y in ids if y!=z)for z in ids)
def d2(H,K):return sum((dd(i,j,k)*(Ps[i]*H*Ps[j]*K*Ps[k]+Ps[i]*K*Ps[j]*H*Ps[k])for i,j,k in itertools.product(range(3),repeat=3)),matrix(R,3))
phase=[]
for i,K in enumerate(Ks):
 h=xs[i];H=Hs[i];dD=-h*h*(K*dl(K)).trace()-h*(H*L).trace();dI=-2*h*h*(K*dl(K)).trace()-h*h*(V*d2(K,K)).trace()-h*(H*L+V*dl(H)).trace();curv=(dI*Ent-I*dD)/Ent**2;phase.append(curv)
# Quantitative center-to-full395 amplitude cube plus actualepsilon spatialterms.
r=QQ(1)/10**7;eps=QQ(1)/10**12;e=3*r+3*eps;m=QQ(1)/25;h=QQ(21)/1000+r+3*eps;vv=QQ(3)/50;ell=QQ(2);dh=r+3*eps
assert min(es)-e>m and max(sum(abs(z).upper()for z in row)for row in V.rows())+e<vv
assert max(sum(abs(z).upper()for z in row)for row in L.rows())+e/m<ell
# Dlog norm<=1/m, D2log<=1/m², D3log<=2/m³.
q=3*h*h/m;dq=3*(2*h*dh/m+h*h*e/m**2)
acc=3*h*ell;dacc=3*(dh*ell+h*e/m)
vdd=3*vv*h*h/m**2;dvdd=3*(e*h*h/m**2+2*vv*h*dh/m**2+2*vv*h*h*e/m**3)
vacc=3*vv*h/m;dvacc=3*(e*h/m+vv*dh/m+vv*h*e/m**2)
D2b=q+acc;I2b=2*q+vdd+acc+vacc;D2e=dq+dacc;I2e=2*dq+dvdd+dacc+dvacc
De=3*e*ell;Ie=3*e*ell+3*vv*e/m
Dint=Ent+R(-De,De);Iint=I+R(-Ie,Ie)
# Exact center numeratorcurvature then perturb numerator and denominator.
base=phase[0]*Ent**2;numerr=I2e*(abs(Ent).upper()+De)+I2b*De+Ie*D2b+(abs(I).upper()+Ie)*D2e
bound=(base+R(-numerr,numerr))/Dint**2
assert bound.lower()>0,(bound,numerr,Ent)
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
out={'schema':'Theory397AngularPhaseNeighborhood-v1','tests':[9],'center_phase_curvatures':[enc(z)for z in phase],'full_amplitude_cube_radius':str(r),'actual_nonconstant_epsilon':str(eps),'spectral_floor':str(m),'phase_curvature_bound':enc(bound),'gauge_statement':'Everyconstantdiagonalunitaryis anexact symmetryoftheoriginalscalar-generator/pinchingfunctional. Offdiagonalphasequotienthasonecycleflux Phi=phi01+phi12-phi02; twophasedirectionsaregauge. AtrealpositiveamplitudesPhicurvatureispositiveoverfull395amplitudecube, withactualboundedspatialcorrectionincluded bythelistedresolventbounds.','finite_phase_result':'Togetherwith395amplitudecriticalpoint,thissupplies a localminimuminconstantcomplexoffdiagonalcoefficientsmodulo diagonalunitarygauge.','spatial_residual':'An arbitraryspatiallyvaryingphase changes the originalgenerator and adds commutator terms; nofull infinite-dimensionalstationaryneighborhoodorfiniteentangledgeneratortransport isclaimed.','bound_derivation':{'state_change':str(e),'direction_change':str(dh),'D_error':str(De),'I_error':str(Ie),'D2_error':str(D2e),'I2_error':str(I2e),'curvature_numerator_error':str(numerr)},'automatic_promotions':0,'native_composition':False}
(Dpath/'angular-neighborhood-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('phasecurvatures',phase,'fullcube',bound)
