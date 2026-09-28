"""Post-proof mixed-coefficient literal probes and receiver hostiles."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory309_interfaces import engine,SPECS
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads
def fixtures():
 payloads=[('selection',{'coefficient':'F2','receiver':'actual-octic-native-sharp-class','tail':[1,1]+[0]*46}),
  ('reduction',{'coefficient':'Z','receiver':'addressed-K7-integral-core','degree':2,'port':[1]+[0]*19}),
  ('retraction',{'coefficient':'Q','receiver':'rational-rectangular-factor-retraction','u':[[1,0,0],[0,1,0]],'v':[[1,0],[0,0],[0,1]]})]
 return [(tag,name,ins,out,value) for (tag,value),(name,ins,out,_) in zip(payloads,SPECS)]
def build():
 template=engine([]);base=SearchEngine(ObjectRegistry([]))
 rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
 interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
 def execute(row,name,value=None):
  given,request,goal=example_payloads(row,value)
  for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
   install(f'search-examples/t309-{name}-{suffix}.json',json_data(data))
  runner=SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
  assert runner.translate(request)['goal']==goal
  proposal=runner.plan(goal);probe=runner.execute(proposal,goal=goal,reviewer='Theory309 main',evidence='reviewed literal receiver',checker_budget=1)
  return {'question':request,'proposal':proposal,'probe':probe,'feedback':'literal receiver only; no historical binding','example_prefix':f'search-examples/t309-{name}'}
 events=[];hostiles=[]
 for row in fixtures():
  event=execute(row,row[0]);assert event['probe']['status']=='constructed',event
  events.append(event)
  for key,value in [('receiver','unbound-historical-record'),('coefficient','R')]:
   event=execute(row,'hostile-'+row[0]+'-'+key,{**deepcopy(row[4]),key:value})
   assert event['probe']['status']=='no-certificate',event
   hostiles.append(event)
 assert (len(template._rules),len(template._interfaces))==(166,172)
 install('theory309-native-probes.json',json_data({'schema':'Theory309NativeProbes-v1','events':events,'hostile_events':hostiles,
  'native_rules':166,'native_interfaces':172,'catalogue_objects':54,'source_record_bindings':0,
  'origin':'post-proof supplied executions; no autonomous discovery or ranking gain','automatic_promotions':0}))
 print('PASS3 supplied constructions,6 engine hostiles',flush=True)
if __name__=='__main__':build()
