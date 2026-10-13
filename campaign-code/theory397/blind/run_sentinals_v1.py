from pathlib import Path
import os,json,time,resource,signal,subprocess,datetime,argparse,concurrent.futures,hashlib
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
p=argparse.ArgumentParser(); p.add_argument('mode',choices=['reviewed','native']); args=p.parse_args()
questions=json.loads((OUT/'questions-v1.json').read_text())['questions']
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1')

def limits():
 resource.setrlimit(resource.RLIMIT_CPU,(45,50))

def run(q):
 cid=q['client_id']; mode=args.mode
 if mode=='reviewed':
  argv=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','search-current.json','query',q['reviewed_query'],'--reviewed-only','--limit','4']
 else:
  argv=['python3','apoly/policy_bound_search_393.py','run','--directory','/home/ogi-agent/github/poly-complex-policy-theory397-blind','--','interfaces','--given',str(OUT/'empty-given-v1.json'),'--output-sort',q['native_output_sort'],'--limit','4']
 prefix=OUT/(cid+'-'+mode)
 input_doc=dict(schema='Theory397BlindCommandInput-v1',question_id=q['question_id'],argv=argv,cwd=str(ROOT),environment_overrides={k:env[k] for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','PYTHONDONTWRITEBYTECODE']},bounds=dict(wall_seconds=65,cpu_seconds_soft=45,cpu_seconds_hard=50),automatic_promotions=0)
 Path(str(prefix)+'.input.json').write_text(json.dumps(input_doc,indent=2,sort_keys=True)+'\n')
 t=time.monotonic(); now=datetime.datetime.now(datetime.timezone.utc).isoformat(); stop=None
 proc=subprocess.Popen(argv,cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True,preexec_fn=limits)
 try: stdout,stderr=proc.communicate(timeout=65)
 except subprocess.TimeoutExpired:
  stop='wall-budget-exhausted'; os.killpg(proc.pid,signal.SIGKILL);stdout,stderr=proc.communicate()
 Path(str(prefix)+'.stdout.json').write_bytes(stdout);Path(str(prefix)+'.stderr.txt').write_bytes(stderr)
 result=dict(schema='Theory397BlindCommandReceipt-v1',started_utc=now,elapsed_seconds=time.monotonic()-t,returncode=proc.returncode,budget_stop=stop,automatic_promotions=0,stdout_bytes=len(stdout),stderr_bytes=len(stderr),input_sha256=hashlib.sha256(Path(str(prefix)+'.input.json').read_bytes()).hexdigest())
 try:
  parsed=json.loads(stdout)
  if mode=='native' and parsed.get('returncode') in [-signal.SIGXCPU,-signal.SIGKILL]:result['budget_stop']='child-cpu-or-signal-stop'
 except (json.JSONDecodeError,AttributeError):pass
 Path(str(prefix)+'.receipt.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
 return dict(client_id=cid,mode=mode,**result)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
 for v in pool.map(run,questions):print(json.dumps(v),flush=True)
