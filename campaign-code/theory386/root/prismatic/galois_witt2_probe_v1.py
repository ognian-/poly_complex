"""Changed W2(F9) normalizer and source-chart controls, not a Galois oracle."""
from sage.all import GF,PolynomialRing
from witt2_receiver_v1 import add,mul,neg,integer_multiple
import json

F=GF(9,'i',modulus=[1,0,1]);i=F.gen();one=(F(1),F(0));zero=(F(0),F(0))
I=(i,F(0));assert mul(I,I)==neg(one)
four=integer_multiple(one,4)
assert mul(four,four)==neg(integer_multiple(one,2))
a=add(four,I)
sigma=lambda x:(x[0]**3,x[1]**3)
assert mul(a,sigma(a))==neg(one)
h=neg(a) # bar(a)^(-1), since norm(a)=-1
assert mul(h,sigma(a))==one
samples=[(x,y) for x in F for y in F]
for v in samples:
    T=lambda x:mul(a,sigma(x))
    H=lambda x:mul(h,sigma(x))
    assert T(T(v))==neg(v) and H(H(v))==neg(v)
assert sigma(sigma(one))==one and neg(one)!=one
# Source omega_2 chart has residue x0^3; standard coordinates truncate to x0.
standard=I
omega2=(i**3,F(0))
assert standard[0]!=omega2[0] and omega2[0]==-i
print(json.dumps(dict(schema='Theory386GaloisWitt2Probe-v1',status='PASS',automatic_promotions=0,
    exact_W2F9_elements_checked=len(samples),normalizer_square='-Id',
    Tate_a_coordinates=[str(x) for x in a],cohomological_h_coordinates=[str(x) for x in h],
    coefficient_conjugation_square='Id',Galois_lift_order_inferred=False,
    wrong_omega_chart_plain_truncation_rejected=True,
    actual_period_Witt_coordinates_constructed=False,
    authority='Exact W2 arithmetic on the retained actual normalizer coefficient; full geometric descent and solid action remain written proof imports.'),indent=2))
