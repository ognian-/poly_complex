"""Fresh finite shadows of the new derivative, event and entropy guards."""
import hashlib
import json
from pathlib import Path
import sympy as s

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
t, a, b = s.symbols('t a b', real=True)
den = 1 + 3*t*t
r1 = 1/den
r2 = s.factor(s.diff(r1,t)/den)
r3 = s.factor(s.diff(r2,t)/den)
checks = []


def check(name, expression):
    answer = s.simplify(expression)
    assert answer == 0, (name, answer)
    checks.append({'name':name,'residual':str(answer),'status':'PASS'})


check('actual inverse derivative2',r2+6*t/den**3)
check('actual inverse derivative3',r3-(-6+90*t*t)/den**5)
check('derivative zero hostile hprime0 equals1',r1.subs(t,0)-1)
check('inverse third derivative at0 equals minus6',r3.subs(t,0)+6)
check('real branch uniqueness factor',1+a*a+a*b+b*b-(1+(a+b/2)**2+3*b*b/4))

# An actual Mat2 ancillary density over the central angular algebra, M=2,
# with zero eigenvalues. No finite-dimensional replacement of the free factor.
theta = s.symbols('theta',real=True)
sigma_x = s.Matrix([[0,1],[1,0]])
sigma_z = s.diag(1,-1)
V = s.cos(theta)*sigma_x+s.sin(theta)*sigma_z
rho = s.eye(2)+V
check('rotating Pauli angular density has Vsquare I',sum((V*V-s.eye(2)).applyfunc(s.trigsimp)))
check('zero lower bound exact density determinant',s.trigsimp(rho.det()))
check('normalized finite ancillary density trace',s.trace(rho)/2-1)
q,m = s.symbols('q m',positive=True)
AA = s.eye(2)+q*V
BB = s.eye(2)+m*q*V
check('two channel output traces coincide',s.trace(AA)-s.trace(BB))
check('angular output squared displacement',(s.trigsimp(((AA-BB)**2)[0,0])-(q*(1-m))**2))

event_mass=s.Rational(1,4)
event_density=1/event_mass
check('event order normalizes actual density',event_mass*event_density-1)

sample = []
for q0,m0 in [(s.Rational(1,2),s.Rational(2,3)),(s.Rational(3,4),s.Rational(4,5)),(s.Rational(9,10),s.Rational(10,11))]:
    ent=lambda x:((1+x)*s.log(1+x)+(1-x)*s.log(1-x))/2
    d=q0*(1-m0)
    modulus=d*(5+3*s.Abs(s.log(d))+3*s.log(3))
    value=s.N(modulus-s.Abs(ent(q0)-ent(q0*m0)),60)
    assert value>0
    sample.append({'q':str(q0),'m':str(m0),'density_M':2,'d':str(d),
                   'positive_modulus_slack':str(value),
                   'authority':'numerical shadow of a proved general bound; not an analytic proof'})

data={'schema':'Theory369AnalyticIndividualNewExactShadows-v1','status':'PASS',
      'checks':checks,'exact_check_count':len(checks),'numerical_shadows':sample,
      'new_analytic_proof':'campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md',
      'normal_density_entropy_and_L1_convergence_proved_by_written_arguments':True,
      'numerical_or_finite_shadow_proves_analytic_theorem':False,
      'original81_native_channel_supplied':False,'automatic_promotions':0,'native_checker_calls':0}
(OUT/'new-exact-shadows-v1.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'exact':len(checks),'numerical_shadows':len(sample),'status':'PASS'}))
