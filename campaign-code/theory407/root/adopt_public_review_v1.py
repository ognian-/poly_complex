"""Adopt the sealed, actual postactivation public review without changing outcomes."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory407/';P=D+'review-publication/public/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def check(p):assert pin(p['path'])=={k:p[k]for k in ('path','bytes','sha256')},p
seal=P+'seal-public-review-v1.json';j=read(P+'review-advisory-v1.json');s=read(seal)
assert j['status']=='PASS' and s['status']=='PASS'
for p in s['files']:check(p)
assert j['current_configuration']==pin('theory407-search-current-v2.json')
assert j['current_manual']==pin('theory407-search-manual-v2.md')
assert j['current_required_qualification_count']==24 and j['literal_fenced_commands']==18
assert len(j['checked_invocations'])==16 and all(r['passed']for r in j['checked_invocations'])
assert j['aliases_equal_published_snapshots']and j['published_manual_and_config_unchanged']
assert read(D+'review-publication/qualification-extension-review-v1.json')['status']=='PASS-ADVISORY'
j.update(root_adjudicated=True,root_adoption_required=False,root_adoption=dict(adjudicated_by='root',automatic_promotions=0,changes=[],mathematical_or_execution_outcomes_changed=False,source_advisory=pin(P+'review-advisory-v1.json'),sealed_public_review=pin(seal),independent_qualification_extension_review=pin(D+'review-publication/qualification-extension-review-v1.json'),review_scope='Exact sealed actual postactivation executions on v2 configuration/manual, all24 mandatory qualifications, full current89 view and published authority boundaries. Partial outputs remain partial; no native edge or full benchmark claim.'))
p=R/H/'public-validation/review-v1.json';b=(json.dumps(j,sort_keys=True,indent=2)+'\n').encode();p.parent.mkdir(exist_ok=True)
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print('Root adopted exact actual public review:',len(j['checked_invocations']),'service cases;',j['literal_fenced_commands'],'literal manual commands')
