"""Audit newly frozen campaign publications against the per-file size bound."""
from audit_support_v1 import *
import json

paths=set(local(PREFIX).rglob('*'))|set(local('atlas-deltas/theory377').rglob('*'))|set(local('halo-deltas/theory377').rglob('*'))
paths|=set(ROOT.glob('theory377*'))|set(local('planning/after-theory377').rglob('*'))
rows=[dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size) for p in sorted(paths) if p.is_file() and '__pycache__' not in p.parts]
assert rows and all(r['bytes']<100_000_000 for r in rows),('individual-artifact-too-large',[r for r in rows if r['bytes']>=100_000_000])
receipt=save('artifact-size-scan-v1.json',dict(schema='Theory377PublishedArtifactSizeAudit-v1',status='PASS',
    paths=rows,maximum_bytes=max(r['bytes'] for r in rows),individual_limit_exclusive=100_000_000,
    root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(status='PASS',files=len(rows),receipt=receipt)))
