from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
pins=[]
for p in sorted(O.iterdir()):
 if not p.is_file() or p.name=='seal-v1.json':continue
 b=p.read_bytes();assert len(b)<100_000_000
 pins.append(dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest()))
assert (O/'advisory-packet-v1.json').exists() and (O/'structural-validation-v1.json').exists() and(O/'independent-semantic-review-v1.json').exists()
j=dict(schema='Theory407ContinuitySeal-v1',status='SEALED-ADVISORY',pins=pins,files=len(pins),automatic_promotions=0,root_adoption_required=True,qualification='Exact binding completion occurs only under the pinned root admission and independent predicate review. This seal does not close the campaign or publish its atlas.')
p=O/'seal-v1.json';b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest(),files=len(pins)),indent=2))
