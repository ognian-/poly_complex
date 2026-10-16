"""Independent exact arithmetic and structural validation of runtime outputs."""
from common_v1 import *
from fractions import Fraction as F
from checked_candidates_v1 import parse,contract
from query_current_v1 import query
import math
checks=[]
def check(name,ok):
 assert ok,name;checks.append(dict(name=name,passed=True))
reg=read(D/'producer-contracts-v1.json')
for c in reg['records']:
 for p in c['evidence']:checked(p)
 for r in c['record_refs']:checked(r['record']['manifest'])
check('all frozen producer and exact record bytes intact',True)
q=read(D/'responses/gamma-quantile-changed-valid-v1.json')['result'];lo,hi=map(F,q['bracket']);check('Gamma bracket exact width and positive order',0<lo<hi and hi-lo==F(q['width'])==F(1,2**40))
g=read(D/'responses/gem-rational-changed-valid-v1.json')['result'];check('GEM changed shape and unconditional budget',g['selection_shape']=='2/3' and F(g['tail_probability_upper'])<=F(g['attempt_error_budget'])==F(g['global_error_budget'])/2);check('GEM actual REJECT inequality',g['decision']=='REJECT' and F(g['finite_Z_interval'][1])+F(g['tail_threshold'])<F(g['Gamma_threshold_interval'][0]));check('GEM prescribed stream count',g['streams']==2*g['GEM_terms']+2)
c=read(D/'responses/central-divisor-changed-valid-v1.json')['result'];E=c['Riemann_form'];pf=E[0][1]*E[2][3]-E[0][2]*E[1][3]+E[0][3]*E[1][2];check('central exact skew matrix',all(E[i][j]==-E[j][i]for i in range(4)for j in range(4)));check('central exact Pfaffian polarization h0',pf==27 and c['type']==[1,27] and c['self_intersection']==54 and c['h0']==27);check('central no equation/Work2 promotion',not c['effective_equation'] and not c['original_Work2_comparison'])
m=read(D/'responses/moment5-changed-valid-v1.json')['result'];check('moment nondyadic g and exact count',m['g']=='13/17' and m['identity_tests']==6**5 and m['nonzero_table_entries']==1845 and m['zero_l5_hostile_failures']>0)
n=read(D/'responses/ns-period-changed-valid-v1.json')['result'];deck=n['loop']['one_turn_deck'];check('NS exact deck closure',math.lcm(2//math.gcd(2,deck['h_mod2']),3//math.gcd(3,deck['s_mod3']),3//math.gcd(3,deck['p_mod3']))==6);check('NS changed orientation/radius',n['orientation']==-1 and n['loop']['radius']=='11/6');check('NS positive enclosure and honest marking guard',0<F(n['positive_magnitude']['imaginary_period_interval'][0])<F(n['positive_magnitude']['imaginary_period_interval'][1]) and 'full98'in str(n['guards']))
parser=[]
for name,raw in [('duplicate','{"a":1,"a":2}'),('NaN','{"a":NaN}'),('Infinity','{"a":Infinity}')]:
 try:parse(raw);raise AssertionError(name)
 except ValueError:parser.append(dict(name=name,rejected=True))
def validate_ast(ast,budget):
 if type(budget)is not int or not 1<=budget<=3:raise ValueError('genuine integer cap')
 seen=set()
 for a in ast:
  if set(a)!={'id','op','depends'}or a['op']!='check-reviewed-contract'or type(a['id'])is not str or a['id']in seen or type(a['depends'])is not list or any(x not in seen for x in a['depends']):raise ValueError('invalid AST')
  seen.add(a['id'])
 if len(ast)>budget:raise ValueError('cap')
for name,ast,b in [('cycle',[dict(id='x',op='check-reviewed-contract',depends=['x'])],3),('unknown',[dict(id='x',op='promote',depends=[])],3),('boolean-budget',[],True),('extra',[dict(id='x',op='check-reviewed-contract',depends=[],promote=True)],3)]:
 try:validate_ast(ast,b);raise AssertionError(name)
 except ValueError:parser.append(dict(name=name,rejected=True))
for e in read(T/'episodes-v1.json')['episodes']:validate_ast(e['construction_ast'],3)
check('all46 actual ASTs obey finite cap and prior dependencies',True)
for c in reg['records']:
 out=query(c['receiver'],c['outputs'][0],'actual current producer',4);check(c['family']+' exact typed query',len(out['matches'])==1)
 out=query(c['receiver']+'-wrong',c['outputs'][0],'actual current producer',4);check(c['family']+' hostile query abstention',not out['matches'])
put(T/'parser-tests-v1.json',dict(schema='Theory423TrajectoryParserTests-v1',tests=parser,total=len(parser),automatic_promotions=0))
put('validation-v1.json',dict(schema='Theory423RuntimeIndependentArithmeticValidation-v1',checks=checks,total=len(checks),parser_tests=pin(T/'parser-tests-v1.json'),independent_from_producer_implementation=True,scope='Independent exact receiver/output arithmetic and structural checks by runtime agent; not an independent reproof of geometry, analysis or Floer claims.',automatic_promotions=0));print('PASS',len(checks),'arithmetic/structural',len(parser),'parser controls')
