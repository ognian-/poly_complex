#!/usr/bin/env python3
"""Review root's actual closure selection; no publication or ledger writes."""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import detour_gate_v1 as gate


def pin(path):
    raw = (ROOT / path).read_bytes()
    return gate.pin_bytes(path, raw)


def read(path):
    return gate.decode((ROOT / path).read_bytes())


def main():
    staging_path = 'campaign-code/theory437/continuity/staged-v1/staging-manifest.json'
    staging = read(staging_path)
    plan = read(staging['root_plan']['path'])
    opening = read(plan['opening_scope']['path'])
    executed = read(staging['executed_scope']['path'])
    successor = read(staging['successor_execution_scope']['path'])
    base = ROOT / staging['staged_publication_directory']
    overlay = {str(p.relative_to(base)): p.read_bytes() for p in
               (base / 'discovery-frontier/commitment-segments').glob('*') if p.is_file()}
    gate.all_pins(ROOT, staging, overlay)
    gate.all_pins(ROOT, plan, overlay)
    snapshot = gate.LedgerSnapshot(ROOT, staging['proposed_manifest'], overlay=overlay)
    canonical, cache, before = gate.load_canonical()
    positive = gate.check(ROOT, executed, snapshot, 'closure', canonical=canonical)
    events = list(snapshot.iter_events())
    old = canonical.project(events[:6051])
    final = canonical.project(events)
    recent = events[6051:]
    assert len(events) == 6060 and len(final) == 492
    assert Counter(e['event'] for e in recent) == {'register': 3, 'change': 1, 'attempt': 5}
    assert Counter(e['outcome'] for e in recent if e['event'] == 'attempt') == {'closed': 2, 'partial': 3}
    assert snapshot.manifest['parent_manifest'] == plan['expected_manifest']
    old_manifest = read(plan['expected_manifest']['path'])
    assert snapshot.manifest['segments'][:-1] == old_manifest['segments']
    snapshot.verify_prefix(opening['opening_prefix'], 6051)
    assert b''.join(gate.encode(e) for e in recent) == (HERE / 'staged-v1/events.jsonl').read_bytes()
    assert set(plan['attempts']) == set(opening['active_commitment_ids']) | {
        q['commitment_id'] for q in plan['new_questions'] if q['execution_disposition'] == 'active'}
    # Compare actual serialized suffix with root selections, not just totals.
    for event in recent:
        if event['event'] == 'register':
            requested = next(q for q in plan['new_questions'] if q['commitment_id'] == event['commitment_id'])
            assert all(event[k] == v for k, v in requested.items() if k != 'execution_disposition')
        elif event['event'] == 'change':
            assert all(event[k] == v for k, v in plan['change'].items())
        else:
            requested = plan['attempts'][event['commitment_id']]
            for k in ('outcome', 'result', 'next_action', 'evidence', 'atlas_disposition', 'revisit_triggers'):
                assert event[k] == requested[k]
            assert event['changes'] == {'lines': [], 'inputs': [], 'commitment_ids': []}
    original_deferred = set(opening['deferred_commitment_ids'])
    migration = 'search-native-policy-migration-437'
    assert set(successor['deferred_commitment_ids']) == original_deferred | {migration}
    assert len(original_deferred) == 275 and not final[migration]['attempts']
    for cid in original_deferred:
        assert {k: v for k, v in final[cid].items() if k != 'revisit_after'} == {
            k: v for k, v in old[cid].items() if k != 'revisit_after'}
        inherited = opening['inherited_deferred_watch_changes'][cid]
        assert successor['inherited_deferred_watch_changes'][cid][:len(inherited)] == inherited
    assert len(successor['inherited_deferred_watch_changes']) == 276
    assert executed['closure']['deferred_execution_credit'] == 0
    pending = {cid for cid, item in final.items() if item['status'] != 'closed'}
    assert len(pending) == 279 and len(successor['active_commitment_ids']) == 3
    assert pending == set(successor['active_commitment_ids']) | set(successor['deferred_commitment_ids'])
    closed = [e for e in recent if e.get('outcome') == 'closed']
    expected_residual = {
        'paper-detour-k3-correspondence-projector': 'paper-detour-k3-explicit-nikulin-abelian-bridge',
        'paper-detour-curved-octic-effective-cycles': 'paper-detour-curved-octic-integral-descent-extension'}
    for event in closed:
        cid = event['commitment_id']
        assert event['question_addressed'] == old[cid]['question']
        assert event['completion_test_addressed'] == old[cid]['completion_test']
        assert set(event['residual_commitment_ids']) == {
            expected_residual[cid], 'compiler-definable-algebraization', 'hodge-kuga-satake-tensor'}
        assert all(residual in pending for residual in event['residual_commitment_ids'])
    assert final['paper-detour-octic-orbit-lattice-marking']['status'] == 'partial'
    effort = plan['paper_to_execution']
    assert effort['actual_units'] == 30 and effort['implementation_units'] == 10
    final_effort = read(effort['evidence'][0]['path'])
    initial_effort = read(final_effort['initial_reconciliation']['path'])
    gate.all_pins(ROOT, final_effort)
    gate.all_pins(ROOT, initial_effort)
    assert sum(t['units'] for t in initial_effort['tasks']) + sum(t['units'] for t in final_effort['added_units']) == 30
    assert sum(t['implementation'] for t in initial_effort['tasks']) == 10
    public = read('campaign-code/theory437/review-runtime/public-review-v2.json')
    for key in ('configuration', 'manual', 'current_addendum', 'qualification_overlay'):
        gate.read_pin(ROOT, public[key])
    assert public['configuration']['path'] == 'theory437-search-current-v2.json'
    assert public['native_execution_pass_claimed'] is False
    controls = []

    def rejected(label, action):
        try:
            action()
        except (ValueError, KeyError, TypeError, AssertionError) as exc:
            controls.append(dict(control=label, rejected=True, reason=str(exc)))
        else:
            raise AssertionError('Hostile accepted: ' + label)

    def changed_event(index, operation):
        altered = deepcopy(events)
        operation(altered[index])
        canonical.project(altered)

    for event in closed:
        index = event['sequence'] - 1
        tag = event['commitment_id']
        for label, operation in [
            ('smaller_question', lambda e: e.update(question_addressed='a smaller local example')),
            ('different_completion', lambda e: e.update(completion_test_addressed='a smaller predicate')),
            ('nonroot_closure', lambda e: e.update(adjudicated_by='subagent')),
            ('missing_residual_handoff', lambda e: e.pop('residual_commitment_ids')),
            ('unregistered_residual', lambda e: e.update(residual_commitment_ids=['unregistered-facet']))]:
            rejected(tag + ':' + label, lambda i=index, op=operation: changed_event(i, op))

    def changed_scope(operation):
        altered = deepcopy(executed)
        operation(altered)
        gate.check(ROOT, altered, snapshot, 'closure', canonical=canonical)

    for label, operation in [
        ('false_deferred_execution_credit', lambda s: s['closure'].update(deferred_execution_credit=1)),
        ('drop_active_attempt_receipt', lambda s: s['closure']['active_attempt_receipts'].pop()),
        ('drop_new_deferred_migration', lambda s: s['closure']['new_deferred_commitment_ids'].clear()),
        ('forget_migration_watch', lambda s: s['closure']['deferred_watch_changes'].pop(migration)),
        ('protected_allocation_below_quarter', lambda s: s['closure']['paper_to_execution'].update(implementation_units=7))]:
        rejected(label, lambda op=operation: changed_scope(op))

    snapshot.finish()
    assert cache.trail(cache.CHECKER) == before
    result = dict(schema='Theory437IndependentClosureReview-v1', status='PASS',
        reviewer='t437_continuity', root_plan_author='root',
        independence='Reviewer authored the existing gate/stager and supplied advisory questions, but did not author the root mathematical selection. This review checks its actual canonical conservation and installation artifacts; independent mathematical reviews remain the proof authority.',
        staging=pin(staging_path), root_plan=staging['root_plan'], checker=pin(str(Path(__file__).relative_to(ROOT))),
        gate=positive, original_prefix_exact=True, original_event_count=6051, added_events=9,
        final_event_count=6060, commitments=492, pending=279, active=3, deferred=276,
        original_deferred_unchanged=275, inherited_watch_prefixes_exact=275,
        new_deferred_question=migration, deferred_execution_credit=0,
        closed_original_questions=[e['commitment_id'] for e in closed],
        completion_predicates_exact=True, residual_handoffs_registered_and_pending=True,
        root_plan_matches_staged_events=True, paper_to_execution=dict(implementation=10,total=30),
        public_configuration=public['configuration'], current_native_execution_claimed=False,
        hostile_controls=controls, mathematical_sources_replayed=False,
        historical_physical_evidence_replayed=False, installed_events=0,
        automatic_promotions=0, root_installation_required=True)
    (HERE / 'closure-review-v1.json').write_text(json.dumps(result, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(status='PASS', hostile_controls=len(controls), staging=result['staging'],
                         review=pin(str((HERE / 'closure-review-v1.json').relative_to(ROOT))))))


if __name__ == '__main__':
    main()
