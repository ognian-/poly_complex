from pathlib import Path
import sympy as S,json
D=Path(__file__).parent;r=S.symbols('r',positive=True);y,t=S.symbols('y t');a=S.symbols('a',nonzero=True);c=S.Function('c')(r,t)
p=a*r**S.Rational(3,2)*y*y-S.Rational(1,2)*y+c
u=S.Matrix([S.diff(p,y)/r,-S.diff(p,r)/r]);force=S.Matrix([0,r-1]);R=r*(u.diff(t)+u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-force;Q=S.Poly(S.expand(S.diff(R[1],r)-S.diff(R[0],y)),y);q1=S.factor(Q.coeff_monomial(y));print('q1',q1,flush=True)
k=S.symbols('k');print('response',S.simplify(q1.subs(c,k*r**S.Rational(7,2)*S.log(r)).doit()),flush=True)
K0,K1,K2=[S.Function('K'+str(i))(t)for i in range(3)];ans=K0+K1*r**S.Rational(3,2)+K2*r**S.Rational(7,2)+a*r**S.Rational(7,2)*S.log(r)/7
print('q1 ans',S.simplify(q1.subs(c,ans).doit()),flush=True)
q0=S.expand(Q.coeff_monomial(1).subs(c,ans).doit());print('q0 ans',q0,flush=True)
(D/'physical-nonzero-a-v1.json').write_text(json.dumps({'schema':'Theory417NonzeroConstantARestrictedSlice-v1','q1':str(q1),'ansatz':str(ans),'q0':str(q0),'automatic_promotions':0},indent=2)+'\n')
