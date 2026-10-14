from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=matrix(ZZ,[[1,-3],[1,-2]]);J=matrix(ZZ,[[0,1],[-1,0]]);H=block_diagonal_matrix([-3*J,J]);assert R*R+R+1==0
P=PolynomialRing(QQ,['q','b0','b1']);q,b0,b1=P.gens();a=(q-1)/2*identity_matrix(P,2)+q*R;b=b0*identity_matrix(P,2)+b1*R;bb=(b0-b1)*identity_matrix(P,2)-b1*R;ta=block_matrix([[a,b],[3*bb,-identity_matrix(P,2)-a]])
norm=b0*b0-b0*b1+b1*b1;res=3*(1-q*q+4*norm)/4
assert ta*ta+ta+1==res*identity_matrix(P,4)
assert H.inverse()*ta.T*H==-identity_matrix(P,4)-ta
# All mod3 norm classes: integral centralizer entries b=b0+b1R have norm (b0+b1)^2 mod3.
modrows=[]
for x in range(3):
 for y in range(3):
  nn=(x*x-x*y+y*y)%3;assert nn in [0,1];modrows.append([x,y,nn])
rows=[]
for z in json.load(open('campaign-code/theory409/integral-history/as3-gluing-v1.json'))['rows']:
 A=matrix(ZZ,z['antiisometry_mod3']);assert A.det()%3!=0
 # Any commuting operator is 1 on F0 by norm=3, and no cross blocks (coprime F-polynomials).
 # Integral preservation implies (a-I)A and cA divisible3; hence a=I mod3, c=0 mod3.
 for qv in range(-9,10,2):
  av=matrix(ZZ,((qv-1)//2)*identity_matrix(ZZ,2)+qv*R)
  assert all(v%3==0 for v in ((av-1)*A).list())==(qv%3==0)
 rows.append({'antiisometry_mod3':list(map(list,A.rows())),'a_identity_mod3_forces_q_zero_mod3':True,'required_norm_b_mod3':2,'available_integral_norm_b_mod3':[0,1],'status':'NO_POLARIZED_INTEGRAL_DECK_WITH_STATED_F_NORM'})
out={'schema':'Theory412AS3PolarizedNonscalarDeckObstruction-v1','status':'PASS','automatic_promotions':0,'receiver':'The six409 abstract principally quasi-polarized F,V gluing models, not a changed assertion about existence of the actual AS3 curve','centralizer_ring':'K=Q[R], R=F1+I, R²+R+I=0; integral2x2 centralizer=Z[R] because its lower-left coefficient is the R coefficient','nonscalar_order3_normal_form':{'tau':'[[a,b],[3 conjugate(b),-1-a]]','a':'(q-1)/2+q R','b':'b0+b1 R','condition':'q²-4(b0²-b0b1+b1²)=1','q':'odd integer','b0_b1':'integers'},'six_model_tests':rows,'mod3_norm_table':modrows,'proof':['Norm=tau0²+tau0+I=q0pull*q0push implies tau identity on rank2F0 and has no1eigenvalue on rank4F1; coprime F0/F1 characteristic polynomials exclude rational mixing.','A non-scalar2x2 Kmatrix with polynomial X²+X+1 has Ktrace−1 and determinant1. Symplectic adjoint equals inverse=−1−tau, giving displayed normal form. Scalar primitive roots are the separately excluded411 cases.','Lattice B has vectors(e0+A e1)/3 plus integral e1,e2. The image difference under tau has zero e0, so (a−I)A and cA must be divisible3. Invertibility of A mod3 forces a≡I, hence q≡0 mod3.','But the order3 equation then gives Nm(b)≡2 mod3, impossible for b∈Z[R], whose norm is(b0+b1)²mod3. This excludes every rational nonscalar candidate preserving this lattice, not merely bounded coefficients.'],'hostile_relaxed_condition':{'q':7,'b0':2,'b1':4,'order3_norm_equation':7**2-4*(2**2-2*4+4**2)==1,'reason':'Rational polarized order3 operators do exist; their failure is the specific actual gluing integrality requirement.'},'remaining':'The actual crystalline polarized lattice/F and q0 maps must differ from at least one modeled operand. Reconstruct them using actual curve cohomology; do not infer the real curve has no deck automorphism.'}
(D/'as3-polarized-deck-obstruction-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS six full nonscalar centralizer obstructions, not boundedsearch')
