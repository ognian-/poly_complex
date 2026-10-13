"""Frozen current native API observations; no kernel or authority changes."""
from support_core_v1 import *

def freeze():
 cp,rows,cap,cfg,old=load('campaign-code/theory401/root/candidate-service-contracts-v3.json')
 base=['./campaign-code/theory361/run-python.sh',cfg['entrypoint'],'--config',cap['current_search']['path']]
 probe='campaign-code/theory389/root/native-probes/'
 tasks=[dict(id='current-info',command=base+['info']),dict(id='supporting-engine-counts',command=['./campaign-code/theory361/run-python.sh','-c',"import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"]),dict(id='interfaces',command=base+['interfaces','--given',probe+'positive-given-v1.json','--output-sort','DirichletInterval388'])]
 for budget in (3,2):
  tasks.append(dict(id='native-budget-'+str(budget),command=base+['native','--given',probe+'positive-given-v1.json','--request',probe+'positive-request-v1.json','--goal',probe+'positive-goal-v1.json','--execute','--reviewer','Theory401-advisory-runtime','--evidence','campaign-code/theory389/root/native-composition-admission-v1.json','--checker-budget',str(budget),'--max-steps','3']))
 pins=[cp,cap['current_search'],cap['current_manual'],pin(__file__),pin(cfg['entrypoint']),pin('apoly/policy_bound_search_393.py'),pin('apoly/theory389_interval_native.py'),*[pin(probe+'positive-'+k+'-v1.json')for k in ('given','request','goal')]]
 save('backend/frozen-suite-v1.json',dict(schema='Theory401NativeAPIProbeSuite-v1',tasks=tasks,pins=pins,automatic_promotions=0,reason='Current campaign adds two checked-service contracts; verify public native API authority/count separation and current manual examples at both full and partial budgets.',new_native_kernels=0))

def run():
 suite=read('backend/frozen-suite-v1.json');results=[]
 for ref in suite['pins']:core.read_pin(ref)
 for t in suite['tasks']:
  p=subprocess.run(t['command'],cwd=R,capture_output=True,text=True,timeout=120);out=json.loads(p.stdout)if p.stdout else None
  ref=save('backend/outputs/'+t['id']+'.json',dict(command=t['command'],exit_code=p.returncode,output=out,stderr=p.stderr));need(p.returncode==0,t['id']+': '+p.stderr)
  results.append(dict(id=t['id'],receipt=ref));print(t['id'],'PASS',flush=True)
 for ref in suite['pins']:core.read_pin(ref)
 save('backend/results-v1.json',dict(schema='Theory401NativeAPIResults-v1',status='PASS',suite=pin(D/'backend/frozen-suite-v1.json'),results=results,automatic_promotions=0,new_native_rules=0,new_native_interfaces=0))

if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
