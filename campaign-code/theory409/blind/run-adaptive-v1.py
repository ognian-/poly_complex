#!/usr/bin/env python3
import concurrent.futures,datetime,hashlib,json,os,subprocess,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
BASE='24bf27ac18db694a66bf528c7911f9c60059a505'
def stamp():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
ids={'classical-hodge':'t408-inverse-conic-integral-product-equations','categorical-kahler':'t408-geometry-86','discrete-lie':'t408-integral-history-25','condensed-perfectoid':'t408-analytic-26-full-galois-transition-compatibility-toward-analytic-completion'}
launcher=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory408-search-current-v2.json']
commands=[dict(id=c+'-current-exact',client=c,question=q,argv=launcher+['query',q,'--reviewed-only','--limit','1']) for c,q in ids.items()]
suite={'schema':'Theory409BlindAdaptiveSuite-v1','frozen_at':stamp(),'baseline_commit':BASE,'reason':'Broad lexical queries return old records with historical operands; exact current addresses test current qualifications without source or successor visibility.','input_execution':pin(OUT.relative_to(ROOT)/'execution-v1.json'),'current_record_library':pin(Path('atlas-deltas/theory408/reviewed-records-v1.json')),'commands':commands,'bounds':{'limit':1,'timeout_seconds':90,'native_checker_calls':0,'source_mirror_reads':0},'automatic_promotions':0}
dump(OUT/'adaptive-suite-v1.json',suite)
dump(OUT/'adaptive-prospective-seal-v1.json',{'sealed_at':stamp(),'suite':pin(OUT.relative_to(ROOT)/'adaptive-suite-v1.json'),'runner':pin(Path(__file__).relative_to(ROOT))})
def run(c):
 t=time.monotonic();start=stamp();p=subprocess.run(c['argv'],cwd=ROOT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),capture_output=True,text=True,timeout=90)
 (OUT/(c['id']+'.stdout.json')).write_text(p.stdout);(OUT/(c['id']+'.stderr.txt')).write_text(p.stderr)
 return dict(command=c,started_at=start,finished_at=stamp(),returncode=p.returncode,wall_seconds=round(time.monotonic()-t,4),stdout=pin(OUT.relative_to(ROOT)/(c['id']+'.stdout.json')),stderr=pin(OUT.relative_to(ROOT)/(c['id']+'.stderr.txt')))
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:results=list(ex.map(run,commands))
dump(OUT/'adaptive-execution-v1.json',{'schema':'Theory409BlindAdaptiveExecution-v1','commands':results,'automatic_promotions':0})
for r in results:print(r['command']['id'],r['returncode'])
