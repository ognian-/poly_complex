"""Changed arithmetic receiver: exact point counts for the actual CM11 curve at3."""
from sage.all import GF, ZZ, QQ, PolynomialRing
import json

counts=[]
traces=[]
for n in range(1,6):
    field=GF(3**n,name='u')
    # The odd-degree smooth hyperelliptic model has one point at infinity.
    total=1
    for x in field:
        value=x**11-1
        total += 1 if value==0 else (2 if value.is_square() else 0)
    counts.append(int(total))
    traces.append(ZZ(3**n+1-total))
coefficients=[QQ(1)]
for degree in range(1,6):
    coefficients.append(-sum(coefficients[degree-j]*traces[j-1]
                             for j in range(1,degree+1))/degree)
for degree in range(6,11):
    coefficients.append(3**(degree-5)*coefficients[10-degree])
assert all(c.denominator()==1 for c in coefficients)
ring=PolynomialRing(ZZ,'T');T=ring.gen()
P=sum(ZZ(c)*T**j for j,c in enumerate(coefficients))
assert P==1+24*T**5+243*T**10
orbits=[]
unused=set(range(1,11))
while unused:
    start=min(unused);orbit=[];a=start
    while a not in orbit:
        orbit.append(a);unused.remove(a);a=3*a%11
    orbits.append(orbit)
type_set=set(range(1,6))
fractions=[QQ(len(set(o)&type_set))/len(o)for o in orbits]
assert sorted(fractions)==[QQ(1)/5,QQ(4)/5]
out=dict(schema='Theory384ActualCM11AtThree-v1',status='PASS',automatic_promotions=0,
    curve='y^2=x^11-1',prime=3,genus=5,extension_degrees=list(range(1,6)),
    point_counts=counts,power_traces=[int(x)for x in traces],
    numerator=str(P),newton_vertices=[[0,0],[5,1],[10,5]],
    newton_slopes=['1/5']*5+['4/5']*5,
    CM_type=list(range(1,6)),frobenius_orbits=orbits,
    CM_orbit_fractions=[str(x)for x in fractions],
    elliptic_comparison_slopes=['1/2','1/2'],
    common_slopes=[],
    authority='Exact point counts plus Newton identities and reciprocal functional equation; interpretation as H1 Newton slopes uses smooth proper finite-field comparison. No original poly marking or global Hodge cycle is constructed.')
print(json.dumps(out,indent=2,sort_keys=True))
