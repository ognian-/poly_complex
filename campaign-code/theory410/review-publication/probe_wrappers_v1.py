import json,subprocess,gzip,hashlib,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
E=json.loads((R/'campaign-code/theory410/runtime/trajectory/evaluation-v2.json').read_text())
cases=[x for x in next(iter(E['policy_results'].values()))['outcomes']if x['case_class']in ['positive','changed','hostile']]
def run(x):
 e=x['execution'];t=time.monotonic();p=subprocess.run(e['command'],cwd=R,capture_output=True,timeout=300)
 digest=hashlib.sha256(p.stdout).hexdigest();j=json.loads(p.stdout)
 output=D/(x['case']+'-independent-stdout-v1.json.gz');output.write_bytes(gzip.compress(p.stdout,mtime=0))
 return dict(case=x['case'],command=e['command'],exit_code=p.returncode,expected_exit=e['exit_code'],stdout_sha256=digest,expected_sha256=e['raw_stdout_sha256'],same_bytes=digest==e['raw_stdout_sha256'],stderr_bytes=len(p.stderr),status=j.get('status'),automatic_promotions=j.get('automatic_promotions'),output=str(output.relative_to(R)),wall_seconds=time.monotonic()-t,passed=p.returncode==e['exit_code']and digest==e['raw_stdout_sha256']and not p.stderr and j.get('automatic_promotions')==0)
with ThreadPoolExecutor(max_workers=3)as pool: rows=list(pool.map(run,cases))
result=dict(schema='Theory410IndependentWrapperProbes-v1',status='PASS'if all(x['passed']for x in rows)else'FAIL',rows=rows,actual_new_reviewer_calls=len(rows),old_services_replayed=0,automatic_promotions=0)
(D/'independent-wrapper-probes-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items()if k!='rows'}));print([(x['case'],x['passed'])for x in rows])
