from independent_runtime_review_v1 import *
from copy import deepcopy
N=D/'native';N.mkdir(exist_ok=True);primary=read(P/'native-api-review-v1.json');probes=[]
for row in primary['native_execution_probes']:
 check(row['receipt']);r=read(row['receipt']['path']);check(r['stdout']);check(r['stderr']);need(r['exit_code']==row['expected_exit_code'],'primary native exit');b=gzip.decompress((ROOT/r['stdout']['path']).read_bytes())
 if b:
  out=json.loads(b)
  # Locate actual native callback count without trusting summary prose.
  def counts(v):
   ans=[]
   if type(v)is dict:
    for k,x in v.items():
     if k in ['actual_checker_calls','checker_calls']and type(x)is int:ans.append((k,x))
     ans+=counts(x)
   elif type(v)is list:
    for x in v:ans+=counts(x)
   return ans
  observed=counts(out)
  need(any(n==row['actual_checker_calls']for _,n in observed),'primary native callback count')
 q=dict(row,review_origin='primary-author actual API execution independently inspected',exit_code=r['exit_code']);probes.append(q)
base=deepcopy(read('campaign-code/theory408/review-runtime/native/inputs/changed-given-v1.json'));base[0]['value'].update(a='29/53',b='31/59',n=128,bits=160)
plans=[]
for name,hostile,budget,expect,calls in [('new-rational-partial',False,2,0,2),('new-wrong-source-sort',True,3,2,0)]:
 given=deepcopy(base)
 if hostile:given[0]['type']='UnregisteredEulerRequest413'
 f=N/(name+'-given-v1.json');dump(f,given)
 cmd=['./campaign-code/theory361/run-python.sh','-B','apoly/current_atlas_search_389.py','--config','theory412-search-current-v1.json','native','--given',str(f.relative_to(ROOT)),'--request','campaign-code/theory408/review-runtime/native/inputs/euler-request-v1.json','--goal','campaign-code/theory408/review-runtime/native/inputs/euler-goal-v1.json','--execute','--reviewer','Theory413-fresh-independent-runtime','--evidence','campaign-code/theory389/root/native-composition-admission-v1.json','--checker-budget',str(budget),'--max-steps','3']
 plans.append(dict(case=name,command=cmd,budget=budget,expected_exit_code=expect,expected_calls=calls,input=pin(f)))
dump(N/'frozen-probes-v1.json',dict(schema='Theory413IndependentNativeProbePlan-v1',before_execution=True,automatic_promotions=0,plans=plans))
for plan in plans:
 t=time.monotonic();r=subprocess.run(plan['command'],cwd=ROOT,capture_output=True,timeout=90);out=N/(plan['case']+'-stdout.gz');out.write_bytes(gzip.compress(r.stdout,mtime=0));err=N/(plan['case']+'-stderr.gz');err.write_bytes(gzip.compress(r.stderr,mtime=0));need(r.returncode==plan['expected_exit_code'],'fresh native exit');calls=0
 if r.stdout:
  z=json.loads(r.stdout);observed=counts(z);need(any(n==plan['expected_calls']for _,n in observed),'fresh native callbacks');calls=plan['expected_calls']
 rec=dict(schema='Theory413NativeProcessReceipt-v1',automatic_promotions=0,command=plan['command'],exit_code=r.returncode,actual_checker_calls=calls,stdout=pin(out),stderr=pin(err),elapsed_seconds=time.monotonic()-t);f=N/(plan['case']+'-receipt-v1.json');dump(f,rec);probes.append(dict(case=plan['case'],review_origin='fresh independent reviewer actual API execution',expected_exit_code=plan['expected_exit_code'],exit_code=r.returncode,actual_checker_calls=calls,budget=plan['budget'],passed=True,receipt=pin(f)))
view=deepcopy(primary);view.update(schema='Theory413NativeAPIReview-v1',status='PASS',independent_review=True,primary_observation=pin(P/'native-api-review-v1.json'),independent_probe_plan=pin(N/'frozen-probes-v1.json'),native_execution_probes=probes,actual_native_checker_calls=sum(p['actual_checker_calls']for p in probes),independent_native_checker_calls=2,independent_API_commands=2,primary_API_commands=4,current_receiver_scope='Four primary current-config Euler probes independently inspected, plus two new reviewer API calls: a new rational request stopped after two callbacks and a wrong source sort rejected without callbacks. All remain one inherited Euler family; four new detached services add no native action.',primitive_budget_limitation='Eight total callbacks comprise six primary and two independent callbacks. Six actual API invocations are one inherited mathematical family. No new native service or training sample is claimed.')
dump(D/'native-api-review-v1.json',view);print(json.dumps(dict(status='PASS',total_probes=len(probes),primary_calls=6,independent_calls=2)))
