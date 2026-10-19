#!/usr/bin/env python3
"""Stage exactly three accepted questions and compact scopes; never install."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'campaign-code/theory424/ledger-engineering'))
from segmented_ledger_v1 import LedgerSnapshot, prepare_append, encode, pin_bytes, need
from research_commitments_segmented_v1 import load_canonical, validate_scope


def pin(path):
    return pin_bytes(path, (ROOT / path).read_bytes())


def write(name, data):
    path = HERE / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(encode(data))
    return pin(str(path.relative_to(ROOT)))


def main():
    detour_path = 'planning/after-theory434/paper-detour-v1.json'
    detour = json.loads((ROOT / detour_path).read_bytes())
    base = LedgerSnapshot(ROOT, detour['preserved_ledger_manifest'])
    events = list(base.iter_events())
    canonical, _, _ = load_canonical()
    items = canonical.project(events)
    pending = [cid for cid, item in items.items() if item['status'] != 'closed']
    need(len(pending) == 275, 'Wrong preserved pending count')
    registrations = []
    for question in detour['mandatory_registration_items']:
        registrations.append(dict(schema='ResearchCommitmentEvent-v1',
            sequence=len(events) + len(registrations) + 1, event='register',
            scope_id='theory435-paper-detour', commitment_id=question['id'],
            question=question['question'], next_action=question['next_action'],
            completion_test=question['completion_test'], status='pending',
            lines=['hodge', 'compiler'], dependencies=[],
            related_parent_ids=question['candidate_parent_ids'],
            parent_binding='Related broad questions remain deferred; this exact child does not discharge or require execution of their full breadth.',
            watch_lines=['hodge', 'compiler', 'literature', 'search'],
            watch_inputs=[ref['path'] for ref in question['evidence']],
            origin=[pin(detour_path)] + question['evidence'], automatic_promotions=0))
    suffix = b''.join(encode(e) for e in registrations)
    (HERE / 'registration-events-v1.jsonl').write_bytes(suffix)
    plan = prepare_append(base, suffix)
    overlay_root = HERE / 'staged-publication-v1'
    for path, raw in plan.outputs.items():
        target = overlay_root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    write('staged-manifest-pin-v1.json', plan.manifest_ref)
    all_events = events + registrations
    new_ids = [e['commitment_id'] for e in registrations]
    prefix = plan.snapshot.prefix()
    conservation = dict(schema='ResearchCommitmentScope-v1', scope_id='theory435-conservation',
        automatic_promotions=0, primary_deliverable='searchable typed atlas',
        opening_event_count=len(all_events), opening_prefix=prefix,
        inherited_complete_scope=detour['preserved_full_frontier'],
        authorized_detour=pin(detour_path),
        carried_commitment_ids=pending + new_ids, must_attempt_commitment_ids=pending + new_ids,
        execution_batches=[dict(batch_id='complete-conservation-only', commitment_ids=pending + new_ids)],
        view_semantics='Canonical complete conservation view. Historical canonical must_attempt field is preserved; this view is not a claim of execution. Authorized detour gate governs active execution separately.',
        mathematical_execution_credit=0, registration_preparation_only=True,
        baseline=pin('campaign-code/theory435/root/baseline-v1.json'),
        prospective_contract=pin('campaign-code/theory435/root/prospective-contract-v1.json'))
    validate_scope(canonical, plan.snapshot, all_events, conservation)
    conservation_ref = write('conservation-scope-v1.json', conservation)
    scope = dict(schema='ResearchDetourExecutionScope-v1', scope_id='theory435-paper-detour',
        automatic_promotions=0, primary_deliverable='searchable typed atlas',
        opening_event_count=len(all_events), opening_prefix=prefix,
        conservation_scope=conservation_ref, inherited_complete_scope=detour['preserved_full_frontier'],
        authorized_detour=pin(detour_path), active_commitment_ids=new_ids,
        deferred_commitment_ids=pending, exact_activated_dependency_facets=[],
        deferred_facet_rule='All inherited facets, followups, source variants and watched reopening conditions remain pinned unchanged; only the three narrow questions are active.',
        detour_status='continuing', user_acceptance_recorded=False,
        full_frontier_execution_claimed=False, return_condition=detour['return_rule'],
        baseline=conservation['baseline'], prospective_contract=conservation['prospective_contract'],
        registration_suffix=pin('campaign-code/theory435/continuity/registration-events-v1.jsonl'),
        closure=None)
    scope_ref = write('execution-scope-v1.json', scope)
    proposal = dict(schema='DetourOpeningProposal-v1', status='staged-not-installed',
        root_adjudicated=False, automatic_promotions=0, baseline_manifest=base.manifest_ref,
        proposed_manifest=plan.manifest_ref, registration_count=3, pending_before=275,
        pending_after=278, total_after=len(items)+3, active=3, deferred=275,
        conservation_scope=conservation_ref, execution_scope=scope_ref,
        immutable_canonical_checker=pin('apoly/research_commitments.py'),
        canonical_adapter=pin('campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py'),
        staged_publication_directory=str(overlay_root.relative_to(ROOT)))
    write('opening-proposal-v1.json', proposal)
    plan.snapshot.finish()
    print(json.dumps({k:proposal[k] for k in ('status','registration_count','pending_after','active','deferred')}, indent=2))


if __name__ == '__main__':
    main()
