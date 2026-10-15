"""Changed-input probes, independently of any Theory414 expected frontier."""
from run_v1 import OUT,ROOT,CLI,CONFIG,run,write
import concurrent.futures,json

given=[dict(id='blind-euler-2-3',type='EulerRequest388',value=dict(schema='Theory388EulerRequest-v1',a='2',b='3',n=32,bits=128,budget=1000))]
request=dict(interface='Euler-normalization388',inputs=['blind-euler-2-3'])
goal=dict(accepted_statuses=['constructed','obstructed'],alternatives=[{'rule':'interval-final-reciprocal388','inputs':[{'rule':'shared-Euler-Beta388','inputs':[{'rule':'shared-Euler-factors388','inputs':[{'object':'blind-euler-2-3'}]}]}]}],label='Euler-normalization388',output_type='DirichletInterval388')
for name,value in [('euler-given',given),('euler-request',request),('euler-goal',goal),('monodromy-valid',dict(schema='Theory413ARootMonodromyRequest-v1',receiver='complex-XY-equals-z^r-minus-s^m',r=7,winding=3)),('monodromy-wrong-receiver',dict(schema='Theory413ARootMonodromyRequest-v1',receiver='arbitrary-geometric-family',r=7,winding=3))]: write('inputs/'+name+'.json',value)
rel=str(OUT.relative_to(ROOT))
native=CLI+['native','--given',rel+'/inputs/euler-given.json','--request',rel+'/inputs/euler-request.json','--goal',rel+'/inputs/euler-goal.json','--execute','--reviewer','Theory414-blind-sentinel','--evidence',rel+'/questions-and-bounds-v1.json','--max-steps','3']
service=['python3','-B','apoly/checked_source_service_qualified.py','--config',CONFIG,'execute','t413-A-root-cyclic-monodromy','--input']
tasks=[('native-euler-budget-2',native+['--checker-budget','2']),('native-euler-budget-3',native+['--checker-budget','3']),('service-monodromy-valid',service+[rel+'/inputs/monodromy-valid.json']),('service-monodromy-wrong-receiver',service+[rel+'/inputs/monodromy-wrong-receiver.json'])]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for result in ex.map(lambda p:run(*p),tasks): print(json.dumps(result),flush=True)
