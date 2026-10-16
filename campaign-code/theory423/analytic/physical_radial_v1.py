import sympy as S,json
from pathlib import Path
outdir=Path(__file__).parent;r,y,t=S.symbols('r y t',positive=True);D=S.Function('D')(r,t);A=S.Function('A')(r,t);B=S.Function('B')(r,t);C=S.Function('C')(r,t)
def curl(p):
 u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);return S.expand(S.diff(R[1],r)-S.diff(R[0],y))
q=curl(D*y**3+A*y*y+B*y+C);co=[S.factor(q.coeff(y,k))for k in range(6)];print('q5',co[5],flush=True)
m=S.symbols('m');power=S.factor(co[5].subs(D,r**m).doit());print('power',power,flush=True)
x=S.symbols('x',real=True);f=S.Function('f')(x)
# Euler logarithmic coordinate, D=r^(3/2) f(log r).
trans=S.simplify(co[5].subs(D,r**S.Rational(3,2)*f.subs(x,S.log(r))).doit());print('trans',trans,flush=True)
(outdir/'physical-radial-equations-v1.json').write_text(json.dumps(dict(schema='Theory423RadialCubicLeading-v1',coefficients=list(map(str,co)),power_indicial=str(power),log_transform=str(trans),automatic_promotions=0),indent=2)+'\n')
kappa=S.Function('kappa')(t);aa=S.Function('a')(t);cc=S.Function('c')(t)
F=(r*(D*S.diff(D,r,2)-S.diff(D,r)**2)-D*S.diff(D,r))/r**2
assert S.simplify(S.diff(F,r)+co[5]/3)==0
G=aa*S.exp(cc*r*r/2)
assert S.simplify(co[5].subs(D,G).doit())==0
assert S.simplify(F.subs(D,G).doit())==0
powerF=S.simplify(F.subs(D,aa*r**S.Rational(3,2)).doit());assert powerF==-3*aa**2
q4=S.factor(co[4].subs(D,G).doit())
# Zero A is admissible in q4 for a stationary radial leading Gaussian. It does not solve lower equations.
q4zero=S.simplify(q4.subs(A,0).doit());assert q4zero==0
new=dict(schema='Theory423GeneralRadialLeadingFirstIntegral-v1',status='PASS-EXACT-IDENTITY',highest_coefficient=str(co[5]),first_integral=str(F),identity='dF/dr=-q5/3',all_local_nonzero_D='q5=0 iff F=kappa(t) on each connected open positive radial interval; smooth D=0 points require original polynomial equation',gaussian_branch=str(G),gaussian_F='0',fractional_branch_F=str(powerF),gaussian_q4=str(q4),gaussian_A0_q4_zero=True,lower_equations_gaussian_A0=[str(S.factor(z.subs({D:G,A:0}).doit()))for z in co[:4]],hostile=dict(D='r',q5=str(S.simplify(co[5].subs(D,r).doit())),nonzero=True),remaining='Solve q3,q2,q1,q0 and initialized original endpoints for the genuine nonpower Gaussian or general kappa branch. The leading equation alone is not a physical solution.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(outdir/'physical-radial-output-v1.json').write_text(json.dumps(new,indent=2)+'\n');print('PASS first integral and genuine Gaussian branch',flush=True)
