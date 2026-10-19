"""Root additive policy configuration: reviewed provenance corrections only."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,v):
 raw=(json.dumps(v,indent=2,sort_keys=True)+'\n').encode();f=R/p
 assert not f.exists() or f.read_bytes()==raw
 f.write_bytes(raw)
c=json.loads((R/'theory438-search-policy-v1.json').read_bytes())
h=pin('campaign-code/theory438/policy-migration/prepare_indexed_view_v2.py')
assert h['sha256']=='42f23fbbba61d00f44838716762c9edc1d323ccc638fc7aceb5f175cd399c707'
c['policy_bound_native_search']['preparation_helper']=h
c['policy_bound_native_search']['prepare']=c['policy_bound_native_search']['prepare'].replace('prepare_indexed_view_v1.py','prepare_indexed_view_v2.py').replace('theory438-search-policy-v1.json','theory438-search-policy-v2.json')
m=c['theory438_policy_migration']
m.update(public_final_verification_pending=False,final_policy_runtime_review=pin('campaign-code/theory438/review-runtime/final-policy-review-v1.json'),preparation_metadata_review=pin('campaign-code/theory438/review-runtime/indexed-view-helper-engineering-v2.json'),final_mathematical_configuration_verification_pending=True)
save('theory438-search-policy-v2.json',c)
save('campaign-code/theory438/root/policy-metadata-admission-v2.json',dict(schema='Theory438PolicyMetadataAdmission-v2',root_adjudicated=True,adjudicated_by='root',prior=pin('theory438-search-policy-v1.json'),configuration=pin('theory438-search-policy-v2.json'),preparation_helper=h,decision='Only prepare recipe/helper and migration metadata changed. Root reviewed literal v1-v2 diff: remove inherited private-review marker and refresh immediate source configuration hash. All native/admission/engine mathematical contracts remain exact.',automatic_promotions=0))
print(json.dumps(pin('theory438-search-policy-v2.json')))
