"""Independently exercise all three actual frozen service bindings."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,time
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
P=ROOT/'campaign-code/theory440/runtime/publication';OUT=HERE/'actual-service-runs';OUT.mkdir(exist_ok=True)
def pin(p):
 raw=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(raw),'sha256':sha256(raw).hexdigest()}
contract=P/'candidate-services-v1.json';before=pin(contract);d=json.loads(contract.read_text())
assert d['root_adjudicated'] is False and d['automatic_promotions']==0
cases=[]
for row in d['services']:
 for p in [row['implementation'],*row['dependencies'],*row['evidence']]:assert pin(ROOT/p['path'])==p
 for kind,refs in [('positive',[row['positive']]),('changed',[row['changed']]),('additional',row['additional_valid']),('hostile',row['hostiles'])]:
  for ref in refs:cases.append((row,kind,ref))
def run(c):
 row,kind,ref=c;name=row['id']+'--'+kind+'--'+Path(ref['path']).stem
 args=['python3','-B',str(ROOT/row['implementation']['path']),row['id'],str(ROOT/ref['path'])]
 p=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,timeout=265)
 (OUT/(name+'-stdout.json')).write_text(p.stdout);(OUT/(name+'-stderr.json')).write_text(p.stderr)
 o=json.loads(p.stdout);valid=kind!='hostile'
 assert p.returncode==(0 if valid else 2), (name,p.returncode,p.stdout,p.stderr)
 assert o['schema']=='Theory440CheckedServiceResponse-v1' and o['status']==('checked'if valid else'guard-rejected')
 assert type(o['automatic_promotions'])is int and o['automatic_promotions']==0
 if valid:
  assert o['service']==row['id'] and o['native_composable']is False and o['native_source_port']is False
  assert o['atlas_mutations']==0 and o['child_returncode']==0
  child=o['child_output'];assert child['automatic_promotions']==0
  if 'k3' in row['id']:assert child['arithmetic_isomorphism_proved'] is False
  if 'octic' in row['id']:assert child['Aoki_index256_gap_repaired']is False
  if 'moving' in row['id']:assert child['accepted']is True
 return {'service':row['id'],'kind':kind,'request':ref,'returncode':p.returncode,'status':o['status'],'stdout':pin(OUT/(name+'-stdout.json')),'stderr':pin(OUT/(name+'-stderr.json'))}
start=time.time()
with ThreadPoolExecutor(max_workers=3)as pool:results=list(pool.map(run,cases))
assert pin(contract)==before
for row in d['services']:
 for p in [row['implementation'],*row['dependencies'],*row['evidence']]:assert pin(ROOT/p['path'])==p
out={'schema':'Theory440ActualBoundServiceReview-v1','status':'PASS','candidate_services':before,'services':3,'cases':len(results),
 'positive_or_changed':sum(c['kind']!='hostile'for c in results),'hostiles':sum(c['kind']=='hostile'for c in results),'results':results,'elapsed_seconds':time.time()-start,'automatic_promotions':0,'native_ports':0}
(HERE/'actual-services-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k in ['status','cases','positive_or_changed','hostiles','elapsed_seconds']}))
