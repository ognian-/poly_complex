#!/usr/bin/env python3
"""Stage a root-adjudicated Theory442 suffix with strict closure type guards.

Only real evidence supplied by root populates events. Question/completion text
is read from the canonical ledger. Mathematical decisions are not inferred.
"""
from copy import deepcopy
from pathlib import Path
import argparse
import json
from detour_gate_v2 import (ROOT, HERE, SCOPE_ID, ACTIVE, LANES, RECURRING, OPENING_COUNT,
    check, read_pin, all_pins, validate_effort, affected_ids, load_canonical,
    validate_scope, LedgerSnapshot, decode, encode, need, pin_bytes, contained)
from segmented_ledger_v1 import prepare_append

OPENING = 'campaign-code/theory442/continuity/execution-scope-v2.json'


def pin(path):
    return pin_bytes(path, contained(ROOT, path).read_bytes())


def text(value, label):
    need(type(value) is str and value.strip() and 'REQUIRED:' not in value,
         'Missing actual substantive text: ' + label)


def pins(values, label):
    need(type(values) is list and values, 'Missing actual evidence: ' + label)
    for ref in values:
        read_pin(ROOT, ref)


def write_once(path, value, *, raw=False):
    data = value if raw else encode(value)
    path.parent.mkdir(parents=True, exist_ok=True)
    need(not path.exists() or path.read_bytes() == data,
         'Staged artifact differs; choose a new version: ' + str(path))
    if not path.exists():
        path.write_bytes(data)
    return pin_bytes(str(path.relative_to(ROOT)), data)


def stage(plan_path, output_dir):
    plan_raw = contained(ROOT, plan_path).read_bytes()
    plan = decode(plan_raw)
    need(plan.get('schema') == 'Theory442DetourClosureRootPlan-v1' and
         plan.get('adjudicated_by') == 'root' and plan.get('approved') is True and
         plan.get('template_only') is False and type(plan.get('automatic_promotions')) is int and
         plan['automatic_promotions'] == 0, 'An actual root-approved closure plan is required')
    all_pins(ROOT, plan)
    need(plan['opening_scope'] == pin(OPENING), 'Plan must name the reviewed Theory442 opening')
    opening = decode(read_pin(ROOT, plan['opening_scope']))
    need(plan['expected_manifest'] == opening['opening_prefix']['manifest'], 'Wrong opening manifest')
    snapshot = LedgerSnapshot(ROOT, plan['expected_manifest'])
    events = list(snapshot.iter_events())
    need(len(events) == OPENING_COUNT, 'Opening prefix changed')
    canonical, cache, before = load_canonical()
    opening_items = canonical.project(events)
    output = contained(ROOT, output_dir)
    need(output.is_relative_to(HERE) and output != HERE, 'Staging must remain inside continuity')
    text(plan['successor_scope_id'], 'successor ID')
    need(plan['successor_scope_id'] != SCOPE_ID, 'Successor must have a new scope ID')
    suffix = []
    new_active, new_deferred = [], []
    questions = plan.get('new_questions', [])
    need(type(questions) is list, 'New questions must be explicit list')
    q_by_id = {}
    for question in questions:
        q = deepcopy(question)
        disposition = q.pop('execution_disposition')
        need(disposition in ('active', 'deferred'), 'New discovery needs explicit execution disposition')
        cid = q['commitment_id']
        need(cid not in opening_items and cid not in q_by_id, 'Duplicate new question')
        q_by_id[cid] = q
        (new_active if disposition == 'active' else new_deferred).append(cid)
        for key in ('question', 'completion_test', 'next_action'):
            text(q[key], key)
        pins(q['origin'], 'new question origin')
        suffix.append(dict(q, schema='ResearchCommitmentEvent-v1', event='register',
            sequence=OPENING_COUNT + 1 + len(suffix), scope_id=SCOPE_ID, status='pending', automatic_promotions=0))
    change = plan['change']
    text(change['reason'], 'producer change')
    pins(change['evidence'], 'producer change')
    need(any(change['changes'].values()), 'Consolidated mathematical changes must be explicit')
    suffix.append(dict(deepcopy(change), schema='ResearchCommitmentEvent-v1', event='change',
        sequence=OPENING_COUNT + 1 + len(suffix), scope_id=SCOPE_ID, automatic_promotions=0))
    needed = ACTIVE | set(new_active)
    need(set(plan['attempts']) == needed, 'Actual attempt portfolio must equal active questions')
    receipts = []
    for cid in sorted(needed):
        data = plan['attempts'][cid]
        item = opening_items.get(cid, q_by_id.get(cid))
        need(data['outcome'] in ('partial', 'blocked', 'closed'), 'Invalid root attempt outcome')
        for key in ('result', 'next_action'):
            text(data[key], cid + '/' + key)
        pins(data['evidence'], cid + ' evidence')
        for lane in LANES:
            pins(data[lane], cid + '/' + lane)
        event = dict(schema='ResearchCommitmentEvent-v1', event='attempt',
            sequence=OPENING_COUNT + 1 + len(suffix), scope_id=SCOPE_ID, commitment_id=cid,
            question_addressed=item['question'], outcome=data['outcome'], adjudicated_by='root',
            automatic_promotions=0, changes=dict(lines=[], inputs=[], commitment_ids=[]),
            **{k:deepcopy(data[k]) for k in ('result', 'next_action', 'evidence',
                                           'atlas_disposition', 'revisit_triggers')})
        if data['outcome'] == 'closed':
            need(data['completion_test_addressed'] == item['completion_test'],
                 'Root must explicitly address the original completion predicate')
            event['completion_test_addressed'] = data['completion_test_addressed']
            event['residual_commitment_ids'] = deepcopy(data['residual_commitment_ids'])
        if data['outcome'] == 'blocked':
            event['blocking_commitment_ids'] = deepcopy(data['blocking_commitment_ids'])
        suffix.append(event)
        receipts.append(dict(commitment_id=cid, attempt_sequence=event['sequence'],
            adjudicated_by='root', actual_substantive_pass=True,
            atlas_disposition=deepcopy(data['atlas_disposition']),
            **{lane:deepcopy(data[lane]) for lane in LANES}))
    final_events = events + suffix
    final = canonical.project(final_events)
    deferred = set(opening['deferred_commitment_ids']) | set(new_deferred)
    fresh = {}
    for event in suffix:
        if event['event'] in ('change', 'attempt'):
            for cid in sorted(affected_ids(final, event) & deferred):
                fresh.setdefault(cid, []).append(event['sequence'])
    handoff = deepcopy(opening['inherited_deferred_watch_changes'])
    for cid, sequences in fresh.items():
        handoff.setdefault(cid, []).extend(sequences)
    pending = sorted(cid for cid, item in final.items() if item['status'] != 'closed')
    next_active = sorted(needed & set(pending))
    need(set(pending) == deferred | set(next_active), 'Complete successor conservation failed')
    validate_effort(ROOT, plan['paper_to_execution'])
    for lane in RECURRING:
        pins(plan[lane], lane)
    suffix_raw = b''.join(encode(event) for event in suffix)
    append = prepare_append(snapshot, suffix_raw)
    artifacts = [write_once(output / 'events.jsonl', suffix_raw, raw=True)]
    overlay_root = output / 'staged-publication'
    for path, raw in append.outputs.items():
        artifacts.append(write_once(overlay_root / path, raw, raw=True))
    artifacts.append(write_once(output / 'manifest-pin.json', append.manifest_ref))
    prefix = append.snapshot.prefix()
    conservation = dict(schema='ResearchCommitmentScope-v1',
        scope_id=plan['successor_scope_id'] + '-conservation', automatic_promotions=0,
        primary_deliverable='searchable typed atlas', opening_event_count=len(final_events),
        opening_prefix=prefix, inherited_complete_scope=opening['inherited_complete_scope'],
        authorized_detour=opening['authorized_detour'], carried_commitment_ids=pending,
        must_attempt_commitment_ids=pending,
        execution_batches=[dict(batch_id='complete-conservation-only', commitment_ids=pending)],
        view_semantics='Complete conservation and return frontier; not full-frontier execution.',
        source_execution_scope=plan['opening_scope'])
    validate_scope(canonical, append.snapshot, final_events, conservation)
    conservation_ref = write_once(output / 'successor-conservation-scope.json', conservation)
    artifacts.append(conservation_ref)
    successor = dict(schema='ResearchDetourExecutionScope-v1', scope_id=plan['successor_scope_id'],
        automatic_promotions=0, primary_deliverable='searchable typed atlas',
        opening_event_count=len(final_events), opening_prefix=prefix,
        conservation_scope=conservation_ref, inherited_complete_scope=opening['inherited_complete_scope'],
        authorized_detour=opening['authorized_detour'], active_commitment_ids=next_active,
        deferred_commitment_ids=sorted(deferred), exact_activated_dependency_facets=[],
        inherited_deferred_watch_changes=handoff,
        activated_from_deferred_watch_changes=deepcopy(opening['activated_from_deferred_watch_changes']),
        detour_status='continuing',
        user_acceptance_recorded=False, full_frontier_execution_claimed=False,
        return_condition=opening['return_condition'], continuation_gate_required=True,
        continuation_notice='Theory442 gate verifies this handoff, not a successor opening.',
        previous_execution_scope=plan['opening_scope'], feedback_question_handoff=plan['successor_feedback_handoff'], closure=None)
    successor_ref = write_once(output / 'successor-execution-scope.json', successor)
    artifacts.append(successor_ref)
    executed = deepcopy(opening)
    executed['closure'] = dict(new_active_commitment_ids=new_active,
        new_deferred_commitment_ids=new_deferred, active_attempt_receipts=receipts,
        new_deferred_watch_changes=fresh, deferred_watch_changes=handoff,
        deferred_execution_credit=0, successor_scope=successor_ref,
        paper_to_execution=deepcopy(plan['paper_to_execution']), feedback_disposition=deepcopy(plan['feedback_disposition']),
        **{lane:deepcopy(plan[lane]) for lane in RECURRING})
    executed_ref = write_once(output / 'executed-detour-scope.json', executed)
    artifacts.append(executed_ref)
    receipt = check(ROOT, executed, append.snapshot, 'closure', canonical=canonical)
    append.snapshot.finish()
    need(cache.trail(cache.CHECKER) == before, 'Canonical checker changed during staging')
    need(contained(ROOT, plan_path).read_bytes() == plan_raw, 'Root plan changed during staging')
    all_pins(ROOT, plan)
    artifacts.append(write_once(output / 'closure-gate-receipt.json', receipt))
    result = dict(schema='Theory442ClosureStaging-v1', status='STAGED-CLOSURE-GATE-PASS',
        root_plan=pin_bytes(plan_path, plan_raw), builder=pin(str(Path(__file__).relative_to(ROOT))),
        reviewed_gate=pin('campaign-code/theory442/continuity/detour_gate_v2.py'),
        baseline_manifest=plan['expected_manifest'], proposed_manifest=append.manifest_ref,
        registration_count=len(questions), change_count=1, actual_attempt_count=len(needed),
        pending=len(pending), active_unfinished=len(next_active), deferred=len(deferred),
        inherited_watched=275, newly_watched=len(fresh), conserved_watched=len(handoff),
        executed_scope=executed_ref, successor_execution_scope=successor_ref,
        successor_conservation_scope=conservation_ref, artifacts=artifacts,
        staged_publication_directory=str(overlay_root.relative_to(ROOT)),
        root_installation_required=True, installed_events=0, automatic_promotions=0)
    write_once(output / 'staging-manifest.json', result)
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', required=True)
    parser.add_argument('--output-dir', default=str(HERE.relative_to(ROOT) / 'staged-v1'))
    args = parser.parse_args()
    result = stage(args.plan, args.output_dir)
    print(json.dumps({key:result[key] for key in ('status', 'proposed_manifest', 'pending',
        'active_unfinished', 'deferred', 'inherited_watched', 'conserved_watched', 'installed_events')}, indent=2))
