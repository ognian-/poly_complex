#!/usr/bin/env sage -python
"""Produce and independently multiply out a unit-ideal certificate."""
from pathlib import Path
import hashlib,json,datetime
from sage.all import QQ,PolynomialRing
OWN=Path(__file__).resolve().parent
prior=OWN/'triangular329-receipt-v1.json'
data=json.loads(prior.read_text())
A=PolynomialRing(QQ,names=('a','b','c','d','e','f'))
polynomials=[A(row['coefficient'])for row in data['coefficients']]
I=A.ideal(polynomials)
multipliers=list(A.one().lift(I))
assert len(multipliers)==10
expanded=sum((q*p for q,p in zip(multipliers,polynomials)),A.zero())
assert expanded==1
denominator=1
for q in multipliers:
    for coefficient in q.coefficients():denominator=denominator.lcm(coefficient.denominator()) if hasattr(denominator,'lcm')else coefficient.denominator().lcm(denominator)
assert denominator>0
assert sum((denominator*q*p for q,p in zip(multipliers,polynomials)),A.zero())==denominator
receipt=dict(schema='Theory367Literal329TriangularUnitCertificate-v2',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    status='PASS',automatic_promotions=0,prior_receipt=dict(path=str(prior),sha256=hashlib.sha256(prior.read_bytes()).hexdigest()),
    rational_multipliers=[str(q)for q in multipliers],coefficient_sum='1',
    integer_denominator=int(denominator),integer_multipliers=[str(denominator*q)for q in multipliers],integer_coefficient_sum=str(denominator),
    exact_verification='sum(q_i*f_i)=1 verified by separate full polynomial multiplication',
    no_characteristiczero_extension_valued_points=True,
    positive_characteristic_nonclaim='Integer denominator is not an exhaustive arithmetic incidence classification.',
    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
raw=json.dumps(receipt,indent=2)+'\n'
with (OWN/'triangular329-unit-certificate-v2.json').open('x')as f:f.write(raw)
print(json.dumps(dict(status='PASS',multipliers=len(multipliers),integer_denominator=int(denominator),bytes=len(raw))))
