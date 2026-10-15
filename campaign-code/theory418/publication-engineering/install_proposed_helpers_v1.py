"""Root-only exact-byte helper installation; no atlas, ledger or search changes."""
from pathlib import Path
from hashlib import sha256
import argparse,json
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
E=R/'campaign-code/theory418/publication-engineering'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
a=argparse.ArgumentParser();a.add_argument('--apply',action='store_true');a.add_argument('--root-adjudicated',action='store_true');args=a.parse_args()
m=json.loads((E/'publication-helper-stage-map-v1.json').read_bytes());rows=m['files']
extra=E/'proposed-helpers/publication-prep/native_admission_v5.py';rows.append(dict(staged=pin(extra),destination='campaign-code/theory418/publication-prep/native_admission_v5.py'))
for row in rows:
 p=R/row['staged']['path'];assert pin(p)==row['staged'],'Staged helper changed'
 t=R/row['destination'];assert not t.exists() or t.read_bytes()==p.read_bytes(),'Existing target differs: '+str(t)
if args.apply:
 assert args.root_adjudicated,'Root alone installs reviewed helper bytes'
 for row in rows:
  t=R/row['destination'];t.parent.mkdir(parents=True,exist_ok=True)
  if not t.exists():t.write_bytes((R/row['staged']['path']).read_bytes())
print(json.dumps(dict(status='INSTALLED-HELPERS-ONLY' if args.apply else 'PREVIEW',files=len(rows),automatic_promotions=0,global_publication_performed=False)))
