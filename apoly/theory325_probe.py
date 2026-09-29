"""Post-proof literal constructor execution with retained negative analyses."""
from copy import deepcopy
import importlib
from theory257_adjudication import ROOT,install,json_data
from theory303_probe import example_payloads
from theory325_interfaces import engine,SPECS
from theory325_services import verify

def build():
 verify();rows=[(f.__name__,n,i,o,importlib.import_module('theory325_'+f.__name__).fixture()) for n,i,o,f in SPECS]
 events=[];hostiles=[];examples={}
 def run(row,label,p=None,budget=1):
  value=deepcopy(row[4] if p is None else p)
  given,request,goal=example_payloads(row,value);native=engine(given)
  assert native.translate(request)['goal']==goal
  plan=native.plan(goal)
  result=native.execute(plan,goal=goal,reviewer='Theory325 main',evidence='literal reviewed receiver; inspect residual flags',checker_budget=budget)
  for suffix,obj in [('inputs',given),('request',request),('goal',goal)]:examples[f'search-examples/t325-{label}-{suffix}.json']=obj
  return {'origin_family':row[0],'question':request,'proposal':plan,'probe':result,
    'example_prefix':f'search-examples/t325-{label}','chronology':'post-proof explicit case',
    'feedback':'constructed analysis does not assert every requested realization or period exists'}
 for row in rows:
  e=run(row,row[1]);assert e['probe']['status']=='constructed',e;events.append(e)
  wrong=deepcopy(row[4])
  wrong['coefficient']='F2'
  for kind,p in [('unknown-field',{**row[4],'asserted_theorem':True}),('coefficient',wrong)]:
   e=run(row,'hostile-'+row[1]+'-'+kind,p);assert e['probe']['status']=='no-certificate',e
   e['hostile_class']=kind;hostiles.append(e)
 by={r[0]:r for r in rows};h=importlib.import_module('theory325_hodge')
 for mode in ('period','regulator'):
  e=run(by['hodge'],'K3-'+mode,h.fixture(mode));assert e['probe']['status']=='constructed',e
  e['feedback']='effective closed-cycle period and unevaluated regulator extension remain distinct';events.append(e)
 before=events[0];e=run(by['specialization'],'radius-after-feedback',{**by['specialization'][4],'radius':'3/2'})
 assert e['probe']['status']=='constructed',e
 e['feedback_parent']=before['example_prefix'];e['feedback']='Inspect native radius3/2 after gap-closing r1; Haar and point-cover traces remain distinct';events.append(e)
 e=run(rows[0],'zero-checker-budget',budget=0);assert e['probe']['status']=='budget-stop';e['hostile_class']='budget-stop';hostiles.append(e)
 n=engine([]);assert (len(n._rules),len(n._interfaces))==(265,277)
 for p,obj in examples.items():install(p,json_data(obj))
 install('theory325-native-probes.json',json_data({'schema':'Theory325NativeProbes-v1','events':events,'hostile_events':hostiles,
  'native_rules':265,'native_interfaces':277,'new_primitives':4,'new_interfaces':4,'catalogue_objects':54,
  'source_record_bindings':0,'first_origin_discoveries_from_these_executions':0,'automatic_promotions':0}))
 print('PASS native',len(events),'results',len(hostiles),'rejections',flush=True)
if __name__=='__main__':build()
