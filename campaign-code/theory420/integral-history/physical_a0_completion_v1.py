import sympy as S,json
from pathlib import Path
P=Path(__file__).parent
ns={'__file__':str(P/'physical_a0_completion_v1.py')};src=(P/'physical_quadratic_v1.py').read_text();exec(src[:src.index('out=dict')],ns)
r,y,t,D,a0,a2,a3,b0,b2,b3,B,C,bs,co=[ns[k]for k in ['r','y','t','D','a0','a2','a3','b0','b2','b3','B','C','bs','co']]
q2=S.expand(co[2].subs({a2:0,a3:0,B:bs}).doit());print('q2',S.factor(q2),flush=True)
cs=-4*a0*r*r*S.log(r)+S.Function('c0')(t)+S.Function('c2')(t)*r*r+S.Function('c3')(t)*r**3
res=S.factor(q2.subs(C,cs).doit());print('candidateCres',res,flush=True)
# Solve remaining scalar Euler forcing monomialby monomial through symbolicdsolvewith t frozen.
cf=S.Function('c')(r);ode=q2.subs(C,cf).doit();sol=S.dsolve(ode,cf);print('Csol',sol,flush=True)
cs=sol.rhs;q1=S.expand(co[1].subs({a2:0,a3:0,B:bs,C:cs}).doit());coeff=S.simplify(q1.coeff(S.log(r),2));print('log2',coeff,flush=True)
assert coeff==144*D**2
out=dict(schema='Theory420PhysicalQuadraticA0Complete-v1',status='PASS-NONZERO-QUADRATIC-A0-OBSTRUCTION',automatic_promotions=0,B=str(bs),C=str(cs),q2_zero=S.simplify(q2.subs(C,cs).doit())==0,q1=str(q1),log2_coefficient=str(coeff),scope='D(t)nonzero,A(r,t)=a0(t),a2=a3=0; includesnonzeroquadraticy. q2solvedcompletely inr witharbitrarytime-dependenthomogeneousconstants.',proof='q3givesB; q2forcesC=-2a0r²logr plus homogeneous1,r²,r³. q1log²coefficient144D² cannotcancel. Homogeneousconstantsmaydependont; theyproduceonlylogdegree<=1. HenceD=0onthisbranch.',remaining='a2ora3nonzero branches andfractionalleadingD(r,t), original12endpoints/physicalclock remain.')
(P/'physical-a0-completion-v1.json').write_text(json.dumps(out,indent=2)+'\n')
