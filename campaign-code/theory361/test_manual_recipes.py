"""Test every literal documented current manual recipe with actual CLI."""
from pathlib import Path
from hashlib import sha256
import gzip,json,re,shlex,subprocess
R=Path(__file__).resolve().parents[2]
OUT=R/'campaign-code/theory361/manual-recipes-v1'
assert not OUT.exists();OUT.mkdir()
manual=json.loads((R/'search-current.json').read_text())['documentation_revision']['manual_snapshot'];text=(R/manual).read_text()
blocks=re.findall(r'```bash\n(.*?)```',text,re.S)
commands=[shlex.split(line)for block in blocks for line in block.splitlines()if line.strip()]
assert len(commands)==7
results=[]
for i,argv in enumerate(commands):
 assert argv[0]=='./campaign-code/theory361/run-python.sh'
 p=subprocess.run(argv,cwd=R,capture_output=True,text=True,timeout=300)
 raw=json.dumps(dict(argv=argv,stdout=p.stdout,stderr=p.stderr,exit_code=p.returncode),sort_keys=True).encode()
 q=OUT/(str(i)+'.json.gz');q.write_bytes(gzip.compress(raw,mtime=0))
 item=dict(argv=argv,exit_code=p.returncode,raw=dict(path=str(q.relative_to(R)),sha256=sha256(q.read_bytes()).hexdigest()))
 if p.returncode==0:
  result=json.loads(p.stdout);assert result['automatic_promotions']==0 and result['atlas_mutated'] is False
  item['actual_backend']=result['backend'];item['automatic_promotions']=0
 results.append(item)
 print('RECIPE',i,'exit',p.returncode,flush=True)
receipt=dict(schema='Theory361ActualManualRecipeReceipt-v1',manual=dict(path=manual,sha256=sha256((R/manual).read_bytes()).hexdigest()),
 commands=results,status='PASS'if all(x['exit_code']==0 for x in results)else'FAIL',
 bounds='Literal installed manual recipes; native graph recipe testsCLIexecution, not an independent mathematical sample. Matching360config info is historical and stays separate.',automatic_promotions=0)
(R/'theory361-manual-recipe-receipt.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
assert receipt['status']=='PASS'
print('PASS actualseven documented CLIrecipes')
