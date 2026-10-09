#!/usr/bin/env sage -python
"""A new bounded sixparameter Grassmannian subchart, all coefficients retained."""
from pathlib import Path
import hashlib,json,datetime,time
from sage.all import QQ, PolynomialRing

OWN=Path(__file__).resolve().parent
ROOT=OWN.parents[2]
inp=ROOT/'theory329-scroll-receiver.json'
d=json.loads(inp.read_text())
A=PolynomialRing(QQ,names=('a','b','c','d','e','f'))
a,b,c,dd,e,f=A.gens()
B=PolynomialRing(A,names=('u','v','w'))
u,v,w=B.gens()
X=PolynomialRing(QQ,names=tuple('x'+str(i)for i in range(6)))
F=X(d['integral_cubic'])
substitution=X.hom([u,v,w,a*u+b*v+c*w,dd*v+e*w,f*w],B)
restriction=substitution(F)
coefficients=[]
for i in range(3,-1,-1):
    for j in range(3-i,-1,-1):
        k=3-i-j
        mon=u**i*v**j*w**k
        coefficients.append(dict(monomial=[i,j,k],coefficient=str(restriction.monomial_coefficient(mon))))
assert len(coefficients)==10
I=A.ideal([A(q['coefficient'])for q in coefficients])
t=time.monotonic()
gb=I.groebner_basis()
elapsed=time.monotonic()-t
unit=(len(gb)==1 and gb[0]==1)
receipt=dict(schema='Theory367Literal329TriangularPlaneProbe-v1',
    created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS',
    authority='exact rational coefficient-ideal calculation on the declared sixparameter chart',
    automatic_promotions=0,parameter_ring=str(A),
    literal_parameterization='[u:v:w:a*u+b*v+c*w:d*v+e*w:f*w]',
    coefficients=coefficients,groebner_basis=[str(g)for g in gb],unit_ideal=bool(unit),
    elapsed_groebner_seconds=elapsed,
    conclusion=('No characteristiczero algebraic extension-valued plane in this entire sixparameter triangularchart.' if unit else 'Coefficient incidence scheme survives; further receiver-local analysis required.'),
    exact_bound='Only the specified6parameter graph chart, not all planes, full9parameter chart or other surfaces.',
    source_field='Q; geometric zeros tested by unitideal overQ',
    away_directrix_reason='Projection to first3coordinates isomorphism; a2-dimensional plane cannot contain the x0=x1=x2=x5=0 directrix.',
    necessary_input=dict(path=str(inp.relative_to(ROOT)),bytes=inp.stat().st_size,sha256=hashlib.sha256(inp.read_bytes()).hexdigest()),
    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    marked_hodge_class_supplied=False,all_planes_closed=False)
raw=json.dumps(receipt,indent=2)+'\n'
with (OWN/'triangular329-receipt-v1.json').open('x')as out:out.write(raw)
print(json.dumps(dict(status='PASS',unit_ideal=bool(unit),groebner_size=len(gb),seconds=elapsed)))
