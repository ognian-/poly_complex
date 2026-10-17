from pathlib import Path
from collections import defaultdict
import json,gzip,hashlib,time
D=Path(__file__).parent;V=json.load(open('campaign-code/theory431/opening-engineering/projection-v1/geometry-view-v1.json'));pins={};refs=defaultdict(set)
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():pins[x['path']]={k:x[k]for k in ['path','bytes','sha256']}
  if 'manifest'in x and 'json_pointer'in x:refs[x['manifest']['path']].add(x['json_pointer'])
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
walk(V);resolved=[]
for p,pin in pins.items():
 b=Path(p).read_bytes();assert len(b)==pin['bytes']and hashlib.sha256(b).hexdigest()==pin['sha256'],p
 if p in refs:
  z=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
  for ptr in sorted(refs[p]):
   a=z
   for bit in ptr.split('/')[1:]:a=a[int(bit)]if isinstance(a,list)else a[bit.replace('~1','/').replace('~0','~')]
   resolved.append(dict(path=p,json_pointer=ptr,body_sha256=hashlib.sha256(json.dumps(a,sort_keys=True).encode()).hexdigest()))
 print('read',p,len(refs[p]),flush=True)
out=dict(schema='Theory431GeometryCompleteInputPreparation-v1',baseline='f90bb7a457f4d9603c22283272645dd8ff57cb20',opening='campaign-code/theory431/root/opening-completion-v1.json',pins=list(pins.values()),resolved_references=resolved,counts={k:len(V[k])for k in ['tests','literal_obligations','current_source_consumers','current_discovery_consumers','current_discussion_consumers']},automatic_promotions=0,administrative_execution_credit=0)
(D/'preparation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(pins),len(resolved))
