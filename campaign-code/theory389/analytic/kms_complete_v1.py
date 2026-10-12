"""Actual nonprimitive M9 x classical C2 conditional entropy test."""
import json,sys,runpy
from pathlib import Path
from sage.all import QQ,matrix,identity_matrix,RealIntervalField
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'campaign-code/theory388/analytic'))
from fractions import Fraction as Q
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet'];R=RealIntervalField(256)
I=identity_matrix(QQ,9);sigma=matrix.diagonal([QQ(1)/18,QQ(1)/9,QQ(1)/6]*3);V=matrix(QQ,9);V[0,4]=V[4,0]=QQ(1)/1000;V[0,0]=QQ(1)/1200;V[3,3]=-QQ(1)/1200
rho=[sigma+V,sigma-QQ(2)/3*V];pis=[QQ(2)/5,QQ(3)/5];E=lambda A:matrix(QQ,9,9,lambda i,j:A[i,j]if i//3==j//3 else 0);cond=[E(A)for A in rho];assert sum(p*A for p,A in zip(pis,rho))==sigma
N=72;c=QQ(1)/9;memo={}
def logpart(A):
 key=str(A)
 if key in memo:return memo[key]
 H=I-A/c;rr=max(sum(abs(v)for v in row)for row in H.rows());assert rr<1;P=I;S=matrix(QQ,9)
 for k in range(1,N+1):P=P*H;S-=P/k
 err=rr**(N+1)/((N+1)*(1-rr));memo[key]=(S,err);return S,err
def D(A,B):
 LA,ea=logpart(A);LB,eb=logpart(B);v=(A*(LA-LB)).trace();err=(ea+eb)*A.trace();return R(v-err,v+err)
lam=R(jet(Q(2973,200),Q(1),512,32)[0]);rate=R(1);Dtotal=sum(R(p)*D(A,sigma)for p,A in zip(pis,rho));d1=sum(R(p)*D(A,B)for p,A,B in zip(pis,rho,cond));d2=Dtotal
I1=lam*sum(R(p)*(D(A,B)+D(B,A))for p,A,B in zip(pis,rho,cond));I2=rate*sum(R(p)*(D(A,sigma)+D(sigma,A))for p,A in zip(pis,rho));assert(I1+I2).lower()>Dtotal.upper()
def enc(v):return[str(QQ(v.lower())),str(QQ(v.upper()))]
print(json.dumps({'status':'checked-actual-conditional-complete-entropy-lower-bound','q':'991/200','pinching_rate':enc(lam),'fiber_rate':1,'fiber_weights':['2/5','3/5'],'fixed_algebra_dimension':27,'same_sigma':True,'noncommuting_fiber_states':True,'entropy_to_joint_fixed':enc(Dtotal),'conditional_production':enc(I1+I2),'production_entropy_ratio':enc((I1+I2)/Dtotal),'proved_complete_constant':'min(Psi(3q),r), every finite ancillary matrix size, faithful states (extension by lower-semicontinuity requires separate limit statement)','proof_identity':'I_E=lambda[D(rho||E*rho)+D(E*rho||rho)] for each reset; commuting tensor expectations give D(rho||E1*E2*rho)<=D(rho||E1*rho)+D(rho||E2*rho).','optimality':'Not proved; old finite target triangle still excludes2lambda on product fiber states.','trace':'ordinary matrix trace and explicit classical pi; normalized trace rescales all densities consistently.','automatic_promotions':0,'native_ports':0},indent=2))
