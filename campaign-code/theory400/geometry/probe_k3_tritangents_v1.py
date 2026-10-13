from sage.all import *
from itertools import combinations
import json
from pathlib import Path
R=PolynomialRing(QQ,names=('t','z','lam'));t,z,l=R.gens();factors=[t,z,t-z,t+z,t-2*z,t+2*z];rows=[]
for I in combinations(range(1,6),2):
 ix=(0,)+I;other=tuple(i for i in range(6)if i not in ix)
 f=prod(factors[i]for i in ix);g=prod(factors[i]for i in other);q=l*f+g
 h=q.derivative(t,2)*q.derivative(z,2)-q.derivative(t,z)**2
 pols=[p for m,p in h.dict().items()]
 U=PolynomialRing(QQ,'L');L=U.gen();coef=[]
 for ti,zi in [(2,0),(1,1),(0,2)]:coef.append(sum(c*L**m[2]for m,c in h.dict().items()if tuple(m[:2])==(ti,zi)))
 gg=gcd(coef)
 rows.append({'partition':ix,'f':str(f),'g':str(g),'Hessian_coefficients':list(map(str,coef)),'common_root_polynomial':str(gg)})
 print(ix,gg)
Path('campaign-code/theory400/geometry/k3-tritangent-search-v1.json').write_text(json.dumps({'rows':rows,'scope':'All lines u=at+bz splitting the literal double sextic as two cubics; resultant criterion via ten partitions','automatic_promotions':0},indent=2)+'\n')
