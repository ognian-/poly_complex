"""New bounded obstruction for nonzero constant-A quadratic-y force branch."""
from pathlib import Path
import sympy as S,json
D=Path(__file__).parent;r=S.symbols('r',positive=True);y,t=S.symbols('y t');a=S.symbols('a',nonzero=True);C0=S.Function('C0')(t);C1=S.Function('C1')(t);C2=S.Function('C2')(t)
c=C0+C1*r**S.Rational(3,2)+C2*r**S.Rational(7,2)+a*r**S.Rational(7,2)*S.log(r)/7
p=a*r**S.Rational(3,2)*y*y-y/S.Integer(2)+c
u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);force=S.Matrix([0,r-1]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-force
curl=S.Poly(S.expand(S.diff(R[1],r)-S.diff(R[0],y)),y);assert all(S.simplify(curl.coeff_monomial(y**i))==0 for i in [1,2,3]);res=S.expand(curl.coeff_monomial(1))
# Remaining functions r^(-5/2),r^(-1/2),r^(3/2),r^(-1/2)logr, and1 are independent.
x=S.symbols('x',positive=True);resx=S.expand(res.subs(r,x*x));terms=S.collect(resx,S.log(x));constant=S.expand(resx).coeff(x,0);assert constant==-1
out={'schema':'Theory417ActualForceNonzeroConstantABranch-v1','status':'PASS','receiver':'Original density r>0,force(0,r-1), fulltime-dependent momentum and density continuity.','tested_branch':'A(t)=a nonzero constant; b(r,t)=-1/2+B r^(3/2) with constantB; shiftingy removesB. c(r,t) is unrestricted before the y1 equation.','y1_general_solution':'c=C0(t)+C1(t)r^(3/2)+C2(t)r^(7/2)+(a/7)r^(7/2)logr','full_y0_residual':str(res),'r_sqrt_coordinate_residual':str(resx),'independent_exponents':['-5/2','-1/2','3/2','-1/2 times logr','0'],'uncancellable_constant':-1,'conclusion':'No solution exists in this full constantA/constantB branch on an open radial interval, even allowing time-dependent integration constants C0,C1,C2.','proof':'The y1 EulerODE has exactly the displayed three homogeneous modes plus resonant particular solution. Inserting into y0 gives a linear combination of distinct generalized powers plus constant-1, so the residual cannot vanish identically.','remaining':['time-dependent nonzeroA','nonzero irrational-power b modes r^((17±sqrt313)/8)','full12 initialized endpoint map/boundaries','commonphysicalclock'],'automatic_promotions':0,'native_composable':False}
(D/'physical-nonzero-a-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS bounded no solution; residual',res)
