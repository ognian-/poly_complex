import sympy as S,json
from pathlib import Path
D=Path(__file__).parent;r=S.symbols('r',positive=True);y,t=S.symbols('y t');A=S.Function('A')(t);B=2*S.diff(A,t)/(13*A);c=S.Function('c')(r,t);b=-S.Rational(1,2)+B*r*r;p=A*r**S.Rational(3,2)*y*y+b*y+c
u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);Q=S.Poly(S.expand(S.diff(R[1],r)-S.diff(R[0],y)),y);q1=S.factor(Q.coeff_monomial(y));print(q1,flush=True);print('forcing',S.simplify(q1.subs(c,0).doit()),flush=True)
(D/'physical-nonzero-time-v1.json').write_text(json.dumps({'q1':str(q1),'forcing':str(S.simplify(q1.subs(c,0).doit()))},indent=2)+'\n')
K0,K1,K2=[S.Function('K'+str(i))(t)for i in range(3)];CC=(52*A*S.diff(A,t,2)-68*S.diff(A,t)**2)/(845*A**3);ans=K0+K1*r**S.Rational(3,2)+K2*r**S.Rational(7,2)+A*r**S.Rational(7,2)*S.log(r)/7+CC*r**S.Rational(5,2)
assert S.simplify(q1.subs(c,ans).doit())==0
q0=S.expand(Q.coeff_monomial(1).subs(c,ans).doit());lc=S.simplify(q0.coeff(S.log(r)));print('logcoeff',lc,flush=True)
print('q0',q0,flush=True)
(D/'physical-nonzero-time-v2.json').write_text(json.dumps({'schema':'Theory417NonzeroTimeAMinimalRadialSlice-v1','status':'PASS-OBSTRUCTION','q1':str(q1),'c_general_in_slice':str(ans),'q0':str(q0),'log_coefficient':str(lc),'automatic_promotions':0,'scope':'OnanopenA!=0interval,b=-1/2+(2Aprime/(13A))r²,with allthreeEulerhomogeneousb modes zero. Thefullcsolutionofq1has arbitraryK0,K1,K2. q0logcoeffmustvanishidenticallyinr. DistinctrpowercoefficientsforceA=0,contradiction. Doesnotexclude nonzerohomogeneousb modes.'},indent=2)+'\n')
