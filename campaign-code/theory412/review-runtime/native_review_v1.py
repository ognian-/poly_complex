"""Four fresh current native API cases requested by the root review scope."""
from pathlib import Path
import copy,gzip,json,subprocess,time
from independent_runtime_review_v1 import ROOT,D,read,pin,dump,need
N=D/'native';N.mkdir(exist_ok=True)
cfg='theory411-search-current-v1.json';src='campaign-code/theory408/review-runtime/native/inputs/'
request=N/'request-v1.json';goal=N/'goal-v1.json';dump(request,read(src+'euler-request-v1.json'));dump(goal,read(src+'euler-goal-v1.json'))
cases=[]
for name,budget,status,calls,parts in [('changed-positive',3,'constructed',3,3),('partial',2,'budget-stop',2,2),('hostile-zero-shape',3,'no-certificate',1,0),('zero-budget',0,'budget-stop',0,0)]:
 z=read(src+'positive-given-v1.json');z[0]['value'].update(a='29/61',b='31/67')
 if name=='hostile-zero-shape':z[0]['value']['a']='0'
 p=N/(name+'-given-v1.json');dump(p,z);cmd=['./campaign-code/theory361/run-python.sh','-B','apoly/current_atlas_search_389.py','--config',cfg,'native','--given',str(p.relative_to(ROOT)),'--request',str(request.relative_to(ROOT)),'--goal',str(goal.relative_to(ROOT)),'--execute','--reviewer','Theory412-fresh-independent-runtime','--evidence','campaign-code/theory389/root/native-composition-admission-v1.json','--checker-budget',str(budget),'--max-steps','3']
 cases.append(dict(id=name,budget=budget,expected_status=status,expected_calls=calls,expected_partials=parts,command=cmd,given=pin(p),request=pin(request),goal=pin(goal)))
dump(N/'frozen-suite-v1.json',dict(schema='Theory412FreshIndependentNativePlan-v1',before_execution=True,automatic_promotions=0,configuration=pin(cfg),manual=pin('theory411-search-manual-v1.md'),cases=cases,reason='Explicit root-requested four-case independent API audit at the changed campaign boundary. No new native action.'))
rows=[]
for c in cases:
 t=time.monotonic();r=subprocess.run(c['command'],cwd=ROOT,capture_output=True,timeout=120);need(r.returncode==0,(c['id'],r.stderr.decode()));o=json.loads(r.stdout);need(o['automatic_promotions']==0 and o['atlas_mutated']is False,'authority');v=o['result']['result'];need(v['status']==c['expected_status']and v['checker_calls']==c['expected_calls']and len(v['partial_constructions'])==c['expected_partials'],(c['id'],v['status']))
 files={}
 for k,b in [('stdout',r.stdout),('stderr',r.stderr)]:
  p=N/(c['id']+'-'+k+'.gz');p.write_bytes(gzip.compress(b,mtime=0));files[k]=pin(p)
 row=dict(id=c['id'],budget=c['budget'],actual_checker_calls=v['checker_calls'],partial_construction_count=len(v['partial_constructions']),result_status=v['status'],command=c['command'],inputs={k:c[k]for k in ['given','request','goal']},exit_code=0,expected_exit_code=0,passed=True,elapsed_seconds=time.monotonic()-t,primitive_arithmetic_nodes=[len(x['value'].get('trace',[]))for x in v['partial_constructions'].values()],**files);rows.append(row);print(c['id'],v['status'],v['checker_calls'],flush=True)
old=read('campaign-code/theory412/runtime/native-api-review-v1.json');out=copy.deepcopy(old);out.update(schema='Theory412IndependentlyReviewedNativeAPI-v1',status='PASS',primary_zero_budget_observation=pin('campaign-code/theory412/runtime/native-api-review-v1.json'),frozen_suite=pin(N/'frozen-suite-v1.json'),native_execution_probes=rows,actual_native_checker_calls=sum(x['actual_checker_calls']for x in rows),current_receiver_scope='Four fresh calls on the unchanged admitted EulerRequest388 component: changed rational positive, budget-limited useful partial, exact shape rejection, and zero-budget abstention. Three Theory412 detached proposals remain non-native.',primitive_budget_limitation='Six constructor callbacks across four API calls; arithmetic trace nodes remain separate. All four probes are one inherited mathematical family, not new research examples.',retained_source_status='Inherited Source counts retained from pinned observation; no deep Source reexecution.',new_native_rules=0,new_native_interfaces=0,root_adjudicated=False,independent_review=True)
dump(D/'native-api-review-v1.json',out);print('PASS native',len(rows),sum(x['actual_checker_calls']for x in rows),flush=True)
