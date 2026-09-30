"""Actual constructor probes, corrective round and strict operational hostiles."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory303_probe import example_payloads
from theory327_interfaces import engine,SPECS
from theory327_services import verify
def fixtures():
 from theory327_hodge import fixture as h
 from theory327_spectral import fixture as s,trace_fixture,contraction_fixture
 from theory327_artin import fixture as a
 from theory327_geometric import fixture as g
 return [{'mode':'segment-synthesis'},{'mode':'theta-isogeny'},h('cut'),s(),trace_fixture(),contraction_fixture(),a(),g('root-reconstruction')]
def build():
 verify();rows=[(fn.__name__,n,i,o,p) for (n,i,o,fn),p in zip(SPECS,fixtures())]
 events=[];hostiles=[];examples={}
 def run(row,label,p=None,budget=1):
  given,request,goal=example_payloads(row,deepcopy(row[4] if p is None else p));native=engine(given)
  assert native.translate(request)['goal']==goal
  plan=native.plan(goal)
  result=native.execute(plan,goal=goal,reviewer='Theory327 root',evidence='reviewed native local proofs; global and source debts retained',checker_budget=budget)
  for suffix,obj in [('inputs',given),('request',request),('goal',goal)]:examples[f'search-examples/t327-{label}-{suffix}.json']=obj
  return {'origin_family':row[0],'question':request,'proposal':plan,'probe':result,'example_prefix':f'search-examples/t327-{label}',
   'chronology':'concrete AST post-proof; semantic question deck pre-proof','feedback':'inspect internal results, obstructions and source-scoped/native boundaries'}
 for row in rows:
  e=run(row,row[1]);assert e['probe']['status']=='constructed',e;events.append(e)
  e=run(row,'hostile-'+row[1],{**row[4],'promote_to_global_theorem':True})
  assert e['probe']['status']=='no-certificate',e;e['hostile_class']='unknown-field';hostiles.append(e)
 by={r[0]:r for r in rows}
 from theory327_hodge import fixture as h
 from theory327_geometric import fixture as g
 for fam,label,p in [('hodge','relative-all-arity',{**h('relative'),'max_arity':4}),
                     ('geometric','nonsplit-stack',g('stacky-tangent')),
                     ('geometric','smooth-Green',g('smooth-kummer-green'))]:
  e=run(by[fam],label,p);assert e['probe']['status']=='constructed';events.append(e)
 # A real investigation feedback changes the coupling floor after a zero-floor
 # analysis, not the operator or its protected exterior cluster.
 e=run(by['spectral'],'zero-internal-gap-floor',{**by['spectral'][4],'minimum_coupling':'0'})
 assert e['probe']['status']=='constructed';events.append(e);parent=e['example_prefix']
 e=run(by['spectral'],'nonzero-floor-after-feedback')
 assert e['probe']['status']=='constructed';e['feedback_parent']=parent
 e['feedback']='zero floor cannot certify internal gap; restrict to explicit nonzero coupling interval and retain old zero-floor result';events.append(e)
 e=run(rows[0],'zero-checker-budget',budget=0);assert e['probe']['status']=='budget-stop';e['hostile_class']='budget-stop';hostiles.append(e)
 n=engine([]);assert(len(n._rules),len(n._interfaces))==(280,292)
 for p,obj in examples.items():install(p,json_data(obj))
 install('theory327-native-probes.json',json_data({'schema':'Theory327NativeProbes-v1','events':events,'hostile_events':hostiles,
  'native_rules':280,'native_interfaces':292,'new_primitives':8,'new_interfaces':8,'catalogue_objects':54,
  'source_record_bindings':0,'first_origin_discoveries_from_these_executions':0,'automatic_promotions':0}))
 print('PASS native',len(events),'results',len(hostiles),'guard/budget rejections')
if __name__=='__main__':build()
