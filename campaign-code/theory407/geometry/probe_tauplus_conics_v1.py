from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K0=CyclotomicField(12);zz=K0.gen();ii=zz**3;P=PolynomialRing(K0,'b');b=P.gen();K=K0.extension(b**3-3,'b');b=K.gen();ii=K(ii);zeta=K(zz**4)
R=PolynomialRing(K,names=('t','z','u','V'));t,z,u,V=R.gens();F=V*V-t*z*(t*t-z*z)*(t*t-4*z*z)+u**6;cycles=[]
for fam,c0,eps,scale in [('minus',K(-1),-1,K(1)),('plus',-1/(b*b),1,K(3))]:
 for j in range(3):
  c=c0*zeta**j;alpha=ii/(scale*c);q=c*u*u-t*z;B=alpha*u*(t*t+eps*2*z*z)
  assert F(V=B).reduce([q])==0
  assert B(-t,z,ii*u,V)==-(-ii*B)
  # actual tau fixes ideal, g switches sheets, sigma sends c to c*zeta.
  assert q(t,z,-u,-V)==q and B(t,z,-u,-V)==-B
  assert (c*zeta)*(zeta*u)**2-t*z==q
  cycles.append({'family':fam,'j':j,'c':c,'alpha':alpha,'eps':eps,'quadric':q,'cubic':B})
# Each smooth conic param t=p²,z=c q²,u=pq gives scheme intersections by homogeneous gcd.
Q=PolynomialRing(K,names=('p','q'));p,q=Q.gens()
def intersection(i,j):
 if i==j:return -2
 a,bb=cycles[i],cycles[j];vv=[p*p,a['c']*q*q,p*q,0]
 qa=Q(bb['quadric'](*vv));vb=Q((bb['cubic']-a['cubic'])(*vv));g=qa.gcd(vb);return int(g.total_degree())
G=matrix(ZZ,6,6,intersection);assert G==2*ones_matrix(ZZ,6)-4*identity_matrix(ZZ,6)
B=matrix(ZZ,[[1,-1,0,0,0,0],[0,1,-1,0,0,0],[0,0,0,1,-1,0],[0,0,0,0,1,-1]]);GG=B*G*B.transpose();assert GG==block_diagonal_matrix(matrix(ZZ,[[-8,4],[4,-8]]),matrix(ZZ,[[-8,4],[4,-8]]))
out={'schema':'Theory407OriginalTauPlusGMinusConics-v1','receiver':'Original characteristiczero a2 K3 V²=tz(t²−z²)(t²−4z²)−u6, weightedP(1,1,1,3)','field':'Q(zeta12,b),b³=3; i=zeta12³,zeta3=zeta12⁴; any fixedcompatible complexembedding, bchosenpositivefororiginalmarking','conics':[{'family':a['family'],'sigma_index':a['j'],'c':str(a['c']),'alpha':str(a['alpha']),'ideal':[str(a['quadric']),'V−('+str(a['cubic'])+')'],'parametrization':['t=p²','z=cq²','u=pq','V=alpha*pq*(p4+eps2c²q4)'],'saturated_prime_multiplicity':1}for a in cycles],'containment_proof':'Direct polynomial division F(V=B) by c*u²−tz equalszero in the exactnumberfield. Quadratic conic smoothsincec!=0, projectiongraph thereforeprime/saturated.','symmetries':{'tau':'(t,u,z,V)→(t,−u,z,−V); eachconicfixed','g':'(t,u,z,V)→(−t,i*u,z,−i*V); gR isoppositesheet on samequadric; R+gR=2h','sigma':'u→zeta3*u, sendsc→zeta3*c'},'Gram6':[[int(x)for x in row]for row in G],'difference_matrix4x6':[[int(x)for x in row]for row in B],'Gram4':[[int(x)for x in row]for row in GG],'determinant4':int(GG.det()),'rank4':int(GG.rank()),'exact_character_statement':'EachdifferenceR_j−R_j+1 is taufixed,gminus andkilledby1+sigma+sigma². Thusit lies in originalsigma-noninvarianttauplusgminus algebraic4; the nondegenerateGram proves all4 rationaldirections spanned.','intersection_proof':'Distinctprojectedconicsmeet only[t:z:u]=[1:0:0],[0:1:0]. Homogeneousgcd ofrestrictions ontheexplicitP1parameterization hasdegree2, preservinglocalmultiplicity.','elliptic_quotient_discovery':'Tauquotient hasX=P/u²,Y=P*V/u³ andY²=X³−P². ItssectionsX=c(t²−z²)(t²−4z²),Y=i(t²−z²)(t²−4z²)(t²−2z²),orY=i/3*(...)(t²+2z²), lift totheseconics.','original_coordinate_matrix_computed':False,'integral_saturation':False,'historical_eight_embedding_inferred':False,'automatic_promotions':0}
(D/'tauplus-conics-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS originaltauplusgminusK4 actualconics, Gramdet',GG.det())
