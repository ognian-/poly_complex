"""Run documented immutable433 retrieval and policy-boundary recipes."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json, re, subprocess, sys, time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;CONFIG='theory433-search-current-v1.json'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,v):
 b=(json.dumps(v,sort_keys=True,indent=2)+'\n').encode();p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists()or p.read_bytes()==b,str(p)
 if not p.exists():p.write_bytes(b)
 return pin(p)
def main():
 began=time.monotonic();base=['-B','apoly/reviewed_frontier_qualified_433.py','--config',CONFIG]
 jobs=[]
 for short,ident in [('theta','t433-geometry-theta'),('work2','t433-integral-work2'),('historical-theta','t432-geometry-theta'),('historical-dgr','t432-analytic-cm')]:jobs.append((short,[sys.executable,*base,'get',ident],0))
 jobs.extend([
  ('text-query',[sys.executable,*base,'query','curve period orientation','--limit','2'],0),
  ('combined-info',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_433.py','--config',CONFIG,'info'],0),
  ('combined-reviewed',[sys.executable,'-B','apoly/current_atlas_search_qualified_433.py','--config',CONFIG,'query','t433-analytic-cm','--reviewed-only','--limit','1'],0),
  ('combined-source-policy',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_433.py','--config',CONFIG,'query','t433-analytic-cm','--limit','1'],2),
  ('corpus',[sys.executable,'-B','apoly/corpus_card_search.py','elliptic flex quaternion','--library','literature/october-2026-high-value','--limit','2'],0)])
 def run(job):
  label,argv,code=job;p=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=300);raw=p.stdout if p.stdout.strip()else p.stderr
  assert p.returncode==code,(label,p.returncode,raw[:1200]);out=json.loads(raw)
  op=put(D/'public-search-outputs'/f'{label}.json',out)
  return dict(check=label,command=argv,expected_returncode=code,actual_returncode=p.returncode,status='PASS',output=op)
 with ThreadPoolExecutor(max_workers=2)as pool:checks=list(pool.map(run,jobs))
 info=json.loads((D/'reviewed-info-v1.json').read_text());assert info['records']==4286 and len(info['ids'])==len(set(info['ids']))==4286
 assert len([x for x in info['ids']if x.startswith('t433-')])==37 and info['automatic_promotions']==0 and info['native_execution']is False
 pub=json.loads((ROOT/'theory433-scoped-math-publication-v1.json').read_text());assert (pub['cumulative_reviewed_records'],pub['cumulative_scoped'],pub['cumulative_pending'],pub['total_checked_services'])==(4286,4040,246,422)
 manual=(ROOT/'theory433-search-manual-v1.md').read_text();assert all('{'+k+'}'not in manual for k in ['total','scoped','pending','new_records','services','new_services'])
 assert '4286' in manual and '4040' in manual and '246' in manual and '422' in manual
 combined=json.loads((D/'public-search-outputs/combined-info.json').read_text());assert combined['automatic_promotions']==0 and combined['atlas_mutated']is False
 refusal=json.loads((D/'public-search-outputs/combined-source-policy.json').read_text());assert refusal['status']=='rejected' and ('policy' in refusal['reason'].lower()or 'owner' in refusal['reason'].lower()or 'AGENTS' in refusal['reason'])
 result=dict(schema='Theory433ActualPublicSearchValidation-v1',status='PASS-IMMUTABLE-PREALIAS',configuration=pin(CONFIG),manual=pin('theory433-search-manual-v1.md'),reviewed_info=pin(D/'reviewed-info-v1.json'),checks=checks,counts=dict(records=4286,scoped=4040,pending=246,new_records=37,services=422),automatic_promotions=0,canonical_mutation=False,alias_native_route_pending=True,wall_seconds=round(time.monotonic()-began,2))
 put(D/'public-search-v1.json',result);print(json.dumps(dict(status=result['status'],checks=len(checks),wall_seconds=result['wall_seconds'])))
if __name__=='__main__':main()
