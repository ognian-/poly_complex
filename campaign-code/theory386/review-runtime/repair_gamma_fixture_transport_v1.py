"""Preserve literal pinned Gamma fixture bytes instead of increasing indentation."""
from runtime_common_v1 import *
import copy
q=read(HERE/'case-freeze-v1.json');v=copy.deepcopy(q);updates=[]
for c in v['cases']:
 if c['service']=='t386-gamma':
  old=c['input'];ref=c['fixture'];raw=(ROOT/ref['path']).read_bytes();assert len(raw)<100000
  target=HERE/'inputs'/(c['id']+'-literal-v2.json');assert not target.exists();target.write_bytes(raw);c['input']=pin(target)
  assert read(c['input'])==read(old)
  updates.append(dict(case=c['id'],previous_input=old,literal_input=c['input'],identical_JSON_value=True))
v['status']='FROZEN-CORRECTED-TRANSPORT-BEFORE-GAMMA-RETRY';v['predecessor_freeze']=pin(HERE/'case-freeze-v1.json');v['transport_correction']='Review indented Gamma copies grew beyond the 100000-byte original-input limit; dispatcher correctly rejected. New literal bytes are identical to pinned source fixtures, with unchanged JSON values and no mathematical change. Other completed invocations retained.'
write('case-freeze-v2.json',v);write('fixture-transport-correction-v1.json',dict(schema='Theory386FixtureTransportCorrection-v1',status='PASS',updates=updates,previous_attempt_outcome='Actual original-byte guard rejection',public_code_changed=False,automatic_promotions=0))
