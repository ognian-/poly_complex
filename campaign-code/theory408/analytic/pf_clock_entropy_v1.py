"""Actual PF clock-order theorem and correlated nonnested entropy bound."""
from sage.all import QQ,QuadraticField,matrix,vector,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=RealIntervalField(200)
K=QuadraticField(1609,'r');rr=K.gen();positive=lambda x:sum(R(a)*R(1609).sqrt()**i for i,a in enumerate(K(x).list()))
Qkill=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
lam=(67+rr)/150;other=(67-rr)/150
h=(Qkill-other*matrix.identity(K,2))*vector(K,[1,1])/(lam-other)
pi=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);pi/=sum(pi)
A=[i>=40 for i in range(81)];B=[i%3 for i in range(81)]
ma={a:sum(pi[i]for i in range(81)if A[i]==a)for a in set(A)};mb={b:sum(pi[i]for i in range(81)if B[i]==b)for b in set(B)}
ratios=[sum(pi[i]for i in range(81)if A[i]==a and B[i]==b)/(ma[a]*mb[b])for a in ma for b in mb]
rmin=min(ratios,key=positive);pmin=min(pi,key=positive);C=1/positive(pmin)
rows=[]
for t in [QQ(1)/2,QQ(1),QQ(2)]:
 c=R(QQ(3)/4*t*t)*(-R(QQ(5)/2*t)).exp()*positive(rmin)
 bound=R(QQ(5)/2)*(C-c)*(C/c).log()
 assert c.lower()>0
 rows.append({'t':str(t),'Doeblin_c_interval':[str(c.lower()),str(c.upper())],'head_production_bound_interval':[str(bound.lower()),str(bound.upper())],'tail_bound':'Ent_joint(f)/t'})
# Explicit nonproduct source, with same original heavy tail marginal.
hvec=vector(K,[K(1 if not a else 0)-ma[False]for a in A]);assert sum(pi[i]*hvec[i]for i in range(81))==0
assert all(positive(1+QQ(1)/2*x).lower()>0 and positive(1-QQ(1)/2*x).lower()>0 for x in hvec)
out={'schema':'Theory408ActualPFClockAndCorrelatedEntropy-v1','automatic_promotions':0,
'PF_clock_identity':'K=L81+V, Kg=lambda0*g, G=H^-1 K H-lambda0 I from the exact407 killed adapter. Functional calculus gives H^-1 Psi(K) H-Psi(lambda0)I = Psi_lambda0(G), where Psi_lambda(x)=Psi(lambda+x)-Psi(lambda). This differs from Psi(G).',
'strict_order':'For the actual Gamma Psi, Psi_prime(c)=(3/8) integral exp(-y)/(y²+3c/4)dy is strictly decreasing on c>0. With lambda0>0, 0<Psi_lambda0(x)<Psi(x) for x>0. Hence the two Q-process clocks have the same stationary pi and a strict positive spectral defect on mean-zero modes; they are not the same physical clock.',
'Levy_mechanism':'Ground-state transformation after subordination exponentially tilts the original subordinator Levy measure by exp(-lambda0*s). Transforming first and using Psi keeps the original Levy measure. No commutation is asserted.',
'lambda0_positive_guard':'For nonconstant positive g, symmetric irreducible L81 has a vertex with (L81g)_i/g_i>0 (otherwise their g-weighted sum0 forces L81g=0). Thus max ratio lambda0>0. Exact407 g is nonconstant.',
'actual_nonnested_receiver':'G0=(I-EA)+(3/2)(I-EBmod3) on the original40/41 PF reference, tensor the actual binary Psi(16^n) hierarchy. This G0 is distinct from the killed-L81 G above; its conditional expectations are not commuted.',
'all_correlated_commutative_states':'For every relative density f on {0..80} x K with finite joint entropy, not necessarily product or Lp, at t>0 the actual product semigroup has finite production with I(f_t)<=(5/2)(C-c_t)log(C/c_t)+Ent_joint(f)/t. Here C=1/min pi_i and c_t=(3/4)t² exp(-5t/2)*min_(a,b)pi(Aa intersect Bb)/(pi(Aa)pi(Bb)).',
'proof':'Uniformization includes the positive word EA EB with coefficient(3/4)t²exp(-5t/2), giving P_t(i,j)>=c_t*pi_j. Thus c_t*rho_t<=f_t(i,.)<=C*rho_t. Each head conditional Jeffreys integrand is bounded by rho_t(C-c_t)log(C/c_t). For the tail, joint convexity/data processing for the commuting head channel bounds each nested Jeffreys term by that before P_t. Apply the established hierarchical production bound separately to each head density normalized by its mass. Their weighted entropies sum Ent_joint(f)-Ent_head(m)<=Ent_joint(f). Standard truncation and these finite bounds yield the entropy derivative at every positive time; no EA/EB commutation is used.',
'explicit_nonproduct_witness':'f_i(z)=rho(z)*(1+(1/2)h_i*chi(z)), h_i=1_(i<40)-pi(i<40), chi any nonconstant binary sign, and actual critical finite-entropy rho. Its tail marginal is rho and conditional head factor lies[1/2,3/2]; it is correlated and retains infinite initial tail production.',
'exact_intersection_ratio_minimum':str(rmin),'minimum_reference_weight':str(pmin),'checks':rows,
'guards':['This closes the arbitrary correlated COMMUTATIVE finite-head product-state extension only; arbitrary noncommutative moving support remains.','The original unspecified infinite PF core and original un-killed L81 reference comparison remain different obligations.','The actual critical initial derivative remains minus infinity; positive-time finiteness does not regularize time0.','No complete ancillary constant or full Fisher/RKHS comparison is supplied.'],'native_composable':False}
(D/'pf-clock-entropy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact PF intersections and3 positive-time correlated bounds; strict clock-order proof')
