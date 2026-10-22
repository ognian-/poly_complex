#!/usr/bin/env python3
"""Theory442-only reviewed-prefix continuation; coverage, never mathematics.

The exact Theory441 closure is the historical evidence boundary. Canonical
event semantics are reapplied to the complete immutable ledger; only evidence
introduced after that reviewed prefix is read again. No historical predicate,
event, or checker is changed. This is not full-frontier execution or paper
acceptance, and is not a gate for opening Theory443.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse
import json
import math
import sys
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'campaign-code/theory435/continuity'))
import importlib.util
_helper_spec = importlib.util.spec_from_file_location('theory435_reviewed_detour_helper',
    ROOT / 'campaign-code/theory435/continuity/detour_gate_v2.py')
_helper = importlib.util.module_from_spec(_helper_spec)
_helper_spec.loader.exec_module(_helper)
read_pin, all_pins, validate_effort, check_partition = (_helper.read_pin, _helper.all_pins,
    _helper.validate_effort, _helper.check_partition)
affected_ids, unique, load_canonical, validate_scope = (_helper.affected_ids, _helper.unique,
    _helper.load_canonical, _helper.validate_scope)
from segmented_ledger_v1 import LedgerSnapshot, decode, encode, need, pin_bytes, contained

SCOPE_ID = 'theory442-paper-detour'
BASELINE = 'abfb7bb139f7a5cc0d6dd82949624748112bde51'
PRIOR = {'path': 'campaign-code/theory441/continuity/staged-v1/successor-execution-scope.json', 'bytes': 29645, 'sha256': 'e33bd68b168c95b46bd4c92a85052902256375b6ac1d8dc691bb43434d9e0f60'}
PRIOR_RECEIPT = {'path': 'campaign-code/theory441/continuity/staged-v1/closure-gate-receipt.json', 'bytes': 420, 'sha256': '3d6b5c20d1861685efc728e96ec426ef66989bf825edfe831dae6330dde72112'}
BACKLOG = {'path': 'theory441-discovery-backlog-v1.json', 'bytes': 299456, 'sha256': 'a4a612b8d29425d272ca0c04646275d70eb1f557a0237fe47b101c399f33170c'}
OPENING_COUNT = 6078
MATH_ACTIVE = {'paper-detour-curved-octic-integral-descent-extension', 'paper-detour-k3-explicit-nikulin-abelian-bridge', 'paper-detour-octic-orbit-lattice-marking'}
ACTIVE = MATH_ACTIVE
LANES = ('prospective_search', 'source_mechanisms', 'atlas_publication', 'root_adjudication')
RECURRING = ('four_client_halo', 'fresh_source_readers', 'skeptical_review', 'trajectory_evaluation')


def check(root, scope, snapshot, mode, *, canonical=None):
    canonical = canonical or load_canonical()[0]
    prior = decode(read_pin(root, PRIOR))
    prior_receipt = decode(read_pin(root, PRIOR_RECEIPT))
    need(prior_receipt['status'] == 'PASS' and prior_receipt['complete_frontier_conserved'] is True,
         'Historical closure has no accepted conservation receipt')
    need(scope['schema'] == 'ResearchDetourExecutionScope-v1' and scope['scope_id'] == SCOPE_ID,
         'This continuation opens Theory442 only')
    need(scope['baseline_commit'] == BASELINE and scope['previous_reviewed_successor'] == PRIOR and
         scope['previous_closure_receipt'] == PRIOR_RECEIPT, 'Wrong reviewed historical boundary')
    gate_path = 'campaign-code/theory442/continuity/detour_gate_v2.py'
    need(scope['continuation_gate'] == pin_bytes(gate_path, contained(root, gate_path).read_bytes()) and
         scope['continuation_gate_required'] is False,
         'Opening must name this exact reviewed continuation implementation')
    need(type(scope['automatic_promotions']) is int and scope['automatic_promotions'] == 0,
         'Automatic promotions must be integer zero')
    all_pins(root, scope, snapshot.overlay)
    # Scheduling and historical watches are copied exactly; the prior operational
    # question is closed, and no registration or activation is inferred here.
    for key in ('inherited_complete_scope', 'authorized_detour', 'return_condition',
                'exact_activated_dependency_facets', 'previous_execution_scope',
                'active_commitment_ids', 'deferred_commitment_ids',
                'activated_from_deferred_watch_changes'):
        need(scope[key] == prior[key], 'Continuation altered inherited ' + key)
    need(scope['opening_event_count'] == OPENING_COUNT, 'Wrong reviewed event prefix')
    # Exactly one reviewed opening refinement extends the historical boundary.
    snapshot.verify_prefix(prior['opening_prefix'], 6077)
    opening_event = decode(read_pin(root, scope['feedback_registration']))
    all_events = list(snapshot.iter_events())
    need(len(all_events) >= OPENING_COUNT and all_events[6077] == opening_event and
         opening_event['event'] == 'change' and opening_event['sequence'] == 6078 and
         opening_event['scope_id'] == 'theory442-feedback-opening' and
         opening_event['mathematical_execution_claimed'] is False and
         opening_event['new_parent_registrations'] == 0 and
         opening_event['changes'] == dict(lines=[], inputs=[], commitment_ids=sorted(ACTIVE)),
         'Opening must append exactly the accepted feedback refinement, not an attempt or parent')
    old_items = canonical.project(all_events[:6077])
    changed_deferred = affected_ids(old_items, opening_event) & set(prior['deferred_commitment_ids'])
    opening_watch = deepcopy(prior['inherited_deferred_watch_changes'])
    for cid in sorted(changed_deferred):
        opening_watch.setdefault(cid, []).append(6078)
    need(scope['inherited_deferred_watch_changes'] == opening_watch,
         'Opening refinement lost a deferred dependency watch')
    need(scope['inherited_facet_backlog'] == BACKLOG, 'Wrong inherited facet frontier')
    backlog = decode(read_pin(root, BACKLOG))
    contract = decode(read_pin(root, scope['prospective_contract']))
    need(contract['schema'] == 'Theory442ProspectiveContinuityContract-v1' and
         contract['scope_id'] == SCOPE_ID and contract['baseline_commit'] == BASELINE and
         type(contract['automatic_promotions']) is int and contract['automatic_promotions'] == 0,
         'Invalid prospective contract authority')
    expected_summary = dict(total=492, closed=214, unfinished=278, active=3,
        mathematical_active=3, operational_active=0, original_deferred=275, events=6078)
    summary = contract['canonical_summary']
    need(all(type(summary.get(key)) is int and summary[key] == value
             for key, value in expected_summary.items()),
         'Prospective contract canonical counts differ from reviewed prefix')
    need(set(contract['active_commitments']) == ACTIVE, 'Incomplete active contract')
    for entry in backlog['active']:
        current = contract['active_commitments'][entry['commitment_id']]
        need(current['facets'] == entry['facets'], 'Inherited active facets changed')
    need(sum(len(entry['facets']) for entry in backlog['active']) == 19,
         'Inherited nineteen-facet frontier changed')
    need(contract['adjudication_owner'] == 'root', 'Root owns mathematical adjudication')
    supplement = decode(read_pin(root, contract['paper_finalization_supplement']))
    need(supplement['schema'] == 'Theory442PaperFinalizationScopeSupplement-v1' and
         supplement['facet_count'] == 19 and supplement['manuscript_count'] == 2 and
         supplement['research_direction_count'] == 3 and
         supplement['inherited_detour'] == scope['authorized_detour'] and
         supplement['complete_return_frontier'] == scope['conservation_scope'],
         'Paper-finalization scope must preserve the exact inherited detour/frontier')
    expected_facets = {(cid, f['facet']) for cid, entry in contract['active_commitments'].items() for f in entry['facets']}
    actual_facets = {(entry['commitment_id'], entry['facet']) for entry in supplement['facet_treatment']}
    need(len(supplement['facet_treatment']) == 19 and actual_facets == expected_facets and
         all(entry['new_mathematical_execution_claimed'] is False and entry['parent_closed'] is False
             for entry in supplement['facet_treatment']), 'Editorial facet coverage cannot manufacture mathematical execution')
    feedback = decode(read_pin(root, supplement['feedback_question_supplement']))
    need(feedback['schema'] == 'Theory442FeedbackQuestionSupplement-v1' and
         feedback['question_count'] == len(feedback['questions']) and
         len({q['question_id'] for q in feedback['questions']}) == len(feedback['questions']),
         'Missing or duplicate feedback subquestions')
    need(all((q['commitment_id'], q['facet']) in expected_facets and
             q['new_parent_registration'] is False and
             q['mathematical_claim_accepted'] is False and
             q['optional_extension_is_exit_prerequisite'] is False
             for q in feedback['questions']), 'Feedback changed parent/facet or promotion boundary')
    expected_refinements = [dict(question_id=q['question_id'], commitment_id=q['commitment_id'],
        facet=q['facet'], question=q['question'], completion_test=q['completion_test'],
        disposition=q['disposition']) for q in feedback['questions']]
    need(opening_event['question_refinements'] == expected_refinements and
         supplement['feedback_question_supplement'] in opening_event['evidence'],
         'Canonical opening refinement does not bind every exact feedback question')
    need({q['question_id'] for q in feedback['questions']} ==
         {qid for f in supplement['facet_treatment'] for qid in f['feedback_question_ids']},
         'Accepted feedback disappeared from facet treatment')
    need(scope['activated_from_deferred_watch_changes'] ==
         {'search-native-policy-migration-437': [6055]}, 'Archived operational watch changed')
    need(all(6066 in sequences and 6070 in sequences and 6074 in sequences for sequences in scope['inherited_deferred_watch_changes'].values()),
         'Lost inherited producer changes6066/6070/6074')
    effort = contract['protected_effort']
    allocation = effort['allocation']
    need(type(allocation) is list and allocation, 'Missing implementation allocation')
    need(all(type(x['units']) is int and type(x['source_to_execution_units']) is int
             and x['units'] > 0 and 0 <= x['source_to_execution_units'] <= x['units']
             for x in allocation), 'Invalid planned substantive effort units')
    total = sum(x['units'] for x in allocation)
    implemented = sum(x['source_to_execution_units'] for x in allocation)
    need(type(effort['planned_total_units']) is int and
         type(effort['planned_source_to_execution_units']) is int and
         effort['planned_total_units'] == total and
         effort['planned_source_to_execution_units'] == implemented and
         4 * implemented >= total and effort['actual_reconciliation_required'] is True,
         'Protected implementation effort allocation is incomplete')
    for key in ('minimum_fraction', 'planned_fraction'):
        value = effort[key]
        need(type(value) in (int, float) and
             (type(value) is int or math.isfinite(value)),
             'Declared effort fractions must be finite nonboolean numbers')
    need(Fraction(effort['minimum_fraction']) == Fraction(1, 4) and
         Fraction(effort['planned_fraction']) == Fraction(implemented, total),
         'Declared protected effort fractions disagree with actual allocation')
    events = list(snapshot.iter_events())
    conservation = decode(read_pin(root, scope['conservation_scope'], snapshot.overlay))
    opening = validate_scope(canonical, snapshot, events, conservation)
    need(conservation['opening_event_count'] == OPENING_COUNT and
         conservation['opening_prefix'] == scope['opening_prefix'], 'Conservation prefix mismatch')
    for cid in ACTIVE:
        for key in ('question', 'completion_test', 'dependencies', 'watch_lines', 'watch_inputs'):
            need(contract['active_commitments'][cid][key] == opening[cid][key],
                 'Prospective contract altered canonical ' + key + ': ' + cid)
    need(len(opening) == 492 and sum(item['status'] == 'closed' for item in opening.values()) == 214,
         'Wrong canonical492/214 boundary')
    pending_open = {cid for cid, item in opening.items() if item['status'] != 'closed'}
    active, deferred = check_partition(scope, pending_open)
    need(active == ACTIVE and len(deferred) == 275 and len(pending_open) == 278 and
         len(scope['inherited_deferred_watch_changes']) == 275, 'Unexpected inherited partition')
    snapshot.verify_prefix(scope['opening_prefix'], OPENING_COUNT)
    # This applies every immutable canonical question/completion/dependency
    # predicate. No root=None result is mislabeled as historical evidence replay.
    items = canonical.project(events)
    recent = events[OPENING_COUNT:]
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
        need(len(events) == OPENING_COUNT and scope.get('closure') is None,
             'Opening needs exact opening ledger and no claimed closure')
        return dict(status='PASS', mode=mode, active=3, mathematical_active=3, operational_active=0, deferred=275, pending=278,
            canonical_commitments=len(opening), activated_watched_handoffs=1,
            inherited_watched_handoffs=275, canonical_event_semantics='complete-prefix',
            historical_evidence='pinned-reviewed-Theory441-closure',
            historical_evidence_replayed=False, campaign_executed=False, automatic_promotions=0)
    need(mode == 'closure', 'Unknown gate mode')
    closure = scope.get('closure')
    need(type(closure) is dict, 'Actual closure evidence required')
    need(type(closure.get('deferred_execution_credit')) is int and
         closure['deferred_execution_credit'] == 0, 'Deferred execution credit must be integer zero')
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
    need(type(successor.get('automatic_promotions')) is int and
         successor['automatic_promotions'] == 0, 'Successor automatic promotions must be integer zero')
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
    dispositions = decode(read_pin(root, closure['feedback_disposition'], snapshot.overlay))
    need(dispositions.get('adjudicated_by') == 'root' and
         dispositions.get('automatic_promotions') == 0,
         'Root adjudication of feedback dispositions is required')
    rows = dispositions['questions']
    by_id = {q['question_id']: q for q in rows}
    expected = {q['question_id']: q for q in feedback['questions']}
    need(len(rows) == len(by_id) and set(by_id) == set(expected),
         'Closure dropped or invented an accepted feedback question')
    pending_feedback = []
    for qid, original in expected.items():
        row = by_id[qid]
        need(row['commitment_id'] == original['commitment_id'] and
             row['facet'] == original['facet'] and
             row['question'] == original['question'] and
             row['completion_test'] == original['completion_test'],
             'Feedback closure silently narrowed the registered question')
        need(row['status'] in ('addressed', 'narrowed', 'partial', 'pending') and
             row.get('result') and row.get('next_action'), 'Missing actual feedback disposition')
        if original['disposition'] == 'required-revision':
            need(row['status'] in ('addressed', 'narrowed') and row.get('evidence'),
                 'Required paper revision lacks a checked repair or explicit claim narrowing')
        if row['status'] in ('addressed', 'narrowed', 'partial'):
            need(row.get('evidence'), 'Feedback disposition lacks actual evidence')
            for ref in row['evidence']:
                read_pin(root, ref, snapshot.overlay)
        if row['status'] != 'addressed':
            pending_feedback.append(qid)
    handoff_feedback = decode(read_pin(root, successor['feedback_question_handoff'], snapshot.overlay))
    handoff_rows = handoff_feedback['questions']
    need(len(handoff_rows) == len({q['question_id'] for q in handoff_rows}) and
         {q['question_id'] for q in handoff_rows} == set(pending_feedback),
         'Successor omitted an unfinished optional or narrowed feedback question')
    for row in handoff_rows:
        need(row == by_id[row['question_id']], 'Successor changed an unfinished feedback question')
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
