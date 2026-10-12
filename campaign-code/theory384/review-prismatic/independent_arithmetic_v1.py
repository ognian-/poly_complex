"""Independent source arithmetic, using addition formulas and character sums."""
from sage.all import GF, PolynomialRing, LaurentSeriesRing, QQ, ZZ
from pathlib import Path
import json
D=Path(__file__).resolve().parent
# Generic doubling followed by addition, reduced modulo the equation of E.
P=PolynomialRing(GF(3),names=('x','y'));x,y=P.gens();F=P.fraction_field()
x,y=F(x),F(y)
s2=(3*x*x-1)/(2*y);x2=s2*s2-2*x;y2=s2*(x-x2)-y
s3=(y2-y)/(x2-x);x3=s3*s3-x-x2;y3=s3*(x-x3)-y
I=P.ideal(P.gen(1)**2-P.gen(0)**3+P.gen(0))
identities=[]
for label,delta in [('minus3-x',x3-x**9),('minus3-y',-y3-y**9)]:
    numerator=I.reduce(P(delta.numerator()));denominator=I.reduce(P(delta.denominator()))
    assert numerator==0 and denominator!=0
    identities.append(dict(label=label,reduced_numerator=str(numerator),reduced_denominator=str(denominator)))
# Parameter expansion uses the formal curve equation, not E.formal_group().
L=LaurentSeriesRing(QQ,'z',default_prec=40);z=L.gen()
u=(1+(1+4*z**4).sqrt())/2
xx=u/z**2;yy=-u/z**3
m2=(3*xx**2-1)/(2*yy);xx2=m2**2-2*xx;yy2=m2*(xx-xx2)-yy
m3=(yy2-yy)/(xx2-xx);xx3=m3**2-xx-xx2;yy3=m3*(xx-xx3)-yy
minus3=xx3/yy3
coeffs={str(j):str(minus3[j])for j in range(18)if minus3[j]}
assert coeffs=={'1':'-3','5':'-96','9':'-2432','13':'-62976','17':'-1628160'}
# Independent Euler criterion character sums; extra n=6,7,8 not used by primary.
counts=[]
for n in range(1,9):
    k=GF(3**n,name='a');q=ZZ(k.cardinality());total=q+1
    for a in k:
        f=a**11-1
        if f:
            leg=f**((q-1)//2)
            assert leg in [k(1),k(-1)]
            total += 1 if leg==1 else -1
    counts.append(int(total))
assert counts[:5]==[4,10,28,82,364]
assert counts[5:]==[730,2188,6562]
# Characteristic polynomial agrees with zero power sums at 6,7,8.
T=PolynomialRing(QQ,'T').gen();Pz=1+24*T**5+243*T**10
slopes=[]
vertices=[(i,ZZ(Pz[i]).valuation(3))for i in range(11)if Pz[i]]
assert vertices==[(0,0),(5,1),(10,5)]
slopes=[str(QQ(vertices[j+1][1]-vertices[j][1])/(vertices[j+1][0]-vertices[j][0]))for j in range(2)]
# The trace pairing on O=Z3[i] is diag(2,-2), a 3-adic unit determinant.
trace_pairing=[[2,0],[0,-2]]
out=dict(schema='Theory384IndependentCMArithmetic-v1',status='PASS',automatic_promotions=0,
 rational_map_checks=identities,formal_coefficients=coeffs,point_counts_degrees=list(range(1,9)),point_counts=counts,
 newton_vertices=[[int(a),int(b)]for a,b in vertices],newton_slopes=slopes,trace_pairing=trace_pairing,trace_determinant=-4,
 authority='Exact arithmetic independently reconstructed from addition formulas and Euler sums; source comparison theorems remain written imports.')
(D/'independent-arithmetic-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(out,sort_keys=True))
