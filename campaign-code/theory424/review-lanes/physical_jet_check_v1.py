"""Independent Taylor-polynomial reconstruction of the physical four-jet."""
import sympy as S,json
from pathlib import Path
D=Path(__file__).parent
r,y=S.symbols('r y');p=json.load(open('campaign-code/theory424/analytic/physical-gaussian-jet-output-v1.json'))
B=sum(S.sympify(v)*(r-1)**j/S.factorial(j)for j,v in enumerate(p['B_jet']))
C=sum(S.sympify(v)*(r-1)**j/S.factorial(j)for j,v in enumerate(p['C_jet']))
psi=S.exp(r*r/2)*y**3+B*y+C
u=S.diff(psi,y)/r;v=-S.diff(psi,r)/r
mr=r*(u*S.diff(u,r)+v*S.diff(u,y))-S.diff(r*S.diff(u,r),r)-r*S.diff(u,y,2)
my=r*(u*S.diff(v,r)+v*S.diff(v,y))-S.diff(r*S.diff(v,r),r)-r*S.diff(v,y,2)-(r-1)
curl=S.expand(S.diff(my,r)-S.diff(mr,y))
co=[S.simplify(curl.coeff(y,k).subs(r,1))for k in range(6)]
assert co==[0]*6
(D/'physical-jet-check-output-v1.json').write_text(json.dumps(dict(schema='Theory424FreshPhysicalJet-v1',six_coefficients=list(map(str,co)),method='Substitute actual Taylor polynomials and independently form two scalar momentum components.',scope='Jet at r1 only, no open-interval solution; constant-leading exclusion is Theory420 input.',automatic_promotions=0),indent=2)+'\n')
print('PASS physical Taylor-polynomial reconstruction')
