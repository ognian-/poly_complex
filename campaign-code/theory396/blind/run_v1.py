from pathlib import Path
import concurrent.futures,datetime,hashlib,json,os,resource,signal,subprocess,time
R=Path.cwd();O=R/'campaign-code/theory396/blind';Q=json.loads((O/'questions-v1.json').read_text()); V=R.parent/'poly_complex-theory396-blind-policy-v1'
def dump(p,x):p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def limits():
 resource.setrlimit(resource.RLIMIT_CPU,(20,21));resource.setrlimit(resource.RLIMIT_AS,(2147483648,2147483648));resource.setrlimit(resource.RLIMIT_FSIZE,(4194304,4194304));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
def run(name,argv,wall=25,bounded=True):
 out=O/'raw'/f'{name}.stdout';err=O/'raw'/f'{name}.stderr';start=time.monotonic(); timed=False
 with out.open('wb') as so,err.open('wb') as se:
  p=subprocess.Popen(argv,cwd=R,stdout=so,stderr=se,start_new_session=True,preexec_fn=limits if bounded else None,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
  try:code=p.wait(timeout=wall)
  except subprocess.TimeoutExpired:
   timed=True;os.killpg(p.pid,signal.SIGKILL);code=p.wait()
 status='stopped-wall-budget' if timed else ('completed' if code==0 else 'rejected-or-process-failed')
 row={'probe_id':name,'argv':argv,'elapsed_seconds':round(time.monotonic()-start,3),'wall_bound_seconds':wall,'returncode':code,'status':status,'stdout':pin(out),'stderr':pin(err),'automatic_promotions':0,'native_checker_calls':0}
 try:
  data=json.loads(out.read_text());row['output_schema']=data.get('schema');row['outer_returncode']=data.get('returncode');payload=data.get('result',{})
  if isinstance(payload,dict):
   row['payload_status']=payload.get('status');row['payload_keys']=sorted(payload)
 except (ValueError,UnicodeError):pass
 dump(O/'raw'/f'{name}.receipt.json',row);print(name,status,round(row['elapsed_seconds'],2),flush=True);return row
prep=run('policy-prepare',['python3','apoly/policy_bound_search_393.py','prepare','--directory',str(V),'--config','theory395-search-current-v1.json'],wall=60,bounded=False)
base=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory395-search-current-v1.json']
probes=[]
for c in Q['clients']:
 cid=c['client_id']
 for s in [c['target_interface']]+[o['expected_type'] for o in c['obligations']]:
  probes.append((f'{cid}-declaration-{s}',base+['grammar','--output-sort',s,'--limit','4']))
 probes.append((f'{cid}-reviewed',base+['query',c['literal_question'],'--reviewed-only','--limit','2']))
results=[prep]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for row in pool.map(lambda x:run(*x),probes):results.append(row)
if prep['status']=='completed':
 native=[]
 for c in Q['clients']:
  native.append((c['client_id']+'-interfaces',['python3','apoly/policy_bound_search_393.py','run','--directory',str(V),'--','interfaces','--given','campaign-code/theory396/blind/empty-given-v1.json','--output-sort',c['target_interface'],'--limit','2']))
 with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
  for row in pool.map(lambda x:run(*x),native):results.append(row)
dump(O/'executions-v1.json',{'schema':'Theory396BlindExecutions-v1','namespace':str(O.relative_to(R)),'question_pin':pin(O/'questions-v1.json'),'probes':results,'automatic_promotions':0,'native_checker_calls':0,'finished_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
