"""Finite deterministic typed route planner; ranking carries no authority."""
from pathlib import Path
from hashlib import sha256
import json
FAMILIES={'fractional-selected-laplace':('selected-Gamma-Laplace','complex-interval'), 'GEM-tail':('external-iid-Gamma-GEM','unconditional-tail-certificate'), 'a5-cyclotomic':('original-A5-crystal','finite-precision-cyclotomic-action'), 'moment-ternary':('original-cellular-moment','arity-three-homotopy'), 'octic-marked-recipe':('named-Fermat-V1','rational-equation-recipe')}
PARTIAL={'GEM-tail':{'bounded-error-stopping-wrapper':'Certified finite-prefix arithmetic, fixed probing rule or summable error allocation, and actual iid tape producer remain.'},'octic-marked-recipe':{'integral-marked-cycle':'Original 24-dimensional integral comparison and saturation remain; rational V1 output is retained.'}}

def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'))
def digest(x):return sha256(canonical(x).encode()).hexdigest()
def plan(q,policy):
 if type(q)is not dict or set(q)!={'schema','family','source_type','target_type','request','max_checks'}:raise ValueError('exact route schema')
 if q['schema']!='Theory421TypedRoute-v1':raise ValueError('route version')
 if policy not in ['typed-receiver-first','shortest-route-first']:raise ValueError('unknown policy')
 if type(q['max_checks'])is not int or not 1<=q['max_checks']<=2:raise ValueError('genuine bounded checker integer')
 if q['family']not in FAMILIES:raise ValueError('unavailable family')
 if type(q['request'])is not dict:raise ValueError('request object')
 src,out=FAMILIES[q['family']]
 initial={'source_type':q['source_type'],'target_type':q['target_type'],'request':q['request'],'remaining_checks':q['max_checks']}
 events=[]
 def ev(action,result,detail):events.append(dict(action=action,result=result,detail=detail,state_hash=digest(dict(initial,events=events)),automatic_promotions=0))
 if q['source_type']!=src:
  ev('receiver-guard','rejected','Original source type mismatch; similarity cannot supply comparison.');return dict(terminal='invalid',execute=False,events=events,checker_calls=0,missing='Actual receiver comparison',automatic_promotions=0)
 candidate_actions=[dict(action='exact-receiver-constructor',target=out,cost=1),dict(action='unprovided-generalized-cast',target=q['target_type'],cost=0)]
 ranked=sorted(candidate_actions,key=(lambda x:(x['target']!=q['target_type'],x['cost']))if policy=='typed-receiver-first'else(lambda x:(x['cost'],x['target'])))
 ev('rank','candidate-only',ranked)
 ev('authority-guard','rejected','The generalized cast has no supplied exact map and is rejected before execution; rank does not certify it.')
 if q['target_type']==out:return dict(terminal='validated-scoped',execute=True,events=events,checker_calls=1,missing=None,automatic_promotions=0)
 if q['target_type']in PARTIAL.get(q['family'],{}):return dict(terminal='useful-partial',execute=True,events=events,checker_calls=1,missing=PARTIAL[q['family']][q['target_type']],automatic_promotions=0)
 ev('target-guard','rejected','The exact constructor does not have the requested output authority or target type.')
 return dict(terminal='invalid',execute=False,events=events,checker_calls=0,missing='Actual typed producer for requested target',automatic_promotions=0)
