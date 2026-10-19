"""Exact ordinary closed-cover Cech obstruction on actual split octic normal cones."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
rows=[]
for b in [2,3]:
 # a^8=b^8+1; c=sqrt2*a^4 has c²=2(b^8+1).
 K=QuadraticField(2*(b**8+1),'c');c=K.gen();T=PolynomialRing(K,'t');t=T.gen();q=t**4-c*t*t+1
 assert q.is_irreducible();L=K.extension(q,'lam');lam=L.gen();slopes=[lam,-lam,1/lam,-1/lam]
 assert len(set(slopes))==4 and all(s**4-L(c)*s*s+1==0 for s in slopes)
 assert q.discriminant()==64*(b**8-1)**2
 ranks=[]
 for n in [2,3,4]:
  dimensions=[]
  for degree in range(1,7):
   V=matrix(L,[[s**j for j in range(degree+1)]for s in slopes[:n]])
   rank=V.rank();assert rank==min(n,degree+1);dimensions.append(n-rank)
  assert sum(dimensions)==(n-1)*(n-2)//2
  ranks.append(dict(branches=n,positive_degrees=list(range(1,7)),H1_dimensions=dimensions,total_H1_length=sum(dimensions),higher_positive_cohomology=0))
 Labs=L.absolute_field('z');from_abs,to_abs=Labs.structure();aslope=[to_abs(s)for s in slopes]
 P=PolynomialRing(Labs,names=('u','v','w'));u,v,w=P.gens();I=[P.ideal(u,w-s*v)for s in aslope]
 prior=I[0].intersection(I[1]).intersection(I[2]);assert prior==P.ideal(u,prod(w-s*v for s in aslope[:3]))
 den=prior+I[3];assert den==P.ideal(u,w-aslope[3]*v,v**3)
 # m/den has dimension2, whereas S/den has dimension3.
 assert den.vector_space_dimension()==3
 rows.append(dict(actual_b=b,actual_a_power8=b**8+1,quartic=str(q),splitting_degree=int(L.absolute_degree()),slopes=list(map(str,slopes)),graded_checks=ranks,T4_length=2,actual_normal_cone_polynomial=True))
P=PolynomialRing(QQ,names=('u','v','w'));u,v,w=P.gens();A=P.ideal(u,v);B=P.ideal(u,w);C=P.ideal(u,v-w)
num=(A+C).intersection(B+C);den=A.intersection(B)+C
assert num==P.ideal(u,v,w) and den==P.ideal(u,v-w,v*v)
assert den.reduce(v)!=0 and den.reduce(v*v)==0
# Triple intersection proper obstruction; repeated roots fail source receiver guard.
Q=PolynomialRing(QQ,'t');t=Q.gen();assert (t**4-2*t*t+1).discriminant()==0
source=Path('../poly-assist/sources/arxiv/2610.13450/source/Conca-Tsakiris-JA26.tex')
out=dict(schema='Theory434OcticOrdinaryCechObstruction-v1',status='PASS-EXACT-ACTUAL-NORMAL-CONE',source=dict(path=str(source),sha256=hashlib.sha256(source.read_bytes()).hexdigest(),locations='ordinarytensor281-285; longex310-316; triple334-341'),actual_changed_normal_cones=rows,generic_theorem='On the split generic octic fourbranch normalcone, ordinaryclosedcoverCech H1 has graded dimensions2 in degree1 and1 in degree2, total length3; H^i=0 for i>=2. PairH1=0, tripleH1length1.',normal_receiver='S=k[u,v,w], I_i=(u,w-lambda_i v), fourdistinctactualquarticroots',generic_guard='Characteristic0 branchsplittingfield, a*b*x5 nonzero and b^8!=1; no unprovided geometricconductor/deformation comparison.',hostiles=['Repeatedquartic atb^8=1 fails distinctrootguard','Paircover is exact; extrapolatingpairlocalgluing tofourfails','Ordinarytensor is not derivedtensor','Normalcone gradedcohomology not globalformalgeometry'],global_formal_receiver_realized=False,automatic_promotions=0)
(D/'octic-cech-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualb2,b3: H1graded2,1; T4length2')
