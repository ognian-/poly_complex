from sage.all import *
from pathlib import Path
from itertools import combinations
import json,hashlib
D=Path(__file__).parent
p=json.load(open('campaign-code/theory406/geometry/A5-derham-output-v1.json'));M=matrix(GF(3),p['rows'][0]['F']);rows=[]
for dd in [1,2,3,4]:
 K=GF(3**dd,'a');a=K.gen();basis=[a**i for i in range(dd)]
 for k in range(5):
  inds=list(combinations(range(4),k));W=matrix(K,[[M.matrix_from_rows_and_columns(I,J).det()for J in inds]for I in inds]);n=len(inds)
  def op(v):return W*vector(K,[z**3 for z in v])
  cols=[]
  for j in range(n):
   for b in basis:
    e=zero_vector(K,n);e[j]=b;v=op(e);cols.append(sum([([z]if dd==1 else list(z._vector_()))for z in v],[]))
  L=matrix(GF(3),cols).transpose();N=identity_matrix(GF(3),n*dd)-L
  ker=n*dd-N.rank();assert ker==(1 if k==0 else 0)
  if k>0: assert L**3==0
  rows.append({'extension_degree':dd,'degree':k,'F3_dimension':n*dd,'kernel_1minus_semilinear_F':int(ker),'cokernel_1minus_semilinear_F':int(ker)})
out={'schema':'Theory410ActualA5SemilinearExteriorFibre-v1','input':'Actual A5=J(y2=x5−1)/F3 de Rham Frobenius in inherited marked basis','rows':rows,'unbounded_argument':'For each finite unramified residue extension F3^d, positive-degree exterior Frobenius is nilpotent and 1−F is an additive F3-isomorphism. On degree0 it is 1−sigma, with kernel F3 and cokernel F3 via trace, independent of d. This is not a kernel of dimension1 over F3^d; treating sigma as identity incorrectly produces F3-dimension d.','integral_guard':'Positive-degree crystalline F has positive slopes, and its integral reduction is nilpotent, so the unscaled additive 1−F on complete Witt modules is invertible by the convergent geometric series. This is not a divided-F Nygaard result or a total chain calculation.','hostile':'For d2,d3,d4 the degree0 F3 kernel is1 rather than d. Replacing 1−F by F gives different dimensions.','remaining':'Original integral total chain, filtration, Tate twists, rank10/full95, singular Witt and physical/solid maps.','automatic_promotions':0};(D/'A5-unramified-semilinear-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Check actual conjugation identities for the map used in the twisted trace norm.
K=GF(729,'a');g=K.multiplicative_generator();ii=g**182;alpha=g**91
assert alpha**4==-1 and alpha**52==-1 and alpha**78==-ii
R=PolynomialRing(K,names=('V','W'));V,W=R.gens();I=R.ideal(W**2-V**4-1);gb=I.groebner_basis()
# q(W,V)=(2(W+1)/V2,4(W+1)/V3); q(-W,V)=T0-q(W,V).
# Addition by T0=(0,0) on E gives x->-1/x,y->y/x2; negation flips y.
x=2*(W+1)/V**2;y=4*(W+1)/V**3;xc=2*(1-W)/V**2;yc=4*(1-W)/V**3
assert (xc+1/x).numerator().reduce(gb)==0
assert (yc+y/x**2).numerator().reduce(gb)==0
# L scales V by i: q(L point)=iota q(point), no translation.
assert 2*(W+1)/(ii*V)**2==-x and 4*(W+1)/(ii*V)**3==ii*y
p2=json.load(open(D/'Hermitian-explicit-twisted-trace-output-v1.json'));A=matrix(GF(2),json.load(open('campaign-code/theory407/geometry/Hermitian-CRT-descent-output-v1.json'))['full_J7_2torsion_Frobenius']);J=matrix(GF(2),[[1,1],[0,1]]);C=matrix(GF(2),p2['psi_mod2']);B=matrix(GF(2),p2['triple_mod2']);T=block_matrix([[zero_matrix(GF(2),2),zero_matrix(GF(2),2),J],[J,zero_matrix(GF(2),2),zero_matrix(GF(2),2)],[zero_matrix(GF(2),2),J,zero_matrix(GF(2),2)]])
assert B*A==T*B and B.is_invertible()
checks={'schema':'Theory410TwistedTraceDescentIndependentChecks-v1','j_inverse_j_Frob27':'(x,y)→(−x,−i*y)=−iota','q_Frob27':'T0−q as curve map; hence −q on Jacobians','lift_iota':'diag(1,g26,1), since (g26)^7=i','psi_after_identification':'(F_M+iota F_(M27))/2 = (F_M+F_(diag(1,g26,1)M27))/2','actual_F3_intertwining':'B A=T B checked independently, with cyclic twisted target Frobenius','isogeny_proof':'If the kernel identity component had positive dimension, its abelian reduced identity component would contain nonzero geometric 2-torsion (char3). Injectivity on full2-torsion excludes this, so equal-dimension source and target make the map an isogeny. Its finite kernel has no2-primary subgroup, hence odd length/degree, including any3-primary inseparable part.','degree_not_15':'15 is the scalar norm of one elliptic map psi, not the degree of the threefold isogeny.','automatic_promotions':0};(D/'Hermitian-trace-independent-checks-v1.json').write_text(json.dumps(checks,indent=2)+'\n')
print('PASS A5 all exterior semilinear fibres and actual twisted trace conjugation/descent')
