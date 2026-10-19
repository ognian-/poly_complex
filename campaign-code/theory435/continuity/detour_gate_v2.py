#!/usr/bin/env python3
"""Theory435-only conservation/active-execution gate; never edits the ledger.

This version validates the original Theory435 opening and its closure handoff.
It is not a successor-campaign opening gate; continuation requires a new reviewed
scope-specific gate. Version1 evidence remains historical and unchanged.

Uses the immutable canonical projection and segment transport. Does not claim to
implement canonical full-frontier closure, mathematical verification, or user
acceptance of a paper. The complete inherited facet scope remains pinned.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import math
from fractions import Fraction
import sys

ROOT = Path(__file__).resolve().parents[3]
ENGINE = ROOT / 'campaign-code/theory424/ledger-engineering'
sys.path.insert(0, str(ENGINE))
from segmented_ledger_v1 import LedgerSnapshot, decode, need, pin_bytes, contained, valid_pin
from research_commitments_segmented_v1 import load_canonical, validate_scope


def read_pin(root, ref, overlay=None):
    valid_pin(ref)
    # Resolve before reading even when bytes are supplied by a staged overlay.
    # This rejects symlinked files/parents, literal escapes and noncanonical paths.
    target = contained(root, ref['path'])
    if overlay is not None and ref['path'] in overlay:
        raw = overlay[ref['path']]
        need(type(raw) is bytes, 'Overlay evidence must be literal bytes')
    else:
        need(target.is_file(), 'Pinned evidence is not a regular file: ' + ref['path'])
        raw = target.read_bytes()
    need(pin_bytes(ref['path'], raw) == ref, 'Changed pin: ' + ref['path'])
    return raw


def validate_effort(root, effort, overlay=None):
    need(isinstance(effort, dict), 'Missing effort reconciliation')
    total = effort.get('actual_units')
    implementation = effort.get('implementation_units')
    for value in (total, implementation):
        need(type(value) in (int, float) and
             (type(value) is int or math.isfinite(value)),
             'Effort counts must be finite nonboolean numbers')
    need(total > 0 and 0 <= implementation <= total,
         'Effort must satisfy total > 0 and 0 <= implementation <= total')
    # Exact comparison avoids overflow/underflow for finite extreme float values.
    need(4 * Fraction(implementation) >= Fraction(total),
         'Protected paper-to-execution allocation not met')
    need(type(effort.get('rationale')) is str and effort['rationale'].strip(),
         'Effort requires a nonempty substantive-work rationale')
    need(effort.get('administration_and_writing_excluded') is True,
         'Effort must exclude administration and manuscript writing')
    evidence = effort.get('evidence')
    need(isinstance(evidence, list) and evidence, 'Effort requires pinned evidence')
    for ref in evidence:
        read_pin(root, ref, overlay)


def all_pins(root, value, overlay=None):
    if isinstance(value, dict):
        if {'path', 'bytes', 'sha256'} <= value.keys():
            read_pin(root, {k: value[k] for k in ('path', 'bytes', 'sha256')}, overlay)
        else:
            for child in value.values():
                all_pins(root, child, overlay)
    elif isinstance(value, list):
        for child in value:
            all_pins(root, child, overlay)


def unique(values, label):
    need(isinstance(values, list) and len(values) == len(set(values)), 'Duplicate/malformed ' + label)
    return set(values)


def check_partition(scope, pending):
    active = unique(scope['active_commitment_ids'], 'active partition')
    deferred = unique(scope['deferred_commitment_ids'], 'deferred partition')
    need(not active & deferred and active | deferred == pending,
         'Active/deferred partition dropped or invented commitments')
    need(scope['full_frontier_execution_claimed'] is False, 'False full-frontier execution claim')
    need(scope['detour_status'] == 'continuing' and scope['user_acceptance_recorded'] is False,
         'Campaign gate cannot certify paper acceptance or detour exit')
    need(scope['automatic_promotions'] == 0, 'Automatic promotion forbidden')
    return active, deferred


def affected_ids(items, event):
    changes = event['changes']
    result = set()
    for cid, item in items.items():
        if item['status'] == 'closed':
            continue
        if (set(item['watch_lines']) & set(changes['lines']) or
            ('all-lines' in item['watch_lines'] and (changes['lines'] or changes['inputs'])) or
            set(item['watch_inputs']) & set(changes['inputs']) or
            set(item['dependencies']) & set(changes['commitment_ids']) or
            cid in changes['commitment_ids']):
            result.add(cid)
    return result


def check(root, scope, snapshot, mode, *, canonical=None):
    """Read-only gate. Closure needs root-authored evidence and latest successor."""
    canonical = canonical or load_canonical()[0]
    all_pins(root, scope, snapshot.overlay)
    need(scope['schema'] == 'ResearchDetourExecutionScope-v1', 'Wrong detour schema')
    need(scope['scope_id'] == 'theory435-paper-detour',
         'This gate is Theory435-only; successor opening needs a reviewed continuation gate')
    conservation = decode(read_pin(root, scope['conservation_scope']))
    all_pins(root, conservation, snapshot.overlay)
    inherited = decode(read_pin(root, scope['inherited_complete_scope']))
    supplement = decode(read_pin(root, scope['authorized_detour']))
    all_pins(root, supplement)
    need(conservation['inherited_complete_scope'] == scope['inherited_complete_scope'] ==
         supplement['preserved_full_frontier'], 'Inherited complete facet frontier replaced')
    need(scope['return_condition'] == supplement['return_rule'], 'Return condition changed')
    events = list(snapshot.iter_events())
    opening = validate_scope(canonical, snapshot, events, conservation)
    need(scope['opening_event_count'] == conservation['opening_event_count'], 'Opening mismatch')
    snapshot.verify_prefix(scope['opening_prefix'], scope['opening_event_count'])
    need(scope['opening_prefix'] == conservation['opening_prefix'], 'Different opening prefix')
    pending_open = {cid for cid, item in opening.items() if item['status'] != 'closed'}
    active, deferred = check_partition(scope, pending_open)
    baseline_count = inherited['opening_event_count']
    baseline = canonical.project(events[:baseline_count])
    baseline_pending = {cid for cid, item in baseline.items() if item['status'] != 'closed'}
    need(len(baseline_pending) == supplement['preserved_canonical_counts']['pending'] == 275,
         'Baseline pending commitments changed')
    snapshot.verify_prefix(inherited['opening_prefix'], baseline_count)
    required = {x['id'] for x in supplement['mandatory_registration_items']}
    need(len(required) == 3 and required == active, 'Opening must activate exactly three accepted paper questions')
    registration = events[baseline_count:conservation['opening_event_count']]
    need(len(registration) == 3 and {e.get('commitment_id') for e in registration} == required and
         all(e['event'] == 'register' for e in registration), 'Unexpected opening registration suffix')
    by_id = {e['commitment_id']: e for e in registration}
    for question in supplement['mandatory_registration_items']:
        event = by_id[question['id']]
        need(event['question'] == question['question'] and
             event['completion_test'] == question['completion_test'] and
             event['next_action'] == question['next_action'], 'Registered question narrowed or changed')
        need(event['related_parent_ids'] == question['candidate_parent_ids'] and
             all(cid in baseline for cid in event['related_parent_ids']), 'Parent relation lost')
    for facet in scope['exact_activated_dependency_facets']:
        need(facet['parent_commitment_id'] in deferred and facet['consumer_id'] in active and
             facet.get('facet') and facet.get('evidence') and facet['adjudicated_by'] == 'root',
             'Dependency facet activation needs precise root-reviewed binding')
    for cid in baseline:
        need(opening[cid] == baseline[cid], 'Opening rewrote inherited commitment: ' + cid)
    need(baseline_pending <= active | deferred, 'Inherited pending commitment dropped')
    # Cheap exact schema/semantics rejection precedes historical evidence I/O.
    # Successful outputs still require the complete canonical root-aware pass.
    items = canonical.project(events)
    # Deferred mathematical status/attempts are invariant. Watch-trigger metadata
    # may change, but is explicitly retained in the closure handoff below.
    for cid in deferred:
        need(items[cid]['status'] == opening[cid]['status'] and
             items[cid]['attempts'] == opening[cid]['attempts'],
             'Deferred question falsely attempted or closed: ' + cid)
    if mode == 'opening':
        need(len(events) == scope['opening_event_count'], 'Opening gate requires opening ledger only')
        canonical.project(events, root)
        return dict(status='PASS', mode=mode, active=len(active), deferred=len(deferred),
                    pending=len(pending_open), campaign_executed=False, automatic_promotions=0)
    need(mode == 'closure', 'Unknown gate mode')
    closure = scope.get('closure')
    need(isinstance(closure, dict), 'Missing actual closure evidence')
    need(closure.get('successor_scope'), 'Missing complete successor scope')
    all_pins(root, closure, snapshot.overlay)
    recent = events[scope['opening_event_count']:]
    relevant = [e for e in recent if e.get('scope_id') == scope['scope_id']]
    need(len(relevant) == len(recent), 'Unaccounted events from another scope')
    need(all(e['event'] in ('register', 'attempt', 'change') for e in recent),
         'Reopening requires an explicit new detour-scope revision')
    new_ids = {e['commitment_id'] for e in recent if e['event'] == 'register'}
    active_new = unique(closure['new_active_commitment_ids'], 'new active questions')
    deferred_new = unique(closure['new_deferred_commitment_ids'], 'new deferred questions')
    need(not active_new & deferred_new and active_new | deferred_new == new_ids,
         'New discoveries lack disjoint active/deferred disposition')
    needed = active | active_new
    receipts = {r['commitment_id']: r for r in closure['active_attempt_receipts']}
    need(len(receipts) == len(closure['active_attempt_receipts']) and set(receipts) == needed,
         'Active attempt receipt coverage differs')
    for cid in needed:
        item = items[cid]
        attempts = [e for e in recent if e['event'] == 'attempt' and e['commitment_id'] == cid]
        need(attempts, 'Unattempted active question: ' + cid)
        latest = attempts[-1]
        need(latest['sequence'] > item['revisit_after'], 'Stale active attempt after watched change: ' + cid)
        receipt = receipts[cid]
        need(receipt['attempt_sequence'] == latest['sequence'], 'Attempt receipt is not latest actual event')
        need(receipt['adjudicated_by'] == 'root', 'Receiver-local root adjudication required')
        need(receipt['atlas_disposition'] == latest['atlas_disposition'], 'Atlas disposition mismatch')
        for lane in ('prospective_search', 'source_mechanisms', 'atlas_publication', 'root_adjudication'):
            need(receipt.get(lane), 'Missing active execution lane: ' + lane)
            for ref in receipt[lane]:
                read_pin(root, ref)
        need(receipt['actual_substantive_pass'] is True, 'Scheduling is not a substantive pass')
    for cid in deferred_new:
        need(not items[cid]['attempts'] and items[cid]['status'] != 'closed', 'False new-deferred closure')
    change_handoff = {}
    for e in recent:
        if e['event'] in ('change', 'attempt'):
            for cid in affected_ids(items, e) & (deferred | deferred_new):
                change_handoff.setdefault(cid, []).append(e['sequence'])
    need(closure['deferred_watch_changes'] == change_handoff, 'Deferred watched-change handoff incomplete')
    need(closure['deferred_execution_credit'] == 0, 'Deferred execution credit forbidden')
    successor = decode(read_pin(root, closure['successor_scope']))
    all_pins(root, successor, snapshot.overlay)
    current_pending = {cid for cid, item in items.items() if item['status'] != 'closed'}
    succ_active, succ_deferred = check_partition(successor, current_pending)
    need(successor['inherited_complete_scope'] == scope['inherited_complete_scope'] and
         successor['authorized_detour'] == scope['authorized_detour'], 'Successor loses inherited facets/detour')
    need(successor['opening_event_count'] == len(events), 'Successor omits latest events')
    snapshot.verify_prefix(successor['opening_prefix'], len(events))
    successor_conservation = decode(read_pin(root, successor['conservation_scope']))
    validate_scope(canonical, snapshot, events, successor_conservation)
    need(successor_conservation['opening_event_count'] == len(events) and
         successor_conservation['inherited_complete_scope'] == scope['inherited_complete_scope'],
         'Successor conservation omitted latest ledger or inherited facets')
    need((needed & current_pending) <= succ_active, 'Unfinished paper target silently deferred')
    need((deferred | deferred_new) <= succ_active | succ_deferred, 'Successor lost deferred question')
    need(successor['inherited_deferred_watch_changes'] == change_handoff,
         'Successor dropped watched-change handoff')
    need(successor['return_condition'] == scope['return_condition'], 'Successor return condition changed')
    validate_effort(root, closure['paper_to_execution'], snapshot.overlay)
    for lane in ('four_client_halo', 'fresh_source_readers', 'skeptical_review', 'trajectory_evaluation'):
        need(closure.get(lane), 'Missing recurring lane: ' + lane)
        for ref in closure[lane]:
            read_pin(root, ref)
    canonical.project(events, root)
    return dict(status='PASS', mode=mode, active_attempted=len(needed),
                deferred_without_execution_credit=len(deferred | deferred_new),
                pending=len(current_pending), deferred_changed=len(change_handoff),
                complete_frontier_conserved=True, full_frontier_executed=False,
                detour_continues=True, user_paper_acceptance=False, automatic_promotions=0)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=('opening', 'closure'))
    p.add_argument('--scope', required=True)
    p.add_argument('--manifest-pin')
    p.add_argument('--overlay-root', help='Read-only staged segmented publication directory')
    args = p.parse_args()
    scope = decode((ROOT / args.scope).read_bytes())
    manifest = decode(Path(args.manifest_pin).read_bytes()) if args.manifest_pin else None
    overlay = {}
    if args.overlay_root:
        base = Path(args.overlay_root)
        overlay = {str(f.relative_to(base)): f.read_bytes() for f in
                   (base / 'discovery-frontier/commitment-segments').glob('*') if f.is_file()}
    snapshot = LedgerSnapshot(ROOT, manifest, overlay=overlay)
    canonical, cache_module, before = load_canonical()
    cache = cache_module.EvidenceCache(canonical)
    with cache.installed():
        result = check(ROOT, scope, snapshot, args.mode, canonical=canonical)
        cache.finish()
    snapshot.finish()
    need(cache_module.trail(cache_module.CHECKER) == before and
         sha256(cache_module.CHECKER.read_bytes()).hexdigest() == cache_module.EXPECTED_CHECKER_SHA256,
         'Canonical checker changed')
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
