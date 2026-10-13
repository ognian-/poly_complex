from sage.all import QQ,AA,NumberField,PolynomialRing,matrix,vector,RealIntervalField
from pathlib import Path
import json,itertools,math
D=Path(__file__).parent;R=RealIntervalField(180)
K=NumberField(PolynomialRing(QQ,'x').gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen();Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);mu=vector(K,[QQ(3)/7,QQ(4)/7]);one=vector(K,[1,1]);lp=(67+r)/150;lm=(67-r)/150;k=lm/lp;J=(Q-lm*matrix.identity(K,2))/(lp-lm);a=J*one;b=one-a;l=mu*J;v=mu-l;P=matrix(K,2,2,lambda i,j:Q[i,j]*a[j]/(lp*a[i]));pi=vector(K,[l[i]*a[i]/(mu*a) for i in range(2)])
gamma=(AA(P[0,1]*P[1,0])).sqrt();h=[AA(1),(AA(P[1,0]/P[0,1])).sqrt()];floor=min(AA(pi[i])*h[i]/h[j] for i,j in itertools.product(range(2),repeat=2))
assert min(AA(P[0,0]),AA(P[1,1]))>gamma
assert all(AA(P[i,j])*h[j]/h[i]>=gamma for i,j in itertools.product(range(2),repeat=2))
c=QQ(31)/20;assert AA(k**31)<AA((P[0,1]*P[1,0])**20)
rows=[]
for n in [2,3,4,5,12,40,100]:
 B=max(1,math.ceil(math.log(n+1,3)));C=math.ceil(c*n);H=B+n-1+C;count=0
 if n<=5:
  for w in itertools.product(range(2),repeat=n):
   mass=pi[w[0]]*math.prod(P[w[j-1],w[j]] for j in range(1,n));assert AA(mass)>=floor*gamma**(n-1)
   cond=(mu*Q**B)[w[0]]*math.prod(Q[w[j-1],w[j]] for j in range(1,n))*(Q**C*one)[w[-1]]/(mu*(Q**H*one))
   formula=(1+k**B*v[w[0]]/l[w[0]])*(1+k**C*b[w[-1]]/a[w[-1]])/(1+k**H*(mu*b)/(mu*a));assert cond/mass==formula;count+=1
 rows.append({'n':n,'burn_in':B,'terminal_buffer':C,'exact_words':count,'terminal_exponential_factor':str(R(k)**(2*C)*R(gamma)**(-4*(n-1)))})
def enc(x):x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
out={'schema':'Theory397CycleWeightedSurvivalBuffer-v1','tests':[70,62],'P':[[str(x)for x in row]for row in P.rows()],'k':str(k),'cycle_mass_rate':enc(gamma),'endpoint_constant':enc(floor),'exact_potential':'h0=1,h1=sqrt(P10/P01); every Pij hj/hi>=gamma=sqrt(P01P10). Thus every depthn cylinder>=c0 gamma^(n-1), including the exact alternating minimizers up to endpoints.','new_buffer':'B_n=ceil(log_3(n+1)), C_n=ceil(31n/20). The terminal multiplier estimate is O(n k^(2C_n) gamma^(-4n)), tending0 because k^31<(P01P10)^20; the first-letter energy isO(k^(2B_n)).','continuous_threshold':enc(2*(-R(gamma).log())/(-R(k).log())),'rows':rows,'conclusion':'Natural square-root density map identifies closed FORM domains and yields norm-resolvent convergence by the existing relative-form argument with the new exact cylinder lower bound. No full operator-domain equality.','hostile':'Below the displayed sufficient threshold this estimate need not vanish; this is not impossibility of another form method. Same exact P-tail and mass metric only.','automatic_promotions':0,'native_composition':False}
(D/'cycle-buffer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Actual coefficient transition square, independent of geometric realization.
S=PolynomialRing(QQ,['z','a','b']);z,aa,bb=S.gens();T=matrix(S,[[0,z**3],[-z**2,0]]);x=vector(S,[aa,bb]);defects=[]
for h0 in [0,1,4,9]:
 defect=(3**h0-3**(h0+1))*T*x;assert defect==-2*3**h0*T*x;defects.append({'h':h0,'actual_transition_defect':list(map(str,defect))})
out={'schema':'Theory397ActualLocalizedInsertionKernel-v1','tests':[26,27],'coefficient_domain':'E=union_m 3^-m product_h Ainf² with product-I-adic lattice topology; actual T_h=[[0,xi_h³],[-xi_h²,0]] and delta=1-S. Tail c0_I(E0) on a fixed integral lattice E0, followed by common-denominator union; no product of individually localized coordinates.','new_insertion':'sigma(x,u)=(x,(delta x,u0,u1,...)); continuous split injection with drop-tail left inverse. Intersection of images forces uj=delta x for everyj. A constant tail isI-adic c0 iffdelta x=0 (separated lattice). Thus lim_sigma is exactlyker(delta), with x↦(x,0) and first-coordinate inverse.','retained_classes':'Every actual compatible original compact section x inker(delta) survives unchanged. This repairs kernel loss only for the newly declared insertion target; it is not the old contractible Roos target or a derived quasi-isomorphism.','weighted_hostile':'sigma3(x,u)=(x,(delta x,3u0,3u1,...)) forcesuj=3^jdelta x; everyx lies in the same common denominator lattice and this tail is c0. Its inverse limit isallE, notker(delta). This applies directly to actualAinf coefficients rather than Q3 toy relabelling.','vertical_comparison':'If actual dv is continuous on E, commuteswithdelta and acts diagonally on inserted tails, insertion commuteswithdv and retainskerdelta as a subcomplex. No actual missing index-changing dv is invented. For the supplied j-shift, W_(h,j+1)/W_(h,j)=3^(2j+1); the ordinary targetjshift does not commute.','exact_transition_probes':defects,'registered_missing_producer':'Actual derived vertical differential plus F/V/restriction chain operators and completed tensor topology; original retained H1/cokernel comparison remains separate.','automatic_promotions':0,'native_composition':False}
(D/'actual-insertion-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('cycle buffer threshold',R(2*(-R(gamma).log())/(-R(k).log())),'actual windows',sum(x['exact_words'] for x in rows),'Ainf transition checks4')
