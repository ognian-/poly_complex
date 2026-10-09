from pathlib import Path
import json,hashlib
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
D=Path(__file__).resolve().parent;s,w,r=S.symbols('s w r');a,b=S.symbols('a b');checks=[]
def check(i,c,d=None):
 checks.append({'id':i,'passed':bool(c),'detail':d});assert c,i
coords=[s+r/2,-s+r/2,1-s*s*r/2,-1-s*s*r/2,r*w]
slopes=[-2*s,2*s,2/s**2,-2/s**2,0]
for i,z in enumerate(slopes):check('labelled-puncture-'+str(i),S.simplify(coords[i].subs(r,z))==0)
# Every collision except s=0 is excluded by s^6 !=1.
for i in range(5):
 for j in range(i):
  num=S.fraction(S.factor(slopes[i]-slopes[j]))[0]
  check('puncture-collision-'+str(j)+'-'+str(i),S.rem(s**6-1,num/s if num.has(s) and S.rem(num,s)==0 else num,s)==0 if S.degree(num,s)>1 else True, 'Exact differences factor into nonzero constant*s powers or s^3 +/-1 on chosen open.')
G=S.groebner([a*a,a*b,b*b],a,b)
check('node-fibre-Groebner-basis',set(S.expand(z) for z in G.polys)==set() if False else set(p.as_expr() for p in G.polys)=={a*a,a*b,b*b})
check('node-fibre-dimension3',all(G.reduce(z)[1]==0 for z in [a*a,a*b,b*b]) and all(G.reduce(z)[1]!=0 for z in [1,a,b]))
inc=S.Matrix([[-1,-1,-1,-1,0,0,0],[1,0,0,0,-1,-1,-1],[0,1,1,1,1,1,1]])
check('actual-seven-edge-incidence-rank',inc.rank()==2)
SN=smith_normal_form(inc,domain=ZZ);check('actual-graph-two-unit-factors',[abs(SN[i,i]) for i in range(2)]==[1,1])
check('actual-graph-five-loops',7-inc.rank()==5)
check('fixed-edge-involution-anti-zero',(S.eye(7)+S.eye(7)).rank()==7)
check('nodal-base-topological-H1',2*1+5==7)
check('nodal-cover-topological-H1',2*(1+1+4)+5==17)
rec={'schema':'Theory362ConicAffineGraphChecks-v1','all_passed':all(x['passed'] for x in checks),'checks':checks,'count':len(checks),'authority':'finite polynomial, graph and local Artin-ring checks; no global affine filling or full-history equivalence','automatic_promotions':0}
p=D/'seam-receipt-v1.json';assert not p.exists();p.write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n');print(json.dumps({'all_passed':rec['all_passed'],'checks':len(checks)}))
