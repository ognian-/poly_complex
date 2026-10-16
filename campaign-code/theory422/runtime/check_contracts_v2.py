from common422_v1 import *
from fractions import Fraction as F
import sympy as S
checks=[]
def check(name,condition):
 assert condition,name;checks.append(dict(name=name,passed=True))
for case in ['valid','changed']:
 ns=read(D/f'responses/ns-differential-{case}-v2.json')['output'];q=ns['input'];data=read(ns['basis_pin']['path']);b=next(x for x in data['blocks']if (x['epsilon'],x['s_exponent'],x['p_exponent'])==(q['epsilon'],q['j'],q['k']));v=S.Symbol('v')
 a=sum(S.Rational(c)*S.sympify(row['a'].replace('^','**'))for c,row in zip(q['coefficients'],b['basis']));z=sum(S.Rational(c)*S.sympify(row['b'].replace('^','**'))for c,row in zip(q['coefficients'],b['basis']))
 check('NS exact independent linear combination '+case,S.expand(a-S.sympify(ns['a']))==0 and S.expand(z-S.sympify(ns['b']))==0)
 check('NS period authority '+case,ns['geometric_periods_computed']is False and ns['native_composable']is False)
 o=read(D/f'responses/octic-family-{case}-v2.json')['output'];q=o['input'];r,s=F(q['r']),F(q['s']);D0=__import__('math').lcm(r.denominator,s.denominator)
 b=next(x for x in read('campaign-code/theory421/root/octic-native-slice-output-v2.json')['branches']if(x['sigma'],x['tau'])==(q['sigma'],q['tau']));c0,c1=map(F,o['cycle_basis_coefficients']);eps,eta=b['epsilon'],b['eta']
 check('octic marked inverse '+case,8*(eps*c0-eta*c1)==r and 8*(eta*c0+eps*c1)==s)
 check('octic clearing and degree '+case,o['bounds']['clears_every_displayed_coefficient']==2**19*D0 and F(o['bounds']['absolute_rational_degree_at_most'])==112*max(abs(r),abs(s)) and o['bounds']['bound_is_integral_saturation_index']is False)
 f=read(D/f'responses/fractional-reciprocal-{case}-v2.json')['output'];tol=F(f['request']['absolute_error'])
 check('fractional rectangle radius '+case,all((F(f[k][1])-F(f[k][0]))/2<=tol for k in ['real_interval','imag_interval']))
 g=read(D/f'responses/gem-interval-{case}-v2.json')['output'];j=g['attempt'];delta=F(g['global_error_budget'])
 check('GEM predetermined error budget '+case,F(g['attempt_error_budget'])==delta/(j*(j+1)) and F(g['tail_probability_upper'])<=F(g['attempt_error_budget']))
 if g['decision']=='REJECT':check('GEM reject strict separation '+case,F(g['finite_Z_interval'][1])+F(g['tail_threshold'])<F(g['Gamma_threshold_interval'][0]))
 m=read(D/f'responses/moment-arity4-{case}-v2.json')['output'];check('moment full fiber table '+case,m['identity_tests']==1296 and m['zero_l4_hostile_failures']>0 and m['native_composable']is False)
for tag,value in [('dyadic-retained','-3/2'),('rational-negative','-7/11'),('rational-positive','13/17')]:
 m=read(D/f'responses/moment-arity4-{tag}-v2.json')['output'];check('moment repaired rational '+value,m['g']==value and m['identity_tests']==1296 and m['zero_l4_hostile_failures']>0)
cli=read(D/'core-field-cli-example-v1.json');exp=read(D/'search-experiment-v2.json')['queries'][0]['core-fields']['matches'];
for a,b in zip(cli['matches'],exp):
 check('reranker exact record '+a['id'],a['record']==b['record'] and a['guards_sha256']==b['guards_sha256'])
put('mathematical-contract-checks-v2.json',dict(schema='Theory422RuntimeMathematicalContractChecks-v2',status='PASS',checks=checks,count=len(checks),authority='Independent exact contract arithmetic, not replacement for compact analytic/geometric proofs',automatic_promotions=0))
print('PASS',len(checks))
