from pathlib import Path
import json,hashlib,datetime,subprocess,time
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).parent
assert json.load(open('campaign-code/theory421/root/opening-validation-v1.json'))['status']=='PASS'
Q=[('q8','Can an oriented periodic Q8 resolution distinguish u and5u and extend actual relation disks to degree3?','quaternion periodic resolution chain comparison orientation'),('signed','Can exact Bezout basis changes repair the no-unit signed21 Morse residue?','2609.19560'),('heisenberg','Can configuration local coefficients produce an explicit braid chain and marked boundary map?','2401.04477'),('central','Can marked Abel Jacobi four torsion select the actual degree8 central kernel?','elliptic division polynomial Abel Jacobi isogeny'),('physical','Can the fractional cubic r3/2 leading branch with nonzero quadratic terms satisfy actual Euler?','solenoidal shear finite instructions'),('as3','Can an actual target nonpolarized O action be detected through F V compatibility rather than curve automorphisms?','2609.30236'),('boundary','Can the actual ordered building lattice map to boundary cylinders equivariantly?','Bruhat Tits building boundary lattice coefficients'),('recorder','Can exact fair tape prefixes support rigorous two sided Gamma stopping?','finite machine randomness stopping interval'),('work2','What global event follows actual127-negative active-set extension?','Work2 active set weighted minimax')]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
rows=[]
for id,question,query in Q:
 for arm in ['reviewed','corpus']:
  cmd=['python3','-B','apoly/current_atlas_search_417.py','--config','theory420-search-current-v1.json','query',query,'--reviewed-only','--limit','4']if arm=='reviewed'else ['python3','-B','apoly/corpus_card_search.py',query,'--limit','4']
  rows.append(dict(id=id+'-'+arm,question=question,proposal='Inspect bounded matches, exact source guards, and inherited actual producer before choosing mechanism.',argv=cmd))
f=D/'prospective-questions-v1.json';assert not f.exists();f.write_text(json.dumps(dict(schema='Theory421IntegralProspectiveQuestions-v1',frozen_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=rows,planned_protected_fraction=.5,effort_unit='substantive agent-minutes estimate; not wall-clock',automatic_promotions=0),indent=2)+'\n')
(D/'search').mkdir(exist_ok=True)
def run(r):
 s=time.monotonic();p=subprocess.run(r['argv'],text=True,capture_output=True,timeout=180);base=D/'search'/r['id'];out=base.with_suffix('.stdout.json');err=base.with_suffix('.stderr.txt');out.write_text(p.stdout);err.write_text(p.stderr)
 z=dict(id=r['id'],argv=r['argv'],returncode=p.returncode,elapsed_seconds=time.monotonic()-s,stdout=pin(out),stderr=pin(err),completed_at=datetime.datetime.now(datetime.timezone.utc).isoformat());base.with_suffix('.receipt.json').write_text(json.dumps(z,indent=2)+'\n');return z
with ThreadPoolExecutor(max_workers=2)as pool:receipts=list(pool.map(run,rows))
(D/'search-execution-v1.json').write_text(json.dumps(dict(question_freeze=pin(f),receipts=receipts,automatic_promotions=0),indent=2)+'\n');print([(r['id'],r['returncode'])for r in receipts])
