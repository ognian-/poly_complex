from pathlib import Path
import sympy as S,json
D=Path(__file__).parent;r=S.symbols('r',positive=True);y,t=S.symbols('y t');A=S.Function('A')(t);b=S.Function('b')(r,t);c=S.Function('c')(r,t);p=A*r**S.Rational(3,2)*y*y+b*y+c
u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);force=S.Matrix([0,r-1]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-force;Q=S.Poly(S.expand(S.diff(R[1],r)-S.diff(R[0],y)),y);coeff=[S.factor(Q.coeff_monomial(y**i))for i in range(4)];print('coeff',coeff,flush=True)
k=S.symbols('k');q2=coeff[2];E=S.factor(q2.subs(b,r**k).doit());print('q2 rk',E,flush=True)
# A=0 time-dependent vertical family u=(0,U(r,t)); convection and density continuity vanish.
# Exact stationary particular U0=-r²/4+r plus arbitrary t-dependent spatial constant C(t)
# has pressure p_y=r-1 -r Cprime +(rU0prime)prime=-r Cprime.
# This pressure can have r-dependent y-gradient only if p_x=0 => Cprime=0.
C=S.Function('C')(t);U=-r*r/4+r+C;uv=S.Matrix([0,U]);Rv=r*uv.diff(t)-S.Matrix([0,S.diff(r*S.diff(U,r),r)])-force;curl=S.simplify(S.diff(Rv[1],r));assert curl==S.diff(C,t)
# Genuine time-dependent vertical heat eigenmode: r U_t -(rU_r)_r=0.
# Polynomial U1=r²+4t has U_t=4 and (rU_r)_r=4r.
U1=r*r+4*t;assert S.expand(r*S.diff(U1,t)-S.diff(r*S.diff(U1,r),r))==0
eta=S.symbols('eta');UU=-r*r/4+r+eta*U1;VV=S.Matrix([0,UU]);RR=r*(VV.diff(t)+VV.jacobian([r,y])*VV)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in VV])-force;assert RR.applyfunc(S.simplify)==S.zeros(2,1)
# General finite polynomial solution: recursively coeff a_(k-1)'=k² a_k.
# DegreeN family P_N=sum (N!/(N-j)!)²/j! r^(N-j)t^j.
polys=[]
for N in range(2,13,2):
 f=sum(S.prod((N-2*l)**2 for l in range(j))/S.factorial(j)*r**(N-2*j)*t**j for j in range(N//2+1));assert S.expand(r*S.diff(f,t)-S.diff(r*S.diff(f,r),r))==0;polys.append(str(f))
out={'schema':'Theory416ActualTimeDependentForce-v1','status':'PASS','automatic_promotions':0,'density':'r=1+x>0','force':'(0,r-1)','full_quadratic_y_stream':'A(t) r^(3/2)y²+b(r,t)y+c(r,t)','full_curl_coefficients_y0_to3':list(map(str,coeff)),'new_exact_time_dependent_family':'u=(0,-r²/4+r+sum_N eta_N P_N(r,t)), P_N=sum_j product_(l<j)(N-2l)²/j! r^(N-2j)t^j for evenN; pressure constant. Each finite sum solves the full density-weighted momentum and continuity equations.','polynomial_modes_N2_to12_even':polys,'time_dependent_constant_only_hostile':'Adding C(t) to stationary vertical solution leaves curl Cprime(t); arbitrary time shift is not a solution unless Cconstant.','endpoint_jet_guard':'Every member has horizontal velocity identically0 and vertical velocity independent ofy; each initialized pair requiring horizontal displacement or y-dependent endpoint jet is outside this family. Actual12 source cylinders still need their named global map.','nonzero_A_y2_general_solution':'On A(t)!=0, b=-1/2+B1(t)r^(3/2)+Bminus(t)r^((17-sqrt313)/8)+Bplus(t)r^((17+sqrt313)/8)+(2A′/(13A))r²; remaining y1/y0 coupled equations constrain these coefficients.', 'nonzero_A_remaining':'Full displayed coupled coefficient equations are new operands; existence/nonexistence for A(t)nonzero and general y-dependence remains unresolved, as do original12endpoint jets/common physical clock.'}
(D/'physical-time-dependent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual force time-dependent vertical polynomial family')
