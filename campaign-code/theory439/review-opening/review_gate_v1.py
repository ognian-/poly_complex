#!/usr/bin/env python3
"""Independent opening/hostile checks against a verified current ledger snapshot."""
from pathlib import Path
from copy import deepcopy
import json,sys,hashlib
R=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'campaign-code/theory439/continuity'))
import detour_gate_v1 as g
import stage_closure_v1 as stager
scope_path='campaign-code/theory439/continuity/execution-scope-v1.json'
scope=g.decode((R/scope_path).read_bytes());cpath=scope['prospective_contract']['path'];contract=g.decode((R/cpath).read_bytes())
canonical,cache,before=g.load_canonical();snapshot=g.LedgerSnapshot(R,scope['opening_prefix']['manifest']);events=list(snapshot.iter_events())
class FrozenEvents:
 overlay={}
 def iter_events(self):return iter(events)
 def verify_prefix(self,*a):return snapshot.verify_prefix(*a)
frozen=FrozenEvents();results=[]
positive=g.check(R,scope,frozen,'opening',canonical=canonical)
(H/'opening-check-output-v1.json').write_text(json.dumps(positive,indent=2,sort_keys=True)+'\n')
def rejected(name,mutation,mode='opening'):
 x=deepcopy(scope);mutation(x)
 try:g.check(R,x,frozen,mode,canonical=canonical)
 except (ValueError,KeyError) as e:results.append(dict(case=name,status='REJECTED',reason=str(e)))
 else:raise AssertionError('Accepted hostile '+name)
def contract_change(name,mutation):
 d=deepcopy(contract);mutation(d);p='campaign-code/theory439/review-opening/hostile-'+name+'-v1.json';raw=g.encode(d);(R/p).write_bytes(raw)
 rejected(name,lambda s:s.update(prospective_contract=g.pin_bytes(p,raw)))
rejected('drop-active-id',lambda s:s['active_commitment_ids'].pop())
rejected('drop-deferred-id',lambda s:s['deferred_commitment_ids'].pop())
rejected('duplicate-deferred-id',lambda s:s['deferred_commitment_ids'].append(s['deferred_commitment_ids'][0]))
rejected('drop-deferred-watch-id',lambda s:s['inherited_deferred_watch_changes'].pop(next(iter(s['inherited_deferred_watch_changes']))))
rejected('drop-new-6061-watch',lambda s:s['inherited_deferred_watch_changes'][next(iter(s['inherited_deferred_watch_changes']))].pop())
rejected('drop-archived-operational-watch',lambda s:s.update(activated_from_deferred_watch_changes={}))
rejected('wrong-baseline',lambda s:s.update(baseline_commit='0'*40))
rejected('wrong-prefix',lambda s:s['opening_prefix'].update(sha256='0'*64))
rejected('wrong-next-scope',lambda s:s.update(scope_id='theory440-paper-detour'))
for value,name in [(False,'boolean-zero'),(0.0,'floating-zero'),(True,'boolean-one'),(1,'integer-one')]:
 rejected(name+'-promotion',lambda s,v=value:s.update(automatic_promotions=v))
rejected('false-full-frontier-credit',lambda s:s.update(full_frontier_execution_claimed=True))
rejected('false-user-acceptance',lambda s:s.update(user_acceptance_recorded=True))
rejected('numeric-false-full-frontier',lambda s:s.update(full_frontier_execution_claimed=0))
rejected('detour-exit-without-user',lambda s:s.update(detour_status='completed'))
rejected('opening-already-closed',lambda s:s.update(closure={'deferred_execution_credit':0}))
contract_change('valid-pin-drop-facet',lambda c:c['active_commitments'][next(iter(c['active_commitments']))]['facets'].pop())
contract_change('valid-pin-change-completion',lambda c:c['active_commitments'][next(iter(c['active_commitments']))].update(completion_test='A smaller example closes this parent.'))
contract_change('valid-pin-drop-active-contract',lambda c:c['active_commitments'].pop(next(iter(c['active_commitments']))))
contract_change('valid-pin-underfund-source-effort',lambda c:c['protected_effort']['allocation'][0].update(source_to_execution_units=0))
contract_change('valid-pin-boolean-source-units',lambda c:c['protected_effort']['allocation'][0].update(source_to_execution_units=True))
contract_change('valid-pin-boolean-contract-authority',lambda c:c.update(automatic_promotions=False))
for value,name in [(False,'boolean-zero'),(0.0,'floating-zero'),(1,'positive-credit')]:
 rejected('closure-'+name+'-deferred-credit',lambda s,v=value:s.update(closure={'deferred_execution_credit':v}),mode='closure')
try:stager.stage('campaign-code/theory439/continuity/closure-plan-template-v1.json','campaign-code/theory439/continuity/review-must-not-exist')
except ValueError as e:results.append(dict(case='premature-template-closure',status='REJECTED',reason=str(e)))
else:raise AssertionError('Unapproved template staged')
assert not (R/'campaign-code/theory439/continuity/review-must-not-exist').exists()
snapshot.finish();assert cache.trail(cache.CHECKER)==before
pins=[]
for p in [scope_path,cpath,'campaign-code/theory439/continuity/detour_gate_v1.py','campaign-code/theory439/continuity/stage_closure_v1.py','campaign-code/theory439/continuity/trajectory-plan-v1.json','campaign-code/theory439/continuity/closure-plan-template-v1.json']:
 pins.append(g.pin_bytes(p,(R/p).read_bytes()))
receipt=dict(schema='Theory439IndependentOpeningReview-v1',status='PASS-ADVISORY',positive_opening=positive,hostile_controls=results,rejected=len(results),pins=pins,test_boundary='One physically verified immutable6065event ledger snapshot shared by independent gate invocations; snapshot metadata and canonical checker pins verified after all invocations. New fixtures have valid physical pins, not hash failures.',no_historical_mathematical_replay=True,root_admission_required=True,closure_engine_fully_reviewed=False,closure_engine_scope='Strict malformed credit and unapproved template refusal only; actual closure needs fresh review with mathematical evidence.',automatic_promotions=0)
(H/'opening-review-receipt-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=receipt['status'],rejected=len(results),positive_opening=positive),indent=2))
