"""Install the reviewed immutable stage3; leave current aliases untouched."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
s=read(P+'publication/publication-stage-v3.json')
assert s['root_admission']==pin(P+'root/publication-admission-v3.json')
assert read(P+'review-runtime/publication-engineering-review-v2.json')['status'].startswith('PASS')
review=read(P+'publication/root-selection-review-v1.json')
assert review['status'].startswith('PASS')
for p in s['input_pins']:assert pin(p['path'])==p,p['path']
for row in s['outputs']:
 assert pin(row['staged']['path'])==row['staged']
 b=(R/row['staged']['path']).read_bytes();dest=R/row['destination']
 assert dict(path=row['destination'],bytes=len(b),sha256=sha256(b).hexdigest())==row['expected']
 assert not dest.exists() or dest.read_bytes()==b
for row in s['outputs']:
 dest=R/row['destination'];dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes((R/row['staged']['path']).read_bytes())
receipt=dict(schema='Theory438RootPublicationInstallation-v1',status='INSTALLED-IMMUTABLE-OUTPUTS',stage=pin(P+'publication/publication-stage-v3.json'),root_admission=s['root_admission'],semantic_review=pin(P+'publication/root-selection-review-v1.json'),outputs=[r['expected'] for r in s['outputs']],aliases_activated=False,automatic_promotions=0)
f=R/P/'root/publication-installation-v1.json';b=(json.dumps(receipt,indent=2)+'\n').encode();assert not f.exists() or f.read_bytes()==b;f.write_bytes(b)
print('Installed',len(s['outputs']),'immutableoutputs; aliases remain437.')
