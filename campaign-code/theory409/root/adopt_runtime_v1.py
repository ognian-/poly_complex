"""Root adopts exactly reviewed service definitions and immutable evidence roles."""
import json,hashlib,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory409/';H=D+'root/'
def read(p):
 import gzip
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
proposal=D+'review-runtime/candidate-service-contract-proposals-v1.json';q=read(proposal)
assert q['root_adjudicated']is False and q['root_admission_pending']is True and q['mathematics_changed']is False and len(q['services'])==4
j=dict(q,schema='Theory409CandidateServiceContracts-v1',root_adjudicated=True,adjudicated_by='root',selection_input=pin(proposal),root_admission_pending=True,mathematics_changed=False)
freeze(H+'candidate-service-contracts-v1.json',j)
roles={
 'runtime':D+'review-runtime/review-v2.json',
 'reviewed_contracts':proposal,
 'root_contracts':H+'candidate-service-contracts-v1.json',
 'native':D+'review-runtime/native-api-review-v1.json',
 'evaluation':D+'review-runtime/trajectory/evaluation-v2.json',
 'qualification':D+'review-runtime/trajectory/publication-qualification-v2.json',
 'scope':D+'review-runtime/trajectory/scope-qualification-v2.json',
 'model_card':D+'review-runtime/trajectory/model-card-v2.json',
 'canonical':D+'review-runtime/trajectory/canonical-trajectories-v2.json.gz'}
a=dict(schema='Theory409PublicationEvidenceAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,arithmetic_or_execution_changed=False,new_mathematical_authority=False,roles={k:pin(p)for k,p in roles.items()},implementation=pin(D+'publication-prep/publication_evidence_v1.py'),qualification=pin(D+'review-runtime/immutable-snapshot-alias-qualification-v1.json'),reason='Adopt exact reviewed v2 immutable-snapshot evidence roles; preserve original receipts. Service fixes were independently executed and proposed before this evidence routing; no new mathematics is inferred here.')
freeze(H+'publication-evidence-adoption-v1.json',a)
sys.path[:0]=[str(R/D/'publication-prep')]
from publication_evidence_v1 import load_adoption,service_contract_bridge,native_bridge,trajectory_publication_view
from campaign_context_v1 import load_capture
ad=load_adoption(read,pin);runtime=read(roles['runtime']);service_contract_bridge(read,pin,ad,runtime,pin(roles['root_contracts']));native_bridge(read,pin,ad,runtime,read(roles['native']),load_capture());t,n,v=trajectory_publication_view(read,pin,ad)
freeze(H+'runtime-evidence-adoption-check-v1.json',dict(status='PASS',automatic_promotions=0,adoption=pin(H+'publication-evidence-adoption-v1.json'),checked_service_count=4,trajectory=v,native=n))
print('PASS exact runtime/service/native/trajectory evidence adoption')
