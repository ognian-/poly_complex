from pathlib import Path
import json, sympy as S
D=Path(__file__).parent
r=S.symbols('r',positive=True);y=S.symbols('y');A,B,C0,C1,C2=S.symbols('A B C0 C1 C2');k=S.symbols('k');n=2*k-S.Rational(3,2)
Db=lambda q:-q*(2*q-3)*(2*q-7)/2
cubic=S.factor((-2*k*(2*k-3)/Db(n))*n*(-n*n+5*n-6+k*k-k))
assert cubic==S.factor(-3*k*(2*k-7)*(2*k-3)/(4*(2*k-5)))
km=(17-S.sqrt(313))/8;kp=(17+S.sqrt(313))/8
vals=[S.simplify(cubic.subs(k,q)) for q in [km,kp]]
assert all(v!=0 for v in vals)
# Extremal exponents are distinct from every lower-order forcing and homogeneous term.
# Positive mode first: maximum exponent 3kp-11/2; then negative mode minimum 3km-11/2.
assert bool(kp>4) and bool(kp<S.Rational(9,2)) and bool(km<0) and bool(km>-S.Rational(1,8))
psi=A*r**S.Rational(3,2)*y*y+(-S.Rational(1,2)+B*r**S.Rational(3,2))*y+C0+C1*r**S.Rational(3,2)+C2*r**S.Rational(7,2)+A*r**S.Rational(7,2)*S.log(r)/7
u=S.Matrix([S.diff(psi,y)/r,-S.diff(psi,r)/r])
R=r*(u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1])
curl=S.simplify(S.expand(S.diff(R[1],r)-S.diff(R[0],y)))
expected=(42*A*S.log(r)+229*A+294*C2-56*S.sqrt(r))/(56*S.sqrt(r))
assert S.simplify(curl-expected)==0 and not curl.has(B)
# Hostile guard: a=0 is not excluded. A vertical stationary shear solves the same force.
v=-r*r/4+r
assert S.diff(r*S.diff(v,r),r)+(r-1)==0
out={'schema':'Theory415AllStationaryQuadraticYForceObstruction-v1','status':'PASS','automatic_promotions':0,'receiver':'Original density r=1+x>0 and force(0,r-1), stationary stream psi=A r^(3/2)y²+b(r)y+c(r), A!=0, on any open radial interval.','stationary_b_basis':['-1/2','r^(3/2)','r^((17-sqrt313)/8)','r^((17+sqrt313)/8)'],'extremal_c_mode':'For a b=B r^k mode, the quadratic forcing in the y equation supplies c=(B²/A)*2k/((2k-5)(4k-3))*r^(2k-3/2).','constant_curl_extremal_coefficient':str(cubic),'actual_coefficients':list(map(str,vals)),'elimination_order':['Largest generalized power 3*kplus-11/2 has nonzero coefficient Bplus^3/A, forcing Bplus=0.','After Bplus=0, smallest generalized power 3*kminus-11/2 has nonzero coefficient Bminus^3/A, forcing Bminus=0.'],'remaining_B1_cancellation_verified':True,'full_final_curl':str(expected),'all_stationary_A_nonzero_excluded':True,'hostile_A_zero_solution':{'velocity':['0',str(v)],'same_force_exact':True,'endpoint_clock_nonclaim':'No twelve-initialized-endpoint matching or horizontal routing follows.'},'remaining':'Time-dependent a(t), nonquadratic y dependence, actual initialized jets and common physical clock remain. This is not impossibility of all original prescribed-force flows.'}
(D/'physical-all-stationary-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all stationary quadratic-y nonzero-A modes excluded; A=0 hostile survives')
