"""Apply exact reviewed helper-schema changes, not mathematical publication."""
from pathlib import Path
from hashlib import sha256
import argparse,json
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent
ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');ap.add_argument('--root-adjudicated',action='store_true');a=ap.parse_args()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
m=json.loads((E/'publication-helper-stage-map-v10.json').read_bytes());changed=[]
for r in m['files']:
 s=R/r['staged']['path'];t=R/r['destination'];assert pin(s)==r['staged'];assert t.is_relative_to(R/'campaign-code/theory418')
 if t.read_bytes()==s.read_bytes():continue
 assert pin(t)==r['installed_before'],'Current helper differs from reviewed starting bytes';changed.append((s,t))
if a.apply:
 assert a.root_adjudicated
 for s,t in changed:t.write_bytes(s.read_bytes())
print(json.dumps(dict(status='INSTALLED-HELPER-QUALIFICATION'if a.apply else'PREVIEW',changed_helpers=len(changed),automatic_promotions=0,raw_research_evidence_changed=False,atlas_changed=False)))
