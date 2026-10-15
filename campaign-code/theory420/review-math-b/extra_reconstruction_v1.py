from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
OUT=Path(__file__).parent
P=PolynomialRing(QQ,'r');r=P.gen();K=NumberField(r**4-2*r*r-QQ(1)/3,'r',embedding=(AA(1)+2*AA(3).sqrt()/3).sqrt());r=K.gen()
a=9-30*r*r;b=42*r-70*r**3
F=EllipticCurve(K,[a,b]);jp=F.j_invariant().minpoly();assert str(jp)=='x^2 - 153542016*x - 1790957481984'
# The actual order3 x equation is the E_i division polynomial divided by3.
E=EllipticCurve(K,[-1,0]);assert E.division_polynomial(3)(r)==0
old=json.load(open('campaign-code/theory419/integral-history/central-quotient-polarization-v1.json'));row=next(z for z in old['rows']if z['central_quotient_vector']==[1,2,2]);S=matrix(ZZ,row['isogeny_columns']);Q=matrix(ZZ,row['pullback_polarization']);Si=S.inverse()
ker=set(tuple(x-floor(x)for x in Si*vector(ZZ,v))for v in product(range(4),repeat=4));assert len(ker)==8
assert sorted(lcm(x.denominator()for x in v)for v in ker)==[1,2,2,2,4,4,4,4]
assert all(vector(QQ,u)*Q*vector(QQ,v)in ZZ for u in ker for v in ker)
out=dict(schema='Theory420ReviewBExactCentralEquations-v1',authority='independent exact field reconstruction of existing new quotient',field_polynomial='r^4-2r^2-1/3',embedding='positive real r with r^2=1+2sqrt(3)/3',Weierstrass_a=str(a),Weierstrass_b=str(b),division4_polynomial=str(F.division_polynomial(4)),j_minpoly=str(jp),kernel_structure=[2,4],kernel_isotropic=True,guard='These exact algebraic formulas replace decimal question-mark serialization only; normalized period labels still must select the marked4torsion points, and surface quotient equations remain open.',automatic_promotions=0)
(OUT/'central-exact-equations-v1.json').write_text(json.dumps(out,indent=2)+'\n')
raw=json.load(gzip.open('campaign-code/theory419/root/marking/ns-cellular-prym-matrices-v1.json.gz','rt'));haar=json.load(gzip.open('campaign-code/theory419/root/marking/ns-cellular-haar-matrices-v1.json.gz','rt'));J=matrix(QQ,raw['cover']['intersection']);Es=[matrix(QQ,x)for x in haar['H1_averages']];Ps=[Es[0]]+[Es[i]-Es[i-1]for i in range(1,5)];M=sum((A.T*A for A in Ps),matrix(QQ,98))
assert sum(Ps)==1 and all(P*Q==0 for i,P in enumerate(Ps)for j,Q in enumerate(Ps)if i!=j)
assert all(E.T*M==M*E for E in Es)
defect=(J.inverse()*M)**2+1;assert defect!=0
out=dict(schema='Theory420ReviewBHodgeMetric-v1',actual_Haar_ranks=[A.rank()for A in Es],rational_M_positive_by_sum_of_squares=True,rational_M_not_Hodge=True,genuine_hodge_proof='On actual compact smooth complex NS curve, deck maps are holomorphic; on real1forms Hodge star is conformally invariant. They preserve the harmonic metric, so subgroup averages and nested differences are orthogonal. Transport to H1 uses the dual metric and stated contragredient convention.',remaining='Actual98basis period/Hodge-star entries and original Work2/K3/octic comparison.',automatic_promotions=0)
(OUT/'hodge-metric-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS exact central quotient field and compact98 Haar metric distinction')
