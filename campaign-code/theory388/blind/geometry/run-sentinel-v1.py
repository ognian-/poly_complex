from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from hashlib import sha256
import datetime,json,subprocess,time
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
BASELINE='fb440e5f4f9f35795e34fca50454017b72c73062'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==BASELINE
(OUT/'empty-given-v1.json').write_text('[]\n')
targets=['CycleClassMap','AlgebraicCycleFamily','FilteredPeriodComparison','OffDiagonalResponse','GeometricMorphism','SameObjectComparison','NonlinearMomentCorrespondence']
jobs=[]
for target in targets:
 jobs.append(('native-'+target,['python3','apoly/policy_bound_search.py','run','--directory','../.poly-complex-theory387-search-view','--','interfaces','--output-sort',target,'--given',str(OUT/'empty-given-v1.json'),'--limit','64']))
for key,question in [('hodge','t387-cm11'),('kahler','brane')]:
 jobs.append(('reviewed-'+key,['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified.py','--config','theory387-search-current-v2.json','query',question,'--reviewed-only','--limit','4']))
def run(job):
 key,cmd=job; t=time.monotonic()
 try:
  p=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=180)
  try: result=json.loads(p.stdout)
  except ValueError: result=p.stdout
  rec=dict(schema='BlindGeometrySearchInvocation-v1',key=key,argv=cmd,returncode=p.returncode,stdout=result,stderr=p.stderr,elapsed_seconds=round(time.monotonic()-t,3),automatic_promotions=0)
 except subprocess.TimeoutExpired as e:
  rec=dict(schema='BlindGeometrySearchInvocation-v1',key=key,argv=cmd,status='resource-stop-inconclusive',elapsed_seconds=round(time.monotonic()-t,3),automatic_promotions=0)
 (OUT/(key+'-v1.json')).write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n')
 return dict(key=key,returncode=rec.get('returncode'),status=rec.get('status'),elapsed_seconds=rec['elapsed_seconds'])
with ThreadPoolExecutor(max_workers=3) as pool:
 results=list(pool.map(run,jobs))
report=dict(schema='BlindGeometryExecution-v1',baseline_commit=BASELINE,finished_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),invocations=results,automatic_promotions=0)
(OUT/'execution-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps(report,indent=2))
