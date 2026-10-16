"""Exact reviewed runtime payload proposals; root alone adopts authoritative copies."""
from pathlib import Path
from hashlib import sha256
import json,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());D='campaign-code/theory424/';P=D+'publication-engineering/'
sys.path.insert(0,str(R/D/'publication-prep'))
from publication_evidence_v2 import load_adoption,runtime_publication_view,service_contract_bridge,ADOPTION

def encode(x):return(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def proposed_pin(p,x):
 b=encode(x);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def wrapper(name,dest,payload):
 value=dict(schema='Theory424ExactRootPayloadProposal-v1',status='ADVISORY-ROOT-ADOPTION-REQUIRED',root_adjudicated=False,automatic_promotions=0,intended_root_destination=dest,expected_root_payload=proposed_pin(dest,payload),proposed_root_payload=payload,mathematical_execution_credit=0,source_execution_credit=0)
 p=P+name;raw=encode(value);target=R/p;assert not target.exists()or target.read_bytes()==raw;target.write_bytes(raw);return pin(p)
map_path=D+'runtime/publication-role-map-v1.json';mapping=read(map_path);proposal=read(mapping['roles']['reviewed_contracts']['path']);contract_path=D+'root/candidate-service-contracts-v1.json'
contracts=dict(proposal,root_adjudicated=True,root_admission_pending=True,mathematics_changed=False,selection_input=mapping['roles']['reviewed_contracts'])
contract_ref=proposed_pin(contract_path,contracts)
roles=dict(mapping['roles'],root_contracts=contract_ref)
adoption=dict(schema='Theory424PublicationEvidenceAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,arithmetic_or_execution_changed=False,new_mathematical_authority=False,roles=roles,role_owners={k:r['path'][len(D):].split('/')[0]for k,r in roles.items()},runtime_role_map=pin(map_path),independent_runtime_review=pin(D+'review-runtime/advisory-review-v1.json'),implementation=pin(D+'publication-prep/publication_evidence_v2.py'),runtime_validator=pin(D+'runtime/publication_validation_v1.py'),authority='Root exact adoption of reviewed current routing and the exact current guarded checked-service contracts; publication and registry activation remain separate. No native rule, broad parent closure or learned policy is admitted.')
adoption_ref=proposed_pin(ADOPTION,adoption)
def vr(p):return contracts if p==contract_path else adoption if p==ADOPTION else read(p)
def vp(p):return contract_ref if p==contract_path else adoption_ref if p==ADOPTION else pin(p)
a=load_adoption(vr,vp);runtime=runtime_publication_view(vr,vp,a);bridge=service_contract_bridge(vr,vp,a,runtime,contract_ref)
print(json.dumps(dict(status='PASS-VIRTUAL-ROOT-ADOPTION',contracts=wrapper('candidate-service-contracts-proposal-v1.json',contract_path,contracts),evidence_adoption=wrapper('publication-evidence-adoption-proposal-v1.json',ADOPTION,adoption),runtime_total=runtime['total_services'],exact_services_preserved=bridge['exact_services_preserved'],authoritative_writes=0),indent=2))
