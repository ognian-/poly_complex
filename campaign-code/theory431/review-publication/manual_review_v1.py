"""Execute documented Theory431 public recipes after root installation."""
from pathlib import Path
from hashlib import sha256
import concurrent.futures,json,subprocess,sys,time
ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(v,m):
 if not v:raise AssertionError(m)
def write(name,x):
 p=OWN/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
def main():
 cfg='theory431-search-current-v1.json';manual='theory431-search-manual-v1.md';cp=pin(cfg);mp=pin(manual)
 aliases_at_start=dict(configuration=(ROOT/'search-current.json').read_bytes()==(ROOT/cfg).read_bytes(),manual=(ROOT/'search-manual.md').read_bytes()==(ROOT/manual).read_bytes())
 rp='campaign-code/theory431/publication-engineering/manual-cli-recipes-v3.json';recipes=json.loads((ROOT/rp).read_bytes())['recipes']
 def one(c):
  start=time.monotonic();p=subprocess.run(c['argv'],cwd=ROOT,capture_output=True,text=True,timeout=310)
  result=write('manual-runtime-v1/'+c['name']+'.json',dict(recipe=c,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,elapsed_seconds=time.monotonic()-start,automatic_promotions=0))
  need(p.returncode==c['expected_returncode'],c['name']+' code '+str(p.returncode))
  out=json.loads(p.stdout)
  if c['name']=='reviewed-info':need(out.get('automatic_promotions')==0,'info authority')
  if c['name']=='service-list':need(len(out['matches'])==14,'actual14 current services')
  if c['name']=='pipeline-useful-partial':need(out['output']['child_status']=='REFINE'and out['output']['child_output'].get('partial_construction'),'manual actual useful partial')
  return dict(name=c['name'],receipt=result,status='PASS')
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(one,recipes))
 need(pin(cfg)==cp and pin(manual)==mp,'installed config/manual immutable')
 report=write('manual-runtime-review-v1.json',dict(schema='Theory431IndependentManualRuntimeReview-v1',status='PASS',current_configuration=cp,current_manual=mp,recipe_manifest=pin(rp),cases=results,case_count=len(results),current_aliases_at_start=aliases_at_start,alias_activation_review_pending=not all(aliases_at_start.values()),automatic_promotions=0))
 print(json.dumps(report))
if __name__=='__main__':main()
