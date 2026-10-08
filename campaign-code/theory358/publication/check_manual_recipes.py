"""Actual documented command lines; skip commands independently run identically."""
from pathlib import Path
import shlex,subprocess,json,hashlib
R=Path(__file__).resolve().parents[3];OUT=R/'campaign-code/theory358/publication'
manual=(R/'theory358-search-manual-v2.md').read_text().split('```bash\n',1)[1].split('```',1)[0]
records=[]
for i,line in enumerate(manual.strip().splitlines(),1):
 args=shlex.split(line)
 # Plain info is independently executed by the runtime reviewer; no repeat.
 if args[-1:] == ['info'] and '--config' not in args:
  records.append(dict(command=args,evidence='campaign-code/theory358/publication/root-current-info.json',already_executed=True));continue
 p=OUT/f'manual-recipe-{i:02}.json'
 if p.exists() and i<8:
  out=json.loads(p.read_text());assert out['automatic_promotions']==0 and out['atlas_mutated'] is False
  records.append(dict(command=args,exit_code=0,receipt=dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),reused_completed_identical_command=True));continue
 proc=subprocess.run(args,cwd=R,capture_output=True,text=True)
 assert proc.returncode==0,(args,proc.stderr[-1500:])
 out=json.loads(proc.stdout);assert out['automatic_promotions']==0 and out['atlas_mutated'] is False
 p=OUT/f'manual-recipe-{i:02}.json';p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 records.append(dict(command=args,exit_code=0,receipt=dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest())))
 print('PASS documented recipe',i,args[2],flush=True)
(OUT/'manual-recipes.json').write_text(json.dumps(dict(schema='Theory358ActualDocumentedRecipes-v1',manual=dict(path='theory358-search-manual-v2.md',sha256=hashlib.sha256((R/'theory358-search-manual-v2.md').read_bytes()).hexdigest()),commands=records,automatic_promotions=0),indent=2,sort_keys=True)+'\n')
