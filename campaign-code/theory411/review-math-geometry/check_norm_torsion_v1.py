"""Independent native Jacobian and norm-polynomial checks on actual pinned maps."""
from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();a=json.load(open('campaign-code/theory410/root/marking/conic-elliptic-maps-output-v1.json'))
R0=PolynomialRing(QQ,'x');Kb=NumberField(R0(a['field_polynomial']),'k');k=Kb.gen();T=PolynomialRing(Kb,'r');r0=T.gen();K=T.quotient(r0**3-3,'r');r=K.gen();R=PolynomialRing(K,'x');x=R.gen();env=dict(k=K(k),r=r,x=x);P=x*(x*x-1)*(x*x-4)
polys={}
for row in a['maps']:
 q=R(sage_eval(row['Q2'],locals=env));b=R(sage_eval(row['B3'],locals=env));assert b*b-q**3==P and q.gcd(b)==1
 # Degree-three and degree-two leading coefficients are needed at infinity.
 assert q.degree()==2 and b.degree()==3
 polys[row['catalog_index']]=(q,b)
U=PolynomialRing(K,'u');u=U.gen();triples=[]
for i in [24,27,48,51]:
 q,b=polys[i];assert all(polys[i+j][1]==b for j in range(3))
 assert prod(u*u+U(polys[i+j][0](x=0))for j in range(3))==u**6+U(b(x=0)**2-P(x=0))
 # Repeat the identity in a bivariate ring to retain all coefficients.
S=PolynomialRing(K,names=('x','u'));xx,uu=S.gens()
for i in [24,27,48,51]:
 q,b=polys[i];qs=[S(polys[i+j][0](x=xx))for j in range(3)];bb=S(b(x=xx));pp=S(P(x=xx))
 assert prod(uu**2+q0 for q0 in qs)==uu**6+bb**2-pp
 assert len(set(qs))==3
 triples.append(i)
print('12 actual norm identities and four homogeneous factor triples reconstructed',time.time()-start,flush=True)
C=HyperellipticCurve(P);J=C.jacobian()(K);ids=[24,27,48,51];pts=[];pairs=[]
for i in ids:
 q,b=polys[i];p=J([q.monic(),b%q]);assert p!=J(0) and 3*p==J(0);pts.append(p)
assert pts[1] not in [J(0),pts[0],-pts[0]]
assert pts[2]==pts[0]-pts[1] and pts[3]==pts[0]+pts[1]
for n,i in enumerate(ids):
 for j in ids[n+1:]:
  q,b=polys[i];Q,B=polys[j];assert q.gcd(Q)==1
  val=(-Q.leading_coefficient()**3)/(-q.leading_coefficient()**3)*(B-b).resultant(Q.monic())/(b-B).resultant(q.monic())
  assert val==1;pairs.append([i,j])
print('actual native torsion coordinates and all six BFT pairings reconstructed',time.time()-start,flush=True)
# Independent finite-dimensional derivative inverse: direct coefficient matrix.
der=[]
for i in ids:
 q,b=polys[i];cols=[2*b*x**j for j in range(4)]+[-3*q*q*x**j for j in range(3)]
 N=matrix(K,[[f[j]for f in cols]for j in range(7)]);assert N.rank()==7
 # Coprime homogeneous forms give the Sylvester-type determinant argument; exact rank checks the actual receiver.
 der.append({'catalog_index':i,'rank':7})
out={'schema':'Theory411IndependentNormTorsionReview-v1','automatic_promotions':0,'actual_norm_maps':12,'triple_factorizations':triples,'generic_multiplicity_one':'coprime B,Q; distinct q factors; leading coefficients nonzero; literal ideal association audited in source and independently replayed separately','native_Jacobian_coordinates':[[1,0],[0,1],[1,2],[1,1]],'native_order3_checks':4,'pairing1_pairs':pairs,'isotropic_dimension':2,'maximal_isotropic':True,'norm_derivative_ranks':der,'source':'BFT section2 Lemma4 with monic H and lambda=-lc(Q)^3; odd-degree model uses the same finite-fiber divisor proof, kappa=2 infinity','elapsed_seconds':time.time()-start}
(D/'norm-torsion-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS norm torsion and etale derivative',time.time()-start,flush=True)
