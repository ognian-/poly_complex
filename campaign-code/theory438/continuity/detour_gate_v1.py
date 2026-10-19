#!/usr/bin/env python3
"""Theory438-only reviewed-prefix continuation; coverage, never mathematics.

The exact Theory437 closure is the historical evidence boundary. Canonical
event semantics are reapplied to the complete immutable ledger; only evidence
introduced after that reviewed prefix is read again. No historical predicate,
event, or checker is changed. This is not full-frontier execution or paper
acceptance, and is not a gate for opening Theory439.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'campaign-code/theory435/continuity'))
from detour_gate_v2 import (read_pin, all_pins, validate_effort, check_partition,
    affected_ids, unique, load_canonical, validate_scope)
from segmented_ledger_v1 import LedgerSnapshot, decode, encode, need, pin_bytes, contained

SCOPE_ID = 'theory438-paper-detour'
BASELINE = '509623ec07e4bd5775a7d947eafb429886b69513'
PRIOR = {'bytes': 24140, 'path': 'campaign-code/theory437/continuity/staged-v1/successor-execution-scope.json', 'sha256': '4af3f366dc067245363eceec6633f254aa86fc65e6c3f57748dd226ab7994d27'}
PRIOR_RECEIPT = {'path': 'campaign-code/theory437/continuity/staged-v1/closure-gate-receipt.json', 'bytes': 387, 'sha256': '930dced4e2a102d86c3f16c640260c5ac66dd8a63cd4731e91d8bb0106988c92'}
OPERATIONAL = 'search-native-policy-migration-437'
MATH_ACTIVE = {'paper-detour-curved-octic-integral-descent-extension', 'paper-detour-k3-explicit-nikulin-abelian-bridge', 'paper-detour-octic-orbit-lattice-marking'}
ACTIVE = MATH_ACTIVE | {OPERATIONAL}
LANES = ('prospective_search', 'source_mechanisms', 'atlas_publication', 'root_adjudication')
RECURRING = ('four_client_halo', 'fresh_source_readers', 'skeptical_review', 'trajectory_evaluation')


def check(root, scope, snapshot, mode, *, canonical=None):
    canonical = canonical or load_canonical()[0]
    prior = decode(read_pin(root, PRIOR))
    prior_receipt = decode(read_pin(root, PRIOR_RECEIPT))
    need(prior_receipt['status'] == 'PASS' and prior_receipt['complete_frontier_conserved'] is True,
         'Historical closure has no accepted conservation receipt')
    need(scope['schema'] == 'ResearchDetourExecutionScope-v1' and scope['scope_id'] == SCOPE_ID,
         'This continuation opens Theory438 only')
    need(scope['baseline_commit'] == BASELINE and scope['previous_reviewed_successor'] == PRIOR and
         scope['previous_closure_receipt'] == PRIOR_RECEIPT, 'Wrong reviewed historical boundary')
    gate_path = 'campaign-code/theory438/continuity/detour_gate_v1.py'
    need(scope['continuation_gate'] == pin_bytes(gate_path, contained(root, gate_path).read_bytes()) and
         scope['continuation_gate_required'] is False,
         'Opening must name this exact reviewed continuation implementation')
    need(type(scope['automatic_promotions']) is int and scope['automatic_promotions'] == 0,
         'Automatic promotions must be integer zero')
    all_pins(root, scope, snapshot.overlay)
    # Preserve the exact complete question/facet view. The sole schedule delta
    # activates the already registered bounded operational dependency; preserve
    # its old watch separately and every original deferred watch unchanged.
    for key in ('opening_event_count', 'opening_prefix', 'conservation_scope',
                'inherited_complete_scope', 'authorized_detour', 'return_condition',
                'exact_activated_dependency_facets',
                'previous_execution_scope'):
        need(scope[key] == prior[key], 'Continuation altered inherited ' + key)
    need(set(prior['active_commitment_ids']) == MATH_ACTIVE and
         OPERATIONAL in prior['deferred_commitment_ids'], 'Wrong prior activation boundary')
    need(scope['active_commitment_ids'] == sorted(MATH_ACTIVE | {OPERATIONAL}) and
         scope['deferred_commitment_ids'] == [cid for cid in prior['deferred_commitment_ids']
                                               if cid != OPERATIONAL],
         'Only the registered operational dependency may change execution disposition')
    expected_deferred_watches = {cid: seq for cid, seq in
        prior['inherited_deferred_watch_changes'].items() if cid != OPERATIONAL}
    expected_activated_watches = {OPERATIONAL: prior['inherited_deferred_watch_changes'][OPERATIONAL]}
    need(scope['inherited_deferred_watch_changes'] == expected_deferred_watches and
         scope['activated_from_deferred_commitment_ids'] == [OPERATIONAL] and
         scope['activated_from_deferred_watch_changes'] == expected_activated_watches,
         'Activation lost inherited watches or broadened the registered question')
    need(scope['opening_event_count'] == 6060, 'Wrong reviewed event prefix')
    events = list(snapshot.iter_events())
    conservation = decode(read_pin(root, scope['conservation_scope'], snapshot.overlay))
    opening = validate_scope(canonical, snapshot, events, conservation)
    need(conservation['opening_event_count'] == 6060 and
         conservation['opening_prefix'] == scope['opening_prefix'], 'Conservation prefix mismatch')
    pending_open = {cid for cid, item in opening.items() if item['status'] != 'closed'}
    active, deferred = check_partition(scope, pending_open)
    need(active == ACTIVE and len(deferred) == 275 and len(pending_open) == 279 and
         len(scope['inherited_deferred_watch_changes']) == 275, 'Unexpected inherited partition')
    snapshot.verify_prefix(scope['opening_prefix'], 6060)
    # This applies every immutable canonical question/completion/dependency
    # predicate. No root=None result is mislabeled as historical evidence replay.
    items = canonical.project(events)
    recent = events[6060:]
    need(all(e.get('scope_id') == SCOPE_ID and e['event'] in ('register', 'change', 'attempt')
             for e in recent), 'Unaccounted scope or reopening needs reviewed extension')
    for event in recent:
        refs = event['origin'] if event['event'] == 'register' else event['evidence']
        for ref in refs:
            # New evidence has literal physical pins, and may be staged.
            read_pin(root, ref, snapshot.overlay)
    for cid in deferred:
        for key, value in opening[cid].items():
            if key != 'revisit_after':
                need(items[cid][key] == value, 'Deferred mathematical record changed: ' + cid)
    if mode == 'opening':
        need(len(events) == 6060 and scope.get('closure') is None,
             'Opening needs exact opening ledger and no claimed closure')
        return dict(status='PASS', mode=mode, active=4, mathematical_active=3, operational_active=1, deferred=275, pending=279,
            canonical_commitments=len(opening), activated_watched_handoffs=1,
            inherited_watched_handoffs=275, canonical_event_semantics='complete-prefix',
            historical_evidence='pinned-reviewed-Theory437-closure',
            historical_evidence_replayed=False, campaign_executed=False, automatic_promotions=0)
    need(mode == 'closure', 'Unknown gate mode')
    closure = scope.get('closure')
    need(type(closure) is dict, 'Actual closure evidence required')
    all_pins(root, closure, snapshot.overlay)
    new_ids = {e['commitment_id'] for e in recent if e['event'] == 'register'}
    active_new = unique(closure['new_active_commitment_ids'], 'new active questions')
    deferred_new = unique(closure['new_deferred_commitment_ids'], 'new deferred questions')
    need(not active_new & deferred_new and active_new | deferred_new == new_ids,
         'New discovery disposition incomplete')
    needed = active | active_new
    receipts = {r['commitment_id']: r for r in closure['active_attempt_receipts']}
    need(len(receipts) == len(closure['active_attempt_receipts']) and set(receipts) == needed,
         'Active attempt receipt coverage differs')
    for cid in needed:
        attempts = [e for e in recent if e['event'] == 'attempt' and e['commitment_id'] == cid]
        need(attempts, 'Unattempted active question: ' + cid)
        latest = attempts[-1]
        need(latest['sequence'] > items[cid]['revisit_after'], 'Stale active attempt: ' + cid)
        receipt = receipts[cid]
        need(receipt['attempt_sequence'] == latest['sequence'] and
             receipt['adjudicated_by'] == 'root' and latest.get('adjudicated_by') == 'root' and
             receipt['actual_substantive_pass'] is True and
             receipt['atlas_disposition'] == latest['atlas_disposition'],
             'Actual root-adjudicated attempt/receipt mismatch: ' + cid)
        for lane in LANES:
            need(type(receipt.get(lane)) is list and receipt[lane], 'Missing actual lane: ' + lane)
            for ref in receipt[lane]:
                read_pin(root, ref, snapshot.overlay)
    for cid in deferred_new:
        need(not items[cid]['attempts'] and items[cid]['status'] != 'closed', 'False deferred credit')
    fresh_handoff = {}
    for event in recent:
        if event['event'] in ('change', 'attempt'):
            for cid in sorted(affected_ids(items, event) & (deferred | deferred_new)):
                fresh_handoff.setdefault(cid, []).append(event['sequence'])
    handoff = deepcopy(scope['inherited_deferred_watch_changes'])
    for cid, sequences in fresh_handoff.items():
        handoff.setdefault(cid, []).extend(sequences)
    need(closure['new_deferred_watch_changes'] == fresh_handoff and
         closure['deferred_watch_changes'] == handoff and
         closure['deferred_execution_credit'] == 0, 'Watch conservation or deferred credit failure')
    successor = decode(read_pin(root, closure['successor_scope'], snapshot.overlay))
    all_pins(root, successor, snapshot.overlay)
    pending = {cid for cid, item in items.items() if item['status'] != 'closed'}
    succ_active, succ_deferred = check_partition(successor, pending)
    need(successor['scope_id'] != SCOPE_ID and successor['continuation_gate_required'] is True,
         'Successor needs a separate opening gate')
    for key in ('inherited_complete_scope', 'authorized_detour', 'return_condition'):
        need(successor[key] == scope[key], 'Successor changed ' + key)
    need(successor['opening_event_count'] == len(events), 'Successor omitted latest events')
    snapshot.verify_prefix(successor['opening_prefix'], len(events))
    next_conservation = decode(read_pin(root, successor['conservation_scope'], snapshot.overlay))
    validate_scope(canonical, snapshot, events, next_conservation)
    need(next_conservation['opening_event_count'] == len(events) and
         next_conservation['opening_prefix'] == successor['opening_prefix'] and
         next_conservation['inherited_complete_scope'] == scope['inherited_complete_scope'],
         'Successor conservation omitted current prefix or inherited facets')
    need((needed & pending) == succ_active and (deferred | deferred_new) == succ_deferred,
         'Successor silently deferred paper targets or activated unrelated breadth')
    need(successor['inherited_deferred_watch_changes'] == handoff and
         successor['activated_from_deferred_watch_changes'] == scope['activated_from_deferred_watch_changes'],
         'Successor lost inherited/new or activated historical watches')
    validate_effort(root, closure['paper_to_execution'], snapshot.overlay)
    for lane in RECURRING:
        need(type(closure.get(lane)) is list and closure[lane], 'Missing recurring lane: ' + lane)
        for ref in closure[lane]:
            read_pin(root, ref, snapshot.overlay)
    return dict(status='PASS', mode=mode, active_attempted=len(needed),
        deferred_without_execution_credit=len(succ_deferred), pending=len(pending),
        inherited_watched_handoffs=275, activated_historical_watches=1, newly_changed_deferred=len(fresh_handoff),
        conserved_watched_handoffs=len(handoff), complete_frontier_conserved=True,
        full_frontier_executed=False, historical_evidence_replayed=False,
        detour_continues=True, user_paper_acceptance=False, automatic_promotions=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('opening', 'closure'))
    parser.add_argument('--scope', required=True)
    parser.add_argument('--manifest-pin')
    parser.add_argument('--overlay-root')
    args = parser.parse_args()
    scope = decode(contained(ROOT, args.scope).read_bytes())
    manifest = decode(Path(args.manifest_pin).read_bytes()) if args.manifest_pin else None
    overlay = {}
    if args.overlay_root:
        base = Path(args.overlay_root)
        overlay = {str(f.relative_to(base)): f.read_bytes() for f in
                   (base / 'discovery-frontier/commitment-segments').glob('*') if f.is_file()}
    snapshot = LedgerSnapshot(ROOT, manifest, overlay=overlay)
    canonical, cache, before = load_canonical()
    result = check(ROOT, scope, snapshot, args.mode, canonical=canonical)
    snapshot.finish()
    need(cache.trail(cache.CHECKER) == before, 'Canonical checker changed during invocation')
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
