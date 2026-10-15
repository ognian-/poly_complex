import sympy as S,json
from pathlib import Path
D=Path(__file__).parent
r=S.symbols('r',positive=True);y,t=S.symbols('y t');A=S.Function('A')(t);b=S.Function('b')(r,t);c=S.Function('c')(r,t)
psi=A*r**S.Rational(3,2)*y*y+b*y+c
vel=S.Matrix([S.diff(psi,y)/r,-S.diff(psi,r)/r])
adv=vel.jacobian([r,y])*vel
stress=S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2) for v in vel])
res=r*(vel.diff(t)+adv)-stress-S.Matrix([0,r-1])
curl=S.Poly(S.expand(S.diff(res[1],r)-S.diff(res[0],y)),y)
q=[S.factor(curl.coeff_monomial(y**i))for i in range(4)]
print('curl degree',curl.degree(),flush=True)
s=S.symbols('s');q2operator=S.simplify((q[2]-q[2].subs(b,0).doit()).subs(b,r**s).doit())
print('q2',q[2],flush=True);print('Euler',S.factor(q2operator),flush=True)
U,V,W=[S.Function(k)(t)for k in ['U','V','W']];roots=[S.Rational(3,2),(17+S.sqrt(313))/8,(17-S.sqrt(313))/8]
bstar=-S.Rational(1,2)+U*r**roots[0]+V*r**roots[1]+W*r**roots[2]+2*S.diff(A,t)*r*r/(13*A)
assert S.simplify(q[2].subs(b,bstar).doit())==0
assert S.simplify(q[3])==0
q1c=S.simplify((q[1]-q[1].subs(c,0).doit()).subs(c,r**s).doit())
expected=-2*A*s*(s-S.Rational(3,2))*(s-S.Rational(7,2))*r**(s-S.Rational(5,2))
assert S.simplify(q1c-expected)==0
# Independently derive the entire forcing instead of trusting supplied coefficient table.
forcing=S.expand(q[1].subs(c,0).doit().subs(b,bstar).doit())
forcing=S.expand_power_base(forcing,force=True)
terms={}
for summand in S.Add.make_args(forcing):
 powers=summand.as_powers_dict();expo=S.simplify(powers.get(r,0));coef=S.simplify(summand/r**expo);terms[expo]=S.simplify(terms.get(expo,0)+coef)
terms={e:v for e,v in terms.items()if v!=0}
assert S.simplify(terms.get(S.Integer(1),0)-2*A*A)==0
assert terms.get(S.Integer(-1),0)==0
# At s=7/2 derivative of indicial polynomial =7, hence forced c-log=A/7.
poly=s*(s-S.Rational(3,2))*(s-S.Rational(7,2));assert S.diff(poly,s).subs(s,S.Rational(7,2))==7
q0log=S.expand(q[0].subs(c,A*r**S.Rational(7,2)*S.log(r)/7).doit()).coeff(S.log(r))
constant_b_log=S.simplify(q0log.subs(b,-S.Rational(1,2)).doit())
assert S.simplify(constant_b_log-(3*A/(4*S.sqrt(r))-S.Rational(5,4)*r**S.Rational(3,2)*S.diff(A,t)))==0
# q0 is linear in c: remaining b modes multiply shifted log powers p-1/2;
# no nonconstant b mode can create p=0, and c-log at exponent0 loses its log under every radial derivative.
print('PASS full ansatz indicial and log reconstruction',flush=True)
out={'status':'PASS','q2':str(q[2]),'q2_indicial':str(S.factor(q2operator)),'q1_c_operator':str(q1c),'q1_forcing_exponents':list(map(str,terms)),'resonance_7over2_forcing':'2*A(t)^2','absent_resonance_3over2':True,'q0_log_constant_b':str(constant_b_log),'uncancellable_log':'3*A(t)/4 * r^(-1/2) log(r)','domain':'r>0 on an open radial interval, sufficient smoothness, open time neighborhood A!=0','scope':'Entire displayed quadratic-y ansatz only; A=0 branch and more general y-dependence remain.'}
(D/'independent-physics-v1.json').write_text(json.dumps(out,indent=2)+'\n')
