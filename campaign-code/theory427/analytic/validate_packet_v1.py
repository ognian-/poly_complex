from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];cache={};digests={};errors=[];nrefs=0;npointers=0

def raw(p):return p.read_bytes()
def parse(p):
 if p not in cache:
  b=raw(p);cache[p]=json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
 return cache[p]
def visit(x,where):
 global nrefs,npointers
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):
   p=Path(x['path']);p=p if p.is_absolute()else R/p
   if not p.exists():errors.append([where,'missing',str(p)])
   else:
    if p not in digests:
     b=raw(p);digests[p]=(hashlib.sha256(b).hexdigest(),len(b))
    h,n=digests[p]
    if h!=x['sha256']:errors.append([where,'digest',str(p)])
    if 'bytes'in x and x['bytes']!=n:errors.append([where,'bytes',str(p)])
   nrefs+=1
  if isinstance(x.get('manifest'),dict)and isinstance(x.get('json_pointer'),str):
   try:
    p=Path(x['manifest']['path']);p=p if p.is_absolute()else R/p;z=parse(p)
    for k in x['json_pointer'].lstrip('/').split('/') if x['json_pointer']else []:
     k=k.replace('~1','/').replace('~0','~');z=z[int(k)]if isinstance(z,list)else z[k]
    npointers+=1
   except Exception as e:errors.append([where,'pointer',str(e),x['json_pointer']])
  for k,v in x.items():visit(v,where+'/'+k)
 elif isinstance(x,list):
  for i,v in enumerate(x):visit(v,where+'/'+str(i))
files=[]
# Queries contain third-party catalogue records, not publication references.
for p in sorted(D.glob('*.json*')):
 if p.name.startswith('query-')or p.name in ['validation-v1.json','seal-v1.json']:continue
 try:visit(parse(p),p.name);files.append(p.name)
 except Exception as e:errors.append([p.name,'parse',str(e)])
z=dict(schema='Theory427AnalyticPacketValidation-v1',status='PASS'if not errors else'FAIL',files=len(files),hash_reference_occurrences=nrefs,distinct_pinned_files=len(digests),resolved_json_pointers=npointers,errors=errors,automatic_promotions=0)
(D/'validation-v1.json').write_text(json.dumps(z,indent=2,sort_keys=True)+'\n');print(json.dumps(z,indent=2));assert not errors
