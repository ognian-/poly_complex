from pathlib import Path
from hashlib import sha256
import json,os,subprocess,time,datetime,signal
from concurrent.futures import ThreadPoolExecutor,as_completed
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
qpath=OUT/'questions-v1.json';q=json.loads(qpath.read_text())
qseal=json.loads((OUT/'questions-seal-v1.json').read_text())
assert sha256(qpath.read_bytes()).hexdigest()==qseal['questions']['sha256']
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==q['repository_commit']
for p in q['baseline_pins']:
 assert sha256((ROOT/p['path']).read_bytes()).hexdigest()==p['sha256'],p['path']
(OUT/'runs').mkdir(exist_ok=False)
base=['./campaign-code/theory361/run-python.sh',q['actual_entrypoint'],'--config',q['configuration']]
tasks=[]
for c in q['clients']:
 tasks.append((c['client_id']+'-reviewed',c['client_id'],'reviewed-query',base+['query',c['query'],'--reviewed-only','--limit','4']))
 for o in c['hard_obligations']:
  tasks.append((c['client_id']+'-'+o['id'],c['client_id'],'exact-grammar',base+['grammar','--output-sort',o['expected_type'],'--limit','4']))
def pin(path):
 b=path.read_bytes();return {'path':str(path.relative_to(ROOT)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
def run(t):
 name,client,kind,argv=t
 started=datetime.datetime.now(datetime.timezone.utc).isoformat();then=time.monotonic()
 actual=['prlimit','--cpu=12:13','--']+argv
 p=subprocess.Popen(actual,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,start_new_session=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
 timed_out=False
 try: out,err=p.communicate(timeout=25)
 except subprocess.TimeoutExpired:
  timed_out=True;os.killpg(p.pid,signal.SIGKILL);out,err=p.communicate()
 stdout=OUT/'runs'/(name+'.stdout.json');stderr=OUT/'runs'/(name+'.stderr.txt')
 with stdout.open('x') as f:f.write(out)
 with stderr.open('x') as f:f.write(err)
 status='wall-resource-bound' if timed_out else ('cpu-resource-bound' if p.returncode in [-24,-9] else ('completed' if p.returncode==0 else 'rejected-or-error'))
 receipt={'schema':'Theory398BlindProbeReceipt-v1','name':name,'client_id':client,'kind':kind,'argv':argv,'execution_wrapper':actual[:3],
'started_utc':started,'elapsed_seconds':round(time.monotonic()-then,6),'returncode':p.returncode,'status':status,'bounds':q['probe_plan'],'stdout':pin(stdout),'stderr':pin(stderr),'automatic_promotions':0,'native_checker_calls':0,'no_path_claim':False}
 path=OUT/'runs'/(name+'.receipt.json');path.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
 return receipt,pin(path)
results=[]
with ThreadPoolExecutor(max_workers=4) as pool:
 for future in as_completed([pool.submit(run,t) for t in tasks]):
  receipt,ref=future.result();results.append(ref);print(receipt['name'],receipt['status'],receipt['elapsed_seconds'],flush=True)
(OUT/'probe-index-v1.json').write_text(json.dumps({'schema':'Theory398BlindProbeIndex-v1','questions':qseal['questions'],'probes':sorted(results,key=lambda p:p['path']),'automatic_promotions':0},sort_keys=True,indent=2)+'\n')
