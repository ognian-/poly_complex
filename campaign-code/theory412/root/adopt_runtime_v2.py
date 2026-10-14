"""Root adoption of exact freshly reviewed detached contracts and evidence roles."""
import hashlib
import json
from pathlib import Path

R=Path(__file__).resolve().parents[3]
D='campaign-code/theory412/'
H=D+'root/'

def read(p): return json.loads((R/p).read_text())
def pin(p):
    p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
    b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    f=R/p
    assert not f.exists() or f.read_bytes()==b, 'Frozen '+p
    f.write_bytes(b)

mappath=D+'review-runtime/publication-role-map-v2.json'
mapping=read(mappath)
assert mapping['status']=='PASS' and mapping['automatic_promotions']==0
roles=mapping['roles']
for p in roles.values(): assert pin(p['path'])==p
proposal=roles['reviewed_contracts']
p=read(proposal['path'])
assert p['root_adjudicated'] is False and p['root_admission_pending'] is True
assert p['mathematics_changed'] is False and len(p['services'])==3
j=dict(p,schema='Theory412CandidateServiceContracts-v1',root_adjudicated=True,
    adjudicated_by='root',root_admission_pending=True,selection_input=proposal,
    decision='Adopt the three exact reviewed bounded detached contracts. Final registry admission and actual public invocation remain separate closure steps; no native or automatic promotion.')
freeze(H+'candidate-service-contracts-v1.json',j)
roles=dict(roles,root_contracts=pin(H+'candidate-service-contracts-v1.json'))
j=dict(schema='Theory412PublicationEvidenceAdoption-v1',root_adjudicated=True,
    adjudicated_by='root',automatic_promotions=0,arithmetic_or_execution_changed=False,
    new_mathematical_authority=False,roles=roles,
    implementation=pin(D+'publication-prep/publication_evidence_v1.py'),
    independent_review=pin(D+'review-runtime/advisory-review-v1.json'),
    qualification=mapping['qualification'],
    reason='Adopt the exact independently reviewed operative runtime roles and three bounded contracts. Earlier metadata revisions remain preserved; current target sorts, dependencies and authority flags govern publication. Mathematical receiver-local decisions remain separate.')
j['previous_revision']=pin(H+'publication-evidence-adoption-v1.json')
j['compatibility_reason']='The original native evidence remains sealed; explicit v2 schema and four receipt aliases satisfy the unchanged strict publication bridge. No execution or mathematical claim is changed.'
freeze(H+'publication-evidence-adoption-v2.json',j)
print('Adopted exact reviewed roles and three bounded service contracts')
