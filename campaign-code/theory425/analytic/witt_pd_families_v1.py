"""Root-depth V formulas and nonunique classical PD structures on actual image ideals."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;P=PolynomialRing(GF(3),names=('t','d'));t,d=P.gens()
def trunc(f,n=27):return P(sum(c*t**ij[0]*d**ij[1]for ij,c in P(f).dict().items()if ij[1]<n))
def gp(x,n,c):
 x=trunc(x)
 if any(ij[1]<9 for ij in x.dict()):raise ValueError('actual PD image ideal(d9) required')
 if n==0:return P(1)
 if n==1:return x
 if n==2:return trunc(x*x/GF(3)(2))
 if n==3:
  a=P(sum(v*t**ij[0]*d**(ij[1]-9)for ij,v in x.dict().items()));return trunc(a**3*c*d**18)
 return P(0)
xs=[d**9,(1+t)*d**9+d**10,t*t*d**12+d**18,d**18,t*d**26];cs=[P(0),P(1),t+t*t];rows=[]
for c in cs:
 checks=0
 for x in xs:
  for y in xs:
   for n in range(7):
    assert gp(trunc(x+y),n,c)==trunc(sum(gp(x,i,c)*gp(y,n-i,c)for i in range(n+1)));checks+=1
  for a in [t,d,1+t+d]:
   for n in range(1,7):assert gp(trunc(a*x),n,c)==trunc(a**n*gp(x,n,c));checks+=1
  for m in range(1,6):
   for n in range(1,6):
    assert trunc(gp(x,m,c)*gp(x,n,c))==trunc(binomial(m+n,m)*gp(x,m+n,c));checks+=1
    coeff=factorial(m*n)//(factorial(m)*factorial(n)**m)
    assert gp(gp(x,n,c),m,c)==trunc(coeff*gp(x,m*n,c));checks+=1
 rows.append(dict(c=str(c),gamma3_d9=str(gp(d**9,3,c)),all_PD_controls=checks))
# Originalsource quotient Abar=F3[t,e]/e9 -> B, e->d3, with correspondinggamma3(e3)=c e6.
Q=PolynomialRing(GF(3),names=('t','e'));u,e=Q.gens()
def trA(f):return Q(sum(c*u**ij[0]*e**ij[1]for ij,c in Q(f).dict().items()if ij[1]<10))
roots=[]
for h in [u,u+1,u*u+u]:
 for v in [1,2]:
  j=9//3**v;g=h**(3**v);assert trA((1+e**j*h)**(3**v))==1+e**9*g
  inv=sum((-e**j*h)**m for m in range(10));dt=trA(e**j*h.derivative(u)*inv);de=trA(j*e**(j-1)*h*inv)
  # Omega_A has relation e9 de=0 (10 is1 modulo3).
  de=Q(sum(c*u**ij[0]*e**ij[1]for ij,c in de.dict().items()if ij[1]<9))
  roots.append(dict(h=str(h),root_depth=v,first_unsettled_length=v+1,theta_representative=f'V^{v}({dt} dt + ({de}) de)',ordinary_root_log_nonzero=bool(dt or de),nonzero_after_V_not_inferred=True))
try:gp(d**8,3,t)
except ValueError:hostile=True
else:hostile=False
assert hostile
out=dict(schema='Theory425ActualWittRootAndPDChoice-v1',status='PASS-EXACT-PD-FAMILIES-AND-SOURCE-AXIOM-ROOT-FORMULAS',receiver='A=F3[t,e]/e10 -> B=F3[t,d]/d27, e->d3; classical PD idealJ=(d9), t untruncated',new_root_formula='For v=1,2 andn>v, theta_n(h^(3^v))=V^v(dlog[1+e^(9/3^v)h]_(n-v)). Thisfollowsfrompω=V(Fω), Fdlog[u]=dlog[u], andtheactualrootidentity. Atlengthv+1theordinary differential displayedisexplicit.',root_controls=roots,PD_family='For eachc(t)inF3[t], gamma1(x)=x, gamma2(x)=x²/2, gamma3(a d9)=a³c(t)d18, gamman(x)=0 forn>=4. Theyarewell-definedbecauseann(d9)=(d18); Gamma3valueslandinJ², J³=0. SourceA/(e9)hascompatiblegamma3(a e3)=a³c(t)e6.',PD_controls=rows,all_length_proof='Additionforn3usesFrobeniusadditivityandJ³0; mixedtermsforn>=4landinJ³. Scalingisexplicit. Productswithgamma3landinJ³exceptgamma0; gamma2²inJ4. Iteratedgamma_m(gamma_nx) vanishesform,n>=2becausegamma2/gamma3landinJ²,and sourcecoefficientsforpossiblemn2or3arethetrivialm1orn1cases. ThusallPDaxioms holdatallindices.',new_boundary='TheactualclassicaltargethasinfinitelymanyPDstructurescompatiblewiththesamesingularringmap andallkilltheoldlogfamily. UnderlyingringandPDexistence alone do notchooseaNygaard/prismaticcomparison. Theseareexplicitchoices,notaninitial/universalPD-envelope claim.',hostile_wrong_ideal_rejected=hostile,remaining='DeterminekernelofVonthedisplayedordinarylogforms, inparticulartheta2(t3), fullpositiveWittkernel/cokernelwithF,V,R,d; actualderived/prismaticNygaard andsolidtensor/limits; separateoriginalsmoothAS3markingremain.',source='HesselholtDefinition2.1projectionformula,Fdlog andLemma7.2; Stacks07GKdividedpoweraxioms',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'witt-pd-families-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',rows,'rootforms',len(roots))
