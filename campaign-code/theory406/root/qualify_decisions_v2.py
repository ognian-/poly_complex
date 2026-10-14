"""Adopt the exact reviewed count schema and canonical callable authority text."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];H='campaign-code/theory406/root/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
p=H+'publication-decisions-v1.json';d=json.loads((R/p).read_text())
d['previous_revision']=pin(p)
d['local_binding_independent_review']=pin('campaign-code/theory406/review-publication/local-binding-review-v3.json')
authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
d['checked_service_authorities']={k:authority for k in d['checked_service_authorities']}
d['revision_qualification']='Exact serializer authority wording and explicit positive local-binding review revision only; selected mathematics, services, guards, partial-output semantics, continuity and counts unchanged.'
b=(json.dumps(d,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();out=R/H/'publication-decisions-v2.json'
if out.exists():assert out.read_bytes()==b
else:out.write_bytes(b)
print('Root decisionv2: exact compatible authority and review schema')
