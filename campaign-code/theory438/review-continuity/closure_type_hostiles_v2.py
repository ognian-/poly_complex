#!/usr/bin/env python3
"""Bounded v2 wrapper guard tests; no real closure is asserted."""
from pathlib import Path
from copy import deepcopy
import json
import sys
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory438/continuity'))
import detour_closure_gate_v2 as gate
import stage_closure_v2 as stager
canonical,cache,before=gate.load_canonical()
base=gate.decode((ROOT/'campaign-code/theory438/continuity/execution-scope-v1.json').read_bytes())
class Boundary:
    def __init__(self, overlay):self.overlay=overlay
    def iter_events(self):raise RuntimeError('Delegated to unchanged opening ledger boundary')

def case(credit,promotion):
    s=deepcopy(base)
    path='campaign-code/theory438/review-continuity/guard-only-successor-fixture.json'
    raw=gate.encode(dict(automatic_promotions=promotion))
    s['closure']=dict(deferred_execution_credit=credit,successor_scope=gate.pin_bytes(path,raw))
    return s,Boundary({path:raw})
results=[]
for name,credit,promotion in [('credit-bool-false',False,0),('credit-bool-true',True,0),('credit-float-zero',0.0,0),('credit-negative',-1,0),('successor-bool-false',0,False),('successor-bool-true',0,True),('successor-float-zero',0,0.0),('successor-string-zero',0,'0')]:
    s,b=case(credit,promotion)
    try:gate.check(ROOT,s,b,'closure',canonical=canonical)
    except ValueError as exc:results.append(dict(case=name,status='REJECTED',reason=str(exc)))
    else:raise AssertionError(name)
s,b=case(0,0)
try:gate.check(ROOT,s,b,'closure',canonical=canonical)
except RuntimeError as exc:
    assert str(exc)=='Delegated to unchanged opening ledger boundary'
    positive=dict(status='PASS-TYPE-GUARDS-AND-DELEGATION',full_closure=False)
else:raise AssertionError('Expected boundary sentinel')
try:stager.stage('campaign-code/theory438/continuity/closure-plan-template-v1.json','campaign-code/theory438/continuity/review-v2-must-not-exist')
except ValueError as exc:results.append(dict(case='premature-v2-template',status='REJECTED',reason=str(exc)))
else:raise AssertionError('Template staged')
assert not (ROOT/'campaign-code/theory438/continuity/review-v2-must-not-exist').exists()
assert cache.trail(cache.CHECKER)==before

def pin(path):return gate.pin_bytes(path,(ROOT/path).read_bytes())
r=dict(schema='Theory438ClosureTypeHardeningSelfcheck-v2',status='PASS',automatic_promotions=0,independent_review=False,root_admission_required=True,full_closure_executed=False,tests=results,positive_guard_boundary=positive,gate=pin('campaign-code/theory438/continuity/detour_closure_gate_v2.py'),stager=pin('campaign-code/theory438/continuity/stage_closure_v2.py'),unchanged_opening_gate=pin('campaign-code/theory438/continuity/detour_gate_v1.py'),unchanged_opening_scope=pin('campaign-code/theory438/continuity/execution-scope-v1.json'))
(ROOT/'campaign-code/theory438/review-continuity/closure-type-selfcheck-v2.json').write_text(json.dumps(r,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=r['status'],rejected=len(results),positive=positive,independent_review=False)))
