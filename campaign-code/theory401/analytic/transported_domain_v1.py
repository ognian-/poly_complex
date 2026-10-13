"""Original binary PB kernel and a bounded transported maximal-domain perturbation."""
from sage.all import QQ,AA,NumberField,PolynomialRing,matrix,vector,RealIntervalField
from itertools import product
from pathlib import Path
import json
D=Path(__file__).parent;RI=RealIntervalField(180)
K=NumberField(PolynomialRing(QQ,'x').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen();P=matrix(K,[[-r/36+QQ(67)/36,r/36-QQ(31)/36],[3*r/160-QQ(41)/160,-3*r/160+QQ(201)/160]])
pi=vector(K,[P[1,0]/(P[0,1]+P[1,0]),P[0,1]/(P[0,1]+P[1,0])]);assert min(AA(x)for x in P.list()+list(pi))>QQ(1)/4
enc=lambda x:[str(RI(x).lower().exact_rational()),str(RI(x).upper().exact_rational())]
def check(e,a,N):
 if not 0<e<QQ(1)/16 or not 0<a<QQ(1)/256 or not 1<=N<=6:raise ValueError('rapid-tail e,a,N guard')
 words=list(product(range(2),repeat=N));mus={():K(1)};nus={():K(1)}
 for k in range(1,N+1):
  for w in product(range(2),repeat=k):
   p=pi[w[0]] if k==1 else P[w[-2],w[-1]]
   # Original continuation convention j>=1 is transition from digit1 to digit2.
   dp=K(0)if k==1 else e*a**(k-1)*(1 if w[-1]==0 else -1)
   assert AA(p+dp)>QQ(1)/4
   mus[w]=mus[w[:-1]]*p;nus[w]=nus[w[:-1]]*(p+dp)
 masses=[mus[w]for w in words];newm=[nus[w]for w in words];rn=[newm[i]/masses[i]for i in range(len(words))]
 A=matrix(K,len(words));B=matrix(K,len(words))
 for i,x in enumerate(words):
  for j,y in enumerate(words):
   if i==j:continue
   k=next(h for h in range(N)if x[h]!=y[h]);v=x[:k]
   km=mus[v]**-3/(mus[v+(0,)]*mus[v+(1,)])
   kn=nus[v]**-3/(nus[v+(0,)]*nus[v+(1,)])
   A[i,j]=-km*masses[j];B[i,j]=-kn*newm[j]
  A[i,i]=-sum(A[i,j]for j in range(len(words))if j!=i);B[i,i]=-sum(B[i,j]for j in range(len(words))if j!=i)
 # In the equivalent L2(mu) function space (before multiplication by sqrt(r)).
 R=B-matrix.diagonal(K,[x**-4 for x in rn])*A
 # Bound via absolute kernel rows and weighted columns in L2(mu).
 rr=max(sum(AA(abs(R[i,j]))for j in range(len(words)))for i in range(len(words)))
 cc=max(sum(AA(abs(R[i,j])*masses[i]/masses[j])for i in range(len(words)))for j in range(len(words)))
 # Tail oscillation valid for all prefix depths including0; coarse constant deliberately conservative.
 osc=64*e/(1-a);bound=QQ(5376)*osc/(1-256*a)
 assert rr<=bound and cc<=bound
 assert all(sum(A[i,j]for j in range(len(words)))==0 for i in range(len(words)))
 assert matrix.diagonal(K,masses)*A==(matrix.diagonal(K,masses)*A).transpose()
 assert matrix.diagonal(K,newm)*B==(matrix.diagonal(K,newm)*B).transpose()
 return {'epsilon':str(e),'tail_ratio':str(a),'levels':N,'points':2**N,'row_remainder_bound':enc(rr),'weighted_column_remainder_bound':enc(cc),'uniform_infinite_remainder_bound':str(bound),'RN_interval':[str(min(AA(x)for x in rn)),str(max(AA(x)for x in rn))],'constants_killed':True,'both_reversible_forms':True}
rows=[check(QQ(1)/100,QQ(1)/1024,N)for N in [2,3,4]]+[check(QQ(1)/200,QQ(1)/2048,3)]
out={'schema':'Theory401TransportedPBMaximalDomain-v1','tests':[10,34,62,70],'rows':rows,'kernel':'K_mu(x,y)=mu(v)^(-3)/(mu(v0)mu(v1)) for branching prefix v; diameter=mu(v)^2 and s=1/2. A_mu f=int K_mu(x,y)(f(x)-f(y))dmu(y).','operator_identity':'With nu=r mu and r_v=nu(v)/mu(v), K_nu/K_mu=r_v^-3/(r_v0 r_v1). Therefore A_nu=M_(r^-4) A_mu+R on cylinder functions, where R is bounded on L2(mu) when a<1/256. The displayed explicit Schur bound is uniform in cylinder depth.','domain_conclusion':'The cylinder spaces are invariant under both operators and their union is an operator core. Equivalent L2 norms and bounded invertible M_(r^-4) make the closure of M_(r^-4)A_mu+R have exactly Dom(A_mu). Hence Dom(A_nu)=Dom(A_mu) as function sets. Theory400 rapid-tail multiplier theorem also gives sqrt(r) Dom(A_mu)=Dom(A_mu), so Dom(U A_nu U^-1)=Dom(A_mu).','qualification':'Equality concerns the declared changed canonical-metric PB continuation, rapid-tail guard and exact common cylinder realization only. It does not give generator equality, original H/E81 physical core, PF/Fock equivalence or unchanged clock. Outside the guard no domain equality or inequality is inferred.','hostile_controls':['Use a=1/32: form multiplier alone supplies no bounded R theorem.','Use mere bounded RN density without cylinder oscillation: the level sum need not converge.','Use U=1 on unequal L2 measures: not the unitary transport.'],'proof_constants':{'density_range':'[1/2,2]','kernel_ratio_lipschitz_sum':'672','oscillation_bound':'64 epsilon/(1-a) times a^k','level_kernel_mass_bound':'4 times256^k','bounded_remainder':'5376 [64 epsilon/(1-a)]/(1-256a)'},'automatic_promotions':0,'native_ports':0}
(D/'transported-domain-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(x['levels'],x['row_remainder_bound'],x['uniform_infinite_remainder_bound'])for x in rows])
