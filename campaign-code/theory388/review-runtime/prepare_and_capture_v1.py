from pathlib import Path
from hashlib import sha256
import json,subprocess,concurrent.futures,os
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
contracts=json.loads((R/'campaign-code/theory388/analytic/callable-contracts-v1.json').read_bytes())['contracts']
cases=[(c['id'],c['input_example']['path'])for c in contracts]
cases += [('t388-checked-schreyer','campaign-code/theory388/review-integral/schreyer-fresh-positive-input.json'),('t388-cm11-integral-pairing','campaign-code/theory388/review-geometry/service-positive-input-v1.json')]
def job(x):
 sid,inp=x;out=D/(sid+'-dependencies-v1.json');cmd=['./campaign-code/theory361/run-python.sh',str((D/'capture_dependencies_v1.py').relative_to(R)),'--service',sid,'--input',inp,'--output',str(out.relative_to(R))]
 p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=300,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
 (D/(sid+'-dependency-run-v1.log')).write_text(p.stdout+p.stderr)
 if p.returncode:raise RuntimeError(sid+': '+p.stderr[-2000:])
 return json.loads(out.read_bytes())
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(job,cases))
(D/'dependency-closure-v1.json').write_text(json.dumps(dict(schema='Theory388ReviewedDependencyClosure-v1',services=rows,method='fresh-process audit of repository code/data reads plus loaded-module source paths; changed/hostile control closures separately reviewed',automatic_promotions=0),indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',services=len(rows),counts=[len(x['files'])for x in rows])))
