"""Exact published-service comparison allowing only explicitly adopted authority.

No execution, registration, inferred fields, or mutation is performed here.
"""
from pathlib import Path
from hashlib import sha256
import json
DECISIONS='campaign-code/theory409/root/publication-decisions-v2.json'
def need(ok,message):
 if not ok:raise ValueError(message)
def pin(root,p):
 path=Path(root)/p;b=path.read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read_checked(root,ref):
 need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact root decision pin required')
 need(pin(root,ref['path'])==ref,'Changed root publication metadata: '+ref['path'])
 return json.loads((Path(root)/ref['path']).read_bytes())
def compare_services(actual,inherited,proposals,authorities):
 need(len(inherited)==237 and actual[:237]==inherited,'Inherited237 service objects changed')
 ids=[r['id']for r in proposals]
 need(len(ids)==4 and len(set(ids))==4 and type(authorities)is dict and set(authorities)==set(ids),'Exact four root service authority decisions required')
 need(all(type(authorities[sid])is str and authorities[sid].strip()for sid in ids),'Nonempty literal root authority required')
 expected=[dict(row,authority=authorities[row['id']])for row in proposals]
 need(actual[237:]==expected,'Published new service differs outside exact root authority decision')
 return dict(inherited237_exact_prefix=True,new_service_count=4,only_root_decided_authority_field_added_or_replaced=True,all_other_reviewed_fields_exact=True)
def verified_publication_contracts(root,registry,inherited,proposal):
 root=Path(root);contract=json.loads((root/'campaign-code/theory409/root/publication-contract-v1.json').read_bytes());ref=contract['root_publication_decisions']
 need(ref['path']==DECISIONS,'Expected explicit final409 publication decisionsv2')
 decisions=read_checked(root,ref)
 need(decisions.get('root_adjudicated')is True and decisions.get('adjudicated_by')=='root'and type(decisions.get('automatic_promotions'))is int and decisions['automatic_promotions']==0,'Root service metadata authority missing')
 candidate_ref=decisions['candidate_service_contracts'];candidate=read_checked(root,candidate_ref)
 proposal_ref=pin(root,'campaign-code/theory409/review-runtime/candidate-service-contract-proposals-v1.json')
 need(candidate.get('root_adjudicated')is True and candidate['selection_input']==proposal_ref and candidate['services']==proposal['services'],'Root contract does not adopt exact reviewed services')
 result=compare_services(registry['services'],inherited['services'],proposal['services'],decisions['checked_service_authorities'])
 return dict(result,root_publication_decisions=ref,root_candidate_service_contracts=candidate_ref,reviewed_proposals=proposal_ref,automatic_promotions=0,mathematical_or_execution_fields_changed=False)
