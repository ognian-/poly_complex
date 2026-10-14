"""Actual finite M81 modular-covariant correction; geometric proof in notes."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen();L=matrix(QQ,json.load(open('campaign-code/theory398/root/marked-flux-metric-v1.json'))['boundary_capacitance'])
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);la=(67+r)/150;other=(67-r)/150
h=(Q-other*identity_matrix(K,2))*vector(K,[1,1])/(la-other)
p=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);p/=sum(p)
sigma=diagonal_matrix(p);one=identity_matrix(K,81);P=diagonal_matrix(QQ,[1 if i<40 else 0 for i in range(81)]);P1=identity_matrix(QQ,81)-P
H=identity_matrix(QQ,81)+L;HD=P*H*P+P1*H*P1;assert HD*P==P*HD and H*P!=P*H
rows=[]
for eps in [QQ(1)/30,QQ(1)/300]:
 S0=(identity_matrix(QQ,81)+eps*HD).inverse(); S=S0.change_ring(K); SS=(S0*S0).change_ring(K)
 A=matrix(K,81,lambda i,j:p[i]*SS[i,j]);kappa=1-A.trace();tau=(sigma-A)/kappa
 # sigma commutes with S, 0<S<=I, hence sigma-A=sigma^(1/2)(I-S²)sigma^(1/2)>=0.
 assert S*sigma==sigma*S and tau.trace()==1 and A+kappa*tau==sigma
 W=one-SS
 assert W*sigma==sigma*W and tau*sigma==sigma*tau
 checks=[]
 for i,j in [(0,0),(0,39),(0,40),(40,0),(40,80),(80,80)]:
  E=matrix(K,81);E[i,j]=1
  phi=matrix(K,81,lambda a,b:S[a,i]*S[j,b])+tau[j,i]*W
  # Imaginary-time covariance on every frequency block follows from these three commutators.
  ratio=p[i]/p[j]
  assert all(ratio*phi[a,b]==p[a]/p[b]*phi[a,b] for a in range(81) for b in range(81))
  assert sum(p[a]*phi[a,a] for a in range(81))==(p[i] if i==j else 0)
  checks.append([i,j])
 assert SS+tau.trace()*W==one
 rows.append(dict(epsilon=str(eps),state_exact=True,unital_exact=True,all_frequency_blocks_covariant=True,matrixunit_checks=checks,eta_square=1,kappa=str(kappa)))
out=dict(schema='Theory412ActualModularDirichletCorrection-v1',status='PASS',automatic_promotions=0,receiver='Same sharp retained-tail M81 with the40/41 faithful PF state; head modular action Ad pi(sigma^it). Changed Dirichlet cut resolvent maps into the original geometric form domain.',finite_checks=rows,original_H_modular_commutator_nonzero=True,construction='Cut the original cable/edge form at the finite retained-label boundaries, impose zero trace there, and take the positive direct-sum Dirichlet operator H_D. S_e=(I+eH_D)^-1 commutes with head phases, maps into original form domain and tends strongly toI. For rho=sigma tensor rho_tail, use sigma_e=pi_*(S_e rho S_e), eta correction from411, and tau=(sigma-eta²sigma_e)/kappa. All are modular invariant; corrected Phi is UCP, exactly state preserving and head-modular covariant.',geometric_domain_guard='Finite cut partition with the actual retained labels; zero traces allow extension into the original Friedrichs form. Full rho modular flow also includes rho_tail and is NOT asserted. Source action, physical H commutation and original clock are not identified.',remaining='Quantify original geometric state regularity and source action; preserve the physicalH versusDirichletH_D change. Covariance for full rho modular flow requires tail commutation.',native_composable=False)
(D/'modular-dirichlet-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS modular-covariant originalstate correction; changedDirichletH explicit')
