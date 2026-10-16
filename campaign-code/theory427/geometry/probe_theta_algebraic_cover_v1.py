from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;data=json.load(open('campaign-code/theory423/integral-history/central-divisor-v1.json'));E=matrix(ZZ,data['Riemann_form']);M=matrix(ZZ,data['Hom_period_matrix']);assert M.det()==72
# Coordinates ordered G real pair, F real pair. h(x,y)=(9x,y-phi(x)).
H=block_matrix(ZZ,[[9*identity_matrix(ZZ,2),zero_matrix(ZZ,2)],[-M,identity_matrix(ZZ,2)]]);Ep=H.T*E*H
J=matrix(ZZ,[[0,1],[-1,0]]);expect=block_diagonal_matrix(81*J,9*J)
assert Ep==expect and H.det()==81
R=PolynomialRing(QQ,names=('a','b','x','y'));a,b,x,y=R.gens();I=R.ideal(y*y-x**3-a*x-b)
def basis(n):
 return [(i,0)for i in range(n//2+1)if 2*i<=n]+[(i,1)for i in range(max(0,(n-3)//2+1))if 2*i+3<=n]
def multiply(u,v):
 i,j=u;k,l=v
 if j+l<2:return {(i+k,j+l):R(1)}
 return {(i+k+3,0):R(1),(i+k+1,0):a,(i+k,0):b}
rows=[]
for n in [1,2]:
 BG=basis(81*n);BF=basis(9*n);assert len(BG)==81*n and len(BF)==9*n;Gtarget=set(basis(162*n));Ftarget=set(basis(18*n));checks=0
 for bs,tar in [(BG,Gtarget),(BF,Ftarget)]:
  for u in bs:
   for v in bs:
    out=multiply(u,v);assert set(out)<=tar
    assert I.reduce(x**u[0]*y**u[1]*x**v[0]*y**v[1]-sum(c*x**w[0]*y**w[1]for w,c in out.items()))==0;checks+=1
 rows.append(dict(n=n,G_basis=BG,F_basis=BF,external_basis_count=len(BG)*len(BF),elliptic_multiplication_checks=checks,descended_expected_dimension=9*n*n,cover_group_order=81,all_product_reductions=True))
# Retained conductor a=(Q2,0) pulls back to (Q2,phi(Q2)); phi factors[2], so phi(Q2)=0.
assert H*vector(QQ,[0,QQ(1)/2,0,0])-vector(QQ,[0,QQ(1)/2,0,0]) in ZZ**4
out=dict(schema='Theory427AlgebraicThetaSplittingCover-v1',status='PASS-PULLBACK-SECTIONS',cover='h:GxF→GxF, (x,y)↦([9]x,y−phi(x)), phi actual retained degree72 map',integral_cover_matrix=[list(map(int,row))for row in H],pulled_Riemann_form=[list(map(int,row))for row in Ep],degree=81,pulled_line_bundle='h*Theta ≅ O_G(81[0]) external_tensor O_F(9[0]) after normalized exact divisor rigidification',rows=rows,proof='The exact current Riemann form diagonalizes under H. Restrict the actual signed graph divisor: on G, degrees(8phi)^2−63[9]^2+8phi^2=4608−5103+576=81; on F degree1+8=9. Every even-degree map in this calculation contains the full2-torsion in its kernel, whose sum vanishes, so there is no residual2-torsion restriction. The normalized see-saw theorem therefore identifies the pullback line bundle, beyond its NS class. Standard Weierstrass pole bases give729 actual algebraic sections of h*Theta and2916 for its square, with exact product reductions. Descending to nine sections still requires the actual81-element theta-group linearization.',kernel='K={(P,phi(P)):P inG[9]}; finite etale in characteristiczero',Miller_adapter='For a named9-torsionP, f_(9,-P)^9 onG times f_(9,-phiP) onF supplies the divisor of a deck multiplier. Their scalar cocycle must be fixed by the original pullback rigidification before taking invariants.',conductor='Since9Q2=Q2 andphi(Q2)=0, the conductor translation lifts to the same(Q2,0); actual gluinglambda andN twists remain.',hostile='Characteristic3 makes h inseparable and invalidates the etale invariant-dimension argument; arbitrary scalar choices in Miller multipliers need not satisfy the81-element group law.',remaining='Actual torsion coordinates/field and coherent Miller scalars, nine invariant sections, all81 descended product constants, rational descent and original15/6/134/Work2 comparisons',automatic_promotions=0,root_adjudicated=False)
(D/'theta-algebraic-cover-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS algebraic theta cover and basis',[(r['n'],r['external_basis_count'])for r in rows])
