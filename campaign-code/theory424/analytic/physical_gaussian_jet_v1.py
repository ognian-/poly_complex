import sympy as S,json
from pathlib import Path
D=Path(__file__).parent;r,y=S.symbols('r y',positive=True);B=S.Function('B')(r);C=S.Function('C')(r)
def curl(p):
 u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);R=r*(u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);return S.expand(S.diff(R[1],r)-S.diff(R[0],y))
q=curl(S.exp(r*r/2)*y**3+B*y+C);co=[S.factor(q.coeff(y,k))for k in range(6)]
B3=S.solve(co[3],S.diff(B,r,3))[0];B4=S.diff(B3,r).subs(S.diff(B,r,3),B3)
b2=S.symbols('b2');subs={B:0,S.diff(B,r):0,S.diff(B,r,2):b2};equ=S.simplify(co[1].subs(S.diff(B,r,4),B4).subs(S.diff(B,r,3),B3).subs(subs).subs(r,1));sol=S.solve(equ,b2);assert len(sol)==1
bb2=S.simplify(sol[0]);bb3=S.simplify(B3.subs(subs).subs(r,1).subs(b2,bb2));bb4=S.simplify(B4.subs(subs).subs(r,1).subs(b2,bb2))
jets={B:0,S.diff(B,r):0,S.diff(B,r,2):bb2,S.diff(B,r,3):bb3,S.diff(B,r,4):bb4,C:0,S.diff(C,r):0,S.diff(C,r,2):S.Rational(1,2),S.diff(C,r,3):1,S.diff(C,r,4):1}
res=[S.simplify(v.subs(jets).subs(r,1))for v in co];assert res==[0]*6
host=S.simplify(co[1].subs(S.diff(B,r,4),B4).subs(S.diff(B,r,3),B3).subs({B:0,S.diff(B,r):0,S.diff(B,r,2):0}).subs(r,1));assert host!=0
out=dict(schema='Theory424GaussianConsistentPhysicalFourJet-v1',status='PASS-EXACT-ALL-SIX-COEFFICIENTS-AT-r1',receiver='Originalrho=r force(0,r−1), stationarypsi=e^(r²/2)y³+B(r)y+C(r); r=1 only.',B_jet=list(map(str,[0,0,bb2,bb3,bb4])),C_jet=['0','0','1/2','1','1'],all_curl_coefficients_at_r1=list(map(str,res)),zero_B_initial_jet_hostile_residual=str(host),q3_ODE='Bthird='+str(B3),remaining='Thesecompatible4jetsarenotafullphysicalsolution. Solveq1alongtheq3solutionandq0alongtheq2Csolutiononanopeninterval, thenactual12initializedendpoints andiidclock. NonzeroGaussianbranch remainsopen.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'physical-gaussian-jet-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS allphysicalcurl4jets',out['B_jet'])
