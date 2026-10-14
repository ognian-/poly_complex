"""Validate exact metadata-qualified evidence in memory before root serialization."""
import gzip,hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory408/';H=D+'root/'
def encode(j):return(json.dumps(j,sort_keys=True,indent=2)+'\n').encode()
planned={}
def raw(p):return planned[p] if p in planned else (R/p).read_bytes()
def read(p):
 b=raw(p);return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=raw(p);return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
old=H+'publication-evidence-adoption-v1.json';archive=H+'publication-evidence-adoption-failed-precheck-v1.json'
if not(R/archive).exists():
 b=(R/old).read_bytes();(R/archive).write_bytes(b)
q=D+'review-runtime/candidate-service-contract-proposals-v2.json';j=read(q)
assert len(j['services'])==4 and read(D+'review-runtime/review-v2.json')['status']=='PASS'
j.update(schema='Theory408CandidateServiceContracts-v1',root_adjudicated=True,root_admission_pending=True,adjudicated_by='root',selection_input=pin(q),mathematics_changed=False,previous_root_draft=pin(H+'candidate-service-contracts-v1.json'))
cp=H+'candidate-service-contracts-v2.json';planned[cp]=encode(j)
sys.path.insert(0,str(R/D/'publication-prep'));import publication_evidence_v1 as e
roles=dict(e.ROLES);roles.update(runtime=D+'review-runtime/review-v2.json',reviewed_contracts=q,root_contracts=cp)
a=dict(schema='Theory408PublicationEvidenceAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,arithmetic_or_execution_changed=False,new_mathematical_authority=False,implementation=pin(D+'publication-prep/publication_evidence_v1.py'),roles={k:pin(p)for k,p in roles.items()},previous_failed_unpublished_precheck=pin(archive),metadata_repair=pin(D+'review-runtime/metadata-repair-validation-v1.json'),qualification='Exact v2 metadata-qualified runtime/proposal files retain all four service contracts and successful execution outcomes. Prior root precheck wrote an unpublished draft before detecting a missing mathematics_changed:false declaration; its complete bytes are preserved. Current adoption was checked in memory before replacing that unreferenced draft. No published evidence or mathematical result changed.')
planned[old]=encode(a)
ad=e.load_adoption(read,pin);e.service_contract_bridge(read,pin,ad,read(roles['runtime']),pin(cp));e.trajectory_publication_view(read,pin,ad)
for p,b in planned.items():
 f=R/p
 if f.exists() and f.read_bytes()!=b:assert p==old and f.read_bytes()==(R/archive).read_bytes(),'Unexpected immutable file change'
 f.write_bytes(b)
print('PASS: exact metadata-qualified runtime and all trajectory roles validated and adopted')
