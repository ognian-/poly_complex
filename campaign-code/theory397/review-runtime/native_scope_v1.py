"""Frozen qualified native/search probes, preserving the Source/Euler union distinction."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,copy,time
import runtime_review_v1 as common
R=common.R;D=common.D;pin=common.pin;save=common.save
VIEW=R.parent/'poly-complex-policy-theory397-runtime-v1'
def freeze():
 cfg=json.loads((R/'theory396-search-current-v1.json').read_text());native=cfg['native_composition_extension']
 assert (native['inherited_native_rules'],native['inherited_native_interfaces'],native['current_entrypoint_rule_union'],native['current_entrypoint_interface_union'])==(427,439,430,440)
 given=json.loads((R/'campaign-code/theory389/root/native-probes/positive-given-v1.json').read_text())
 given[0]['value'].update(a='2/7',b='3/5',n=32,bits=128,budget=2000)
 save('native-inputs/positive-given-v1.json',given)
 changed=copy.deepcopy(given);changed[0]['value'].update(a='5/9',b='7/11');save('native-inputs/changed-given-v1.json',changed)
 hostile=copy.deepcopy(given);hostile[0]['value']['a']='0';save('native-inputs/hostile-given-v1.json',hostile)
 request='campaign-code/theory389/root/native-probes/positive-request-v1.json';goal='campaign-code/theory389/root/native-probes/positive-goal-v1.json'
 commands=[]
 for name,budget in [('positive',3),('changed',3),('partial',2),('hostile',3)]:
  path='campaign-code/theory397/review-runtime/native-inputs/'+('positive'if name=='partial'else name)+'-given-v1.json'
  args=['native','--given',path,'--request',request,'--goal',goal,'--execute','--reviewer','Theory397-runtime-advisory','--evidence','campaign-code/theory389/root/native-composition-admission-v1.json','--checker-budget',str(budget),'--max-steps','3']
  commands.append(dict(id=name,args=args,input=pin(R/path),checker_budget=budget))
 queries=[dict(id='zeta',question='shifted AF Hilbert spectral zeta'),dict(id='signed-bar',question='concurrent signed bar retained choice'),dict(id='H1',question='CM15 rational surface H1 map')]
 refs=[pin(R/'theory396-search-current-v1.json'),pin(R/'theory396-search-manual-v1.md'),pin(R/'apoly/current_atlas_search_389.py'),pin(R/'apoly/policy_bound_search_393.py'),pin(R/'apoly/theory389_interval_native.py'),pin(R/'apoly/theory261_search.py'),pin(Path(__file__)),pin(R/request),pin(R/goal),native['admission']]
 save('native-frozen-suite-v1.json',dict(schema='Theory397NativeRuntimeScopeSuite-v1',configuration=refs[0],environment=refs,policy_view=str(VIEW),commands=commands,queries=queries,automatic_promotions=0,prospective=True,source_native_replay='No changed Source dependency or input: the inherited427/439 engine receives a no-change scope review, not a repeat of blind startup timeouts. Euler receives changed rational inputs through the actual frozen qualified router.',public_native_services_addition=0))
 print('FROZEN4native3reviewedqueries')
def run():
 f=json.loads((D/'native-frozen-suite-v1.json').read_text())
 for p in f['environment']:common.core.read_pin(p)
 command=[sys.executable,'apoly/policy_bound_search_393.py','prepare','--directory',str(VIEW),'--config','theory396-search-current-v1.json']
 res=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=120);assert res.returncode==0,(res.stdout,res.stderr)
 save('native-policy-view-v1.json',dict(command=command,returncode=res.returncode,output=json.loads(res.stdout),automatic_promotions=0))
 outputs=[]
 for c in f['commands']:
  command=[sys.executable,'apoly/policy_bound_search_393.py','run','--directory',str(VIEW),'--',*c['args']]
  t=time.monotonic();res=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=60)
  value=json.loads(res.stdout)if res.stdout else None;err=json.loads(res.stderr)if res.stderr else None
  ref=save('native-outputs/'+c['id']+'-v1.json',dict(command=command,exit_code=res.returncode,output=value,error=err,wall_seconds=time.monotonic()-t))
  assert res.returncode==0,(c['id'],value,err)
  outputs.append(dict(id=c['id'],result=ref));print('native',c['id'],'ran',flush=True)
 queries=[]
 for c in f['queries']:
  command=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory396-search-current-v1.json','query',c['question'],'--reviewed-only','--limit','3']
  res=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=60);assert res.returncode==0,(res.stdout,res.stderr)
  value=json.loads(res.stdout);ref=save('search-outputs/'+c['id']+'-v1.json',dict(command=command,exit_code=0,output=value))
  queries.append(dict(id=c['id'],result=ref));print('query',c['id'],'ran',flush=True)
 # Count the actual supporting SearchEngine, not only the three added callbacks.
 code="import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);print(json.dumps({'rules':len(e.rules),'interfaces':len(e.interfaces)}))"
 res=subprocess.run(['./campaign-code/theory361/run-python.sh','-c',code],cwd=R,capture_output=True,text=True,timeout=60)
 save('native-engine-count-output-v1.json',dict(command=['./campaign-code/theory361/run-python.sh','-c',code],exit_code=res.returncode,stdout=res.stdout,stderr=res.stderr))
 assert res.returncode==0,(res.stdout,res.stderr);counts=json.loads(res.stdout);assert counts==dict(rules=25,interfaces=33),counts
 for p in f['environment']:common.core.read_pin(p)
 save('native-probe-results-v1.json',dict(schema='Theory397NativeProbeResults-v1',status='PASS',suite=pin(D/'native-frozen-suite-v1.json'),policy_view=pin(D/'native-policy-view-v1.json'),native_outputs=outputs,qualified_reviewed_queries=queries,actual_supporting_engine_counts=counts,automatic_promotions=0,source_replay='No-op: unchanged inherited Source kernel; earlier blind startup bounds are not no-path evidence.'))
 print('PASS native/query scope')
if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
