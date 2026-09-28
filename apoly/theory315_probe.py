"""Actual supplied constructions, obstruction analyses and prospective paths."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory315_interfaces import engine
from theory261_search import ObjectRegistry,SearchEngine
from theory303_probe import example_payloads

def fixtures():
 from theory315_hodge import example_packet
 from theory315_hom import dilation_linear
 from theory313_hom import native_pair
 labels=native_pair()['labels']
 f=dilation_linear(2,3)
 rows=[{'inputs':[labels[i] for i in w],'output':labels[o],'coefficient':str(c)}
       for (w,o),c in sorted(f.entries.items())]
 return [
 ('Hodge','supplied-isogeny-cycle','SuppliedIsogenyCycleInput','NativeCertificateParametricNonTateCycleRecipe',example_packet()),
 ('Work2','coherent-relative-thom','NativeRelativeChainInput','NativeCoherentRelativeThomComplex',
  {'schema':'Theory315RelativeChainInput-v1','model':'theory314-derived-ball','parameters':[0,2,3,5],
   'relative_subcomplex':'boundary','chain':{'kind':'hostile-simplex'}}),
 ('rank','varying-linear-Hom','VaryingLinearHomInput','NativeVaryingLinearHomAnalysis',
  {'coefficient':'Q','receiver':'actual-S-T-varying-linear-Hom','f1':rows,'theta':{},'gauges':{},'through':5}),
 ('transfer','filtered-path-operation','FilteredPathInput','NativeFilteredPathOperation',
  {'coefficient':'Q','receiver':'filtered-same-object-interval','phi':['0','0','1'],
   'max_power':2,'weights':[0,2,4],'hodge':[0,1,2],'word':[3,5,2],
   'path_object':'Q[x]/(x^3);degree(x)=2','cone_object':'Q[x]/(x^3);degree(x)=2'}),
 ('filtered','Grushin-spectral-mode','GrushinSpectralInput','NativeGrushinSpectralMode',
  {'coefficient':'Q','receiver':'Grushin-Friedrichs-cylinder','fourier_mode':2,'hermite_index':1}),
 ('Hodge','bounded-isogeny-completeness','BoundedIsogenySystemInput','NativeBoundedIsogenyCompleteness',
  {'coefficient':'Q','receiver':'normalized-Ju-to-Ei-kernel-map-system','degree_bound':3})]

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
   install(f'search-examples/t315-{name}-{suffix}.json',json_data(data))
  r=runner(given);assert r.translate(request)['goal']==goal
  plan=r.plan(goal);probe=r.execute(plan,goal=goal,reviewer='Theory315 main',
   evidence='reviewed literal receiver; analysis certificate is not positive realization',checker_budget=1)
  return {'origin_family':row[0],'question':request,'proposal':plan,'probe':probe,
   'feedback':'scoped supplied construction or complete analysis; inspect internal obstructions',
   'example_prefix':f'search-examples/t315-{name}'}
 events=[];hostiles=[]
 for row in fixtures():
  name=row[1];r=execute(row,name);assert r['probe']['status']=='constructed',r;events.append(r)
  changes=([('model','unbound-atlas-record'),('relative_subcomplex','undeclared')]
    if row[0]=='Work2' else [('coefficient','R'),('receiver','unbound-atlas-record')])
  for key,value in changes:
   r=execute(row,'hostile-'+name+'-'+key,{**row[4],key:value})
   assert r['probe']['status']=='no-certificate',r;hostiles.append(r)
 from theory315_hom import product_hostile
 from theory313_hom import native_pair
 labels=native_pair()['labels'];f=product_hostile()
 row=fixtures()[2]
 literal=[{'inputs':[labels[i] for i in w],'output':labels[o],'coefficient':str(c)}
          for (w,o),c in sorted(f.entries.items())]
 r=execute(row,'hom-obstruction',{**row[4],'f1':literal})
 assert r['probe']['status']=='constructed',r
 r['feedback']='constructed Hom ANALYSIS, first obstruction2; not a successful comparison';events.append(r)
 frozen=json.loads((ROOT/'theory315-prospective-questions.json').read_text())
 for q,interface in zip(frozen['questions'],['primitive-port-to-minimum','octonionic-trace-to-residual']):
  given,goal=q['given'],q['goal'];request={'interface':interface,'inputs':['supplied']};r=runner(given)
  translated=r.translate(request)['goal'];assert translated['alternatives']==goal['alternatives']
  for suffix,data in [('inputs',given),('request',request),('goal',goal),('cli-goal',translated)]:
   install(f'search-examples/t315-{q["id"]}-{suffix}.json',json_data(data))
  plan=r.plan(goal,max_steps=2,max_nodes=24,max_candidates=3)
  probe=r.execute(plan,goal=goal,reviewer='Theory315 main',evidence='actual reconstructed precursor consumed',checker_budget=2)
  assert probe['status']=='constructed',probe
  events.append({'origin_family':q['id'],'question':request,'proposal':plan,'probe':probe,
   'feedback':'two supplied reviewed constructors; precursor cannot be forged',
   'example_prefix':f'search-examples/t315-{q["id"]}',
   'question_pin':{'path':'theory315-prospective-questions.json','sha256':file_sha(ROOT/'theory315-prospective-questions.json')},
   'chronology':'complete validated question frozen pre-proof; rule implementation/execution post-proof'})
  limited=runner(given);plan=limited.plan(goal,max_steps=2,max_nodes=24,max_candidates=3)
  probe=limited.execute(plan,goal=goal,reviewer='Theory315 main',evidence='one-step budget',checker_budget=1)
  assert probe['status']!='constructed',probe
  hostiles.append({'origin_family':q['id'],'question':request,'proposal':plan,'probe':probe,
   'feedback':'one remaining step; no implicit free completion'})
 assert (len(template._rules),len(template._interfaces))==(201,212)
 install('theory315-native-probes.json',json_data({'schema':'Theory315NativeProbes-v1',
  'events':events,'hostile_events':hostiles,'native_rules':201,'native_interfaces':212,'catalogue_objects':54,
  'source_record_bindings':0,'automatic_promotions':0,
  'discovery_origin':'manual/source/independent mathematical construction; search executes supplied paths'}))
 print('PASS',len(events),'results',len(hostiles),'hostiles/budgets',flush=True)
if __name__=='__main__':build()
