"""Seal the bounded Theory406 continuity advisory after two distinct reviews."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
for name in ['structural-validation-v1.json','independent-semantic-review-v1.json']:
 d=json.loads((O/name).read_text());assert d['status']=='PASS-ADVISORY'
rows=[]
for p in sorted(O.rglob('*')):
 if not p.is_file()or '__pycache__'in p.parts or p.name=='seal-v1.json':continue
 b=p.read_bytes();assert len(b)<100_000_000
 rows.append(dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest()))
d=dict(schema='Theory406ContinuityAdvisorySeal-v1',status='SEALED-ADVISORY',files=rows,file_count=len(rows),max_bytes=max(r['bytes']for r in rows),automatic_promotions=0,root_adoption_required=True)
b=(json.dumps(d,sort_keys=True,indent=2)+'\n').encode();p=O/'seal-v1.json';assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest(),files=len(rows))))
