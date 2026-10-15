"""Validate advisory coverage and all file pins, then freeze the role directory."""
from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];cache={};documents={};checked=set()
def digest(p):
 p=p.resolve()
 if p not in cache:cache[p]=hashlib.sha256(p.read_bytes()).hexdigest()
 return cache[p]
def read(p):
 p=p.resolve()
 if p not in documents:
  b=p.read_bytes();documents[p]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
 return documents[p]
def walk(x):
 if isinstance(x,dict):
  if 'path'in x and 'sha256'in x:
   p=ROOT/x['path'];assert p.is_file(),p
   assert digest(p)==x['sha256'],('stale pin',str(p))
   if 'bytes'in x:assert p.stat().st_size==x['bytes'],p
   checked.add(str(p.resolve()))
  if 'manifest'in x and 'json_pointer'in x:
   m=x['manifest'];p=ROOT/m['path']
   value=read(p)
   for k in x['json_pointer'].split('/')[1:]:
    k=k.replace('~1','/').replace('~0','~');value=value[int(k)]if isinstance(value,list)else value[k]
  for value in x.values():walk(value)
 elif isinstance(x,list):
  for value in x:walk(value)
files=[p for p in D.iterdir()if p.suffix=='.json'or p.name.endswith('.json.gz')]
for p in files:
 if p.name not in ['seal-v1.json','packet-validation-v1.json']:walk(read(p))
coverage=read(D/'coverage-v1.json')['counts'];assert coverage['tests']==25 and coverage['all_mandatory_literal_rows']==1474
eff=read(D/'effort-v1.json');assert eff['substantive_units']==120 and eff['protected_paper_to_execution_units']>=50
validation=read(D/'service-validation-v1.json');assert validation['status']=='PASS'
for name in ['qms-diagonal-output-v1.json','qms-regularization-output-v1.json','positive-witt-output-v1.json','cable-labels-output-v1.json','af-extension-output-v1.json','observer-overlap-output-v1.json','npt-population-output-v1.json']:
 assert read(D/name)['status']=='PASS',name
out=dict(schema='Theory414AnalyticPacketValidation-v1',status='PASS',json_artifacts=len(files),distinct_pinned_files=len(checked),coverage=coverage,source_mirror_read_only=True,automatic_promotions=0)
(D/'packet-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n')
seal=[]
for p in sorted(D.iterdir()):
 if p.is_file()and p.name!='seal-v1.json':
  assert p.stat().st_size<100_000_000,p
  seal.append(dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=digest(p)))
(D/'seal-v1.json').write_text(json.dumps(dict(schema='Theory414AnalyticSeal-v1',files=seal,automatic_promotions=0,root_adjudication_required=True),indent=2)+'\n')
print('PASS sealed',len(seal),'files;',len(checked),'distinct file pins')
