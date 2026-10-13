"""Changed horizon/depth law and form estimates, exact Q(sqrt1609)."""
from sage.all import QQ,AA,NumberField,PolynomialRing,matrix,vector,RealIntervalField
from pathlib import Path
import json,itertools
D=Path(__file__).parent;R=RealIntervalField(160)
K=NumberField(PolynomialRing(QQ,'x').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);mu=vector(K,[QQ(3)/7,QQ(4)/7]);one=vector(K,[1,1]);lp=(67+r)/150;lm=(67-r)/150;kappa=lm/lp
Proj=(Q-lm*matrix.identity(K,2))/(lp-lm);a=Proj*one;b=one-a
assert Q*a==lp*a and Q*b==lm*b
P=matrix(K,2,2,lambda i,j:Q[i,j]*a[j]/(lp*a[i]));pi=vector(K,[mu[i]*a[i]/(mu*a)for i in range(2)])
beta=[b[i]/a[i]for i in range(2)];betamu=(mu*b)/(mu*a);C=max(abs(AA(x))for x in beta+[betamu]);assert C<1
# Use convenient exact C=1 upper bound; kappa<1/3 proved by ordered field.
assert 0<AA(kappa)<QQ(1)/3
rows=[]
for H,d in [(8,4),(16,8),(32,24),(64,56),(100,90)]:
 eps=(QQ(1)/3**(H-d+1)+QQ(1)/3**H)/(1-QQ(1)/3**H)
 energylo=(1-eps)**2/(1+eps)**5;energyhi=(1+eps)**2/(1-eps)**5
 row={'H':H,'depth':d,'buffer':H-d+1,'uniform_relative_density_error_upper':str(eps),'total_variation_upper':str(eps/2),'energy_ratio_interval':[str(energylo),str(energyhi)]}
 if d<=8:
  h=lambda n:Q**n*one
  ratios=[];massH={};massP={}
  for j in range(d+1):
   for w in itertools.product(range(2),repeat=j):
    if not w:mH=mP=K(1)
    else:
     path=__import__('math').prod(Q[w[t-1],w[t]]for t in range(1,j))
     mH=mu[w[0]]*path*h(H-j+1)[w[-1]]/(mu*h(H))
     mP=pi[w[0]]*__import__('math').prod(P[w[t-1],w[t]]for t in range(1,j))
    assert abs(AA(mH/mP-1))<=eps
    massH[w]=mH;massP[w]=mP;ratios.append(AA(mH/mP))
  # Direct actual conductance comparison for f indicator of lexicographic last leaf.
  f=lambda w:int(all(x==1 for x in w));ener=[]
  leaves=list(itertools.product(range(2),repeat=d))
  for masses in [massH,massP]:
   E=K(0)
   for j in range(d):
    for w in itertools.product(range(2),repeat=j):
     left=[u for u in leaves if u[:j+1]==w+(0,)];right=[v for v in leaves if v[:j+1]==w+(1,)]
     E+=masses[w]**-3*sum(masses[u]*masses[v]*(f(u)-f(v))**2 for u in left for v in right)/(masses[w+(0,)]*masses[w+(1,)])
   ener.append(E)
  assert energylo<=AA(ener[0]/ener[1])<=energyhi
  row.update(cylinder_count=len(massH),direct_energy_ratio=str(ener[0]/ener[1]),direct_energy_ratio_decimal=str(R(AA(ener[0]/ener[1]))))
 rows.append(row)
# Original initial-law limit is not stationary bulk; terminal distribution distinct.
stationary=vector(K,[P[1,0]/(P[0,1]+P[1,0]),P[0,1]/(P[0,1]+P[1,0])]);endpoint=vector(K,[Proj[0,j]/sum(Proj[0,k]for k in range(2))for j in range(2)])
assert pi!=stationary and endpoint!=stationary and pi!=endpoint
out={'schema':'Theory394HorizonDepthPB-v1','eigenvalues':list(map(str,[lp,lm])),'kappa':str(kappa),'right_projection_of_one':list(map(str,a)),'initial_conditioned_Q_law':list(map(str,pi)),'stationary_bulk_law':list(map(str,stationary)),'endpoint_QSD':list(map(str,endpoint)),'relative_error_formula':'C(kappa^(H-d+1)+kappa^H)/(1-C*kappa^H), C=max|b_i/a_i|<=1','rows':rows,'joint_scaling':'d(H)<=H and H-d(H)→infinity implies uniform relative cylinder and finite-depth PB form convergence; bulk requires additional initial burn-in','endpoint_hostile':'d=H+1 gives no decay and terminal QSD differs from bulk','common_infinite_domain_claim':False,'physical_event_map':False,'automatic_promotions':0,'native_composition':False}
(D/'qprocess-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('qprocess rows',len(rows),'exact cylinders',sum(x.get('cylinder_count',0)for x in rows))
