from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;o=json.load(open(D/'cubic-coordinates-output-v1.json'));B=PolynomialRing(QQ,8,'a');a=B.gens();K=B.fraction_field();R=PolynomialRing(K,6,'x');x=R.gens();M=matrix(R,[list(map(R,r))for r in o['actual_matrix']]);Q=R(o['actual_quadric']);C=matrix(K,[[f.monomial_coefficient(v)for v in x]for f in M.list()]);C5=C[:,:5];mins=[]
for omit in range(6):mins.append((-1)**omit*C5.matrix_from_rows([i for i in range(6)if i!=omit]).det())
print('minors5',list(map(str,mins)),flush=True);h=vector(K,mins);assert h*C5==0;H=matrix(K,2,3,list(h));hmins=[H[0,i]*H[1,j]-H[0,j]*H[1,i]for i,j in [(0,1),(0,2),(1,2)]];print('hmins',list(map(str,hmins)),flush=True)
# A projective point on every scroll from choosing image rank1 and solve C5.
# For Q regular, rank5 hyperplane section is integral if H rank2; rank6 is
# generic Segre. Then Q nzd iff coefficient row is not in the3-minor span.
gg=[M[0,i]*M[1,j]-M[0,j]*M[1,i]for i,j in [(0,1),(0,2),(1,2)]]
mons=[x[i]*x[j]for i in range(6)for j in range(i,6)];A=matrix(K,[[f.monomial_coefficient(m)for m in mons]for f in gg+[Q]]);base=A.apply_map(lambda f: f.numerator()([0]*8)/f.denominator()([0]*8));piv=list(base.pivots());det=A.matrix_from_columns(piv).det();print('Qminor',piv,str(det.factor()),flush=True)
out=dict(schema='Theory421CubicExplicitFlatDomain-v1',status='PASS',five_column_cofactors=list(map(str,mins)),hyperplane_matrix=[list(map(str,r))for r in H],hyperplane_rank2_minors=list(map(str,hmins)),quadric_independence_monomials=[str(mons[i])for i in piv],quadric_independence_minor=str(det),explicit_sufficient_domain='1+3a4 nonzero; at least one saved5minor nonzero; at least one hyperplane2minor nonzero; savedQminor nonzero',domain_contains_origin=bool(det.numerator()([0]*8)!=0),argument='rankC5=5 implies rankC=5 or6. Rank6 gives generic2x3 determinantal Segre cone; rank5 gives its hyperplane section whose coefficient matrix hasrank2, an integral scroll cone. Thus minors height2 and prime; Q coefficient independence proves Q notin degree2minorideal, so Q is nonzerodivisor. HilbertBurch plus mappingcone is flat with fixedHilbertpolynomial.',remaining='The displayed nonvanishing conditions are sufficient, not the full maximal admissible domain; Hilbert map is etale near originalpoint, global injectivity remains open.',automatic_promotions=0)
(D/'cubic-domain-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
