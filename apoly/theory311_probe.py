"""Four supplied executions, semantic hostiles and frozen examples."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data
from theory311_interfaces import engine,SPECS
from theory311_hodge import RECEIVER
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads
def fixtures():
 p=json.loads((ROOT/'theory311-residual.json').read_text())
 values=[('diagonal',{'coefficient':'Q','receiver':RECEIVER,'beta':[1,2,1,4],'left':'h1','right':'h2'}),
  ('minimum',{'coefficient':'Z','receiver':'actual-octic-five-new-minimum-orbits','parity_hex':p['orbits'][1]['orbit'][0]['full_parity_hex']}),
  ('ports',{'coefficient':'Z','receiver':'changed-native-K7-integral-metric','case':'native_one_mass_changed','ports':[[int(j==i) for j in range(21)] for i in [2,7,12]]}),
  ('boundary',{'coefficient':'Q','receiver':'named-five-nodal-Prym-boundaries','root_index':0})]
 return [(tag,name,ins,out,value) for (tag,value),(name,ins,out,_) in zip(values,SPECS)]
def build():
 template=engine([]);base=SearchEngine(ObjectRegistry([]))
 rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
 interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
 def execute(row,name,value=None):
  given,request,goal=example_payloads(row,value)
  for suffix,data in [('inputs',given),('request',request),('goal',goal)]:install(f'search-examples/t311v2-{name}-{suffix}.json',json_data(data))
  runner=SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
  assert runner.translate(request)['goal']==goal
  proposal=runner.plan(goal);probe=runner.execute(proposal,goal=goal,reviewer='Theory311 main',evidence='reviewed named construction; exact literal guards',checker_budget=1)
  return {'question':request,'proposal':proposal,'probe':probe,'feedback':'named literal receiver, no implicit source binding','example_prefix':f'search-examples/t311v2-{name}'}
 events=[];hostiles=[]
 for row in fixtures():
  e=execute(row,row[0]);assert e['probe']['status']=='constructed',e;events.append(e)
  for key,value in [('receiver','unbound-record'),('coefficient','R')]:
   e=execute(row,'hostile-'+row[0]+'-'+key,{**deepcopy(row[4]),key:value});assert e['probe']['status']=='no-certificate';hostiles.append(e)
 row=fixtures()[0];e=execute(row,'hostile-odd-elliptic-channel',{**row[4],'left':'f+'})
 assert e['probe']['status']=='no-certificate';hostiles.append(e)
 assert (len(template._rules),len(template._interfaces))==(174,180)
 install('theory311-native-probes-v2.json',json_data({'schema':'Theory311NativeProbes-v1','events':events,'hostile_events':hostiles,
  'native_rules':174,'native_interfaces':180,'catalogue_objects':54,'source_record_bindings':0,
  'origin':'post-proof services, not autonomous discovery; port transfer has separate fixed-budget comparison','automatic_promotions':0}))
 print('PASS4 services,9 hostiles',flush=True)
if __name__=='__main__':build()
