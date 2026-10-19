"""Install complete root-admitted staged bytes; leave public aliases unchanged."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
p='campaign-code/theory439/publication/publication-stage-v1.json';stage=json.loads((R/p).read_text())
assert stage['automatic_promotions']==0 and stage['aliases_activated'] is False
for row in stage['outputs']:
 assert pin(row['staged']['path'])==row['staged']
 raw=(R/row['staged']['path']).read_bytes();dest=R/row['destination']
 assert dest.resolve()==dest and dest.is_relative_to(R)
 assert row['expected']==dict(path=row['destination'],bytes=len(raw),sha256=sha256(raw).hexdigest())
 assert not dest.exists() or dest.read_bytes()==raw
for row in stage['outputs']:
 dest=R/row['destination'];dest.parent.mkdir(parents=True,exist_ok=True)
 if not dest.exists():dest.write_bytes((R/row['staged']['path']).read_bytes())
 assert pin(row['destination'])==row['expected']
out=R/'campaign-code/theory439/root/publication-installation-v1.json'
v=dict(schema='Theory439PublicationInstallation-v1',adjudicated_by='root',stage=pin(p),installed_outputs=len(stage['outputs']),installed_pins=[r['expected']for r in stage['outputs']],current_aliases_activated=False,configured_validation_pending=True,automatic_promotions=0)
raw=(json.dumps(v,indent=2)+'\n').encode();assert not out.exists() or out.read_bytes()==raw;out.write_bytes(raw)
print(json.dumps(dict(installed=len(stage['outputs']),aliases_activated=False)))
