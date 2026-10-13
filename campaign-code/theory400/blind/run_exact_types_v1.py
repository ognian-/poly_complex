from pathlib import Path
import json,hashlib,subprocess,time,datetime,os,signal,concurrent.futures
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
freeze=json.loads((OUT/'question-freeze-v1.json').read_text())
launch=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py']
jobs=[(o['id'],launch+['grammar','--output-sort',o['expected_type'],'--limit','4'],40) for c in freeze['clients'] for o in c['original_hard_obligations']]
pre={'schema':'Theory400BlindExactTypeProbeFreeze-v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reason':'Cheap exact declaration selector, following successful reviewed sentinel. It does not create Source, execute a checker, or make an absence inference. Original stable gate types are independent of returned candidates.','question_freeze_sha256':hashlib.sha256((OUT/'question-freeze-v1.json').read_bytes()).hexdigest(),'jobs':[{'id':j[0],'argv':j[1],'wall_budget_seconds':j[2]} for j in jobs],'max_concurrent_processes':4,'automatic_promotions':0}
p=OUT/'exact-types-probe-freeze-v1.json';assert not p.exists();p.write_text(json.dumps(pre,indent=2)+'\n')
def run(job):
 name,argv,budget=job;name='type-'+name
 started=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.monotonic()
 proc=subprocess.Popen(argv,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),start_new_session=True);timeout=False
 try: stdout,stderr=proc.communicate(timeout=budget)
 except subprocess.TimeoutExpired:
  timeout=True;os.killpg(proc.pid,signal.SIGKILL);stdout,stderr=proc.communicate()
 for suffix,blob in [('stdout.json',stdout),('stderr.txt',stderr)]: (OUT/f'{name}-{suffix}').write_bytes(blob)
 row={'name':name,'argv':argv,'cwd':str(ROOT),'started_utc':started,'elapsed_seconds':round(time.monotonic()-t,6),'wall_budget_seconds':budget,'exit_code':proc.returncode,'timed_out':timeout,'stdout':str((OUT/f'{name}-stdout.json').relative_to(ROOT)),'stderr':str((OUT/f'{name}-stderr.txt').relative_to(ROOT)),'PYTHONDONTWRITEBYTECODE':'1','no_absence_inference':True}
 (OUT/f'{name}-command.json').write_text(json.dumps(row,indent=2)+'\n');return row
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: results=list(pool.map(run,jobs))
(OUT/'exact-type-commands-v1.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps([{k:r[k] for k in ['name','elapsed_seconds','exit_code','timed_out']} for r in results],indent=2))
