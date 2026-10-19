#!/usr/bin/env python3
"""Stage the exact Theory435 closure and complete successor; never install.

Requires an explicit root-approved plan containing existing physical evidence
pins. All mathematical statements come from that plan. The reviewed v2 gate
checks the completed staging once; canonical authority and history are retained.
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
from detour_gate_v2 import (all_pins, affected_ids, check, load_canonical,
                           read_pin, validate_effort, validate_scope)
from segmented_ledger_v1 import (LedgerSnapshot, contained, decode, encode,
                                need, pin_bytes, prepare_append)

SCOPE_ID = 'theory435-paper-detour'
OPENING_PATH = 'campaign-code/theory435/continuity/execution-scope-v1.json'
K3 = 'paper-detour-k3-correspondence-projector'
OCTIC = 'paper-detour-octic-nonplane-nonvanishing'
CURVED = 'paper-detour-curved-octic-effective-cycles'
ORBIT = 'paper-detour-octic-orbit-lattice-marking'
ATTEMPT_IDS = (K3, OCTIC, CURVED, ORBIT)
LANES = ('prospective_search', 'source_mechanisms', 'atlas_publication',
         'root_adjudication')
RECURRING = ('four_client_halo', 'fresh_source_readers', 'skeptical_review',
             'trajectory_evaluation')


def pin(path):
    return pin_bytes(path, contained(ROOT, path).read_bytes())


def substantive_text(value, label):
    need(type(value) is str and value.strip() and 'REQUIRED:' not in value,
         'Missing actual text: ' + label)


def pin_list(values, label):
    need(type(values) is list and values, 'Missing pinned evidence: ' + label)
    for ref in values:
        read_pin(ROOT, ref)


def validate_plan(plan):
    need(plan.get('schema') == 'Theory435DetourClosureRootPlan-v1', 'Wrong plan schema')
    need(plan.get('adjudicated_by') == 'root' and plan.get('approved') is True and
         plan.get('template_only') is False, 'Actual root-approved plan required')
    need(type(plan.get('automatic_promotions')) is int and
         plan['automatic_promotions'] == 0, 'Automatic promotion forbidden')
    need(plan['opening_scope']['path'] == OPENING_PATH, 'Wrong Theory435 opening')
    all_pins(ROOT, plan)
    substantive_text(plan['successor_scope_id'], 'successor scope ID')
    need(plan['successor_scope_id'] != SCOPE_ID, 'Successor must have a distinct scope ID')
    q = plan['new_question']
    need(q['commitment_id'] == ORBIT, 'Only the authorized orbit followup may be registered')
    for key in ('question', 'completion_test', 'next_action'):
        substantive_text(q[key], 'new question ' + key)
    for key in ('lines', 'watch_lines', 'watch_inputs', 'related_parent_ids'):
        need(type(q[key]) is list and q[key] and
             all(type(x) is str and x.strip() for x in q[key]) and
             len(q[key]) == len(set(q[key])), 'Malformed new question ' + key)
    need(type(q['dependencies']) is list, 'Missing new question dependencies')
    need(OCTIC in q['related_parent_ids'], 'New orbit question lost its exact producer')
    pin_list(q['origin'], 'new question origin')
    change = plan['change']
    substantive_text(change['reason'], 'change reason')
    pin_list(change['evidence'], 'consolidated change')
    for key in ('lines', 'inputs', 'commitment_ids'):
        values = change['changes'][key]
        need(type(values) is list and all(type(x) is str and x for x in values) and
             len(values) == len(set(values)), 'Malformed change declaration: ' + key)
    need(any(change['changes'].values()), 'Consolidated change declaration is empty')
    need(set(plan['attempts']) == set(ATTEMPT_IDS), 'Exactly four authorized attempts required')
    for cid in ATTEMPT_IDS:
        attempt = plan['attempts'][cid]
        need(attempt['outcome'] == ('closed' if cid == OCTIC else 'partial'),
             'Unauthorized outcome for ' + cid)
        for key in ('result', 'next_action'):
            substantive_text(attempt[key], cid + ' ' + key)
        pin_list(attempt['evidence'], cid + ' actual attempt')
        need(type(attempt['revisit_triggers']) is list and attempt['revisit_triggers'],
             'Missing precise revisit triggers for ' + cid)
        for trigger in attempt['revisit_triggers']:
            substantive_text(trigger, cid + ' revisit trigger')
        disposition = attempt['atlas_disposition']
        need(disposition.get('status') in ('published', 'candidate',
             'bounded-obstruction', 'unchanged'), 'Invalid atlas disposition for ' + cid)
        if disposition['status'] == 'unchanged':
            substantive_text(disposition.get('reason'), cid + ' unchanged reason')
        if disposition['status'] == 'published':
            need(type(disposition.get('record_ids')) is list and disposition['record_ids'],
                 'Published disposition requires actual record IDs for ' + cid)
        for lane in LANES:
            pin_list(attempt[lane], cid + ' ' + lane)
    validate_effort(ROOT, plan['paper_to_execution'])
    for lane in RECURRING:
        pin_list(plan[lane], lane)


def make_events(plan, opening_items, first_sequence):
    """Pure event construction; root plan text is never replaced by a template."""
    q = plan['new_question']
    need(ORBIT not in opening_items, 'Orbit followup is already registered')
    need(all(cid in opening_items for cid in q['related_parent_ids']),
         'New question names an absent parent')
    registration = dict(schema='ResearchCommitmentEvent-v1', sequence=first_sequence,
        event='register', scope_id=SCOPE_ID, commitment_id=ORBIT, status='pending',
        automatic_promotions=0, **{k:deepcopy(q[k]) for k in
            ('question', 'completion_test', 'next_action', 'lines', 'dependencies',
             'related_parent_ids', 'watch_lines', 'watch_inputs', 'origin')})
    registration['parent_binding'] = ('Exact orbit/lattice followup of the completed octic '
        'nonvanishing detector. Broad parents stay deferred and are not discharged.')
    change = dict(schema='ResearchCommitmentEvent-v1', sequence=first_sequence + 1,
        event='change', scope_id=SCOPE_ID, automatic_promotions=0,
        **deepcopy(plan['change']))
    events = [registration, change]
    receipts = []
    for cid in ATTEMPT_IDS:
        data = plan['attempts'][cid]
        item = q if cid == ORBIT else opening_items[cid]
        event = dict(schema='ResearchCommitmentEvent-v1', sequence=first_sequence + len(events),
            event='attempt', scope_id=SCOPE_ID, commitment_id=cid,
            question_addressed=item['question'], outcome=data['outcome'],
            adjudicated_by='root', automatic_promotions=0,
            # The preceding consolidated change already declares these producers.
            changes=dict(lines=[], inputs=[], commitment_ids=[]),
            **{k:deepcopy(data[k]) for k in
               ('result', 'next_action', 'evidence', 'atlas_disposition', 'revisit_triggers')})
        if cid == OCTIC:
            event['completion_test_addressed'] = item['completion_test']
            event['residual_commitment_ids'] = [ORBIT]
        events.append(event)
        receipts.append(dict(commitment_id=cid, attempt_sequence=event['sequence'],
            adjudicated_by='root', actual_substantive_pass=True,
            atlas_disposition=deepcopy(data['atlas_disposition']),
            **{lane:deepcopy(data[lane]) for lane in LANES}))
    return events, receipts


def write_once(path, value, *, raw=False):
    data = value if raw else encode(value)
    path.parent.mkdir(parents=True, exist_ok=True)
    need(not path.exists() or path.read_bytes() == data,
         'Staging artifact already differs; select a new output directory: ' + str(path))
    if not path.exists():
        path.write_bytes(data)
    return pin_bytes(str(path.relative_to(ROOT)), data)


def stage(plan_path, output_dir):
    plan_raw = contained(ROOT, plan_path).read_bytes()
    plan = decode(plan_raw)
    validate_plan(plan)
    output = contained(ROOT, output_dir)
    need(output.is_relative_to(HERE) and output != HERE,
         'Output must be a child of closure-engineering')
    opening = decode(read_pin(ROOT, plan['opening_scope']))
    need(opening['scope_id'] == SCOPE_ID and opening['opening_event_count'] == 6041 and
         plan['expected_manifest'] == opening['opening_prefix']['manifest'],
         'Plan is not bound to the installed Theory435 opening')
    need(len(opening['deferred_commitment_ids']) == 275 and
         set(opening['active_commitment_ids']) == {K3, OCTIC, CURVED}, 'Changed opening partition')
    baseline = LedgerSnapshot(ROOT, plan['expected_manifest'])
    history = list(baseline.iter_events())
    need(len(history) == 6041, 'Expected exactly the installed opening ledger')
    canonical, cache_module, checker_before = load_canonical()
    opening_items = canonical.project(history)
    suffix_events, receipts = make_events(plan, opening_items, len(history) + 1)
    need(len(suffix_events) == 6, 'Closure must have exactly six new events')
    final_events = history + suffix_events
    final_items = canonical.project(final_events)
    deferred = set(opening['deferred_commitment_ids'])
    for cid in deferred:
        for key in opening_items[cid]:
            if key != 'revisit_after':
                need(final_items[cid][key] == opening_items[cid][key],
                     'Deferred commitment mutated: ' + cid + ' / ' + key)
    need(final_items[OCTIC]['status'] == 'closed', 'Exact octic target was not closed')
    active_next = [K3, CURVED, ORBIT]
    need(all(final_items[cid]['status'] == 'partial' for cid in active_next),
         'Unfinished active question lost its partial status')
    pending = [cid for cid, item in final_items.items() if item['status'] != 'closed']
    need(set(pending) == deferred | set(active_next) and len(pending) == 278,
         'Complete successor conservation failed')
    handoff = {}
    for event in suffix_events:
        if event['event'] in ('change', 'attempt'):
            for cid in sorted(affected_ids(final_items, event) & deferred):
                handoff.setdefault(cid, []).append(event['sequence'])
    suffix = b''.join(encode(event) for event in suffix_events)
    append = prepare_append(baseline, suffix)
    overlay_root = output / 'staged-publication'
    artifacts = [write_once(output / 'events.jsonl', suffix, raw=True)]
    for path, raw in append.outputs.items():
        artifacts.append(write_once(overlay_root / path, raw, raw=True))
    manifest_ref = write_once(output / 'manifest-pin.json', append.manifest_ref)
    artifacts.append(manifest_ref)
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
        conservation_scope=conservation_ref,
        inherited_complete_scope=opening['inherited_complete_scope'],
        authorized_detour=opening['authorized_detour'], active_commitment_ids=active_next,
        deferred_commitment_ids=opening['deferred_commitment_ids'],
        exact_activated_dependency_facets=[], inherited_deferred_watch_changes=handoff,
        detour_status='continuing', user_acceptance_recorded=False,
        full_frontier_execution_claimed=False, return_condition=opening['return_condition'],
        continuation_gate_required=True,
        continuation_notice='Theory435 v2 gate verifies this handoff only. Successor execution '
                            'requires a newly reviewed scope-specific continuation gate.',
        previous_execution_scope=plan['opening_scope'], closure=None)
    successor_ref = write_once(output / 'successor-execution-scope.json', successor)
    artifacts.append(successor_ref)
    executed = deepcopy(opening)
    executed['closure'] = dict(new_active_commitment_ids=[ORBIT], new_deferred_commitment_ids=[],
        active_attempt_receipts=receipts, deferred_watch_changes=handoff,
        deferred_execution_credit=0, successor_scope=successor_ref,
        paper_to_execution=deepcopy(plan['paper_to_execution']),
        **{lane:deepcopy(plan[lane]) for lane in RECURRING})
    executed_ref = write_once(output / 'executed-detour-scope.json', executed)
    artifacts.append(executed_ref)
    cache = cache_module.EvidenceCache(canonical)
    with cache.installed():
        gate_receipt = check(ROOT, executed, append.snapshot, 'closure', canonical=canonical)
        cache.finish()
    append.snapshot.finish()
    need(cache_module.trail(cache_module.CHECKER) == checker_before and
         sha256(cache_module.CHECKER.read_bytes()).hexdigest() == cache_module.EXPECTED_CHECKER_SHA256,
         'Canonical checker changed during staging')
    # Input files may not be silently edited while their closure is checked.
    need(contained(ROOT, plan_path).read_bytes() == plan_raw, 'Root plan changed during staging')
    all_pins(ROOT, plan)
    artifacts.append(write_once(output / 'closure-gate-receipt.json', gate_receipt))
    result = dict(schema='Theory435ClosureStaging-v1', status='STAGED-CLOSURE-GATE-PASS',
        root_plan=pin_bytes(plan_path, plan_raw), builder=pin(str(Path(__file__).relative_to(ROOT))),
        reviewed_gate=pin('campaign-code/theory435/continuity/detour_gate_v2.py'),
        canonical_adapter=pin('campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py'),
        ledger_adapter=pin('campaign-code/theory424/ledger-engineering/segmented_ledger_v1.py'),
        baseline_manifest=plan['expected_manifest'], proposed_manifest=append.manifest_ref,
        registration_count=1, change_count=1, actual_attempt_count=4,
        exact_closed_commitment_ids=[OCTIC], partial_commitment_ids=active_next,
        pending=278, active_unfinished=3, deferred=275, deferred_changed=len(handoff),
        executed_scope=executed_ref, successor_execution_scope=successor_ref,
        successor_conservation_scope=conservation_ref, artifacts=artifacts,
        staged_publication_directory=str(overlay_root.relative_to(ROOT)),
        root_installation_required=True, installed_events=0,
        full_frontier_execution_claimed=False, detour_continues=True,
        user_paper_acceptance=False, automatic_promotions=0)
    write_once(output / 'staging-manifest.json', result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan', required=True, help='Root-approved existing evidence plan, repository-relative')
    parser.add_argument('--output-dir', default=str(HERE.relative_to(ROOT) / 'staged-v1'))
    args = parser.parse_args()
    result = stage(args.plan, args.output_dir)
    print(json.dumps({key:result[key] for key in ('status', 'proposed_manifest', 'pending',
        'active_unfinished', 'deferred', 'deferred_changed', 'installed_events')}, indent=2))


if __name__ == '__main__':
    main()
