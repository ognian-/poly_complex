"""Root independent elementary reconstruction of reviewer-authored repairs."""
from pathlib import Path
from math import comb,prod
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
rows=[]
for p,expected,det,points in [(23,[14,15,21,19,12],12,12),(67,[9,7,5,43,38],16,100)]:
    n=(p-1)//2;M=[]
    for i in range(1,6):
        row=[]
        for j in range(1,6):
            degree=p*i-j
            row.append((comb(n,degree//11)*(-1)**(n-degree//11))%p if degree%11==0 and 0<=degree//11<=n else 0)
        M.append(row)
    assert M==[[expected[i] if i==j else 0 for j in range(5)] for i in range(5)]
    count=1+sum(1 for x in range(p) for y in range(p) if (y*y-pow(x,11,p)+1)%p==0)
    assert count==points and prod(expected)%p==det
    rows.append(dict(prime=p,Cartier_Manin=M,determinant=det,curve_points=count))
def fm(a,b):
    c=0
    while b:
        if b&1:c^=a
        b>>=1;a<<=1
        if a&4:a^=7
    return c
def add(a,b):return [x^y for x,y in zip(a,b)]
def mul(a,b):
    out=[0]*17
    for i,x in enumerate(a):
        for j,y in enumerate(b[:17-i]):out[i+j]^=fm(x,y)
    return out
def compose(a,b):
    out=[0]*17;power=[1]+[0]*16
    for x in a:
        out=add(out,[fm(x,y) for y in power]);power=mul(power,b)
    return out
t=[0,1]+[0]*15
for name,f,g in [('cubic',[0,1,0,1]+[0]*13,[0,1,0,1,0,1,0,0,0,1,0,1]+[0]*5),
                 ('GF4-linear-quadratic',[0,1,2]+[0]*14,[0,1,2,0,1,0,0,0,2]+[0]*7+[1])]:
    assert compose(f,g)==t and compose(g,f)==t
    rows.append(dict(formal_inverse=name,coefficient_vector=g,truncation=17,both_orders=True))
refs=[]
for p in ['campaign-code/theory378/review-geometry/repair-proofs-v1.md','campaign-code/theory378/review-geometry/repair-exact-probes-v1.json']:
    b=(R/p).read_bytes();refs.append(dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest()))
out=dict(schema='Theory378RootGeometryRepairReconstruction-v1',status='PASS',checks=rows,reviewer_inputs=refs,
    formal_or_global_inverse_inferred=False,Cartier_ordinary_criterion='Explicit mathematical import, distinct from coefficient arithmetic',automatic_promotions=0)
(D/'geometry-repair-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(rows))))
