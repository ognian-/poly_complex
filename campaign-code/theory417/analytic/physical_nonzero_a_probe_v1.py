from pathlib import Path
import sympy as S,json
D=Path(__file__).parent;r=S.symbols('r',positive=True);y,t=S.symbols('y t');a=S.symbols('a',nonzero=True);c=S.Function('c')(r)
p=a*r**S.Rational(3,2)*y*y-y/S.Integer(2)+c
u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);force=S.Matrix([0,r-1]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-force
curl=S.Poly(S.expand(S.diff(R[1],r)-S.diff(R[0],y)),y)
for i in range(4):print(i,S.factor(curl.coeff_monomial(y**i)),flush=True)
print('solve y1',S.dsolve(S.Eq(curl.coeff_monomial(y),0),c),flush=True)
