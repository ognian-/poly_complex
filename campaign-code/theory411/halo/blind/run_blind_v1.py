"""Bounded blind sentinel runner: argv execution, complete output retention, no promotions."""
from pathlib import Path
import json,subprocess,hashlib,datetime,time,concurrent.futures,sys,shlex
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
CONFIG='theory410-search-current-v3.json'

def digest(b):return hashlib.sha256(b).hexdigest()
def run(case):
 ident=case['id']; target=OUT/'calls'/ident;target.mkdir(parents=True,exist_ok=False)
 argv=case['argv']; start=datetime.datetime.now(datetime.timezone.utc).isoformat(); tick=time.monotonic()
 proc=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=180)
 (target/'stdout.txt').write_bytes(proc.stdout);(target/'stderr.txt').write_bytes(proc.stderr)
 record={**case,'cwd':str(ROOT),'shell_command':shlex.join(argv),'started_at_utc':start,'elapsed_seconds':time.monotonic()-tick,'exit_code':proc.returncode,'stdout':{'path':str((target/'stdout.txt').relative_to(ROOT)),'bytes':len(proc.stdout),'sha256':digest(proc.stdout)},'stderr':{'path':str((target/'stderr.txt').relative_to(ROOT)),'bytes':len(proc.stderr),'sha256':digest(proc.stderr)},'automatic_promotions':0}
 (target/'receipt.json').write_text(json.dumps(record,indent=2)+'\n')
 print(json.dumps({'id':ident,'exit':proc.returncode,'stdout_bytes':len(proc.stdout)}),flush=True)
 return record

def query(case):
 return {**case,'argv':['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',CONFIG,'query',case['question'],'--reviewed-only','--limit',str(case['limit'])]}

if __name__=='__main__':
 mode=sys.argv[1]
 if mode=='initial':
  plan=json.loads((OUT/'question-plan-v1.json').read_text()); cases=[query(c) for c in plan['initial_queries']]
  cases.insert(0,dict(id='i01',kind='info',argv=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',CONFIG,'info']))
 else:
  cases=json.loads((OUT/sys.argv[2]).read_text())
  cases=[query(c) if 'question' in c else c for c in cases]
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
  results=list(pool.map(run,cases))
 (OUT/f'{mode}-receipts-v1.json').write_text(json.dumps(results,indent=2)+'\n')
 if any(r['exit_code'] for r in results):sys.exit(1)
