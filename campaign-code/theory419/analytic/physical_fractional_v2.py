from pathlib import Path
import sympy as S,json
D=Path(__file__).parent
src=Path('campaign-code/theory418/analytic/physical_cubic_v1.py').read_text();ns={'__file__':str(D/'physical_fractional_v1.py')};exec(src[:src.index('out={')],ns)
r,y,t,d,a,b,c,Q=[ns[k]for k in ['r','y','t','d','a','b','c','Q']];D0=S.symbols('D0',nonzero=True);A=S.Function('A')(r);B=S.Function('B')(r);C=S.Function('C')(r)
subs={d:D0*r**S.Rational(3,2),a:0,b:B,c:C}
co=[S.factor(Q.coeff_monomial(y**i).subs(subs).doit())for i in range(6)]
print('q3',co[3],flush=True)
solB=S.dsolve(co[3],B);print('B',solB,flush=True)
bs=solB.rhs.subs({S.Symbol('C'+str(i)):S.Symbol('B'+str(i))for i in range(1,4)});co2=[S.expand(z.subs(B,bs).doit())for z in co]
print('q2',S.factor(co2[2]),flush=True)
solC=S.dsolve(co2[2],C);print('C',solC,flush=True)
cs=solC.rhs.subs({S.Symbol('C'+str(i)):S.Symbol('K'+str(i))for i in range(1,4)});low=[S.expand(z.subs(C,cs).doit())for z in co2[:2]]
print('q1',S.factor(low[1]),flush=True)
print('q0',S.factor(low[0]),flush=True)
terms={}
for term in S.expand(low[1]).args:
 z=S.powsimp(term,force=True);power=z.as_powers_dict().get(r,S.Integer(0));coefficient=S.simplify(z/r**power);terms[power]=S.simplify(terms.get(power,0)+coefficient)
assert S.simplify(terms[S.Integer(3)]-27*D0**2)==0
assert all(not coefficient.has(r)for coefficient in terms.values())
q4=S.factor(Q.coeff_monomial(y**4).subs({d:D0*r**S.Rational(3,2),a:A,b:B,c:C}).doit())
solA=S.dsolve(q4,A)
out=dict(schema='Theory419FractionalRadialCubic-v1',receiver='Original rho=r, force(0,r-1), stationary d=D0*r^(3/2), a=0',status='PASS-BOUNDED-OBSTRUCTION',initial_coefficients=list(map(str,co)),B_solution=str(bs),C_solution=str(cs),remaining_q0=str(low[0]),remaining_q1=str(low[1]),q1_distinct_radial_powers={str(k):str(v)for k,v in terms.items()},uncancellable_coefficient='27 D0^2 at r^3',proof='Distinct real radial powers are linearly independent on every open interval r>0. The exact q1 coefficient at r^3 is27D0^2, no other homogeneous B mode or C parameter contributes to that power. Thus this stationary a=0 nonzero fractional cubic branch is impossible.',nonzero_a_equation=str(q4),nonzero_a_leading_solution=str(solA.rhs),remaining=['Full coupled nonzero a(r,t) equations','Time-dependent fractional leading amplitude and higher y-degree','Actual12 initialized endpoints and one physical clock'],automatic_promotions=0,native_composable=False)
(D/'physical-fractional-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS bounded fractional obstruction and nonzero quadratic leading modes',solA,flush=True)
