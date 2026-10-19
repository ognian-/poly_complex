"""Root admits the reviewed internal draft without claiming novelty or acceptance."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
r=json.loads((R/P/'review-math-octic/paper-review-v2.json').read_bytes());assert r['status'].startswith('PASS')
for p in r['accepted_pins']:assert pin(p['path'])==p
v=dict(schema='Theory438RootPaperAdmission-v1',adjudicated_by='root',root_adjudicated=True,status='REVIEWED-INTERNAL-DRAFT',manuscript=pin(P+'paper/manuscript-v2.md'),manifest=pin(P+'paper/draft-manifest-v2.json'),review=pin(P+'review-math-octic/paper-review-v2.json'),mathematical_admission=pin(P+'root/mathematical-admission-v2.json'),scope='Focused octic draft with primitive rank37 integral cycle sector, exact marking, sharp central coefficients and guarded moving descent; K3 companion proofs remain separately linked.',user_accepted=False,submitted=False,novelty_established=False,general_Hodge_claim=False,automatic_promotions=0)
f=R/P/'root/paper-admission-v1.json';b=(json.dumps(v,indent=2)+'\n').encode();assert not f.exists() or f.read_bytes()==b;f.write_bytes(b)
print(v['status'])
