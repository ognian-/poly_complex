"""Seal the append-only two-discovery qualification and its changed dependencies."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
v=json.loads((O/'structural-validation-v2.json').read_text());assert v['status']=='PASS-ADVISORY'
old=O/'seal-v1.json'
for ref in json.loads(old.read_text())['files']:assert pin(R/ref['path'])==ref
rows=[pin(p)for p in sorted(O.glob('*v2*'))if p.is_file()and p.name!='seal-v2.json']
d=dict(schema='Theory406ContinuityAdvisorySeal-v2',status='SEALED-ADVISORY',previous_seal=pin(old),files=rows,file_count=len(rows),max_bytes=max(r['bytes']for r in rows),qualified_discovery_summary_count=2,all_sealed_v1_bytes_unchanged=True,automatic_promotions=0,root_adoption_required=True)
p=O/'seal-v2.json';b=(json.dumps(d,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(pin(p)))
