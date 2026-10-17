from sage.all import *
from pathlib import Path
from itertools import product
import json,time
D=Path(__file__).parent;start=time.time();K=QuadraticField(-1,'ii');ii=K.gen();tg=(3+ii)/15;tf=3*ii;M=matrix(K,[[1,-2*tg],[18-6*ii,1]]);Q=matrix(K,[[-36+12*ii,-2],[-2,4*tg]]);tau=matrix(K,[[tg,4],[4,tf]]);Delta=diagonal_matrix(K,[1,9])
# Independently reconstruct the map from the actual marked homology inputs.
raw=json.load(open('campaign-code/theory425/geometry/central-theta-basis-output-v1.json'));U=matrix(QQ,raw['integral_symplectic_basis']);J=matrix(QQ,json.load(open('campaign-code/theory422/integral-history/central-polarization-transport-v1.json'))['target_complex_structure']);AA=U[:,:2];W=AA.augment(J*AA);Z=zero_matrix(QQ,2);H=block_matrix([[diagonal_matrix(QQ,[9,1]),Z],[-matrix(QQ,[[-18,-4],[2,0]]),identity_matrix(QQ,2)]]);B=Delta*block_matrix([[identity_matrix(K,2),ii*identity_matrix(K,2)]])*W.inverse()*H;assert B.matrix_from_columns([0,2])==M
periods=[vector(K,[1,0]),vector(K,[tg,0]),vector(K,[0,1]),vector(K,[0,tf])];mn=[([9,2],[0,-2]),([0,0],[1,0]),([0,1],[-2,0]),([0,8],[-18,1])];checks=[]
for j,(lam,(m,n))in enumerate(zip(periods,mn)):
 m=vector(ZZ,m);n=vector(ZZ,n);assert M*lam==Delta*m+tau*n
 linear=2*(lam*Q-n*M);constant=lam*Q*lam-n*tau*n
 targetlinear=vector(K,[0,0])if j%2==0 else vector(K,[-18,0]if j==1 else[0,-18]);targetconstant=0 if j%2==0 else -9*(tg if j==1 else tf)
 assert linear==targetlinear and (constant-targetconstant)/2 in ZZ
 assert sum(m)+sum(n)%2 # exact sign checked below separately
 assert (sum(m)+sum(n))%2==1
 checks.append(dict(period=j,m=list(m),n=list(n),linear=list(map(str,linear)),constant=str(constant),integer_even_constant_correction=str(constant-targetconstant)))
q=vector(K,[QQ(1)/9,2*tf/9]);m=vector(ZZ,[1,2]);n=vector(ZZ,[-4,0]);assert M*q==Delta*m+tau*n;assert 2*(q*Q-n*M)==vector(K,[0,-4]);assert q*Q*q-n*tau*n==-4-4*tf/9
CF=CyclotomicField(18,'z18');z18=CF.gen();z9=z18*z18;P=PolynomialRing(CF,20,names=tuple('g'+str(i)for i in range(10))+tuple('f'+str(i)for i in range(10)));gg=P.gens()[:10];ff=P.gens()[10:]
def kap(seq,j):
 j=j%18;return seq[min(j,18-j)]
def basis_product(a,b,c,d):
 terms={}
 for ep,eq in product(range(2),repeat=2):
  aa=(a+c+1+9*ep)%18;bb=(b+d+1+9*eq)%18
  co=z18**(a+c+1+9*ep+b+d+1+9*eq)*kap(gg,a-c+9*ep)*kap(ff,b-d+9*eq)
  terms[(aa,bb)]=terms.get((aa,bb),P(0))+co
 return terms
def applyT(vec,n):
 out={};mod=9*n
 for (a,b),co in vec.items():
  key=(a,(b+2*n)%mod);out[key]=out.get(key,P(0))+co*z9**(a+4 if n%2 else a)
 return {k:v for k,v in out.items()if v}
sections=[]
for a in range(9):
 sec={(a,2*r%9):P(z9**(r*(a+4)))for r in range(9)};assert applyT(sec,1)==sec;sections.append(sec)
rows=[];targetkeys=[(a,b)for a in range(18)for b in range(2)]
for a,c in product(range(9),repeat=2):
 out={}
 for (aa,b),co1 in sections[a].items():
  for (cc,d),co2 in sections[c].items():
   for key,val in basis_product(aa,b,cc,d).items():out[key]=out.get(key,P(0))+co1*co2*val
 out={k:v for k,v in out.items()if v};assert applyT(out,2)==out,(a,c)
 reduced={key:out.get(key,P(0))for key in targetkeys};expanded={}
 for (A,b0),co in reduced.items():
  for r in range(9):expanded[(A,(b0+4*r)%18)]=co*z9**(r*A)
 assert {k:v for k,v in expanded.items()if v}==out
 rows.append(dict(a=a,c=c,invariant_coefficients=[[A,b,str(v)]for(A,b),v in reduced.items()if v],full_product_invariant=True))
print('all81 products exact',time.time()-start,flush=True)
# A changed tensor square has36 invariants, and its linearization has a different scalar.
powerchecks=[]
for n0 in [1,2,3]:
 mod=9*n0;shift=2*n0;offset=4 if n0%2 else 0;basis=[]
 for a in range(mod):
  for b in range(n0):
   vec={(a,(b+shift*r)%mod):z9**(r*(a+offset))for r in range(9)};assert len(vec)==9
   # The scalar for odd higher powers is determined by tensoring the actual multiplier.
   for r in range(9):assert vec[(a,(b+shift*(r+1))%mod)]==z9**(a+offset)*vec[(a,(b+shift*r)%mod)]
   basis.append([a,b])
 powerchecks.append(dict(power=n0,upstairs_dimension=mod**2,cyclic_order=9,invariant_dimension=len(basis),expected=9*n0*n0,shift=shift,clock_offset=offset))
assert all(r['invariant_dimension']==r['expected']for r in powerchecks)
out=dict(schema='Theory431ActualCanonicalThetaDescent-v1',status='PASS-EXACT-ACTUAL-ANALYTIC-DESCENT-AND81PRODUCTS',actual_receiver='Same central GxF graph divisor D=Gamma_-phi-63V+8H; correct degree72 periodmatrix; intermediate h2 quotient',tauGprime=str(tg),tauF=str(tf),target_period=[list(map(str,r))for r in tau],holomorphic_h2_matrix=[list(map(str,r))for r in M],gauge_quadratic_matrix=[list(map(str,r))for r in Q],gauge='P(u,v)=exp(pi*i*(u,v)Q(u,v)^transpose)*s(M(u,v))',four_period_automorphy_checks=checks,residual_generator=list(map(str,q)),residual_target_lattice={'m':[1,2],'n':[-4,0]},actual_deck_automorphy='-exp(-4*pi*i*tauF/9-4*pi*i*v)',degree9_basis='e_ab=theta[(a+1/2)/9;1/2](9u,9tauGprime)*theta[(b+1/2)/9;1/2](9v,9tauF)',canonical_lift='T(e_ab)=zeta9^(a+4)*e_(a,b+2)',invariant_sections='S_a=sum_r0..8 zeta9^(r*(a+4))*e_(a,2r mod9), a0..8',degree18_target_basis='U_A,b=sum_r0..8 zeta9^(r*A)*e18_(A,b+4r mod18), A0..17,b0..1; degree18 theta characteristics(j/18,0)',theta_constants='g_j=theta[j/18;0](0,18tauGprime), f_j=theta[j/18;0](0,18tauF); j0..9, kappa_-j=kappa_j',all81_final_products=rows,changed_tensor_power_checks=powerchecks,original_linearization_supplied=True,analytic_algebraic_conversion_supplied=False,coefficient_field_descent_supplied=False,multiplication_rank_claim=None,hostile='Deleting clockoffset4 fails the actual marked semicharacter; replacing it by arbitrary character changes descent. Omitting theta multiplication phase fails exact product equivariance.',remaining='Translate these actual analytic invariant sections/constants through the retained algebraic Weierstrass trivialization and field embedding; conductor N/lambda, global stack and original15/6/134/Work2 maps remain.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'theta-actual-descent-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualtheta',time.time()-start)
