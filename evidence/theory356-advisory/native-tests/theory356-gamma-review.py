from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from itertools import product
import json
import sympy as s
ROOT=Path('/home/ogi-agent/github/poly_complex')
pins=[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in ('theory356-gamma.md','theory356-gamma-evidence.json','campaign-code/theory356/gamma-tangent.py')]
e,l,t=s.symbols('epsilon lambda t', real=True)
D=s.Rational(1,3)*(1+e)*s.log(1+e)+s.Rational(2,3)*(1-e/2)*s.log(1-e/2)
D1=s.simplify(s.diff(D,e));D2=s.simplify(s.diff(D,e,2))
assert s.simplify(D1-(s.log(1+e)-s.log(1-e/2))/3)==0
assert s.simplify(D2-1/((1+e)*(2-e)))==0
assert D.subs(e,0)==0 and D1.subs(e,0)==0
assert D2.subs(e,0)==s.Rational(1,2)
# Differentiating actual one-mode evolution gives faithful production.
production=s.simplify(-s.diff(D.subs(e,e*s.exp(-l*t)),t).subs(t,0))
assert s.simplify(production-l*e*D1)==0
assert s.limit(production/D,e,0)==2*l
Dh=s.simplify(D.subs(e,s.Rational(1,2)))
EPh=s.simplify(production.subs(e,s.Rational(1,2)))
assert s.simplify(Dh-s.log(s.Rational(9,8))/2)==0
assert s.simplify(EPh-l*s.log(2)/6)==0
assert 9**6>2*8**6
vertices=list(product(range(3),repeat=4))
values={v:Q(1) if v[0]==0 else Q(-1,2) for v in vertices}
assert sum(values.values())==0
assert sum(x*x for x in values.values())/81==Q(1,2)
# Cheap receiver sentinel needed by this new proof: inspect the two degree-one
# nearest neighbors, no old general clock suite replay.
for v in vertices:
 assert 2*values[v]-values[((v[0]+1)%3,)+v[1:]]-values[((v[0]-1)%3,)+v[1:]]==3*values[v]
report={'schema':'Theory356GammaIndependentScalarReview-v1','automatic_promotions':0,'authority':'independent scalar calculus plus necessary81-vertex character sentinel; inherited Gamma clock and lower bound not replayed', 'pins':pins,
 'D_derivative':str(D1),'D_second_derivative':str(D2),'D_second_at_zero':'1/2','production':str(production),'tangent_ratio':'2lambda',
 'positive_interval':'-1<epsilon<2','faithful_half_density_eigenvalues':['3/2','3/4'],'half_D':'log(9/8)/2','half_EP':'lambda*log(2)/6','half_ratio':'lambda*log(2)/(3*log(9/8))',
 'strict_upper_integer_check':{'left':9**6,'right':2*8**6,'holds':True},
 'inherited_lambda':'Psi(3), actual normalized353 Gamma symbol; not log6','tangent_bound_correct':True,'stronger_fixed_density_upper_bound':True,'optimality_proved':False}
Path('/tmp/theory356-gamma-review-check.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps(report,indent=2,sort_keys=True))
