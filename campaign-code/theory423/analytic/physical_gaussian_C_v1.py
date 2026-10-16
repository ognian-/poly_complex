import sympy as S,json
from pathlib import Path
D=Path(__file__).parent;r,c=S.symbols('r c',positive=True);u1=r*S.exp(c*r*r/2);J=S.Function('J')(r)
def op(u):return S.expand(-r*r*S.diff(u,r,2)+2*r*S.diff(u,r)+(r**4*c*c+r*r*c-2)*u)
assert S.simplify(op(u1))==0
u2=u1*J;subs={S.diff(J,r,2):-2*c*r*S.exp(-c*r*r),S.diff(J,r):S.exp(-c*r*r)}
assert S.simplify(op(u2).subs(subs))==0
wr=S.simplify((u1*S.diff(u2,r)-S.diff(u1,r)*u2).subs(subs));assert wr==r*r
out=dict(schema='Theory423GaussianCFullModes-v1',status='PASS-EXACT-FULL-C-SOLUTION-ON-A0-BRANCH',branch='D=a(t)exp(c(t)r²/2), A=0, nonzeroa onopen timeinterval',q2_reduction='Letu=C_r. Then-r²u_rr+2ru_r+(r⁴c²+r²c−2)u=0.',basis=['u1=r exp(c r²/2)','u2=r exp(c r²/2) integral_(1)^r exp(-c x²)dx'],Wronskian=str(wr),all_C='C=c0(t)+c1(t) integral_1^r u1(x,t)dx+c2(t) integral_1^r u2(x,t)dx',parameter_guard='Integralform isregular for everyrealc, includingc=0; cpositivity in thesymboliccheck onlyselects realexponential, andidentity isalgebraicinc. Atc0, u1=r,u2=r(r−1), spanningr,r².',remaining='Still solveq3andq1 forB andq0withactualforce, retainingallCtimefunctions; originalinitializedendpoints andphysicalclock remain.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'physical-gaussian-C-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS GaussianfullCquadraturebasis Wronskianr²')
