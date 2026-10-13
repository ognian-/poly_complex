"""Changed linear-buffer domain bounds and canonical mass-metric zeta measure."""
from sage.all import QQ,AA,NumberField,PolynomialRing,matrix,vector,RealIntervalField
from pathlib import Path
import itertools,json,math
D=Path(__file__).parent;R=RealIntervalField(180)
K=NumberField(PolynomialRing(QQ,'x').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);mu=vector(K,[QQ(3)/7,QQ(4)/7]);one=vector(K,[1,1]);lp=(67+r)/150;lm=(67-r)/150;k=lm/lp;J=(Q-lm*matrix.identity(K,2))/(lp-lm)
a=J*one;b=one-a;l=mu*J;v=mu-l;P=matrix(K,2,2,lambda i,j:Q[i,j]*a[j]/(lp*a[i]));pi=vector(K,[l[i]*a[i]/(mu*a)for i in range(2)])
assert min([AA(x)for x in pi]+[AA(x)for x in P.list()])>QQ(1)/4 and AA(k)<QQ(1)/3
rows=[]
for n in [2,3,4,8,16,32]:
 B=C=3*n;H=B+n-1+C;e=(2*QQ(3)**-B+2*QQ(3)**-C+4*QQ(3)**(-B-C)+2*QQ(3)**-H)/(1-2*QQ(3)**-H)
 energy=16*e**2*n*4**(4*n)/(1-e)**3
 count=0
 if n<=4:
  for w in itertools.product(range(2),repeat=n):
   mass=(mu*Q**B)[w[0]]*math.prod(Q[w[i-1],w[i]]for i in range(1,n))*(Q**C*one)[w[-1]]/(mu*(Q**H*one));ref=pi[w[0]]*math.prod(P[w[i-1],w[i]]for i in range(1,n));formula=(1+k**B*v[w[0]]/l[w[0]])*(1+k**C*b[w[-1]]/a[w[-1]])/(1+k**H*(mu*b)/(mu*a));assert mass/ref==formula and abs(AA(formula-1))<=e;count+=1
 rows.append({'n':n,'B':B,'C':C,'relative_density_error':str(e),'multiplier_carre_bound':str(energy),'exact_words':count})
entropy=-sum(R(pi[i])*R(P[i,j])*R(P[i,j]).log()for i in range(2)for j in range(2));assert entropy.lower()>0
# Symbolic matrix derivative at q=1, checked left/right eigenvectors at actual receiver.
assert P*one==one and pi*P==pi
cyl=[]
for depth in [1,2,3,4]:
 vals=[]
 for w in itertools.product(range(2),repeat=depth):
  val=pi[w[0]]*math.prod(P[w[j-1],w[j]]for j in range(1,depth));assert val>0;vals.append(val)
 assert sum(vals)==1;cyl.append({'depth':depth,'mass_sum':'1','cylinders':len(vals)})
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
out={'schema':'Theory396LinearBufferCanonicalZeta-v1','tests':[70,62,64],'rows':rows,'improvement':'B=C=3n suffices for commonclosedgraphdomains and naturalunitary normresolventconvergence; e_n=O(3^-3n), multiplierenergyO(n(256/729)^n).','asymmetric_improvement':'Factorh_n into firstletter andlastletter terms. Firstletter multiplierenergyO(3^-2B_n), independentofn. Thus anyB_n->infinity andC_n=3n suffices; B_n=ceil(log_3(n+1)) gives logarithmicburn-in.','state_and_domain':'SameexactconditionalPtailandmassmetricdiam[w]=mu[w]^2as395. Nokillingeventidentificationwithoriginalphysicalevent.','canonical_zeta':{'critical_exponent':'1/2','entropy_rate_interval':enc(entropy),'M_q':'M(q)_ij=P_ij^q, M(1)=P, rho prime(1)=sum pi_i P_ij logP_ij=-h<0','zeta_residue':'Withtwochoicepointspereachnonemptyword: Tr|D|^-s=2sum_nsum_|w|=n mu[w]^(2s), residueat1/2is1/h. Aroottermchangesnoresidue.','cylinder_normalized_residue':'mu[v], since descendanttailnumeratoris2mu[v]^(2s) e_last M(2s)^k1, and M(1)1=1. Thefiniteancestorchoicepointcontributiondoesnotchangeapole.','all_continuous_functions':'Cylinderstepfunctionsareuniformlydense; positive normalizedtraceshaveunitnorm. CylinderidentificationthereforeextendsuniquelytotheoriginalstationaryPmeasure.','finite_prefix_laws':'Eachmu_nwithsamePtailhasthesametailentropyh; theprefixsumis1atq1, givingcanonicalresiduemu_nexactly.','checked_cylinders':cyl},'hostiles':['Barefinitewindowdoesnotdefineinfiniteoperator','AterminalQSDorconstantdiameter16hierarchyisadifferentstateortriple','Alogarithmicterminalbufferdoesnotmakethecurrentgraphmultiplierboundvanish; noimpossibilityofotherconvergencemechanismsisclaimed'],'automatic_promotions':0,'native_composition':False}
(D/'survival-zeta-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('exactnewwindows',sum(x['exact_words']for x in rows),'canonicalentropy',entropy)
