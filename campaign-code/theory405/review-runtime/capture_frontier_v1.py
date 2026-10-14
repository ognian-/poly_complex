from support_v1 import *
from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
start=time.monotonic();cfg=json.loads((R/CFG).read_bytes());o=QualifiedReviewedFrontier(cfg)
rows=[o.current_view(x)for x in o._records]
q=o.query('Cayley Menger Work2 cubical cup products',4)
save('runtime-frontier/literal-public-query-v1.json',q)
rawsave('runtime-frontier/current-qualified-rows-v1.json.gz',gzip.compress(canonical(rows),mtime=0))
pins=[pin(CFG),pin('apoly/reviewed_frontier_qualified.py'),o._manifest_ref,*o._pins]
unique={p['path']:p for p in pins}
need(all(unique[p['path']]==p for p in pins),'Conflicting closure pins')
save('runtime-frontier/qualified-dependency-closure-v1.json',dict(schema='Theory405QualifiedDeclaredClosure-v1',scope='Complete dependency closure read and verified by QualifiedReviewedFrontier, including configuration, implementation, operator dependencies, manifest, admissions, records, qualifications and every declared record/qualification evidence pin. This does not recursively execute all evidence generators or assert closure of an arbitrary program.',dependencies=[unique[k]for k in sorted(unique)],files=len(unique),total_bytes=sum(p['bytes']for p in unique.values()),external_environment='CPython and standard library are assumed; repository application code is pinned.',automatic_promotions=0))
o.verify();o.close();print('CAPTURED',len(rows),len(unique),sum(p['bytes']for p in unique.values()),'seconds',time.monotonic()-start,flush=True)
