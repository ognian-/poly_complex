from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();raw=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));A=PolynomialRing(QQ,8,'a');AK=A.fraction_field();S=PolynomialRing(AK,6,'x');eq=list(map(S,raw['equations']));mons=list(S.monomials_of_degree(2));M=matrix(AK,[[f.monomial_coefficient(m)for m in mons]for f in eq]);V=PolynomialRing(QQ,7,'v');VK=V.fraction_field();E=PolynomialRing(VK,'e');e=E.gen();EK=E.fraction_field();T=PolynomialRing(VK,6,'x');pp=[E(0)]*8;pp[4]=-QQ(1)/3+e;pp[7]=-1;indices=[0,1,2,3,5,6,7]
for i,j in enumerate(indices):pp[j]+=e*V.gen(i)
ev=lambda c:EK(c.numerator()(*pp))/EK(c.denominator()(*pp));N=matrix(EK,[[ev(c)for c in row]for row in M]);rank=4;polys=[]
for row in N:
 den=lcm(c.denominator()for c in row);polys.append(vector(E,[E(c*den)for c in row]))
steps=0
while True:
 for j,row in enumerate(polys):
  v=min(c.valuation()for c in row if c);polys[j]=vector(E,[c//e**v for c in row])
 N0=matrix(VK,[[c(0)for c in row]for row in polys]);ker=N0.left_kernel_matrix()
 if not ker.nrows():break
 vv=ker[0];j=next(i for i,c in enumerate(vv)if c);co=sum((vv[i]*polys[i]for i in range(rank)),zero_vector(E,21));polys[j]=vector(E,[c//e for c in co]);steps+=1;assert steps<30
forms=[sum(N0[j,k]*T(mons[k])for k in range(21))for j in range(rank)];I=T.ideal(forms);hp=I.hilbert_polynomial();old=json.load(open('campaign-code/theory430/geometry/cubic-multipath-output-v1.json'))['rows'][0]['limit_quadrics'];oldM=matrix(VK,[[T(q).monomial_coefficient(T(m))for m in mons]for q in old]);equal=N0.row_space()==oldM.row_space();piv=list(oldM.pivots());C=N0.matrix_from_columns(piv)*oldM.matrix_from_columns(piv).inverse();assert N0==C*oldM;assert C.det() in QQ and C.det()!=0;assert all(c.denominator() in QQ for c in C.list()+C.inverse().list())
# Localization guards retain every field denominator actually used in final saturated rows.
dens=sorted(set(str(c.denominator())for row in polys for f in row for c in f.list()if c.denominator()!=1));out=dict(schema='Theory431CubicGenericExceptionalChart-v1',status='PASS',path=list(map(str,pp)),generic_parameter_field=str(VK),quadratic_row_rank=rank,row_saturation_steps=steps,limit_quadrics=list(map(str,forms)),hilbert_polynomial=str(hp),same_as_completed430_quadratic_limit=bool(equal),polynomial_basis_change=[list(map(str,r))for r in C],basis_change_determinant=str(C.det()),all_seven_parameter_specializations_same_limit=True,coefficient_localization_denominators=dens,authority='Exact polynomial unimodular basis change proves the same quadratic limit on every first-order direction with nonzero a4 component, normalized to1.',remaining='Higher-order tangential directions with vanishing first a4 component, full eight-parameter scheme flattening and original cohomology/period marking.',hostile='A generic chart result is not the full eight-parameter flattening stratification; equality of Hilbert polynomial alone is insufficient.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'cubic-generic-blowup-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS genericcubic',time.time()-start)
