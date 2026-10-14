from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;R=D.parents[2]
for p in D.rglob('*.pyc'):p.unlink()
for p in sorted(D.rglob('__pycache__'),reverse=True):
 if not any(p.iterdir()):p.rmdir()
def pin(p):
 b=p.read_bytes();assert len(b)<100_000_000;return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json']
x=dict(schema='Theory413RuntimeAdvisorySeal-v1',status='SEALED-SELF-TESTED',automatic_promotions=0,root_adjudicated=False,independent_review_required=True,operative_role_map=pin(D/'publication-role-map-v2.json'),proposed_records=pin(D/'proposed-records-v2.json'),consumer_handoff=pin(D/'consumer-handoff-v2.json'),advisory=pin(D/'advisory-packet-v2.json'),validation=pin(D/'final-validation-v1.json'),files=files,file_count=len(files),bytes=sum(p['bytes']for p in files),native_ports=0,source_implementation_credit=0)
(D/'seal-v1.json').write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(seal=pin(D/'seal-v1.json'),file_count=len(files),bytes=x['bytes']),indent=2))
