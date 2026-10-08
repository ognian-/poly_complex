"""One-shot physical runtime freeze after the independent unactivated review."""
import json
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
def pin(p):return {'path':p,'sha256':sha256((R/p).read_bytes()).hexdigest()}
parent=json.loads((R/'theory358-runtime-dependencies.json').read_text())
pins={r['path']:r for r in parent['pins']}
paths=set()
for pattern in ['apoly/theory359*.py','theory359*.md','theory359*.json','theory359*.jsonl','search-examples/t359*.json','adjudication/theory359/*','atlas-deltas/theory359/**/*','atlas-deltas/theory359-addendum/**/*','evidence/Theory359-*.json','work-416[567][0-9].md','campaign-code/theory359/**/*','tests/test_theory359*.py','env-lean/EnvLean/Theory359.lean']:
 for p in R.glob(pattern):
  if not p.is_file():continue
  s=str(p.relative_to(R))
  if s=='apoly/theory359_services.py' or s=='theory359-runtime-dependencies.json' or s=='campaign-code/theory359/execution-scope-v2.json' or s.startswith('campaign-code/theory359/review/runtime/'):continue
  if '__pycache__'in s:continue
  paths.add(s)
for p in paths:pins[p]=pin(p)
# Selected external sources remain readonly and are physically version pinned.
for row in json.loads((R/'campaign-code/theory359/corpus/selected-source-pins.json').read_text())['sources']:
 assert pin(row['path'])['sha256']==row['sha256'];pins[row['path']]=pin(row['path'])
for row in pins.values():assert pin(row['path'])['sha256']==row['sha256'],row['path']
service=pin('apoly/theory359_services.py');assert "DEPENDENCY_SHA='PENDING'"in(R/service['path']).read_text()
manifest={'schema':'Theory359ReviewedDependencies-v1','pins':sorted(pins.values(),key=lambda r:r['path']),'parent_manifest':pin('theory358-runtime-dependencies.json'),'reviewed_unactivated_service':service,'root_review':pin('theory359-main-integration.md'),'late_review':pin('theory359-final-integration.md'),'independent_draft_review':pin('campaign-code/theory359/review/integration/inactive-probe-receipt.json'),'authority':'actual supplied literal native constructions; written/source/global authority separately guarded','automatic_promotions':0}
p=R/'theory359-runtime-dependencies.json';assert not p.exists();p.write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
print('FROZEN',len(pins),'physicalpins; service',service['sha256'],'manifest',pin(str(p.relative_to(R)))['sha256'])
