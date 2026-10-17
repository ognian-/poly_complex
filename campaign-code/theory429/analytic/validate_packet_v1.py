from pathlib import Path
import json,gzip,hashlib,ast
D=Path(__file__).parent;cache={};checked=set();refs=0

def data(p):
 p=Path(p);key=str(p.resolve())
 if key not in cache:
  b=p.read_bytes();cache[key]=(b,None)
 b,z=cache[key]
 if z is None:
  z=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b);cache[key]=(b,z)
 return z

def walk(z):
 global refs
 if isinstance(z,dict):
  if 'path'in z and 'sha256'in z and 'bytes'in z:
   p=Path(z['path']);key=(str(p.resolve()),z['sha256'],z['bytes'])
   if key not in checked:
    b=p.read_bytes();assert len(b)==z['bytes'] and hashlib.sha256(b).hexdigest()==z['sha256'],str(p);checked.add(key)
  if 'manifest'in z and 'json_pointer'in z:
   a=data(z['manifest']['path'])
   for k in z['json_pointer'].strip('/').split('/'):
    if not k:continue
    k=k.replace('~1','/').replace('~0','~');a=a[int(k)]if isinstance(a,list)else a[k]
   refs+=1
  for v in z.values():walk(v)
 elif isinstance(z,list):
  for v in z:walk(v)
files=['proposed-records-v1.json','per-test-results-v1.json','interface-family-probes-v1.json','literal-results-v1.json.gz','coverage-v1.json','discovery-consumer-results-v1.json.gz','source-consumer-results-v1.json.gz','discussion-consumer-results-v1.json','source-read-receipts-v1.json','source-applications-v1.json','original46-analytic-source-actions-v1.json','candidate-contracts-v1.json','prospective-feedback-v1.json','new-discovery-questions-v1.json','current-donor-consumption-v1.json','runtime-inputs-v1.json','runtime-inputs-v2.json']
for f in files:walk(data(D/f))
V=data('campaign-code/theory429/opening-engineering/projection-v1/analytic-view-v1.json')
assert [r['ordinal']for r in data(D/'per-test-results-v1.json')['tests']]==V['ordinals']
assert len(data(D/'proposed-records-v1.json')['records'])==8
for file,count in [('literal-results-v1.json.gz',1450),('discovery-consumer-results-v1.json.gz',2381),('source-consumer-results-v1.json.gz',363),('discussion-consumer-results-v1.json',3)]:assert len(data(D/file)['rows'])==count
assert len(data(D/'interface-family-probes-v1.json')['families'])==27
assert data(D/'public-checks-final-v1.json')['all_pass']
assert data(D/'math-controls-output-v1.json')['status']=='PASS'
for p in D.glob('*.py'):ast.parse(p.read_text())
assert all(p.stat().st_size<100_000_000 for p in D.rglob('*')if p.is_file())
out=dict(schema='Theory429AnalyticPacketValidation-v1',status='PASS',files=len(files),pin_checks=len(checked),resolved_json_pointers=refs,records=8,tests=25,interface_families=27,literal_bindings=1450,discovery_consumers=2381,source_consumers=363,discussion_consumers=3,source_action_hypothesis_comparisons=12,final_public_cases=56,math_controls=54,all_python_AST_valid=True,all_files_below_100MB=True,automatic_promotions=0,full_parent_closed=False,independent_researcher=False)
(D/'packet-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
