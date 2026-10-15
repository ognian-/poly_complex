import sympy as S,json
from pathlib import Path
Dout=Path(__file__).parent;r,y,t=S.symbols('r y t',positive=True);D=S.Function('D')(t);b0,b2,b3=[S.Function('b'+str(i))(t)for i in [0,2,3]];C=S.Function('C')(r,t)
def curl(p):
 u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);return S.expand(S.diff(R[1],r)-S.diff(R[0],y))
B=-6*D*r*r*S.log(r)+b0+b2*r*r+b3*r**3;p=D*y**3+B*y+C;q=curl(p)
assert S.simplify(q.coeff(y,3))==0
q2=S.factor(q.coeff(y,2));q1=S.expand(q.coeff(y,1));print('q2',q2);print('q1',q1)
# C affects onlyeven ycoefficients inoddmainbranch; highest log² inq1 isuncancellable byradialhomogeneousB.
log2=S.expand(q1).coeff(S.log(r),2);log1=S.expand(q1).coeff(S.log(r),1);assert S.simplify(log2-144*D**2)==0
out=dict(schema='Theory419PhysicalCubicLogResonance-v1',automatic_promotions=0,status='PASS-RESTRICTED-NONPOLYNOMIAL-OBSTRUCTION',ansatz='psi=D(t)y³+[-6D(t)r²logr+b0(t)+b2(t)r²+b3(t)r³]y+C(r,t), Dnonzero, noquadratic_ycoefficient',q3_zero=True,q2=str(q2),q1=str(q1),log2_coefficient=str(log2),log1_coefficient=str(log1),conclusion='The mandatorylogcorrectioncancelsq3,butq1contains144D²log²r. Allothertermsarelinearlogtimesdistinctradialpowersorlogfree; Caffectsonlyevenycoefficients. HenceD=0onthisA=0branch, contradictingexactcubicdegree. Thisdoesnotexcludequadratic_yterms.',remaining='Generalquadratic_ycoefficient A0+A2r²+A3r³ andfractionalr^(3/2)branch, actual12endpoints/clock remain.')
(Dout/'physical-log-resonance-v1.json').write_text(json.dumps(out,indent=2)+'\n')
