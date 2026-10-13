"""Actual killed chain: stationary bulk, infinite-tail extension and form constants."""
from sage.all import QQ,AA,NumberField,PolynomialRing,matrix,vector,RealIntervalField
from pathlib import Path
import json,itertools,math
D=Path(__file__).parent;R=RealIntervalField(180)
K=NumberField(PolynomialRing(QQ,'x').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);mu=vector(K,[QQ(3)/7,QQ(4)/7]);one=vector(K,[1,1]);lp=(67+r)/150;lm=(67-r)/150;k=lm/lp;J=(Q-lm*matrix.identity(K,2))/(lp-lm)
a=J*one;b=one-a;l=mu*J;v=mu-l;P=matrix(K,2,2,lambda i,j:Q[i,j]*a[j]/(lp*a[i]));pi=vector(K,[l[i]*a[i]/(mu*a)for i in range(2)])
assert sum(pi)==1 and pi*P==pi
C=max(abs(AA(x))for x in [v[i]/l[i]for i in range(2)]+[b[i]/a[i]for i in range(2)]+[(mu*b)/(mu*a)])
assert C<2 and k>0 and AA(k)<QQ(1)/3
assert min([AA(x)for x in pi]+[AA(x)for x in P.list()])>QQ(1)/10
rows=[]
for n in [2,3,4,8,16,32]:
 B=n*n;Ctail=n*n;d=n;H=B+d-1+Ctail
 e=(2*QQ(3)**-B+2*QQ(3)**-Ctail+4*QQ(3)**(-B-Ctail)+2*QQ(3)**-H)/(1-2*QQ(3)**-H)
 assert 0<e<1
 row={'depth':n,'burn_in':B,'terminal_buffer':Ctail,'horizon':H,'density_relative_error':str(e),'form_ratio':[str((1-e)**2/(1+e)**5),str((1+e)**2/(1-e)**5)],'sqrt_density_energy_error_bound':str(16*e*e*n*10**(4*n)/(1-e)**3)}
 if n<=4:
  ratios=[]
  for w in itertools.product([0,1],repeat=d):
   mass=(mu*Q**B)[w[0]]*math.prod(Q[w[j-1],w[j]]for j in range(1,d))*(Q**Ctail*one)[w[-1]]/(mu*(Q**H*one))
   ref=pi[w[0]]*math.prod(P[w[j-1],w[j]]for j in range(1,d))
   formula=(1+k**B*v[w[0]]/l[w[0]])*(1+k**Ctail*b[w[-1]]/a[w[-1]])/(1+k**H*(mu*b)/(mu*a))
   assert mass/ref==formula and abs(AA(formula-1))<=e;ratios.append(str(formula))
  row['checked_words']=len(ratios)
 rows.append(row)
out={'schema':'Theory395BulkInfiniteForm-v1','tests':[70],'actual_Q':[[str(x)for x in row]for row in Q.rows()],'P':[[str(x)for x in row]for row in P.rows()],'stationary':list(map(str,pi)),'coefficient_bound':'2','transition_and_initial_floor':'1/10','rows':rows,'new_infinite_measure':'Survival-conditioned length n block after n² burn-in, survival n² additional steps, extended by the exact P-tail conditional on final symbol. Density relative to stationary P-law is constant on n-cylinders.','closed_domain':'Closure of locally constant cylinder functions under ||f||L2(mu)^2+E_PB(f), parameter s=1/2 and diam[w]=mu[w]^2. Natural approximating forms use their own cylinder measures and diameters.','unitary_identification':'U_n:L2(mu_n)->L2(mu), f->sqrt(dmu_n/dmu)*f.','new_convergence':'Common form domains under U_n; pulled-back forms converge in relative graph-form norm. In particular norm-resolvent at -1, hence strong-resolvent, for this explicitly chosen superlinear-buffer P-tail extension.','quantitative_proof':'See primary-proofs-v1.md. Coefficient ratio has seven factors; sqrt-density multiplier energy controlled by16e² n10^(4n)/(1-e)^3. This tends to zero for e=O(3^-n²).','hostile':'No terminal buffer leaves last-state QSD distinct; no burn-in leaves initial law nonstationary. A bare finite survival law has no specified infinite continuation and does not define this operator.','original_physical_event_map':False,'automatic_promotions':0,'native_composition':False}
(D/'bulk-form-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('bulk checked',sum(x.get('checked_words',0)for x in rows),'windows',len(rows))
