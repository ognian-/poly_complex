from pathlib import Path
import sympy as S,json
D=Path(__file__).parent
src=Path('campaign-code/theory418/analytic/physical_cubic_v1.py').read_text();ns={'__file__':str(D/'physical_fractional_v1.py')};exec(src[:src.index('out={')],ns)
r,y,t,d,a,b,c,Q=[ns[k]for k in ['r','y','t','d','a','b','c','Q']];D0=S.symbols('D0',nonzero=True);A=S.Function('A')(r);B=S.Function('B')(r);C=S.Function('C')(r)
subs={d:D0*r**S.Rational(3,2),a:0,b:B,c:C}
co=[S.factor(Q.coeff_monomial(y**i).subs(subs).doit())for i in range(6)]
print('q3',co[3],flush=True)
solB=S.dsolve(co[3],B);print('B',solB,flush=True)
bs=solB.rhs;co2=[S.expand(z.subs(B,bs).doit())for z in co]
print('q2',S.factor(co2[2]),flush=True)
solC=S.dsolve(co2[2],C);print('C',solC,flush=True)
cs=solC.rhs;low=[S.expand(z.subs(C,cs).doit())for z in co2[:2]]
print('q1',S.factor(low[1]),flush=True)
print('q0',S.factor(low[0]),flush=True)
# Retain an exact symbolic bounded branch investigation even if coefficients
# cannot be solved simultaneously; no inference to unrestricted cubic fields.
out=dict(schema='Theory419FractionalRadialCubic-v1',receiver='Original rho=r, force(0,r-1), stationary d=D0*r^(3/2), a=0',status='PASS-PARTIAL',initial_coefficients=list(map(str,co)),B_solution=str(bs),C_solution=str(cs),remaining_q0=str(low[0]),remaining_q1=str(low[1]),automatic_promotions=0,native_composable=False)
(D/'physical-fractional-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
