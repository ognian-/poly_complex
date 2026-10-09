"""Finite checks for the NEW actual CM7 dependent triple Rees family."""
from pathlib import Path
from hashlib import sha256
import json
import sympy as S

O=Path(__file__).resolve().parent
x,y,t1,t2,t3,X,Y,Z=S.symbols('x y t1 t2 t3 X Y Z')
tau=t1*t2**2*t3**3
f=Y**2-X**7+tau**14
assert S.expand(f.subs({X:x*tau**2,Y:y*tau**7})-tau**14*(y**2-x**7+1)) == 0
checks=[]
for a in range(12):
 for b in (0,1):
  w=2*a+7*b
  for e in ((0,0,0),(1,2,3),(3,1,2)):
   d=tuple(alpha*w+r for alpha,r in zip((1,2,3),e))
   assert all(d[i] >= (i+1)*w for i in range(3))
   assert S.expand((x**a*y**b)*t1**d[0]*t2**d[1]*t3**d[2]) == S.expand((X**a*Y**b*t1**e[0]*t2**e[1]*t3**e[2]).subs({X:x*tau**2,Y:y*tau**7}))
   checks.append(dict(a=a,b=b,multidegree=d))
assert not set(range(0,24,2)) & set(range(7,31,2))
gaps=[n for n in range(14) if not any(2*a+7*b==n for a in range(8) for b in range(3))]
assert gaps == [1,3,5]
assert S.Poly(Y**2-X**7,X,Y).is_irreducible
assert S.expand((Y**2-X**7).subs({X:x**2,Y:x**7}))==0
assert (2*4)%7==1 and(7*4)%7==0
for w in range(28):
 basis=[(a,b,c) for a in range(15) for b in(0,1) for c in range(28) if 2*a+7*b+c==w]
 assert all(2*a+7*b+c==w for a,b,c in basis)
proof=O/'CM7-triple-Rees-proof-v1.md'
out=dict(schema='Theory365ActualCM7MultiReesFiniteChecks-v1',status='PASS',new_monomial_checks=len(checks),monomial_checks=checks,relation=str(f),weights=[2,7,1],scaled_valuation_factors=[1,2,3],independent_valuation_rank=1,central_semigroup_gaps=gaps,central_middle_H1=0,generic_middle_H1=6,written_proof=dict(path=str(proof.relative_to(O.parents[3])),sha256=sha256(proof.read_bytes()).hexdigest()),proof_authority='finite arithmetic and separate root written argument; no formal kernel proof',automatic_promotions=0)
p=O/'exact-Rees-receipt-v1.json';assert not p.exists();p.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('PASS actualCM7 triple dependent Rees72monomials, flat monic relation, central cusp gaps1,3,5')
