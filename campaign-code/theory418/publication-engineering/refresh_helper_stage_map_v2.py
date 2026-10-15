from pathlib import Path
from hashlib import sha256
import json,difflib,ast
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;stage=E/'proposed-helpers';rows=[];diff=[]
for p in sorted(stage.rglob('*.py')):
 ast.parse(p.read_text());t=R/'campaign-code/theory418'/p.relative_to(stage);b=p.read_bytes();row=dict(staged=dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest()),destination=str(t.relative_to(R)))
 if t.exists():
  a=t.read_bytes();row['installed_before']=dict(path=str(t.relative_to(R)),bytes=len(a),sha256=sha256(a).hexdigest());row['changed']=a!=b
  if a!=b:diff.extend(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),fromfile=str(t.relative_to(R)),tofile=str(p.relative_to(R))))
 rows.append(row)
m=dict(schema='Theory418QualifiedPublicationHelperStage-v2',files=rows,status='PREPARED-NOT-ADMITTED',automatic_promotions=0,root_adjudicated=False,previous_map='campaign-code/theory418/publication-engineering/publication-helper-stage-map-v1.json')
(E/'publication-helper-stage-map-v2.json').write_text(json.dumps(m,indent=2)+'\n');(E/'publication-helper-stage-diff-v2.patch').write_text(''.join(diff));print(json.dumps({'changed':[r['destination']for r in rows if r.get('changed')]}))
