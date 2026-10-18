"""Validate final-scope routing without running actual campaign preflight."""
import ast
from pathlib import Path
import check_v4 as c
import json
source=Path(c.__file__).read_text();ast.parse(source)
checks=[]
def check(name,value):c.require(value,name);checks.append(dict(case=name,passed=True))
check('preflight no longer reads the stale assembly observation','preclosure_observation'not in source and 'assembly['not in source)
check('preflight uses exact closed scope and counts',"scope_inputs(s, final_scope_pin)"in source and "counts = scope_counts(scope)"in source and "actual_final_predecessor_scope=final_scope_pin"in source)
check('preflight synthetic flags derive authorized membership',"successor_authorized_in_current_batch=(CFG['successor'] in CFG['authorized_campaigns'])"in source and "successor_requires_new_authorization=(CFG['successor'] not in CFG['authorized_campaigns'])"in source)
missing=not(c.ROOT/c.CFG['source_scope']).is_file()
if missing:
 try:c.preflight()
 except ValueError as e:check('absent actual closed scope refuses before preflight','Actual closed predecessor scope required before preflight'in str(e))
 else:raise AssertionError('Missing scope accepted')
for name in ['opening_v1.py','check_v2.py','targeted_controls_v1.py']:
 check('exact historical432 generic retained '+name,(c.ROOT/c.OWN/name).read_bytes()==(c.ROOT/'campaign-code/theory432/opening-engineering'/name).read_bytes())
print(json.dumps(c.write(c.OWN+'preflight-routing-controls-v1.json',dict(schema='Theory433FinalScopePreflightRoutingControls-v1',status='PASS',checks=checks,missing_scope_refusal_exercised=missing,actual_preflight_performed=False,actual_projection_performed=False,implementation=c.pin(c.OWN+'check_v4.py'),opener=c.pin(c.SELF),historical_observation_not_current_authority=True,root_review_pending=True,automatic_promotions=0)),indent=2))
