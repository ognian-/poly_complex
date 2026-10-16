"""Run exact documented read-only/public recipes, selected by deployment phase."""
from pathlib import Path
from hashlib import sha256
import json,re,sys,shlex,subprocess,os
R=Path(__file__).resolve().parents[3];O=R/'campaign-code/theory425/review-publication'
phase=sys.argv[1];manual=Path(sys.argv[2]);manual=manual if manual.is_absolute()else R/manual
view=R/sys.argv[3]if len(sys.argv)>3 else R
raw=manual.read_bytes();commands=[shlex.split(line)for block in re.findall(r'```bash\n(.*?)```',raw.decode(),re.S)for line in block.splitlines()if line.strip()]
assert len(commands)==14,len(commands)
receipts=[]
for index,cmd in enumerate(commands,1):
 is_live='apoly/corpus_card_search.py'in cmd or any(x.endswith('/query_current_v1.py')for x in cmd)
 is_staged='apoly/reviewed_frontier_qualified.py'in cmd or'apoly/checked_source_service_qualified.py'in cmd
 if not((phase=='live-readonly'and is_live)or(phase in ['staged','published']and is_staged)):continue
 cwd=R if is_live else view
 p=subprocess.run(cmd,cwd=cwd,capture_output=True,timeout=180,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
 outpath=O/f'manual-{phase}-{index:02d}-stdout.json';errpath=O/f'manual-{phase}-{index:02d}-stderr.txt';outpath.write_bytes(p.stdout);errpath.write_bytes(p.stderr)
 assert p.returncode==0,(index,p.returncode,p.stderr.decode()[:1000]);d=json.loads(p.stdout)
 assert d.get('automatic_promotions')==0,(index,d)
 if 'info'in cmd:assert d['records']==3999 and d['native_execution']is False
 if 'query'in cmd and is_staged:assert d['matches'][0]['id']==cmd[cmd.index('query')+1]and d['matches'][0]['exact_address']is True and d['native_checker_calls']==0
 if 'list'in cmd:assert len(d['matches'])==3 and {r['id']for r in d['matches']}=={'t425-c49-old-loops-checked-v1','t425-signed22-filler-checked-v1','t425-octic-transport-checked-v1'}
 if 'execute'in cmd:assert d['status']=='checked'and d['native_source_port']is False and d['atlas_mutated']is False
 if is_live and any(x.endswith('/query_current_v1.py')for x in cmd):assert len(d['matches'])==1 and d['mathematical_admission_from_lookup']is False
 if'apoly/corpus_card_search.py'in cmd:assert d['composable']is False and d['source_claims_verified']is False and d['reviewed_atlas_search_executed']is False
 receipts.append(dict(index=index,command=cmd,cwd=str(cwd),returncode=p.returncode,status='PASS',stdout=dict(path=str(outpath.relative_to(R)),bytes=len(p.stdout),sha256=sha256(p.stdout).hexdigest()),stderr=dict(path=str(errpath.relative_to(R)),bytes=len(p.stderr),sha256=sha256(p.stderr).hexdigest())))
report=dict(schema='Theory425LiteralManualPhaseReview-v1',phase=phase,status='PASS',manual=dict(path=str(manual.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest()),literal_commands=commands,executed=receipts,automatic_promotions=0,source_execution_credit=0,scope='Actual documentation recipe execution. Staged/public wiring validation is not mathematical proof.')
(O/f'manual-{phase}-review-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(dict(status='PASS',phase=phase,executed=len(receipts))))
