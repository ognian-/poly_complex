"""Independent PDE differentiation and ordinary Witt detector checks."""
from sage.all import *
import sympy as S
import json
from pathlib import Path
D=Path(__file__).resolve().parent
r,y,t=S.symbols('r y t',positive=True)
dd,aa,bb,cc=[S.Function(n)(r,t) for n in ['D','A','B','C']]
psi=dd*y**3+aa*y**2+bb*y+cc
vr=S.diff(psi,y)/r;vy=-S.diff(psi,r)/r
def residual(v,force):
    return r*(S.diff(v,t)+vr*S.diff(v,r)+vy*S.diff(v,y))-S.diff(r*S.diff(v,r),r)-r*S.diff(v,y,2)-force
curl=S.expand(S.diff(residual(vy,r-1),r)-S.diff(residual(vr,0),y))
q5=curl.coeff(y,5)
F=(r*(dd*S.diff(dd,r,2)-S.diff(dd,r)**2)-dd*S.diff(dd,r))/r**2
assert S.simplify(S.diff(F,r)+q5/3)==0
a=S.Function('a')(t);c=S.Function('c')(t);gauss=a*S.exp(c*r*r/2)
q=S.expand(curl.subs({dd:gauss,aa:0}).doit())
assert S.simplify(q.coeff(y,5))==0 and S.simplify(q.coeff(y,4))==0
q2=S.factor(q.coeff(y,2))
op=-r*r*S.diff(cc,r,3)+2*r*S.diff(cc,r,2)+(r**4*c*c+r*r*c-2)*S.diff(cc,r)
ratio=S.simplify(q2/op)
assert S.simplify(q2-ratio*op)==0 and not ratio.has(cc)
# Verify basis at a negative c and at c=0; this tests the producer's
# claimed regularity beyond the symbolic positive parameter assumption.
x=S.symbols('x',real=True)
changed=[]
for cv in [S.Rational(-3,2),S.Rational(0),S.Rational(5,3)]:
    u1=r*S.exp(cv*r*r/2);J=S.Integral(S.exp(-cv*x*x),(x,1,r));u2=u1*J
    oper=lambda u:S.simplify(-r*r*S.diff(u,r,2)+2*r*S.diff(u,r)+(r**4*cv*cv+r*r*cv-2)*u)
    assert oper(u1)==0 and oper(u2)==0
    W=S.simplify(u1*S.diff(u2,r)-S.diff(u1,r)*u2);assert W==r*r
    changed.append(dict(c=str(cv),basis_residuals=['0','0'],Wronskian=str(W)))
assert S.simplify(q5.subs(dd,r).doit())!=0
P=PolynomialRing(GF(3),names=('t','e'));tt,ee=P.gens();quot=P.quotient(ee**10,names=('t','e'))
witt=[]
for g,h in [(tt**10+tt,tt**11+tt**2),(tt**3,tt**5)]:
    x0,y0=quot(ee**9*g),quot(ee**9*h)
    assert x0*y0==0 and (1+x0)*(1+y0)==1+x0+y0
    witt.append(dict(g=str(g),h=str(h),ordinary_g_detector=str(quot(ee**9*g.derivative(tt))),square_zero_product=True))
out=dict(schema='Theory423PhysicalWittIndependentChecks-v1',status='PASS',physical=dict(first_integral_identity=True,Gaussian_q5_q4_zero=True,q2_exact_nonzero_factor=str(ratio),changed_real_parameters=changed,linear_D_hostile=True,remaining='q3,q1,q0, physical endpoints and clock'),witt=dict(changed_detectors=witt,all_length_authority='Written projection-formula proof, independently checked against actual odd-characteristic Witt axioms; finite detector checks do not prove the all-length statement.'),automatic_promotions=0,root_adjudicated=False)
(D/'physical-witt-checks-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent original PDE curl, complete Gaussian C basis and changed Witt detectors')
