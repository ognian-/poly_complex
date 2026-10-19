#!/usr/bin/env python3
"""Hostile structural checks on the real pinned opening; no installed events."""
from pathlib import Path
from copy import deepcopy
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from detour_gate_v1 import ROOT, check, read_pin, load_canonical
from segmented_ledger_v1 import LedgerSnapshot, encode, need


class EventOverlay:
    """Test-only events atop a genuine opening, never publication or evidence."""
    def __init__(self, snapshot, events):
        self.snapshot, self.events, self.overlay = snapshot, events, snapshot.overlay

    def iter_events(self):
        return iter(self.events)

    def verify_prefix(self, ref, count):
        return self.snapshot.verify_prefix(ref, count)


def main():
    scope = json.loads((HERE / 'execution-scope-v1.json').read_bytes())
    ref = json.loads((HERE / 'staged-manifest-pin-v1.json').read_bytes())
    base = HERE / 'staged-publication-v1'
    overlay = {str(f.relative_to(base)): f.read_bytes() for f in
               (base / 'discovery-frontier/commitment-segments').glob('*') if f.is_file()}
    snapshot = LedgerSnapshot(ROOT, ref, overlay=overlay)
    events = list(snapshot.iter_events())
    canonical, cache_module, _ = load_canonical()
    cache = cache_module.EvidenceCache(canonical)
    results = []

    def reject(label, altered, mode='opening', test_events=None, expected=''):
        candidate = EventOverlay(snapshot, test_events) if test_events is not None else snapshot
        try:
            check(ROOT, altered, candidate, mode, canonical=canonical)
        except (ValueError, KeyError, FileNotFoundError) as exc:
            need(not expected or expected in str(exc), 'Unexpected failure in ' + label + ': ' + str(exc))
            results.append(dict(control=label, rejected=True, reason=str(exc)))
        else:
            raise AssertionError('Hostile input accepted: ' + label)

    with cache.installed():
        valid = check(ROOT, scope, snapshot, 'opening', canonical=canonical)
        changed = deepcopy(scope)
        changed['deferred_commitment_ids'].pop()
        reject('dropped deferred ID', changed, expected='partition')
        changed = deepcopy(scope)
        changed['baseline']['sha256'] = '0' * 64
        reject('changed evidence pin', changed, expected='Changed pin')
        reject('opening is not execution', scope, mode='closure', expected='Missing actual closure')
        changed = deepcopy(scope)
        changed['closure'] = {}
        reject('missing complete successor', changed, mode='closure', expected='successor')
        changed = deepcopy(scope)
        changed['user_acceptance_recorded'] = True
        reject('agent invents user acceptance', changed, expected='acceptance')
        bogus = dict(schema='ResearchCommitmentEvent-v1', sequence=len(events)+1,
                     event='attempt', commitment_id=scope['active_commitment_ids'][0],
                     outcome='partial', automatic_promotions=0)
        reject('bogus active attempt', scope, mode='closure', test_events=events+[bogus],
               expected='missing attempt')
        items = canonical.project(events)
        cid = scope['deferred_commitment_ids'][0]
        fake_close = dict(schema='ResearchCommitmentEvent-v1', sequence=len(events)+1,
            event='attempt', commitment_id=cid, scope_id=scope['scope_id'], outcome='closed',
            question_addressed=items[cid]['question'], result='Hostile synthetic closure; not mathematical evidence.',
            evidence=[scope['authorized_detour']], next_action='Must be rejected.',
            atlas_disposition=dict(status='unchanged', reason='Hostile fixture only.'),
            revisit_triggers=['fixture'], changes=dict(lines=[], inputs=[], commitment_ids=[]),
            adjudicated_by='root', completion_test_addressed=items[cid]['completion_test'],
            residual_commitment_ids=[], automatic_promotions=0)
        reject('false deferred closure despite valid canonical event shape', scope, mode='closure',
               test_events=events+[fake_close], expected='Deferred question falsely')
        cache.finish()
    snapshot.finish()
    result = dict(schema='DetourGateHostileReceipt-v1', status='PASS', genuine_opening=valid,
                  hostile_controls=results, mathematical_execution_credit=0,
                  installed_events=0, automatic_promotions=0)
    (HERE / 'hostile-checks-v1.json').write_bytes(encode(result))
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
