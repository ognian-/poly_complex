import sympy as S,json
from pathlib import Path
D=Path(__file__).parent;r,y,t=S.symbols('r y t',positive=True);d=S.Function('d')(t);A=S.Function('A')(r,t);B=S.Function('B')(r,t);C=S.Function('C')(r,t)
def curl(p):
 u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);return S.expand(S.diff(R[1],r)-S.diff(R[0],y))
q=curl(d*r**S.Rational(3,2)*y**3+A*y*y+B*y+C);co=[S.factor(q.coeff(y,k))for k in range(6)];assert co[5]==0
print('q4',co[4],flush=True)
# Read leading radial Euler indicial exponents before choosing a solution.
m=S.symbols('m');ind=S.factor(co[4].subs(A,r**m).doit());print('indicial',ind,flush=True)
(D/'physical-fractional-equations-v1.json').write_text(json.dumps(dict(schema='Theory421FractionalCubicEulerReduction-v1',status='PASS-EXACT-COUPLED-EQUATIONS',actual_receiver='rho=r>0 force(0,r−1), full time-dependent psi=d(t)r^(3/2)y³+A(r,t)y²+B(r,t)y+C(r,t)',coefficients=list(map(str,co)),A_indicial=str(ind),automatic_promotions=0),indent=2)+'\n')

a=S.Function('a')(t);As=a*r**S.Rational(3,2);q3=S.factor(co[3].subs(A,As).doit());b0=S.factor(q3.subs(B,0).doit());bh=S.factor((q3-b0).subs(B,r**m).doit());print('Bforcing',b0,'Bindicial',bh,flush=True)
out=json.loads((D/'physical-fractional-equations-v1.json').read_text());out.update(quadratic_radial_exponents=['3/2','(9+sqrt89)/4','(9-sqrt89)/4'],A_general='a(t)r^(3/2)+a_plus(t)r^((9+sqrt89)/4)+a_minus(t)r^((9-sqrt89)/4)',selected_A=str(As),selected_B_equation=str(q3),B_forcing=str(b0),B_indicial=str(bh),remaining='Solve coupled B,C and lower coefficients for these exact irrational radial modes; no exclusion of fractional branch and no endpoint completion. Constant-leading420log obstruction cannot be transferred.')
(D/'physical-fractional-equations-v1.json').write_text(json.dumps(out,indent=2)+'\n')
