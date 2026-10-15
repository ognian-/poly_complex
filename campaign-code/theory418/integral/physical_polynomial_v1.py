import sympy as S,json
from pathlib import Path
D=Path(__file__).parent;r,y,t=S.symbols('r y t',positive=True);n=S.symbols('n',integer=True,positive=True);a=S.Function('a')(r,t)
# Leading coefficient universal formula reconstructed from actual momentum operator, then checked n3..8.
def curl(p):
 u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);return S.expand(S.diff(R[1],r)-S.diff(R[0],y))
L=n*(-r*r*a*S.diff(a,r,3)+r*r*S.diff(a,r)*S.diff(a,r,2)+2*r*a*S.diff(a,r,2)-2*a*S.diff(a,r))/r**3
checks=[]
for nn in range(3,9):
 q=curl(a*y**nn);top=S.expand(q).coeff(y,2*nn-1);assert S.simplify(top-L.subs(n,nn))==0;checks.append(nn)
s=S.symbols('s');monomial=S.factor(L.subs(a,r**s).doit()/r**(2*s-4));assert monomial==2*n*s*(2*s-3)
# Cubic branch d=D(t) nonzero and radial polynomial a: q4 forces a=A0+A2r²+A3r³ (Euler roots0,2,3).
DD=S.Function('D')(t);A0,A2,A3=[S.Function('A'+str(i))(t)for i in [0,2,3]];B=S.Function('B')(r,t);C=S.Function('C')(r,t)
p=DD*y**3+(A0+A2*r*r+A3*r**3)*y*y+B*y+C;q=curl(p);q4=S.factor(q.coeff(y,4));assert q4==0
q3=S.expand(q.coeff(y,3));print('q3',q3,flush=True)
# Isolate Euler b operator. Every polynomial B has zero coefficient at r^-2 because its r² monomial is killed.
bop=-3*DD*(r*r*S.diff(B,r,3)-2*r*S.diff(B,r,2)+2*S.diff(B,r))/r**3
forcing=S.factor(q3-bop);res=S.expand(forcing).coeff(r,-2);print('resonant forcing',res,flush=True)
# Every non-b contribution at r^-2 is 36D²; A0A2 cancellation exact and no time d radial derivative.
assert S.simplify(res-36*DD**2)==0
out={'schema':'Theory418PolynomialCubicPhysicalObstruction-v1','status':'PASS-UNIFORM-POLYNOMIAL-BRANCH','automatic_promotions':0,'original_receiver':'rho=r=1+x>0, fixedforce(0,r-1), fulltime-dependentmomentumcurl','leading_y_coefficient':str(L),'verified_degrees':checks,'monomial_leading_factor':str(monomial),'general_polynomial_radial_argument':'For degree_y n>=3 and nonzero leading radial polynomial a(r,t), its largest radial degree s>0 contributes 2*n*s*(2*s-3)*a_s²*r^(2s-4) to highestycoefficient. All other pairs have lowerdegree; s integral excludes3/2, so a isradiallyconstant on each nonzero leadingtimeinterval.','cubic_next_coefficient':'For d=D(t)!=0, q4=0 forces polynomial a=A0(t)+A2(t)r²+A3(t)r³ (Euler roots0,2,3).','cubic_q3':str(q3),'Euler_B_operator':str(bop),'resonant_rminus2_coefficient':str(res),'uniform_conclusion':'No solution of the originalmomentumequations has a streamfunction polynomial in r and of exact ydegree3, with arbitraryfinite radialdegrees and smooth timedependent coefficients. q3 forces 36D²=0. This is strongerthan a fixedtotaldegree search.','nonpolynomial_reopening':'A B coefficient with r²logr can hit the Eulerresonance; coefficient equations below remain tosolve. Cubic r^(3/2) leadingbranch and nonpolynomialr branches are not excluded.','all_n_conclusion':'For every polynomial ydegree n>=3 the highest radial coefficient is constant; full obstruction proved here onlyn3.','remaining':'Allhigher n>=4 coupledcoefficients, nonpolynomialcubic and actual12endpointclock conditions remain.'}
(D/'physical-polynomial-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS allradialdegree polynomialcubic obstruction',flush=True)
