from sage.all import *
from itertools import product,combinations
from pathlib import Path
import json
D=Path(__file__).parent
n=3;N=2*n+3;edges=list(combinations(range(N),2));P=PolynomialRing(QQ,len(edges)+N,'v');v=P.gens();b=dict(zip(edges,v));ys=v[len(edges):]
def a(i,j,k):return b[j,k]-b[i,k]+b[i,j]
def polys(n):return [k for k in product(range(n+1),repeat=n)if sum(k)==n and all(sum(k[:j])<=j for j in range(1,n))]
def bc(x,n):return prod(x-j for j in range(n))/factorial(n)
def T(n,vs):
 Y=[ys[vs[2*i+2]]-ys[vs[2*i]]for i in range(1,n)]+[ys[vs[-1]]-ys[vs[-2]]]
 return-prod(a(*vs[2*i:2*i+3])for i in range(n))*sum(prod(bc(x,k)for x,k in zip(Y,c))for c in polys(n))
vs=tuple(range(N));lhs=sum((-1)**i*T(n,vs[:i]+vs[i+1:])for i in range(N));rhs=sum(T(j,vs[:2*j+2])*T(n-j,vs[2*j+1:])for j in range(1,n));d=lhs-rhs
out=dict(schema='Theory419UniversalCocycleCatalanProbe-v1',arity=n,universal_cocycle_identity=(d==0),residual_terms=len(d.monomials()),conclusion='Cocycle/additive identities alone suffice'if d==0 else'Generic2cocycle/additiveidentity fails; actualHeisenberg additionalstructure required. A universalallarityclaim fromcocyclealone rejected.')
(D/'catalan-structure-probe-n3-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
