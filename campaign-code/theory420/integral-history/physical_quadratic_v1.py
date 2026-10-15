import sympy as S,json
from pathlib import Path
P=Path(__file__).parent;r,y,t=S.symbols('r y t',positive=True);D=S.Function('D')(t);a0,a2,a3,b0,b2,b3=[S.Function(k)(t)for k in ['a0','a2','a3','b0','b2','b3']];B=S.Function('B')(r,t);C=S.Function('C')(r,t)
def curl(p):
 u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);return S.expand(S.diff(R[1],r)-S.diff(R[0],y))
A=a0+a2*r*r+a3*r**3;q=curl(D*y**3+A*y*y+B*y+C);co=[S.factor(q.coeff(y,k))for k in range(6)];assert co[4]==co[5]==0
# Highest remaining coefficient gives linearEuler equation for B with A-dependentforcing.
bs=-6*D*r*r*S.log(r)+b0+b2*r*r+b3*r**3
q3=S.expand(co[3].subs(B,bs).doit());print('q3baseline',S.factor(q3),flush=True)
# a3=0: q3 correction from a0,a2? retain every actual expression.
q30=S.factor(q3.subs(a3,0));print('a3zero q3',q30,flush=True)
out=dict(schema='Theory420PhysicalNonzeroQuadraticBranch-v1',status='EXACT-COUPLED-EQUATION-REDUCTION',automatic_promotions=0,receiver='Originalrho=r,force(0,r-1),time-dependentconstantcubicD(t), nonzeroquadratic A=a0+a2r²+a3r³.',coefficients=list(map(str,co)),q3_after_inherited_B=str(S.factor(q3)),q3_a3zero=str(q30),remaining='Solve mandatoryBcorrection andq2forC, then fullq1/q0with actual12endpoints. InheritedA0log² obstruction cannotbe assertedwithout coupledq2becauseA cancoupleCtoq1.')
(P/'physical-quadratic-v1.json').write_text(json.dumps(out,indent=2)+'\n')
