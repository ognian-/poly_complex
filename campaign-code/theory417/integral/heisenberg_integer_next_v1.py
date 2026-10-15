from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent;p=json.load(open(D/'heisenberg-next-ansatz-v1.json'));P=PolynomialRing(QQ,names=('b','c','e','d'));b,c,e,d=P.gens();poly=sum(QQ(v)*prod(x**a for x,a in zip(P.gens(),m))for m,v in zip(p['monomials'],p['solution']))
rows=[]
for m in p['monomials']:
 z=sum((-1)**(sum(m)-sum(h))*prod(binomial(a,j)for a,j in zip(m,h))*poly(*h)for h in product(*[range(a+1)for a in m]))
 if z:rows.append([m,str(z)])
print(rows,flush=True)
(D/'heisenberg-next-integer-basis-v1.json').write_text(json.dumps({'binomial_basis_coefficients':rows,'remaining':'Inspect integrality before declaring integral filler.'},indent=2)+'\n')
