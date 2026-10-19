#!/usr/bin/env python3
"""Independent bounded Theory437 opening attacks; never edits ledger or scope."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'campaign-code/theory437/continuity'))
import detour_gate_v1 as gate


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def main():
    path = 'campaign-code/theory437/continuity/execution-scope-v1.json'
    scope = json.loads((ROOT / path).read_text())
    snapshot = gate.LedgerSnapshot(ROOT, scope['opening_prefix']['manifest'])
    canonical, cache, before = gate.load_canonical()
    positive = gate.check(ROOT, scope, snapshot, 'opening', canonical=canonical)
    controls = []

    def reject(label, transform, mode='opening'):
        changed = deepcopy(scope)
        transform(changed)
        try:
            gate.check(ROOT, changed, snapshot, mode, canonical=canonical)
        except (ValueError, KeyError, TypeError, AssertionError) as error:
            controls.append(dict(control=label, rejected=True,
                                 reason=type(error).__name__ + ': ' + str(error)))
        else:
            raise AssertionError('Hostile scope accepted: ' + label)

    reject('drop_deferred_question', lambda s: s['deferred_commitment_ids'].pop())
    reject('drop_active_paper_question', lambda s: s['active_commitment_ids'].pop())
    reject('forget_inherited_watched_change', lambda s: s['inherited_deferred_watch_changes'].pop(next(iter(s['inherited_deferred_watch_changes']))))
    reject('replace_return_condition', lambda s: s.update(return_condition='finish after one campaign'))
    reject('invent_user_paper_acceptance', lambda s: s.update(user_acceptance_recorded=True))
    reject('claim_full_frontier_execution', lambda s: s.update(full_frontier_execution_claimed=True))
    reject('use_gate_for_successor', lambda s: s.update(scope_id='theory438-paper-detour'))
    reject('wrong_reviewed_baseline', lambda s: s.update(baseline_commit='0' * 40))
    reject('false_opening_closure', lambda s: s.update(closure={}))
    reject('unexecuted_campaign_closure', lambda s: None, mode='closure')
    reject('drop_previous_execution_scope', lambda s: s.pop('previous_execution_scope'))

    reject('alter_original_question_handoff', lambda s: s.update(inherited_complete_scope={'path':'invalid','bytes':0,'sha256':'0'*64}))

    effort = dict(actual_units=4, implementation_units=1,
        rationale='Synthetic predicate boundary test; not claimed campaign effort.',
        administration_and_writing_excluded=True, evidence=[pin(path)])
    gate.validate_effort(ROOT, effort)
    for label, updates in [('effort_below_quarter',dict(implementation_units=0)),
        ('effort_boolean',dict(implementation_units=True)),
        ('effort_nonfinite',dict(actual_units=float('inf'))),
        ('effort_writing_credit',dict(administration_and_writing_excluded=False)),
        ('effort_missing_evidence',dict(evidence=[]))]:
        changed=deepcopy(effort);changed.update(updates)
        try:
            gate.validate_effort(ROOT, changed)
        except (ValueError, KeyError, TypeError, AssertionError) as error:
            controls.append(dict(control=label,rejected=True,reason=str(error)))
        else:
            raise AssertionError('Hostile effort accepted: '+label)

    prior = json.loads((ROOT / gate.PRIOR['path']).read_text())
    events = list(snapshot.iter_events())
    items = canonical.project(events)
    q = {e['commitment_id']: e for e in events if e['event'] == 'register'}
    for cid in scope['active_commitment_ids']:
        assert items[cid]['question'] == q[cid]['question']
        assert items[cid]['completion_test'] == q[cid]['completion_test']
    assert scope['inherited_deferred_watch_changes'] == prior['inherited_deferred_watch_changes']
    assert len(q) == 489 and len(events) == 6051
    snapshot.finish()
    assert cache.trail(cache.CHECKER) == before
    output = dict(schema='Theory437IndependentOpeningReview-v1', status='PASS',
        reviewer='t437_gate_and_k3', implementation_author='t437_continuity',
        opening=positive, hostile_controls=controls,
        original_active_questions_and_completion_tests_preserved=True,
        inherited_watches_equal_exact_reviewed_handoff=True,
        historical_evidence_replayed=False,
        authority='Structural conservation only; actual mathematics and later closure remain unverified.',
        pins=[pin(path), pin('campaign-code/theory437/continuity/detour_gate_v1.py'),
              pin('campaign-code/theory437/review-continuity/check_opening_v1.py')],
        automatic_promotions=0)
    (HERE / 'opening-check-output-v1.json').write_text(json.dumps(output, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(status='PASS', hostile_controls=len(controls), active=3,
        deferred=275, inherited_watch_handoffs=275)))


if __name__ == '__main__':
    main()
