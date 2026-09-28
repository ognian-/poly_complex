"""Literal receiver paths, prospective completion and budget-limited partials."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory314_interfaces import engine
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads

def fixtures():
 return [
  ('nontate','degree-two-nonTate-cycle','DegreeTwoNonTateInput','NativeDegreeTwoIsogenyNonTateCycleRecipe',
   {'coefficient':'Q','receiver':'native-varying-varying-nonTate-N2222-degree2-locus','beta':[2,2,2,2],
    'left_branch':1,'right_branch':-1,'left_channel':'plus','right_channel':'minus',
    'map_kind':'literal-nonzero-two-torsion-quotient-to-Ei','isogeny_degree':2,'native_degree':64}),
  ('higher-hom','higher-Hom-five-jet','NonminimalHomFiveInput','NativeHigherHomFiveCertificate',
   {'coefficient':'Q','receiver':'named-nonminimal-Hom-arity-five','case':'strict-source'}),
  ('filtered','filtered-bracket-memory','FilteredBracketInput','NativeFilteredBracketMemory',
   {'coefficient':'Q','receiver':'named-Heisenberg-Grushin-filtered-law','case':'grushin'}),
  ('finite','finite-boundary-completeness','FiniteCompletenessInput','NativeFiniteCompletenessCertificate',
   {'coefficient':'Q','receiver':'named-finite-polynomial-completeness','case':'escape'}),
  ('quotient','quotient-differential-realization','QuotientDifferentialInput','NativeQuotientDifferentialCertificate',
   {'coefficient':'Q','receiver':'A2-mu2-Kahler-weight2','coefficients':[0,-1,1,0]})]

def build():
 template=engine([]);base=SearchEngine(ObjectRegistry([]))
 rules=tuple(v for k,v in template._rules.items() if k not in base._rules)
 interfaces=tuple(v for k,v in template._interfaces.items() if k not in base._interfaces)
 def runner(given):
  return SearchEngine(ObjectRegistry(given,extra_raw_types=set(template.registry.raw_types)),
    extra_rules=rules,extra_interfaces=interfaces,pins=dict(template._pins))
 def execute(row,name,value=None):
  given,request,goal=example_payloads(row,value)
  for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
   install(f'search-examples/t314-{name}-{suffix}.json',json_data(data))
  r=runner(given);assert r.translate(request)['goal']==goal
  plan=r.plan(goal);probe=r.execute(plan,goal=goal,reviewer='Theory314 main',
    evidence='independently reviewed literal receiver; no inferred binding',checker_budget=1)
  return {'origin_family':row[0],'question':request,'proposal':plan,'probe':probe,
    'feedback':'exact scoped receiver; constructed separator is not positive realization',
    'example_prefix':f'search-examples/t314-{name}'}
 events=[];hostiles=[]
 for row in fixtures():
  result=execute(row,row[0]);assert result['probe']['status']=='constructed',result;events.append(result)
  for key,value in [('coefficient','R'),('receiver','unbound-atlas-record')]:
   result=execute(row,'hostile-'+row[0]+'-'+key,{**row[4],key:value})
   assert result['probe']['status']=='no-certificate',result;hostiles.append(result)
 for ix,key,value,name in [(1,'case','transferred-source','higher-hom-obstruction'),
                            (3,'case','trace','finite-trace'),
                            (4,'coefficients',[1,2,2,3],'quotient-closed')]:
  row=fixtures()[ix];result=execute(row,name,{**row[4],key:value})
  assert result['probe']['status']=='constructed',result;events.append(result)
 for ix,key,value,name in [(0,'isogeny_degree',1,'nontate-degree'),(0,'left_branch',True,'nontate-boolean'),
                           (1,'case','arbitrary-DGA','hom-unknown'),(4,'coefficients',[0,-1,True,0],'quotient-alias')]:
  row=fixtures()[ix];result=execute(row,'hostile-'+name,{**row[4],key:value})
  assert result['probe']['status']=='no-certificate',result;hostiles.append(result)
 frozen=json.loads((ROOT/'theory314-prospective-question.json').read_text())
 repaired=json.loads((ROOT/'theory314-prospective-baseline-v2.json').read_text())
 graph=json.loads((ROOT/'theory313-prospective-question.json').read_text())
 paths=[('integral-boundary','boundary-to-integral-minimum',frozen['given'],repaired['normalized_goal'],2),
        ('nonproduct','graph-to-nonproduct-ball',graph['given'],None,3)]
 for family,interface,given,goal,budget in paths:
  request={'interface':interface,'inputs':[given[0]['id']]};r=runner(given)
  translated=r.translate(request)['goal']
  if goal is None: goal=translated
  else: assert translated['alternatives']==goal['alternatives']
  for suffix,data in [('inputs',given),('request',request),('goal',goal)]:
   install(f'search-examples/t314-{family}-{suffix}.json',json_data(data))
  plan=r.plan(goal,max_steps=budget,max_nodes=24,max_candidates=3)
  probe=r.execute(plan,goal=goal,reviewer='Theory314 main',evidence='literal derived precursor consumed',checker_budget=budget)
  assert probe['status']=='constructed',probe
  event={'origin_family':family,'question':request,'proposal':plan,'probe':probe,
    'feedback':'actual multi-stage constructor, not a source-record cast',
    'example_prefix':f'search-examples/t314-{family}'}
  if family=='integral-boundary':
   event.update(question_pin={'path':'theory314-prospective-question.json','sha256':file_sha(ROOT/'theory314-prospective-question.json')},
     chronology='semantic AST frozen pre-proof; mandatory display label repaired after metric mathematics but before service implementation')
  events.append(event)
  limited=runner(given);plan=limited.plan(goal,max_steps=budget,max_nodes=24,max_candidates=3)
  stopped=limited.execute(plan,goal=goal,reviewer='Theory314 main',evidence='insufficient checker budget',checker_budget=budget-1)
  assert stopped['status']!='constructed',stopped
  hostiles.append({'origin_family':family,'question':request,'proposal':plan,'probe':stopped,
    'feedback':'remaining constructor cannot be skipped','example_prefix':f'search-examples/t314-{family}-budget'})
 assert (len(template._rules),len(template._interfaces))==(191,200)
 install('theory314-native-probes.json',json_data({'schema':'Theory314NativeProbes-v1',
   'events':events,'hostile_events':hostiles,'native_rules':191,'native_interfaces':200,
   'catalogue_objects':54,'source_record_bindings':0,'automatic_promotions':0,
   'discovery_origin':'manual mathematics plus source mechanisms; search executes supplied constructions'}))
 print('PASS',len(events),'native paths;',len(hostiles),'hostile/budget probes',flush=True)

if __name__=='__main__':build()
