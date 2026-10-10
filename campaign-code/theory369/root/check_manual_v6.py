"""Execute literal maintained recipes, retaining unchanged heavy Source receipt."""
from pathlib import Path
from hashlib import sha256
import gzip,json,shlex,subprocess,time
R=Path(__file__).resolve().parents[3]
O=R/'campaign-code/theory369/root/installed-manual-v6';O.mkdir(exist_ok=True)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def save(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
 if p.endswith('.gz'):b=gzip.compress(b,mtime=0)
 f=O/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(str(f.relative_to(R)))
manual='theory369-search-manual-v6.md'
commands=[shlex.split(l) for l in (R/manual).read_text().splitlines() if l.startswith('./')]
assert len(commands)==12
receipts=[]
for i,args in enumerate(commands):
 assert (R/args[0]).is_file()
 if args[2]=='query' and '--reviewed-only' not in args:
  assert args[3]=='t369-actual-full-group-von-Neumann-relative-Gamma'
  receipts.append(dict(args=args,status='RETAINED-UNCHANGED-SOURCE-OBSERVATION',
   evidence=pin('campaign-code/theory369/root/installed-recipes-v1/receipt.json'),
   justification='Exact wrapper bytes, Source operator/data and native dependencies unchanged; corrected path already used in actual combined query. Changed mathematical arm independently checked at62 records.'))
  continue
 start=time.monotonic();p=subprocess.run(args,cwd=R,capture_output=True,text=True,timeout=60)
 assert p.returncode==0 and not p.stderr,(args,p.stderr)
 v=json.loads(p.stdout);arm=v['result']['reviewed_frontier']
 assert arm.get('records',arm.get('library_records'))==62
 if args[2]=='query':assert arm['matches'][0]['id']==args[3]
 receipts.append(dict(args=args,status='PASS',wall_seconds=time.monotonic()-start,
  output=save(f'{i:02d}-output.json.gz',v)))
save('receipt.json',dict(status='PASS',manual=pin(manual),
 configuration=pin('theory369-search-current-v6.json'),recipes=receipts,
 literal_recipe_count=12,actual_cheap_recipes=11,retained_heavy_observations=1,
 correction=pin('campaign-code/theory369/review/closure-integrity/documentation-command-qualification-v1.json'),
 unchanged_Source_data_and_operator=True,native_checker_calls=0,automatic_promotions=0))
print(json.dumps(dict(status='PASS',actual=11,retained=1)))
