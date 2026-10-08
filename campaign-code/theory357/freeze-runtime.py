"""Root dependency freeze and sole-literal activation after independent review."""
from pathlib import Path
from hashlib import sha256
import json
import theory357_policy as policy
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
service=R/'apoly/theory357_services.py';draft=service.read_text();assert draft.splitlines().count("DEPENDENCY_SHA = 'PENDING'")==1
pins=policy.pins()
paths=[str(p.relative_to(R)) for p in (R/'apoly').glob('theory357*.py') if p!=service]
paths += ['apoly/autonomous_runtime.py','apoly/autonomous_campaign_publication.py','theory357-main-integration.md','theory357-baseline.json','theory357-publication-spec.json','theory357-publication.json','theory357-search-current.json','theory357-search-manual.md','theory357-geometric-adjudication.md','theory357-analytic-adjudication.md','theory357-poly-adjudication.md','theory357-computation-adjudication.md','theory357-primitive-cm-adjudication.md','theory357-discovery-followups.md','adjudication/theory357/manifest.json','adjudication/theory357/records.jsonl','theory357-coordinate-delta.json','theory357-coordinate-delta.jsonl','halo-deltas/theory357/manifest.json','theory357-conditioned-halo.json','theory357-policy-lane.json','campaign-code/theory357/lean-receipt.json','env-lean/EnvLean/Theory357.lean']
paths += [str(p.relative_to(R)) for p in (R/'atlas-deltas/theory357').rglob('*') if p.is_file()]
paths += [str(p.relative_to(R)) for p in (R/'search-examples').glob('t357-*.json')]
# All actual receiver inputs and mathematical derivations, not mutable current
# pointers or an aggregate ledger that later campaigns necessarily append to.
for part in ('geometry','poly-work2','computation','primitive-cm','root-followup','gamma','mechanisms','blind','questions','conditioned','trajectory'):
 paths += [str(p.relative_to(R)) for p in (R/'campaign-code/theory357'/part).rglob('*') if p.is_file() and '__pycache__' not in p.parts]
for name in ('geometry-review.json','geometry-review.md','gamma-review.json','gamma-review.md','poly-review.json','poly-review.md','computation-review.json','computation-review.md','runtime-followup-proof-review.json','runtime-followup-proof-review.md'):
 paths.append('campaign-code/theory357/review/'+name)
registry=json.loads((R/'adjudication/theory357/manifest.json').read_text());paths+=[r['path'] for r in registry['pins']]
for path in set(paths):
 ref=pin(path)
 if path in pins:assert pins[path]==ref['sha256'],path
 pins[path]=ref['sha256']
p=dict(schema='Theory357ReviewedRuntimeDependencies-v1',automatic_promotions=0,reviewed_unactivated_service=pin('apoly/theory357_services.py'),pins=[dict(path=k,sha256=v) for k,v in sorted(pins.items())],authority='root-reviewed literal scoped constructors; independent proof and finite computation distinguished',historical_policy='explicit physical snapshot in theory357_policy; all old mathematical pins retained',coordinate_correction=pin('campaign-code/theory357/computation/coordinate-correction.json'),root_review=pin('theory357-main-integration.md'))
raw=json.dumps(p,sort_keys=True,indent=2)+'\n';(R/'theory357-runtime-dependencies.json').write_text(raw);activation=sha256(raw.encode()).hexdigest();service.write_text(draft.replace("DEPENDENCY_SHA = 'PENDING'","DEPENDENCY_SHA = '"+activation+"'",1));print('activated',activation,'physical pins',len(pins))
