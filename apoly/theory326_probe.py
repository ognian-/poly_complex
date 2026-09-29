"""Post-proof actual constructor probes; all internal mathematical debts retained."""
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data
from theory303_probe import example_payloads
from theory326_interfaces import engine,SPECS
from theory326_services import verify
def fixtures():
 from theory326_hodge import fixture as h
 from theory326_spectral import fixture as s,trace_fixture,contraction_fixture
 from theory326_wave41 import fixture as w
 return [{'mode':'theta-product'},{'g':2,'b':1,'ell':2,'n':1,'variance':'pullback'},h(),s(),trace_fixture(),contraction_fixture(),w('marked-root')]
def build():
 verify();rows=[(fn.__name__,n,i,o,p) for (n,i,o,fn),p in zip(SPECS,fixtures())]
 events=[];hostiles=[];examples={}
 def run(row,label,p=None,budget=1):
  given,request,goal=example_payloads(row,deepcopy(row[4] if p is None else p));native=engine(given)
  assert native.translate(request)['goal']==goal
  plan=native.plan(goal)
  result=native.execute(plan,goal=goal,reviewer='Theory326 root',evidence='receiver-local proofs and exact companions; internal debt retained',checker_budget=budget)
  for suffix,obj in [('inputs',given),('request',request),('goal',goal)]:examples[f'search-examples/t326-{label}-{suffix}.json']=obj
  return {'origin_family':row[0],'question':request,'proposal':plan,'probe':result,'example_prefix':f'search-examples/t326-{label}',
    'chronology':'concrete AST post-proof, semantic questions pre-proof','feedback':'literal analysis is not a generic theorem producer; inspect residuals'}
 for row in rows:
  e=run(row,row[1]);assert e['probe']['status']=='constructed',e;events.append(e)
  e=run(row,'hostile-'+row[1],{**row[4],'promote_to_global_theorem':True})
  assert e['probe']['status']=='no-certificate',e;e['hostile_class']='unknown-field';hostiles.append(e)
 by={r[0]:r for r in rows}
 from theory326_hodge import fixture as h
 from theory326_wave41 import fixture as w
 for fam,label,p in [('tropical','endpoint-higher-moment',{'mode':'endpoint-hostile'}),('tropical','moment-Koszul',{'mode':'moment-lift'}),
  ('hodge','relative-first-repair',h('relative')),('hodge','primitive-bulk',h('bulk-rational')),
  ('wave41','stacky-line',w('stacky-line')),('wave41','current-representatives',w('kummer-current'))]:
  e=run(by[fam],label,p);assert e['probe']['status']=='constructed';events.append(e)
 e=run(by['artin'],'trace-after-variance-feedback',{**by['artin'][4],'variance':'trace'})
 assert e['probe']['status']=='constructed';e['feedback_parent']=events[1]['example_prefix']
 e['feedback']='switch explicit variance after pullback-zero result; opposite-degree trace survives without changing carrier';events.append(e)
 e=run(rows[0],'zero-checker-budget',budget=0);assert e['probe']['status']=='budget-stop';e['hostile_class']='budget-stop';hostiles.append(e)
 n=engine([]);assert(len(n._rules),len(n._interfaces))==(272,284)
 for p,obj in examples.items():install(p,json_data(obj))
 install('theory326-native-probes.json',json_data({'schema':'Theory326NativeProbes-v1','events':events,'hostile_events':hostiles,
 'native_rules':272,'native_interfaces':284,'new_primitives':7,'new_interfaces':7,'catalogue_objects':54,
 'source_record_bindings':0,'first_origin_discoveries_from_these_executions':0,'automatic_promotions':0}))
 print('PASS native',len(events),'results',len(hostiles),'guard/budget rejections')
if __name__=='__main__':build()
