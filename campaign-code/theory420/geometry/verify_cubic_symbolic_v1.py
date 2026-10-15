from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();saved=json.load(open(D/'cubic-closure-output-v1.json'));old=json.load(open('campaign-code/theory415/geometry/cubic-normal-tangent-output-v1.json'))
A=PolynomialRing(QQ,18,'t');tt=A.gens();R=PolynomialRing(A,6,'x');x=R.gens();basegens=list(map(R,old['generator_order']));baseL=list(map(R,old['F_lift']));M0=matrix(R,[[x[0],x[1],x[3]],[x[1],x[2],x[4]]]);VB=matrix(QQ,saved['slice_basis']).transpose();p=VB*vector(A,tt);M=copy(M0);n=0
for i in range(2):
 for j in range(3):
  for k in range(6):M[i,j]+=p[n]*x[k];n+=1
m2=[prod(x[i]**e[i]for i in range(6))for e in IntegerVectors(2,6)];Q=basegens[3]
for mon in m2:Q+=p[n]*mon;n+=1
L=copy(baseL)
for i in range(4):
 for k in range(6):L[i]+=p[n]*x[k];n+=1
assert n==81
pairs=[(0,1),(0,2),(1,2)];gg=[M[0,a]*M[1,b]-M[0,b]*M[1,a]for a,b in pairs]+[Q];phi=sum(L[i]*gg[i]-baseL[i]*basegens[i]for i in range(4))
m3=[prod(x[i]**e[i]for i in range(6))for e in IntegerVectors(3,6)];coefs=vector(A,[phi.monomial_coefficient(mon)for mon in m3]);J=matrix(QQ,[[f.derivative(t).constant_coefficient()for t in tt]for f in coefs]);assert J.rank()==10
ann=J.left_kernel().basis_matrix();assert (ann*coefs).is_zero();piv=list(J.transpose().pivots());eqs=[coefs[i]for i in piv];assert len(eqs)==10
assert all(f.constant_coefficient()==0 and f.degree()<=3 for f in eqs)
out=dict(schema='Theory420CubicSymbolicSliceVerification-v1',status='PASS',parameter_count=18,equation_count=10,jacobian_rank=10,all56_cubic_coefficients_in_fixed_rank10_image=True,ten_equations=list(map(str,eqs)),independent_equation_rows=piv,source_slice_basis='cubic-closure-output-v1.json',method='Independent direct substitution of all81parameters in actual matrix,quadric andlinearF lift; collect56x-cubiccoefficients and annihilate by46independent linearfunctionals.',automatic_promotions=0,seconds=time.time()-start)
(D/'cubic-symbolic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS directpolynomial',time.time()-start)
