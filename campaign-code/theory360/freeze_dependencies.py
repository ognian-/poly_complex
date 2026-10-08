"""Physical immutable mathematical/runtime freeze; activation follows draft review."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest())
pins={r['path']:r for name in ['theory359-runtime-dependencies.json','theory359-search-revision-dependencies.json'] for r in read(name)['pins']}
paths=set()
for pattern in ['apoly/theory360*.py','tests/test_theory360*.py','theory360*.md','theory360*.json','theory360*.jsonl','atlas-deltas/theory360/**/*','adjudication/theory360/*','search-examples/t360*.json','evidence/Theory360-work-*.json','work-416[89][0-9].md','campaign-code/theory360/**/*','env-lean/EnvLean/Theory360.lean']:
 for p in R.glob(pattern):
  if not p.is_file()or '__pycache__' in p.parts:continue
  rel=str(p.relative_to(R))
  if rel in ['apoly/theory360_services.py','theory360-runtime-dependencies.json']or rel.startswith('campaign-code/theory360/review/runtime/')or rel.startswith('campaign-code/theory360/review/scope/'):continue
  paths.add(rel)
# All62 physical paths: historical identity aliases and freshpassages coexist.
for src in read('theory360-source-context-manifest-v2.json')['sources']:
 r=src['physical_source'];assert pin(r['path'])['sha256']==r['sha256'];paths.add(r['path'])
for p in paths:pins[p]=pin(p)
for r in pins.values():assert pin(r['path'])['sha256']==r['sha256'],r['path']
for p in ['search-current.json','search-manual.md','research-frontier-current.json','discovery-frontier/commitments-v1.jsonl','global-relation-complex-roadmap.md']:assert p not in pins
service=pin('apoly/theory360_services.py');assert "DEPENDENCY_SHA='PENDING'"in(R/service['path']).read_text()
m=dict(schema='Theory360ReviewedDependencies-v1',pins=sorted(pins.values(),key=lambda r:r['path']),parent_manifests=[pin(p)for p in ['theory359-runtime-dependencies.json','theory359-search-revision-dependencies.json']],reviewed_unactivated_service=service,root_review=pin('theory360-main-integration.md'),root_adjudication=pin('theory360-commitment-adjudication-v3.json'),independent_mathematical_reviews=[pin(p)for p in ['campaign-code/theory360/review/periods/manifest-v1.json','campaign-code/theory360/review/periods/weight-deck/manifest-v1.json','campaign-code/theory360/review/root-math/freeze-manifest.json','campaign-code/theory360/review/group-source/manifest.json']],activation_boundary='PhysicalPENDING rejects; root mayreplace soledeclared digest literal only afterfresh independentdraft runtime review. Activationreceipt will pin thismanifest and thatreview without changing the frozenmath.',authority='actualsupplied literalreceivers; written/sourceanalytic/geometry/fullparent authority separate',automatic_promotions=0)
p=R/'theory360-runtime-dependencies.json';assert not p.exists();p.write_text(json.dumps(m,indent=2,sort_keys=True)+'\n');print('FROZEN',len(pins),'immutablepins;',pin(str(p.relative_to(R)))['sha256'])
