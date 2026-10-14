"""Root adopts the three independently reviewed detached service definitions."""
import json, hashlib, sys, gzip
from pathlib import Path
R=Path(__file__).resolve().parents[3]; D='campaign-code/theory410/'; H=D+'root/'
def read(p):
 b=(R/p).read_bytes(); return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2)+'\n').encode(); f=R/p
 if f.exists(): assert f.read_bytes()==b,p
 else: f.write_bytes(b)
rolemap=read(D+'review-runtime/publication-role-map-v1.json')
proposal=rolemap['roles']['reviewed_contracts']['path']; q=read(proposal)
assert q['root_adjudicated'] is False and q['root_admission_pending'] is True and q['mathematics_changed'] is False and len(q['services'])==3
review=D+'review-publication/independent-runtime-review-v1.json'
j=dict(q,schema='Theory410CandidateServiceContracts-v1',root_adjudicated=True,adjudicated_by='root',selection_input=pin(proposal),root_admission_pending=True,mathematics_changed=False,independent_review=pin(review),mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'))
freeze(H+'candidate-service-contracts-v1.json',j)
roles={k:v['path'] for k,v in rolemap['roles'].items()}; roles['root_contracts']=H+'candidate-service-contracts-v1.json'
a=dict(schema='Theory410PublicationEvidenceAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,arithmetic_or_execution_changed=False,new_mathematical_authority=False,roles={k:pin(p) for k,p in roles.items()},implementation=pin(D+'publication-prep/publication_evidence_v1.py'),qualification=pin(D+'review-runtime/compatibility-routing-qualification-v1.json'),independent_review=pin(review),reason='Adopt exact independently reviewed runtime evidence through eight reversible compatibility views and the root contract decision. Three literal bounded services only; no native promotion or atomic transitive-read claim.')
freeze(H+'publication-evidence-adoption-v1.json',a)
sys.path[:0]=[str(R/D/'publication-prep')]
from publication_evidence_v1 import load_adoption,service_contract_bridge,native_bridge,trajectory_publication_view
from campaign_context_v1 import load_capture
ad=load_adoption(read,pin); runtime=read(roles['runtime'])
service_contract_bridge(read,pin,ad,runtime,pin(roles['root_contracts']))
native_bridge(read,pin,ad,runtime,read(roles['native']),load_capture())
t,n,v=trajectory_publication_view(read,pin,ad)
freeze(H+'runtime-evidence-adoption-check-v1.json',dict(status='PASS',automatic_promotions=0,adoption=pin(H+'publication-evidence-adoption-v1.json'),checked_service_count=3,trajectory=v,native=n))
print('PASS exact three-service runtime/native/trajectory evidence adoption')
