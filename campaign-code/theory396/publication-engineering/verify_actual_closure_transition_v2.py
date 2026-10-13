#!/usr/bin/env python3
"""Pure hostile controls for the exact397 predecessor implementation exception."""
from pathlib import Path
import copy,importlib.util,json
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('actual_transition',HERE/'successor-engine-v2/transition_actual_closure_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
manifest=m.manifest;v=dict(closure_implementation=manifest['actual_closure'],closure_receipt_adapter=manifest['receipt_adapter'],closure_receipt_adapter_base=manifest['receipt_adapter_base']);checks=[]
def test(name,fn,reject=False):
 try:fn()
 except(ValueError,KeyError)as e:
  if not reject:raise
  checks.append(dict(name=name,status='PASS',result='REJECTED',detail=str(e)));return
 if reject:raise AssertionError('Hostile accepted '+name)
 checks.append(dict(name=name,status='PASS',result='ACCEPTED'))
test('exact-pinned-current-closure-location',lambda:m.declared_verifier(397,v,v['closure_implementation'],v['closure_receipt_adapter']))
for name,change in [('old-unqualified-v5',lambda j:j['closure_implementation'].update(path='campaign-code/theory396/closure-prep/finish_campaign_v5.py')),('arbitrary-code-location',lambda j:j['closure_implementation'].update(path='tmp/anything.py')),('changed-closure-hash',lambda j:j['closure_implementation'].update(sha256='0'*64)),('changed-adapter-hash',lambda j:j['closure_receipt_adapter'].update(sha256='0'*64))]:
 wrong=copy.deepcopy(v);change(wrong);test(name,lambda wrong=wrong:m.declared_verifier(397,wrong,wrong['closure_implementation'],wrong['closure_receipt_adapter']),True)
for n in [396,398,399,True]:test('unsupported-campaign-'+str(n),lambda n=n:m.campaign(n),True)
before=m.base;functions={key:getattr(before,key)for key in ('capture','preview','state_gate','goal_gate','compact_successor','dynamic_counts','stage')};configured=m.configured_base()
test('all-existing-clean-state-goal-and-scope-functions-identical',lambda:m.need(all(getattr(configured,key)is fn for key,fn in functions.items()),'Existing transition gate changed'))
test('exact-predecessor-method-installed',lambda:m.need(configured.predecessor_verifier is m.predecessor_verifier,'Wrong verifier hook'))
outputs=m.prior.engine(397)
# The complete namespace-aware engine is used directly, without a second renderer.
test('same-twelve-reviewed-engine-roles',lambda:m.need(configured.engine is m.prior.engine and len(outputs)==12,'Engine callback/inventory differs'))
report=dict(schema='Theory397ActualClosureTransitionControls-v2',status='PASS',automatic_promotions=0,controls=checks,control_count=len(checks),actual_campaign_opened=False,repository_writes=0,dependencies=manifest,implementation=m.pin(str((HERE/'successor-engine-v2/transition_actual_closure_v1.py').relative_to(m.ROOT))),limit='Pure implementation-location and function-identity checks; actual capture remains gated on later clean committed pushed Theory396 closure.')
path=HERE/'actual-closure-transition-controls-v2.json';raw=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode()
if path.exists():assert path.read_bytes()==raw
else:path.write_bytes(raw)
print(json.dumps(dict(status='PASS',controls=len(checks),actual_campaign_opened=False)))
