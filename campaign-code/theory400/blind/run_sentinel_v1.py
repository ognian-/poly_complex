from pathlib import Path
import json,hashlib,subprocess,time,datetime,os,signal,concurrent.futures
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
freeze=json.loads((OUT/'question-freeze-v1.json').read_text())
for pin in freeze['baseline_pins']:
 assert hashlib.sha256((ROOT/pin['path']).read_bytes()).hexdigest()==pin['sha256'],pin['path']
(OUT/'frozen').mkdir(exist_ok=True)
for p in ['search-current.json','search-manual.md']:
 (OUT/'frozen'/p).write_bytes((ROOT/p).read_bytes())
launch=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py']
jobs=[(x['client_id']+'-reviewed',launch+['query',x['query'],'--reviewed-only','--limit','4'],40) for x in freeze['clients']]
jobs += [('current-info',launch+['info'],40),('native-euler-interface',launch+['interfaces','--given','campaign-code/theory389/root/native-probes/positive-given-v1.json','--output-sort','DirichletInterval388'],40)]

def run(job):
 name,argv,budget=job
 started=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.monotonic()
 proc=subprocess.Popen(argv,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),start_new_session=True)
 timeout=False
 try: stdout,stderr=proc.communicate(timeout=budget)
 except subprocess.TimeoutExpired:
  timeout=True;os.killpg(proc.pid,signal.SIGKILL);stdout,stderr=proc.communicate()
 for suffix,blob in [('stdout.json',stdout),('stderr.txt',stderr)]: (OUT/f'{name}-{suffix}').write_bytes(blob)
 row={'name':name,'argv':argv,'cwd':str(ROOT),'started_utc':started,'elapsed_seconds':round(time.monotonic()-t,6),'wall_budget_seconds':budget,'exit_code':proc.returncode,'timed_out':timeout,'stdout':str((OUT/f'{name}-stdout.json').relative_to(ROOT)),'stderr':str((OUT/f'{name}-stderr.txt').relative_to(ROOT)),'PYTHONDONTWRITEBYTECODE':'1','no_absence_inference':True}
 (OUT/f'{name}-command.json').write_text(json.dumps(row,indent=2)+'\n');return row
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 results=list(pool.map(run,jobs))
(OUT/'commands-v1.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps([{k:r[k] for k in ['name','elapsed_seconds','exit_code','timed_out']} for r in results],indent=2))
