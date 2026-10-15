from pathlib import Path
import sympy as S,json
D=Path(__file__).parent;r=S.symbols('r',positive=True);y,t=S.symbols('y t');d=S.Function('d')(r,t);a=S.Function('a')(r,t);b=S.Function('b')(r,t);c=S.Function('c')(r,t)
def curl(psi):
 u=S.Matrix([S.diff(psi,y)/r,-S.diff(psi,r)/r]);force=S.Matrix([0,r-1]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-force
 return u,R,S.Poly(S.expand(S.diff(R[1],r)-S.diff(R[0],y)),y)
u,res,Q=curl(d*y**3+a*y**2+b*y+c);coeff={str(i):str(S.factor(Q.coeff_monomial(y**i)))for i in range(Q.degree()+1)}
# Exact top homogeneous test d=A(t)*r^s; q5 independent of lower coefficients.
s=S.symbols('s');A=S.Function('A')(t);top=S.factor(Q.coeff_monomial(y**5).subs(d,A*r**s).doit());topfactor=S.factor(top/(A*A*r**(2*s-4)))
# Original force admits an actual A0 stationary vertical shear.
K,L,C=S.symbols('K L C');v=-r*r/4+(1+C)*r+K*S.log(r)+L
psi=r**4/S.Integer(16)-(1+C)*r**3/3-K*(r*r*S.log(r)/2-r*r/4)-L*r*r/2
us,rs,qs=curl(psi);assert S.simplify(us[0])==0 and S.simplify(us[1]-v)==0
# residual equals minus gradient pressure when p=-C*y
assert S.simplify(rs[0])==0 and S.simplify(rs[1]+C)==0
# b(t) branch radial endpoint invariant; derivation uses dr/dt=b(t)/r.
bs=S.Function('B')(t);_,_,qb=curl(bs*y+c);a0={str(i):str(S.factor(qb.coeff_monomial(y**i)))for i in range(qb.degree()+1)}
out={'schema':'Theory418OriginalCubicForce-v1','status':'PASS-PARTIAL','original_receiver':'rho=r=1+x>0, body force(0,r-1), momentum rho(Dt u)-div(rho grad u)+grad p=force, weighted divergence zero','general_cubic_coefficients':coeff,'highest_y_degree':Q.degree(),'leading_power_branch':str(topfactor),'leading_power_allowed':list(map(str,S.solve(topfactor,s))),'A0_shear':{'velocity':str(v),'stream':str(psi),'pressure':'-C*y','exact_momentum_and_continuity':True,'flow':'r(T)=r0; y(T)=y0+T*v(r0)'},'radial_Bt_branch_coefficients':a0,'radial_endpoint_invariant':'r_i(T)^2-r_i(0)^2=2 integral_0^T B(t)dt, identical for every initialized particle','hostile_control':'Two requested endpoints with unequal squared-radius increments cannot be realized by this B(t) branch; nonzero cubic leading mode alone does not solve all coefficients.','remaining':['solve coupled cubic q0..q5 with allowed leading radial modes','generalA0 b(r,t),c(r,t)','actual12 initialized marked endpoint equations and boundary data','physicalclock comparison'],'automatic_promotions':0,'native_composable':False}
(D/'physical-cubic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS cubic leading',topfactor,'and actualA0 shear')
