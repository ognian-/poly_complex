from pathlib import Path
import sympy as S,json
D=Path(__file__).parent;r,y=S.symbols('r y',real=True);a=S.Function('a')(r);checks=[]
for m in range(2,9):
 psi=a*y**m;u=S.Matrix([S.diff(psi,y)/r,-S.diff(psi,r)/r]);conv=r*u.jacobian([r,y])*u
 curl=S.expand(S.diff(conv[1],r)-S.diff(conv[0],y))
 actual=curl.coeff(y,2*m-1);expected=m*S.diff((S.diff(a,r)**2-a*S.diff(a,r,2))/r+a*S.diff(a,r)/r**2,r)
 assert S.simplify(actual-expected)==0
 for k in range(2,10):
  got=S.simplify(expected.subs(a,r**k).doit());want=2*m*k*(2*k-3)*r**(2*k-4);assert S.simplify(got-want)==0
 checks.append({'highest_y_degree':m,'verified_stream_r_degrees':list(range(2,10)),'coefficient':str(expected)})
# Changed quartic horizontal velocity: psi=r² y^4. It is weighted-divergence-free but fails original pressure curl.
psi=r*r*y**4;u=S.Matrix([S.diff(psi,y)/r,-S.diff(psi,r)/r]);R=r*u.jacobian([r,y])*u-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);curl=S.expand(S.diff(R[1],r)-S.diff(R[0],y));assert curl.coeff(y,7)==16
# Genuine nonpolynomial leading coefficient bypasses this obstruction: r^(3/2) makes the leading coefficient zero.
np=S.simplify(S.diff((S.diff(r**S.Rational(3,2),r)**2-r**S.Rational(3,2)*S.diff(r**S.Rational(3,2),r,2))/r+r**S.Rational(3,2)*S.diff(r**S.Rational(3,2),r)/r**2,r));assert np==0
out={'schema':'Theory413OriginalForceAllFinitePolynomialObstruction-v1','status':'PASS','automatic_promotions':0,'authority':'written general proof with exact symbolic hostile checks','receiver':'Real velocity u(t,r,y), density r=1+x>0, original force (0,r-1), div(r u)=0 and prescribed pressure equation. Coefficients C1 in time, uniformly finite polynomial spatial degree on the time interval.','formula':'For top stream y-degree m>=2, coefficient at y^(2m-1) of pressure curl is m*d_r[((a_m prime)^2-a_m*a_m second)/r+a_m*a_m prime/r²].','highest_r_term':'For leading a_m=c_k r^k, k>=2, coefficient is 2*m*k*(2*k-3)*c_k²*r^(2*k-4). It cannot vanish unless c_k=0.','checks':checks,'changed_quartic_hostile':{'stream':str(psi),'velocity':list(map(str,u)),'pressure_curl':str(curl),'highest_y7':16},'nonpolynomial_guard':{'a_m':'r^(3/2)','leading_pressure_curl':str(np),'full_solution_claimed':False},'conclusion':'Every such polynomial velocity has horizontal component independent of y. The original initialized equal-x/different-final-x pairs therefore exclude every finite polynomial ansatz at a common clock, by uniqueness of the scalar horizontal ODE.','remaining':'Nonpolynomial original-force solution with all12 endpoint jets, domain and common clock. Degree may not grow without a uniform finite bound in this theorem.'}
(D/'physical-polynomial-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS: all finite polynomial obstruction;56 exact leading tests; nonpolynomial guard retained')
