import sympy as S,json
from pathlib import Path
D=Path(__file__).parent;r,y,t=S.symbols('r y t',positive=True);a=S.Function('a')(t);b0=S.Function('b0')(t);b2=S.Function('b2')(t);b3=S.Function('b3')(t);C=S.Function('C')(r,t)
def curl(p):
 u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);return S.expand(S.diff(R[1],r)-S.diff(R[0],y))
B=b0+b2*r*r+b3*r**3-6*a*r*r*S.log(r)
q=curl(a*y**3+B*y+C);co=[S.factor(q.coeff(y,k))for k in range(6)];assert co[3]==0 and co[4]==0 and co[5]==0
L=S.symbols('L');q1=S.Poly(S.expand(co[1]).subs(S.log(r),L),L)
print('q1log',q1.as_dict(),flush=True)
# General stationary nonzero c: q3 is third-order linear in B; retain exact fundamental IVP source.
c,aa=S.symbols('c aa',nonzero=True,real=True);BB=S.Function('B')(r);CC=S.Function('C')(r);qq=curl(aa*S.exp(c*r*r/2)*y**3+BB*y+CC);q3=S.factor(qq.coeff(y,3));q1g=S.factor(qq.coeff(y,1))
out=dict(schema='Theory424PhysicalLower-v1',status='PASS-EXACT-LOWER-COEFFICIENTS',c0_B=str(B),c0_q3_identically_zero=True,c0_q1_log_coefficients={str(k):str(S.factor(v))for k,v in q1.as_dict().items()},gaussian_stationary_q3=str(q3),gaussian_stationary_q1=str(q1g),automatic_promotions=0,root_adjudicated=False)
(D/'physical-lower-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
