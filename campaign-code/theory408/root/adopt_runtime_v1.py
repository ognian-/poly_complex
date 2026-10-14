"""Explicit root adoption of the four independently reviewed runtime contracts."""
import gzip,hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory408/';H=D+'root/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b
 else:f.write_bytes(b)
q=D+'review-runtime/candidate-service-contract-proposals-v1.json';j=read(q)
assert len(j['services'])==4 and read(D+'review-runtime/review-v1.json')['status']=='PASS'
j.update(schema='Theory408CandidateServiceContracts-v1',root_adjudicated=True,root_admission_pending=True,adjudicated_by='root',selection_input=pin(q),mathematics_changed=False)
write(H+'candidate-service-contracts-v1.json',j)
sys.path.insert(0,str(R/D/'publication-prep'));import publication_evidence_v1 as e
a=dict(schema='Theory408PublicationEvidenceAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,arithmetic_or_execution_changed=False,new_mathematical_authority=False,implementation=pin(D+'publication-prep/publication_evidence_v1.py'),roles={k:pin(p)for k,p in e.ROLES.items()},qualification='Exact reviewed evidence routing. Four separately callable construction/checker families. Repeated policies and companion controls are grouped by mathematical family; the exact trajectory counts and limits are in the pinned evaluation/model card. No trained model, native composition or ranking gain. Root mathematical admission is separate.')
write(H+'publication-evidence-adoption-v1.json',a)
ad=e.load_adoption(read,pin);e.service_contract_bridge(read,pin,ad,read(D+'review-runtime/review-v1.json'),pin(H+'candidate-service-contracts-v1.json'));e.trajectory_publication_view(read,pin,ad)
print('Four exact runtime contracts and trajectory evidence adopted')
