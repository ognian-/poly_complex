"""Root's explicit installation/adoption of independently reviewed current runtime evidence."""
from pathlib import Path
from hashlib import sha256
import json,sys
D=Path('campaign-code/theory422');H=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=H/n;b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
review=D/'review-runtime/advisory-review-v1.json';r=json.loads(review.read_text());assert r['status']=='PASS-ADVISORY'and r['independent_of_primary']and not r['root_adjudicated']
rows=[]
for source,dest in [('runtime/proposed_publication_evidence_v5.py','publication-prep/publication_evidence_v2.py'),('runtime/proposed_trajectory_schema_v2.py','publication-prep/trajectory_schema_v1.py')]:
 p=D/source;q=D/dest;old=pin(q);q.write_bytes(p.read_bytes());rows.append(dict(previous_installed=old,reviewed_proposal=pin(p),installed=pin(q)))
save('runtime-helper-adoption-v1.json',dict(schema='Theory422RootRuntimeHelperAdoption-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,independent_review=pin(review),repaired_handoff=pin(D/'runtime/adapter-handoff-v2.json'),implementations=rows,scope='Exact current422 role adapters; historical raw trajectory files and old actual executions remain immutable. No native or default-ranking change.'))
rolepath=D/'runtime/publication-role-map-v3.json';roles=json.loads(rolepath.read_text())['roles'];proposal=json.loads(Path(roles['reviewed_contracts']['path']).read_text())
contract=dict(proposal,adjudicated_by='root',root_adjudicated=True,root_admission_pending=True,root_adoption_required=False,mathematics_changed=False,selection_input=roles['reviewed_contracts'],independent_review=pin(review))
cp=save('candidate-service-contracts-v1.json',contract)
evidence=dict(schema='Theory422PublicationEvidenceAdoption-v1',adjudicated_by='root',root_adjudicated=True,root_adoption_required=False,automatic_promotions=0,arithmetic_or_execution_changed=False,new_mathematical_authority=False,roles=dict(roles,root_contracts=cp),role_owners={k:v['path'].split('/')[2]for k,v in dict(roles,root_contracts=cp).items()},runtime_role_map=pin(rolepath),independent_runtime_review=pin(review),implementation=pin(D/'publication-prep/publication_evidence_v2.py'),native_boundary='No new native addition. Current repaired wrapperv2 is tested44 times; the30 exact old trajectory episodes remain historical wrapperv1 observations. Publication views are not execution receipts. Actual postactivation public execution remains required.')
ep=save('publication-evidence-adoption-v1.json',evidence)
sys.path.insert(0,str(D/'publication-prep'))
from publication_evidence_v2 import load_adoption,runtime_publication_view,service_contract_bridge,trajectory_publication_view
read=lambda p:json.loads(Path(p).read_text());a=load_adoption(read,pin);v=runtime_publication_view(read,pin,a);service_contract_bridge(read,pin,a,v,cp);t,n,c=trajectory_publication_view(read,pin,a)
save('runtime-evidence-adoption-validation-v1.json',dict(status='PASS',automatic_promotions=0,adoption=ep,runtime=v,trajectory_checks=c,authority='Root adoption of exact reviewed evidence only; public registry installation and actual public execution remain separate.'))
print(json.dumps(dict(status='PASS',evidence=ep,services=v['total_services'],trajectory=c)))
