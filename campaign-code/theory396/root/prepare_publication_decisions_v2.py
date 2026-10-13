"""Final explicit current guard, continuity and service-display decisions."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory396/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
j=read(H+'publication-decisions-v1.json');sel=read(H+'selected-records-input-v4.json');by={r['id']:r for r in sel['records']}
for c in j['coordinates']:
 r=by[c[1]];c[2]=dict(current_scoped_statement=r['statement'],remaining_operand=r['remaining_operand'],guards=r['guards'])
j['reviews'].append(pin(D+'admission-review/advisory-packet-v2.json'))
for row in j['effort_rows']:
 if row['work']=='Complete continuity and invariant geometric-domain comparison':row['evidence']=pin(D+'continuity-review/advisory-packet-v2.json')
j['effort_rows'].append(dict(work='Independent final admission/current-guard and continuity review',total=8,protected=0,evidence=pin(D+'admission-review/advisory-packet-v2.json')))
j['checked_service_publication_metadata']=dict(inherited_services=192,new_services=3,previous_registry=pin('atlas-deltas/theory395/checked-source-services-v1.json'),root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES')
authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
j['checked_service_authorities']={sid:authority for sid in ['t396-actual-af-expectations','t396-concurrent-signed-bar','t396-shifted-af-zeta']}
j['continuity_authority']=pin(H+'continuity-authority-v2.md')
j.update(schema='Theory396RootPublicationDecisions-v2',previous_revision=pin(H+'publication-decisions-v1.json'),current_selection=pin(H+'selected-records-input-v4.json'),current_guard_adjudication=pin(H+'current-guard-adjudication-v1.md'))
p=R/H/'publication-decisions-v2.json';b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print('Final decisions:74 scoped records,195 checked services,23 supplements;93/336 protected estimated effort.')
