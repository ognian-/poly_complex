"""Reconstruct curl from the PDE, then independently check saved all-mode solutions."""
import sympy as S, json
from pathlib import Path
D=Path(__file__).parent
r,y,t=S.symbols('r y t',positive=True)
names=['d','A','B','C','a','ap','am','b1','bp','bm','c0','c1','c2']
env={n:S.Function(n) for n in names};env.update(r=r,y=y,t=t)
d=env['d'](t);A,B,C=[env[n](r,t) for n in ['A','B','C']]
psi=d*r**S.Rational(3,2)*y**3+A*y*y+B*y+C
u=S.diff(psi,y)/r;v=-S.diff(psi,r)/r
f=r*(S.diff(u,t)+u*S.diff(u,r)+v*S.diff(u,y))-S.diff(r*S.diff(u,r),r)-r*S.diff(u,y,2)
g=r*(S.diff(v,t)+u*S.diff(v,r)+v*S.diff(v,y))-S.diff(r*S.diff(v,r),r)-r*S.diff(v,y,2)-(r-1)
curl=S.expand(S.diff(g,r)-S.diff(f,y))
co=[S.factor(curl.coeff(y,i)) for i in range(6)]
old=json.load(open('campaign-code/theory421/integral-history/physical-fractional-equations-v1.json'))
assert all(S.simplify(a-S.sympify(b,locals=env))==0 for a,b in zip(co,old['coefficients']))
print('PASS independently derived original PDE coefficients',flush=True)
data=json.load(open('campaign-code/theory422/analytic/physical-full-modes-output-v1.json'))
def expr(rows):return sum(S.sympify(x['coefficient'],locals=env)*r**S.sympify(x['power'],locals=env) for x in rows)
As,Bs,Cs=[expr(data[n]) for n in ['A','B','C']]
def groups(q):
    result={}
    for term in S.expand(q).as_ordered_terms():
        num,den=S.fraction(term)
        term=num/S.factor_terms(den,r)
        power=S.expand(term.as_powers_dict().get(r,0))
        coefficient=S.cancel(S.powsimp(S.powdenest(term/r**power,force=True),force=True))
        if coefficient.has(r):
            print('POWER EXTRACTION DIAGNOSTIC',str(term),str(power),str(coefficient),flush=True)
            raise ValueError('reviewer power extraction requires normalization')
        result[power]=result.get(power,0)+coefficient
    return {p:S.simplify(c) for p,c in result.items()}
q4=groups(co[4].subs(A,As).doit());assert all(c==0 for c in q4.values())
q3=groups(co[3].subs({A:As,B:Bs}).doit());assert all(c==0 for c in q3.values())
print('PASS all A and B modes from independent expansion',flush=True)
q2=groups(co[2].subs({A:As,B:Bs,C:Cs}).doit());assert all(c==0 for c in q2.values())
print('PASS all C modes from independent expansion',flush=True)
# Extract the isolated obstruction coefficient before simplifying unrelated powers.
q1=groups(co[1].subs({A:As,B:Bs,C:Cs}).doit())
assert S.simplify(q1.get(S.Integer(3),0)-27*d*d)==0
out={'schema':'Theory422IndependentPhysicalReview-v1','status':'PASS','original_PDE_coefficients_reconstructed':6,'all_mode_q4_q3_q2_zero':True,'q1_r3':'27*d(t)^2','A_B_C_term_counts':[len(data[n]) for n in ['A','B','C']],'scope':'Cubic in y and D=d(t)r^(3/2), on r>0 and a time interval d nonzero; general D and higher y untouched','automatic_promotions':0}
(D/'physical-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent full physical obstruction',flush=True)
