"""Actual constructor execution and named residual feedback, not source casts."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory303_probe import example_payloads
from theory328_interfaces import engine,SPECS
from theory328_services import verify
def fixtures():
 from theory328_compiler import fixture as c
 from theory328_incident import fixture as i
 from theory328_marked import fixture as m
 from theory328_spectral import fixture as s
 from theory328_trace import fixture as t
 from theory328_artin import fixture as a
 from theory328_hodge import fixture as h
 from theory328_geometric import fixture as g
 return [c('cubic'),c('quadric'),i(),m(),s(),t('gapped'),a('completion'),h('relative'),g('projective-marked-chart')]
def build():
 verify();rows=[(fn.__name__,n,i,o,p) for (n,i,o,fn),p in zip(SPECS,fixtures())]
 events=[];hostiles=[];examples={}
 def run(row,label,p=None,budget=1):
  given,request,goal=example_payloads(row,deepcopy(row[4] if p is None else p));native=engine(given)
  assert native.translate(request)['goal']==goal
  plan=native.plan(goal)
  result=native.execute(plan,goal=goal,reviewer='Theory328 main',
    evidence='reviewed scoped native constructions; internal authority and open global inputs retained',checker_budget=budget)
  for suffix,obj in [('inputs',given),('request',request),('goal',goal)]:examples[f'search-examples/t328-{label}-{suffix}.json']=obj
  return {'origin_family':row[0],'question':request,'proposal':plan,'probe':result,
   'example_prefix':f'search-examples/t328-{label}','chronology':'semantic question pre-proof; concrete AST and execution post-proof',
   'feedback':'inspect actual construction, internal source premises, effectivity boundary and residual; no automatic promotion'}
 for row in rows:
  e=run(row,row[1]);assert e['probe']['status']=='constructed',e;events.append(e)
  e=run(row,'hostile-'+row[1],{**row[4],'promote_to_global_theorem':True})
  assert e['probe']['status']=='no-certificate',e;e['hostile_class']='unknown-field';hostiles.append(e)
 by={r[0]:r for r in rows}
 from theory328_hodge import fixture as h
 from theory328_trace import fixture as t
 from theory328_artin import fixture as a
 from theory328_geometric import fixture as g
 for fam,label,p in [('hodge','ambient-membrane',h('membrane')),('trace','critical-nonabelian-log',t('critical')),
                    ('artin','native-infinite-skyscraper',a('native')),('geometric','coarse-central-twist',g('coarse-tangent-end')),
                    ('geometric','actual-Hermitian-Green',g('geometric-kummer-green'))]:
  e=run(by[fam],label,p);assert e['probe']['status']=='constructed',e;events.append(e)
 p=deepcopy(by['spectral'][4]);p['operator']['request']['coupling']='0'
 e=run(by['spectral'],'zero-gap-retained',p);assert e['probe']['status']=='constructed';events.append(e)
 bad={**h('relative'),'comparison':'identity-prefix'}
 e=run(by['hodge'],'identity-anchor-rejected',bad);assert e['probe']['status']=='no-certificate'
 e['hostile_class']='erased-anchor';hostiles.append(e);parent=e['example_prefix']
 e=run(by['hodge'],'native-anchor-after-feedback',{**h('relative'),'max_arity':4})
 assert e['probe']['status']=='constructed';e['feedback_parent']=parent
 e['feedback']='Explicit native J=IP anchor completes transfer, but does not repair identity-prefix or singular comparison.';events.append(e)
 for fam,label,change in [('marked','bare-fold-degree',{'operator':'ordinary degree-preserving pushforward'}),
                          ('cubic','wrong-coefficient',{'coefficient':'F3'})]:
  e=run(by[fam],label,{**by[fam][4],**change});assert e['probe']['status']=='no-certificate',e
  e['hostile_class']='receiver-guard';hostiles.append(e)
 e=run(rows[0],'zero-checker-budget',budget=0);assert e['probe']['status']=='budget-stop'
 e['hostile_class']='budget-stop';hostiles.append(e)
 n=engine([]);assert(len(n._rules),len(n._interfaces))==(289,301)
 # Public-service immutable receipt contract, not the direct helper API.
 original=deepcopy(rows[0][4]);result=SPECS[0][3](original)
 original['receiver']='changed-after-call';assert result['input']['receiver']=='Fermat405GeometricCompiler'
 for p,obj in examples.items():install(p,json_data(obj))
 install('theory328-native-probes.json',json_data({'schema':'Theory328NativeProbes-v1',
  'events':events,'hostile_events':hostiles,'public_service_copy_contract_checked':True,
  'native_rules':289,'native_interfaces':301,'new_primitives':9,'new_interfaces':9,'catalogue_objects':54,
  'source_record_bindings':0,'first_origin_discoveries_from_these_executions':0,'automatic_promotions':0}))
 print('PASS native',len(events),'results',len(hostiles),'guard/budget rejections')
if __name__=='__main__':build()
