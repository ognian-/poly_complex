"""Post-proof mixed-coefficient literal probes and receiver hostiles."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory308_interfaces import engine,SPECS
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads
def fixtures():
 payloads=[('carry',{'coefficient':'F2','receiver':'finite-binary-code-carry-group',
  'H':[[1,1,1]],'left':{'tail':[1,1,0],'carry':[0]},'right':{'tail':[1,0,1],'carry':[0]}}),
  ('cellular',{'coefficient':'Z','receiver':'addressed-K7-CW-spring','degree':2,'mode':'incidence','port':'facet'})]
 return [(tag,name,ins,out,value) for (tag,value),(name,ins,out,_) in zip(payloads,SPECS)]
def build():
 template=engine([]);base=SearchEngine(ObjectRegistry([]))
 rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
 interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
 def execute(row,name,value=None):
  given,request,goal=example_payloads(row,value)
  for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
   install(f'search-examples/t308-{name}-{suffix}.json',json_data(data))
  runner=SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
  assert runner.translate(request)['goal']==goal
  proposal=runner.plan(goal);probe=runner.execute(proposal,goal=goal,reviewer='Theory308 main',evidence='reviewed literal receiver',checker_budget=1)
  return {'question':request,'proposal':proposal,'probe':probe,'feedback':'literal receiver only; no historical binding','example_prefix':f'search-examples/t308-{name}'}
 events=[];hostiles=[]
 for row in fixtures():
  event=execute(row,row[0]);assert event['probe']['status']=='constructed',event
  events.append(event)
  for key,value in [('receiver','unbound-historical-record'),('coefficient','Q')]:
   event=execute(row,'hostile-'+row[0]+'-'+key,{**deepcopy(row[4]),key:value})
   assert event['probe']['status']=='no-certificate',event
   hostiles.append(event)
 assert (len(template._rules),len(template._interfaces))==(163,169)
 install('theory308-native-probes.json',json_data({'schema':'Theory308NativeProbes-v1','events':events,'hostile_events':hostiles,
  'native_rules':163,'native_interfaces':169,'catalogue_objects':54,'source_record_bindings':0,
  'origin':'post-proof supplied executions; no autonomous discovery or ranking gain','automatic_promotions':0}))
 print('PASS2 supplied constructions,4 engine hostiles',flush=True)
if __name__=='__main__':build()
