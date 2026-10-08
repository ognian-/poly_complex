"""Root activation after frozen independent draft review; no mathematical promotion."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
def hashfile(p):return sha256((R/p).read_bytes()).hexdigest()
old=json.loads((R/'theory357-runtime-dependencies.json').read_text())
pins={r['path']:r['sha256'] for r in old['pins']}
paths=['theory357-runtime-dependencies.json','apoly/theory357_services.py','apoly/theory357_interfaces.py','apoly/theory357_policy.py',
 'apoly/theory358_interfaces.py','apoly/theory358_live_search_current.py','apoly/theory358_search.py','apoly/theory358_adjudication.py','apoly/theory358_mechanisms.py',
 'theory358-search-manual.md','theory358-search-current.json','theory358-addendum-main-integration.md','campaign-code/theory358/run-python.sh']
paths += list(json.loads((R/'adjudication/theory358/manifest.json').read_text())['records'].values()) if False else []
for folder in ['campaign-code/theory358/search','campaign-code/theory358/forcing','campaign-code/theory358/gamma-sparse','campaign-code/theory358/geometry','campaign-code/theory358/periods','atlas-deltas/theory358','atlas-deltas/theory358-addendum','adjudication/theory358']:
 paths += [str(p.relative_to(R))for p in (R/folder).rglob('*')if p.is_file() and '__pycache__'not in str(p)]
paths += [str(p.relative_to(R))for p in (R/'search-examples').glob('t358-*.json')]
paths += [str(p.relative_to(R))for p in R.glob('theory358-*.md') if p.name!='theory358-synthesis.md']
paths += [str(p.relative_to(R))for p in R.glob('theory358*coordinate*.json*')]
paths += [str(p.relative_to(R))for p in R.glob('theory358*publication*.json')]
paths += ['apoly/theory358_'+s+'.py'for s in ['phase','flow','geometry','forcing','thorin','periods']]
paths += ['campaign-code/theory358/frontier-sources/'+s for s in ['surprise-supplement-freeze.json','surprise-dimension-supplement-freeze.json','all62-surprise-reassessment.json','local-moment-carrier-proof.md','local-moment-dimension-supplement.md']]
paths += ['campaign-code/theory358/review/runtime-routing-review.json','campaign-code/theory358/review/final-integration-freeze.json','campaign-code/theory358/review/final-integration-snapshot-theory358_services.py']
for p in sorted(set(paths)):
 h=hashfile(p)
 if p in pins:assert pins[p]==h, 'conflicting historical dependency '+p
 pins[p]=h
for p,h in pins.items():assert hashfile(p)==h,'changed physical dependency '+p
service=R/'apoly/theory358_services.py';draft=service.read_text();expected=hashfile('campaign-code/theory358/review/final-integration-snapshot-theory358_services.py')
assert sha256(draft.encode()).hexdigest()==expected and draft.splitlines().count("DEPENDENCY_SHA = 'PENDING'")==1
manifest=dict(schema='Theory358ReviewedDependencies-v1',pins=[dict(path=p,sha256=h)for p,h in sorted(pins.items())],reviewed_unactivated_service=dict(path='apoly/theory358_services.py',sha256=expected),root_review=dict(path='theory358-main-integration.md',sha256=hashfile('theory358-main-integration.md')),late_review=dict(path='theory358-addendum-main-integration.md',sha256=hashfile('theory358-addendum-main-integration.md')),authority='actual declared literal native constructors; written/sourcepremised/benchmark authority remains scoped',automatic_promotions=0)
p=R/'theory358-runtime-dependencies.json';assert not p.exists();p.write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n');h=hashfile(p.name)
service.write_text(draft.replace("DEPENDENCY_SHA = 'PENDING'", "DEPENDENCY_SHA = '"+h+"'",1))
print('rootactivated',h,'physicalpins',len(pins))
