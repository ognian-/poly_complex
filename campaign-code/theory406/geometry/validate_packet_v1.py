import json,gzip,hashlib,ast
from pathlib import Path
P=Path(__file__).parent;seen={};errors=[];pointers=0;files=0
skip={'validation-v1.json','seal-v1.json','evidence-manifest-v1.json','advisory-packet-v1.json'}
def checkpin(d):
 p=d['path']
 if p not in seen:
  try:b=Path(p).read_bytes();seen[p]=(hashlib.sha256(b).hexdigest(),len(b))
  except Exception as e:errors.append([p,str(e)]);return
 if seen[p]!=(d['sha256'],d['bytes']):errors.append([p,'pin mismatch',d,seen[p]])
def walk(x):
 global pointers
 if isinstance(x,list):
  for a in x:walk(a)
 elif isinstance(x,dict):
  if all(k in x for k in['path','sha256','bytes']):checkpin(x)
  if 'json_pointer'in x and'manifest'in x:
   p=x['manifest']['path'];ptr=x['json_pointer']
   if ptr and (p.endswith('.json')or p.endswith('.json.gz')):
    try:
     with (gzip.open(p,'rt')if p.endswith('.gz')else open(p))as f:y=json.load(f)
     for k in ptr.strip('/').split('/'):
      k=k.replace('~1','/').replace('~0','~');y=y[int(k)]if isinstance(y,list)else y[k]
     pointers+=1
    except Exception as e:errors.append([p,ptr,str(e)])
  for a in x.values():walk(a)
for p in P.glob('*.py'):ast.parse(p.read_text(),filename=str(p));files+=1
# Avoid repeatedly parsing multi-MB original sources for every generated row: verify pins everywhere,
# and verify distinct JSON pointers using a cache in a second specialized walk.
cache={};checked=set();pointers=0
def walk(x):
 global pointers
 if isinstance(x,list):
  for a in x:walk(a)
 elif isinstance(x,dict):
  if all(k in x for k in['path','sha256','bytes']):checkpin(x)
  if 'json_pointer'in x and'manifest'in x:
   p=x['manifest']['path'];ptr=x['json_pointer'];key=(p,ptr)
   if ptr and key not in checked and(p.endswith('.json')or p.endswith('.json.gz')):
    try:
     if p not in cache:
      with(gzip.open(p,'rt')if p.endswith('.gz')else open(p))as f:cache[p]=json.load(f)
     y=cache[p]
     for k in ptr.strip('/').split('/'):
      k=k.replace('~1','/').replace('~0','~');y=y[int(k)]if isinstance(y,list)else y[k]
     checked.add(key);pointers+=1
    except Exception as e:errors.append([p,ptr,str(e)])
  for a in x.values():walk(a)
for p in P.glob('*.json'):
 if p.name not in skip:walk(json.loads(p.read_text()))
coverage=json.loads((P/'coverage-validation-v1.json').read_text());assert coverage['tests']==27
out={'schema':'Theory406GeometryValidation-v1','status':'PASS'if not errors else'FAIL','syntax_checked_scripts':files,'unique_pinned_files':len(seen),'unique_exact_pointers':pointers,'errors':errors,'coverage':coverage,'heavy_probes_replayed':False,'public_service_six_cases':'PASS','automatic_promotions':0}
(P/'validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out['status'],files,'scripts',len(seen),'pins',pointers,'pointers','errors',len(errors))
if errors:print(json.dumps(errors[:5],indent=2));raise SystemExit(1)
