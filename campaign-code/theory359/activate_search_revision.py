"""Root activates only the independently reviewed append-only metadata revision."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[2]
def pin(p):return {'path':p,'sha256':sha256((R/p).read_bytes()).hexdigest()}
review='campaign-code/theory359/review/final-integrity/v2-boundary-receipt-v2.json'
backend='apoly/theory359_live_search_current_v2.py'
assert pin(backend)['sha256']=='650be6773ebe5efe436fa46fe113b754c4e5469295f8f430cf38a791b692b300'
paths=['theory359-runtime-dependencies.json','apoly/theory359_services.py','apoly/theory359_adjudication_v2.py','apoly/theory359_search_v2.py','adjudication/theory359/manifest-v2.json','adjudication/theory359/records-v2.jsonl','adjudication/theory359/goal-reference-delta-v2.jsonl','theory359-receiver-scope-clarification.json','theory359-scope-publication.json','theory359-mechanism-contracts-v2.json','theory359-canonical-trajectories-v2.json','theory359-search-current-v2.json','theory359-search-manual-v2.md','campaign-code/theory359/runtime-profiles-v2.json',review,'campaign-code/theory359/review/final-integrity/v2-boundary-manifest.json']
paths += [str(p.relative_to(R))for p in (R/'atlas-deltas/theory359-scope/atlas').glob('*')if p.is_file()]
paths += [str(p.relative_to(R))for p in (R/'search-examples').glob('t359-*-goal-v2.json')]
manifest={'schema':'Theory359SearchRevisionDependencies-v1','pins':[pin(p)for p in sorted(set(paths))],'reviewed_unactivated_backend':pin(backend),'independent_boundary_review':pin(review),'automatic_promotions':0,'native_math_or_service_guards_changed':False}
p=R/'theory359-search-revision-dependencies.json';assert not p.exists();p.write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n');h=sha256(p.read_bytes()).hexdigest()
p=R/backend;s=p.read_text();assignment="\nEXTENSION_SHA='PENDING'\n";assert s.count(assignment)==1;p.write_text(s.replace(assignment,"\nEXTENSION_SHA='"+h+"'\n",1))
(R/'search-current.json').write_bytes((R/'theory359-search-current-v2.json').read_bytes());(R/'search-manual.md').write_bytes((R/'theory359-search-manual-v2.md').read_bytes())
(R/'theory359-search-revision-activation.json').write_text(json.dumps({'schema':'Theory359SearchRevisionActivation-v1','adjudicated_by':'root','automatic_promotions':0,'extension_manifest':pin('theory359-search-revision-dependencies.json'),'original_activation':pin('theory359-activation.json'),'only_backend_extension_assignment_changed':True,'independent_review':pin(review),'native_service_unchanged':True},indent=2,sort_keys=True)+'\n')
print('ACTIVATEDv2',h,len(manifest['pins']),'directrevisionpins')
