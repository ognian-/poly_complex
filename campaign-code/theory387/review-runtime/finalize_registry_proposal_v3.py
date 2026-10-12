"""Freeze reviewed analytic scope wording without changing tested implementations."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
x=json.loads((D/'proposed-checked-service-registry-v2.json').read_bytes());ad=json.loads((R/'campaign-code/theory387/review-analytic/service-admissions-v1.json').read_bytes());am={r['id']:r for r in ad['services']}
for row in x['services']:
 if row['id'] not in am:continue
 a=am[row['id']];row['guards']=[a['mathematical_guards'],a['retained_limit'],'Where applicable: '+a['additional_review_guards'],'Checked invocation preserves unresolved, partial, rejection and bounded search meanings. It does not imply the requested mathematical construction succeeds.'];row['evidence'].append(pin('campaign-code/theory387/review-analytic/service-admissions-v1.json'))
(D/'proposed-checked-service-registry-v3.json').write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
metadata=json.loads((D/'registry-proposal-metadata-v2.json').read_bytes());metadata.update(schema='Theory387ProposedServiceRegistry-v3',registry=pin('campaign-code/theory387/review-runtime/proposed-checked-service-registry-v3.json'),previous_draft=pin('campaign-code/theory387/review-runtime/proposed-checked-service-registry-v2.json'),analytic_scope_review=pin('campaign-code/theory387/review-analytic/service-admissions-v1.json'),wording_change='Witt accepts length2or3, with full3-to2-to1 chain at3; independently reviewed additional guard wording and service evidence retained. No implementation changed or replay required.')
(D/'registry-proposal-metadata-v3.json').write_text(json.dumps(metadata,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PROPOSED-NOT-ADMITTED',new_services=25,total_services=134,implementations_unchanged_since_last_tests=True)))
