from pathlib import Path
import concurrent.futures,datetime,hashlib,json,os,resource,signal,subprocess,time
R=Path.cwd();O=R/'campaign-code/theory396/blind';Q=json.loads((O/'questions-v1.json').read_text());V=R.parent/'poly_complex-theory396-blind-policy-v1'
def dump(p,x):p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def limits():
 resource.setrlimit(resource.RLIMIT_CPU,(20,21));resource.setrlimit(resource.RLIMIT_AS,(2147483648,2147483648));resource.setrlimit(resource.RLIMIT_FSIZE,(4194304,4194304));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
adj={'schema':'Theory396BlindOperationalRetry-v1','question_pin':pin(O/'questions-v1.json'),'reason':'All four original interface probes failed at OpenBLAS memory allocation before producing mathematical results.','change':{'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1'},'unchanged':['literal questions','current configuration and wrapper pins','25 s wall bound','20 s CPU bound','2 GiB address space','empty given','no catalogue','zero checker execution'],'max_retries_per_client':1,'automatic_promotions':0}
dump(O/'retry-declaration-v1.json',adj)
def run(c):
 name=c['client_id']+'-interfaces-retry';argv=['python3','apoly/policy_bound_search_393.py','run','--directory',str(V),'--','interfaces','--given','campaign-code/theory396/blind/empty-given-v1.json','--output-sort',c['target_interface'],'--limit','2'];out=O/'raw'/f'{name}.stdout';err=O/'raw'/f'{name}.stderr';start=time.monotonic();timed=False
 with out.open('wb') as so,err.open('wb') as se:
  p=subprocess.Popen(argv,cwd=R,stdout=so,stderr=se,start_new_session=True,preexec_fn=limits,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',**adj['change']))
  try:code=p.wait(timeout=25)
  except subprocess.TimeoutExpired:timed=True;os.killpg(p.pid,signal.SIGKILL);code=p.wait()
 row={'probe_id':name,'argv':argv,'elapsed_seconds':round(time.monotonic()-start,3),'wall_bound_seconds':25,'returncode':code,'status':'stopped-wall-budget' if timed else ('completed' if code==0 else 'rejected-or-process-failed'),'stdout':pin(out),'stderr':pin(err),'automatic_promotions':0,'native_checker_calls':0,'environment_change':adj['change']};dump(O/'raw'/f'{name}.receipt.json',row);print(name,row['status'],row['elapsed_seconds'],flush=True);return row
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(run,Q['clients']))
dump(O/'retry-executions-v1.json',{'schema':'Theory396BlindRetryExecutions-v1','probes':rows,'automatic_promotions':0})
