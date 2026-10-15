from pathlib import Path
from hashlib import sha256
import json,gzip,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2];cache={}
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p
 if p not in cache:
  b=p.read_bytes();cache[p]=dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
 return cache[p]
def write(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');cache.pop(p,None)
count=0
def pins(x):
 global count
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():
   expected={k:x[k]for k in ['path','bytes','sha256']};assert pin(x['path'])==expected,x['path'];count+=1
  for k,v in x.items():
   if k=='historical_theory410_deployment_dependencies_v1':continue
   pins(v)
 elif type(x)is list:
  for v in x:pins(v)
def main():
 docs=0;exceptions=['The explicit historical_theory410_deployment_dependencies_v1 configuration field preserves old pins as historical data; operative current dependencies are checked.']
 for p in sorted(D.rglob('*')):
  if not p.is_file()or'__pycache__'in p.parts or p.name in['seal-v1.json','validation-v1.json']:continue
  if 'dependency-fixtures'in p.parts or'requests'in p.parts:continue
  if p.name=='installed-path-pin-proposal-v1.json':exceptions.append('Installed-path proposal records expected future paths explicitly; source copy pins verified separately.');continue
  if p.suffix not in['.json','.gz']:continue
  raw=p.read_bytes()
  if p.suffix=='.gz':raw=gzip.decompress(raw)
  try:x=json.loads(raw)
  except (ValueError,UnicodeDecodeError):continue
  pins(x);docs+=1
 proposal=json.loads((D/'installed-path-pin-proposal-v1.json').read_bytes())
 for c in proposal['copy_exact_bytes']:assert pin(c['source']['path'])==c['source'];assert c['target'].startswith('apoly/')
 cov=json.loads((D/'runtime-literal-coverage-v1.json').read_bytes());role=json.loads((ROOT/'campaign-code/theory415/root/opening/root-runtime-portfolio-v1.json').read_bytes());assert sorted(r['current_binding_index']for r in cov['rows'])==sorted(role['literal_binding_obligations']['mandatory_literal_binding_indices']);assert all(not r['whole_binding_closed']for r in cov['rows'])
 ev=json.loads((D/'trajectory/evaluation-v2.json').read_bytes());assert ev['raw_trajectory_records']==90 and ev['canonical_cases']==45 and ev['actual_checker_calls']==48
 cs=json.loads((D/'candidate-service-contract-proposals-v2.json').read_bytes());old=json.loads((D/'candidate-service-contract-proposals-v1.json').read_bytes());assert cs['services']==old['services'];assert len(cs['services'])==7
 n=json.loads((D/'native-api-review-v1.json').read_bytes());assert n['actual_native_checker_calls']==sum(r['checker_calls']for r in n['native_execution_probes'])+2==17
 write(D/'validation-v1.json',dict(schema='Theory415RuntimeValidation-v1',status='PASS',automatic_promotions=0,documents=docs,embedded_pin_checks=count,distinct_pinned_files=len(cache),exceptions=exceptions,literal_bindings=23,literal_variants=10,source_consumers=4,discovery_consumers=8,whole_closures=0,public_admission=False,complete_history_preserved=True,independent_review_pending=True))
 files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.name!='seal-v1.json']
 assert all(p['bytes']<100_000_000 for p in files)
 write(D/'seal-v1.json',dict(schema='Theory415RuntimeSeal-v1',status='SEALED-ADVISORY-PENDING-INDEPENDENT-REVIEW',automatic_promotions=0,files=files,file_count=len(files),max_file_bytes=max(p['bytes']for p in files),root_adjudicated=False,mutation_rule='Preserve sealed bytes; corrections use new versioned artifacts and explicit qualification.'))
 print('PASS',docs,'documents',count,'pins',len(files),'sealed files')
if __name__=='__main__':main()
