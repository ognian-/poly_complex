#!/usr/bin/env python3
"""Independently test the25percent bound with consistent but insufficient units."""
from pathlib import Path
from copy import deepcopy
import sys,json
R=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'campaign-code/theory439/continuity'))
import detour_gate_v1 as g
s=g.decode((R/'campaign-code/theory439/continuity/execution-scope-v1.json').read_bytes());c=g.decode(g.read_pin(R,s['prospective_contract']))
for row in c['protected_effort']['allocation']:row['source_to_execution_units']=0
c['protected_effort']['allocation'][0]['source_to_execution_units']=1
c['protected_effort']['planned_source_to_execution_units']=1
c['protected_effort']['planned_fraction']=1/32
p='campaign-code/theory439/review-opening/hostile-consistent-underfund-effort-v1.json';raw=g.encode(c);(R/p).write_bytes(raw);s['prospective_contract']=g.pin_bytes(p,raw)
class EarlyBoundary:
 overlay={}
 def iter_events(self):raise AssertionError('Underfunded contract reached ledger traversal')
canonical,cache,before=g.load_canonical()
try:g.check(R,s,EarlyBoundary(),'opening',canonical=canonical)
except ValueError as e:reason=str(e)
else:raise AssertionError('Insufficient protected effort accepted')
assert reason=='Protected implementation effort allocation is incomplete'
assert cache.trail(cache.CHECKER)==before
result=dict(schema='Theory439IndependentProtectedEffortHostile-v1',status='PASS-ADVISORY',case='internally-consistent-one-source-unit-of32',outcome='REJECTED',reason=reason,note='The earlier underfund fixture tests inconsistent totals; this additional fixture tests the actual threshold with consistent totals.',fixture=g.pin_bytes(p,raw),mathematics_replayed=False,automatic_promotions=0)
(H/'protected-effort-review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,indent=2))
