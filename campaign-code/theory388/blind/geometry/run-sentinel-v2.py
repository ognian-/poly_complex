from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import datetime,json,subprocess,time,signal,os
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
BASELINE='fb440e5f4f9f35795e34fca50454017b72c73062'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==BASELINE
prefix=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified.py','--config','theory387-search-current-v2.json']
targets=['CycleClassMap','AlgebraicCycleFamily','FilteredPeriodComparison','OffDiagonalResponse','GeometricMorphism','SameObjectComparison','NonlinearMomentCorrespondence']
jobs=[('grammar-'+s,prefix+['grammar','--output-sort',s,'--limit','16']) for s in targets]
for key,question in [('hodge','t387-cm11'),('kahler','t387-geometry-brane-resonant-energy')]:
 jobs.append(('reviewed-'+key,prefix+['query',question,'--reviewed-only','--limit','4']))
def run(job):
 key,cmd=job;t=time.monotonic();p=subprocess.Popen(cmd,cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
 try:
  stdout,stderr=p.communicate(timeout=60)
  try:result=json.loads(stdout)
  except ValueError:result=stdout
  rec=dict(schema='BlindGeometrySearchInvocation-v1',key=key,argv=cmd,returncode=p.returncode,stdout=result,stderr=stderr,elapsed_seconds=round(time.monotonic()-t,3),automatic_promotions=0)
 except subprocess.TimeoutExpired:
  os.killpg(p.pid,signal.SIGTERM);p.communicate()
  rec=dict(schema='BlindGeometrySearchInvocation-v1',key=key,argv=cmd,status='resource-stop-inconclusive',elapsed_seconds=round(time.monotonic()-t,3),automatic_promotions=0)
 (OUT/(key+'-v1.json')).write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n')
 return dict(key=key,returncode=rec.get('returncode'),status=rec.get('status'),elapsed_seconds=rec['elapsed_seconds'])
with ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(run,jobs))
report=dict(schema='BlindGeometryExecution-v2',baseline_commit=BASELINE,finished_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),native_attempt='native-resource-stop-v1.json',invocations=results,automatic_promotions=0)
(OUT/'execution-v2.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps(report,indent=2))
