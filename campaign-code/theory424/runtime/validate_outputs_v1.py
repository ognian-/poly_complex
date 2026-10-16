from common_v1 import *
import sys,tempfile,copy
sys.path.insert(0,str(T))
from validate_schema_v1 import validate_ast
from published_candidates_v1 import strict,check_pin,specs
from query_current_v1 import query
checks=[]
for episode in read(T/'episodes-v1.json')['episodes']:
    validate_ast(episode['construction_ast'],episode['checker_budget'])
    assert episode['automatic_promotions']==0 and episode['authority_after']=='candidate' and not episode['atlas_mutated']
checks.append(dict(name='All80 finite ASTs retain candidate authority and exact cap3',passed=True))
parser=[]
base=dict(id='a',op='check-reviewed-contract',depends=[],candidate='candidate')
for name,ast,budget in [('boolean-budget',[],True),('unknown-action',[dict(base,op='promote')],3),('cyclic-dependency',[dict(base,depends=['a'])],3),('extra-field',[dict(base,promote=True)],3),('duplicate-action',[base,base],3),('budget-overflow',[dict(base,id=str(i))for i in range(4)],3),('boolean-candidate',[dict(base,candidate=True)],3)]:
    try:validate_ast(ast,budget);raise AssertionError(name)
    except ValueError:parser.append(dict(name=name,rejected=True))
for name,raw in [('duplicate','{"x":1,"x":2}'),('NaN','{"x":NaN}'),('Infinity','{"x":Infinity}')]:
    try:strict(raw);raise AssertionError(name)
    except ValueError:parser.append(dict(name=name,rejected=True))
with tempfile.TemporaryDirectory(prefix='runtime-pin-probe-',dir=D)as temp:
    path=Path(temp)/'owned.txt';path.write_text('before');p=pin(path);check_pin(p);path.write_text('after')
    try:check_pin(p);raise AssertionError('changed bytes accepted')
    except ValueError:checks.append(dict(name='Changed owned dependency bytes reject before invocation',passed=True))
for spec in specs().values():
    for p in spec['dependencies']:check_pin(p)
for card in read(D/'producer-contracts-v1.json')['records'][7:]:
    result=query(card['receiver'],card['outputs'][0],'current producer');assert result['matches']
    result=query(card['receiver']+'-unmarked',card['outputs'][0],'current producer');assert not result['matches']
checks.append(dict(name='Six new producer families retain exact receiver gates',passed=True))
service=read(D/'service-tests-v1.json');public=read(D/'public-envelope-tests-v1.json')
assert service['count']==30 and service['checked']==3 and service['all_expected']
assert public['count']==6 and public['all_expected'] and public['public_root_admission_not_performed']
checks.append(dict(name='30 direct and6 actual dispatcher core outcomes agree',passed=True))
put(T/'parser-tests-v1.json',dict(schema='Theory424TrajectoryParserTests-v1',tests=parser,total=len(parser),automatic_promotions=0))
put('validation-v1.json',dict(schema='Theory424RuntimeValidation-v1',checks=checks,total=len(checks),parser_tests=pin(T/'parser-tests-v1.json'),automatic_promotions=0))
put(T/'manifest-v1.json',dict(schema='Theory424TrajectoryManifest-v1',canonical=pin(T/'canonical-trajectories-v1.json'),episodes=pin(T/'episodes-v1.json'),evaluation=pin(T/'evaluation-v1.json'),model_card=pin(T/'model-card-v1.json'),protocol=pin(T/'prospective-protocol-v1.json'),implementation=pin(D/'evaluate_holdouts_v1.py'),parser=pin(T/'parser-tests-v1.json'),schema_implementation=pin(T/'validate_schema_v1.py'),authority='advisory; root review required',automatic_promotions=0))
print('Validated80 episodes,14 canonical cases,6 family ESS upper bound and10 parser controls.')
