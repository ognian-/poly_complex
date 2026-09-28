"""Post-proof exact recipe/constructor executions and bounded hostiles."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data
from theory310_interfaces import engine,SPECS
from theory310_hodge import RECEIVER
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads
def fixtures():
 p=json.loads((ROOT/'theory310-residual.json').read_text())
 values=[('genus3',{'coefficient':'Q','receiver':RECEIVER,'beta':[1,1,3,3],'left':'h1','right':'h2'}),
  ('minimum',{'coefficient':'Z','receiver':'actual-octic-nonframe-minimum-six','parity_hex':p['minimum_six']['full_parity_hex']}),
  ('ports',{'coefficient':'Z','receiver':'native-K7-spectral-gluing','ports':[[int(j==i) for j in range(21)] for i in [1,2,7,12]]}),
  ('normalization',{'coefficient':'Q','receiver':'literal-rank-one-idempotent','matrix':[[2,1],[-2,-1]],'pivot':[0,1]})]
 return [(tag,name,ins,out,value) for (tag,value),(name,ins,out,_) in zip(values,SPECS)]
def build():
 template=engine([]);base=SearchEngine(ObjectRegistry([]))
 rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
 interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
 def execute(row,name,value=None):
  given,request,goal=example_payloads(row,value)
  for suffix,data in [('inputs',given),('request',request),('goal',goal)]:install(f'search-examples/t310-{name}-{suffix}.json',json_data(data))
  runner=SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
  assert runner.translate(request)['goal']==goal
  proposal=runner.plan(goal);probe=runner.execute(proposal,goal=goal,reviewer='Theory310 main',evidence='reviewed literal recipe or constructor',checker_budget=1)
  return {'question':request,'proposal':proposal,'probe':probe,'feedback':'named literal receiver; recipe is not expanded cycle equations','example_prefix':f'search-examples/t310-{name}'}
 events=[];hostiles=[]
 for row in fixtures():
  event=execute(row,row[0]);assert event['probe']['status']=='constructed',event
  events.append(event)
  for key,value in [('receiver','unbound-historical-record'),('coefficient','R')]:
   event=execute(row,'hostile-'+row[0]+'-'+key,{**deepcopy(row[4]),key:value})
   assert event['probe']['status']=='no-certificate',event
   hostiles.append(event)
 row=fixtures()[0];event=execute(row,'hostile-genus3-type-only',{**row[4],'beta':[1,2,1,4]})
 assert event['probe']['status']=='no-certificate';hostiles.append(event)
 assert (len(template._rules),len(template._interfaces))==(170,176)
 install('theory310-native-probes.json',json_data({'schema':'Theory310NativeProbes-v1','events':events,'hostile_events':hostiles,
  'native_rules':170,'native_interfaces':176,'catalogue_objects':54,'source_record_bindings':0,
  'origin':'post-proof supplied executions; no autonomous discovery or measured ranking gain','automatic_promotions':0}))
 print('PASS4 supplied executions,9 engine hostiles',flush=True)
if __name__=='__main__':build()
