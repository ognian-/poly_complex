#!/usr/bin/env python3
"""Independent bounded early-rejection review; no authoritative writes.

A separate real CLI run supplies positive logical-prefix coverage. Early tests
use a sentinel snapshot whose iter_events raises, showing each mutation rejects
before historical ledger traversal rather than fabricating ledger acceptance.
"""
from copy import deepcopy
from pathlib import Path
import json
import sys
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'campaign-code/theory438/continuity'))
import detour_gate_v1 as gate
import stage_closure_v1 as stager

class EarlyBoundarySentinel:
    overlay = {}
    def iter_events(self):
        raise RuntimeError('EARLY TEST unexpectedly reached ledger traversal')

scope_path = 'campaign-code/theory438/continuity/execution-scope-v1.json'
scope = gate.decode((ROOT / scope_path).read_bytes())
canonical, cache, before = gate.load_canonical()
results = []

def reject(name, mutation):
    candidate = deepcopy(scope)
    mutation(candidate)
    try:
        gate.check(ROOT, candidate, EarlyBoundarySentinel(), 'opening', canonical=canonical)
    except ValueError as exc:
        results.append(dict(case=name, status='REJECTED', reason=str(exc)))
    else:
        raise AssertionError('Accepted hostile mutation: ' + name)

reject('drop-active-ID', lambda s: s['active_commitment_ids'].pop())
reject('drop-deferred-ID', lambda s: s['deferred_commitment_ids'].pop())
reject('drop-original-deferred-watch', lambda s: s['inherited_deferred_watch_changes'].pop(next(iter(s['inherited_deferred_watch_changes']))))
reject('drop-activated-watch', lambda s: s.update(activated_from_deferred_watch_changes={}))
reject('wrong-scope-Theory439', lambda s: s.update(scope_id='theory439-paper-detour'))
reject('wrong-logical-prefix', lambda s: s['opening_prefix'].update(sha256='0'*64))
reject('boolean-zero-promotion', lambda s: s.update(automatic_promotions=False))
reject('boolean-one-promotion', lambda s: s.update(automatic_promotions=True))
reject('invented-precise-facet-activation', lambda s: s.update(exact_activated_dependency_facets=[dict(facet='invented')]))
# A validly pinned replacement still must not replace the complete original
# facet frontier. The test fixture is not presented as an authorized scope.
original = gate.decode(gate.read_pin(ROOT, scope['inherited_complete_scope']))
fixture = deepcopy(original)
fixture.pop('current_paper_facet_adjudication')
fixture_path = 'campaign-code/theory438/review-continuity/hostile-inherited-facet-drop-v1.json'
fixture_raw = gate.encode(fixture)
(ROOT / fixture_path).write_bytes(fixture_raw)
reject('valid-pin-replacement-drops-inherited-facet-binding', lambda s: s.update(inherited_complete_scope=gate.pin_bytes(fixture_path, fixture_raw)))
try:
    stager.stage('campaign-code/theory438/continuity/closure-plan-template-v1.json',
                 'campaign-code/theory438/continuity/review-must-not-exist')
except ValueError as exc:
    results.append(dict(case='premature-closure-template', status='REJECTED', reason=str(exc)))
else:
    raise AssertionError('Template staged')
assert not (ROOT / 'campaign-code/theory438/continuity/review-must-not-exist').exists()
# This is an isolated dependency contract probe, not a successful closure.
probe = deepcopy(scope)
probe['automatic_promotions'] = False
try:
    gate.check_partition(probe, set(probe['active_commitment_ids'] + probe['deferred_commitment_ids']))
except ValueError as exc:
    dependency = dict(case='successor-partition-boolean-zero', status='REJECTED', reason=str(exc))
else:
    dependency = dict(case='successor-partition-boolean-zero', status='ACCEPTED-TYPE-GAP',
                      actual_closure_claimed=False,
                      reason='Imported partition helper compares == 0 without a nonboolean integer guard; Theory438 closure uses it on the successor.')
assert cache.trail(cache.CHECKER) == before
receipt = dict(schema='Theory438IndependentOpeningHostiles-v1', automatic_promotions=0,
               status='PASS-OPENING-EARLY-REJECTIONS', test_boundary='No historical traversal in hostile early-rejection tests; positive CLI run recorded separately.',
               tests=results, dependency_probe=dependency,
               gate=gate.pin_bytes('campaign-code/theory438/continuity/detour_gate_v1.py', (ROOT/'campaign-code/theory438/continuity/detour_gate_v1.py').read_bytes()),
               scope=gate.pin_bytes(scope_path,(ROOT/scope_path).read_bytes()),
               builder=gate.pin_bytes('campaign-code/theory438/continuity/stage_closure_v1.py', (ROOT/'campaign-code/theory438/continuity/stage_closure_v1.py').read_bytes()),
               ledger_events_installed=0, mathematical_promotions=0)
output = ROOT/'campaign-code/theory438/review-continuity/hostile-receipt-v1.json'
output.write_text(json.dumps(receipt, indent=2, sort_keys=True)+'\n')
print(json.dumps(dict(status=receipt['status'], rejected=len(results), dependency_probe=dependency), indent=2))
