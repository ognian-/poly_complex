"""Final independent saved-branch, ledger and complete successor audit.

Requires actual root completion artifacts. No Source query or theorem replay.
"""
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json
import subprocess

from audit_conservation_v2 import canonical, check_ref, pin, read, reconstruct, walk, zero

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
OPEN = 'campaign-code/theory364/execution-scope-v1.json'
SUCCESSOR = 'planning/after-theory364/scope-v1.json'
CLOSURE = 'campaign-code/theory364/execution-scope-v2.json'


def leaves(value):
    if type(value) is dict:
        return sum((leaves(child) for child in value.values()), Counter())
    if type(value) is list:
        return sum((leaves(child) for child in value), Counter())
    return Counter({canonical(value): 1})


def read_ledger_changes():
    events = [json.loads(line) for line in (ROOT / 'discovery-frontier/commitments-v1.jsonl').read_bytes().splitlines()]
    return [event for event in events[561:] if event['event'] == 'change']


def main():
    opening, successor, closing = map(read, (OPEN, SUCCESSOR, CLOSURE))
    parents = {row['commitment_id']: row for row in opening['questions']}
    newer = {row['commitment_id']: row for row in successor['questions']}
    assert len(parents) == len(newer) == len(successor['questions']) == 63
    assert set(newer) == set(parents) == set(successor['carried_commitment_ids']) == set(successor['must_attempt_commitment_ids'])
    book = read('theory364-discovery-candidates-v2.json')
    assert len(book['facets']) == book['new_local_facets'] == 19
    assert book['adjudicated_by'] == 'root' and book['root_written_admission'] is True
    new_ids = {row['facet_id'] for row in book['facets']}
    alias = {row['full_advisory_proposal_preserved']['facet_id']: row['facet_id']
             for row in book['facets']
             if 'facet_id' in row['full_advisory_proposal_preserved']
             and row['full_advisory_proposal_preserved']['facet_id'] != row['facet_id']}
    assert alias == {
        't364-exact-fermat-deck-chow-matrix-algebra': 't364-fermat-graph-matrix-tensor-cycle-compiler',
        't364-equivariant-reynolds-hermite-chow-choice': 't364-equivariant-averaged-chow-projector-lift',
        't364-joint-intersection-all-S-affine-lift': 't364-joint-snc-all-conic-affine-lifts',
    }
    preserved_fields = 0
    for cid, old in parents.items():
        new = newer[cid]
        assert set(old) <= set(new), ('lost-parent-key', cid)
        for key in ('question', 'completion_test', 'original_registered_next_action', 'pending_candidate_extensions'):
            if key in old:
                assert new[key] == old[key], ('lost-original-parent-field', cid, key)
        assert not leaves(old) - leaves(new), ('lost-literal-leaf-occurrence', cid)
        assert new['status'] == 'partial'
        for key in ('retained_guards', 'source_ids', 'watch_inputs', 'watch_lines', 'accepted_cross_facets',
                    'local_evidence', 'integrated_local_advances', 'current_facet_receiver_interpretations'):
            if key in old:
                assert new[key][:len(old[key])] == old[key], ('lost-inherited-union-prefix', cid, key)
        attached = [facet for facet in book['facets'] if cid in facet['parents']]
        assert new['new_facets_from_theory364'] == new['current_local_inputs_from_theory364'] == attached
        assert {row['facet_id'] for row in attached} <= {row['facet_id'] for row in new['current_facet_receiver_interpretations']}
        preserved_fields += len(old)
    old_variants, old_inc, old_current, old_candidates = reconstruct(opening['questions'])
    new_variants, new_inc, new_current, new_candidates = reconstruct(successor['questions'])
    assert set(old_variants) | new_ids | set(alias) == set(new_variants)
    assert all(records <= new_variants[fid] for fid, records in old_variants.items())
    assert old_inc <= new_inc and old_current <= new_current
    assert old_candidates == new_candidates
    assert set(successor['current_cp_remaining_operands']) == {'CP' + str(i) for i in range(1, 10)}
    assert set(successor['current_prym_remaining_operands']) == {'P' + str(i) for i in range(1, 10)}
    assert len(successor['current_projector_action_remaining_operands']) == 5
    for field in ('new_discoveries', 'new_discoveries_from_theory362', 'new_discoveries_from_theory363',
                  'current_remaining_operands_from_theory362', 'current_remaining_operands_from_theory363',
                  'local_tests_integrated_from_theory362', 'local_tests_integrated_from_theory363'):
        assert successor[field] == opening[field], ('lost-inherited-global-scope-field', field)
    assert successor['new_discoveries_from_theory364']['facets'] == book['facets']
    assert successor['new_discoveries_from_theory364']['author_facet_aliases'] == alias
    first_registered = {}
    for event in read_ledger_changes():
        for facet in event.get('persistent_candidate_extensions', []):
            if facet['facet_id'] in new_ids:
                first_registered.setdefault(facet['facet_id'], facet)
    registered = list(first_registered.values())
    assert len(registered) == 19
    assert successor['new_discoveries_from_theory364']['full_first_registered_variants'] == registered
    for facet in registered:
        assert canonical(facet) in new_variants[facet['facet_id']], ('lost-first-registered-question-variant', facet['facet_id'])
    remaining = successor['current_remaining_operands_from_theory364']
    assert new_ids | set(alias) <= set(remaining) and all(remaining[fid] for fid in new_ids | set(alias))
    assert all(remaining[author] == remaining[root] for author, root in alias.items())

    frozen = read('campaign-code/theory364/postchange/freeze.json')
    receipt = read('campaign-code/theory364/postchange/receipt.json')
    portfolio = read('campaign-code/theory364/discovery-prep/prospective-portfolio-v1.json')
    assert receipt['status'] == 'PASS' and receipt['actual_backend'] == 'theory364_live_search_current'
    assert receipt['uncaptured_branches'] == receipt['native_checker_calls'] == receipt['automatic_promotions'] == 0
    assert receipt['consumed_actual_independent_queries'] == 0
    assert len(receipt['requests']) == receipt['request_count'] == len(frozen['requests']) == 170
    assert Counter(row['kind'] for row in frozen['requests']) == Counter(parent=63, facet=54, candidate=6,
                            **{'cp-test': 9, 'prym-test': 9, 'cp-action': 5, 'new-facet': 19, 'external-source': 5})
    proposal = {row['request_id']: row for row in portfolio['requests']}
    requests = {row['id']: row for row in frozen['requests']}
    branches = Counter()
    for observed in receipt['requests']:
        request = requests[observed['id']]
        check_ref(observed['raw'])
        raw = read(observed['raw']['path'])
        assert raw['request'] == request and raw['source_query_branch_captured'] is True
        assert observed['source_query_branch_captured'] is True
        branches[observed['status']] += 1
        result, error = raw['result'], raw['error']
        assert (result is None) != (error is None)
        if result is not None:
            assert observed['status'] == 'returned-full-portfolio'
            assert result['current_root_adjudication'] == 'theory364-commitment-adjudication-v1.json'
            assert result['current_source_context_manifest'] == 'theory364-source-context-manifest-v1.json'
            assert result['literature_candidates']['native_checker_calls'] == 0
            assert result['current_manual_receiver_bindings']['registry_record_count'] == 80
            assert result['current_manual_receiver_bindings']['native_input_inferred_from_question'] is False
            if request['kind'] == 'external-source':
                assert len(result['reviewed_external_source_candidates']['portfolio']) == request['expected_external_cards']
        else:
            assert observed['status'] == 'bounded-literal-intent-rejection'
            assert error['reason'] in ('declared-intent-not-visible', 'conflicting-declared-intent')
        if request['kind'] == 'parent':
            cid = request['id'][7:]
            assert request['query'] == parents[cid]['question']
            assert raw['exact_context']['rows'][0]['commitment_id'] == cid and len(raw['exact_context']['rows']) == 1
            if result is not None:
                assert result['retained_question_context'] == raw['exact_context']
        if request['id'] in proposal:
            assert request['full_context'] == proposal[request['id']]['full_context']
            if request['kind'] != 'parent':
                assert request['query'] == proposal[request['id']]['query']
        zero(raw)
    assert branches['returned-full-portfolio'] == receipt['full_source_portfolios']
    assert branches['bounded-literal-intent-rejection'] == receipt['bounded_literal_rejections']
    assert read('theory363-postchange-observation-boundary-v1.json')['original63_branch_outcomes'] is None

    raw_ledger = (ROOT / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
    prefix = b''.join(raw_ledger.splitlines(keepends=True)[:561])
    assert len(prefix) == opening['opening_prefix']['bytes'] and sha256(prefix).hexdigest() == opening['opening_prefix']['sha256']
    events = [json.loads(line) for line in raw_ledger.splitlines()]
    recent = events[561:]
    changes = [event for event in recent if event['event'] == 'change']
    attempts = [event for event in recent if event['event'] == 'attempt' and event['scope_id'] == opening['scope_id']]
    assert {event['commitment_id'] for event in attempts} == set(parents)
    latest_change = max(event['sequence'] for event in changes)
    assert all(event['sequence'] > latest_change for event in attempts)
    assert all(event['outcome'] == 'partial' for event in attempts)
    assert all(event['question_addressed'] == parents[event['commitment_id']]['question'] for event in attempts)
    assert successor['opening_event_count'] == len(events)
    commands = []
    for command, scope in (('validate', SUCCESSOR), ('closure', CLOSURE)):
        process = subprocess.run(['python3', 'apoly/research_commitments.py', command, '--scope', scope], cwd=ROOT, capture_output=True, text=True)
        assert process.returncode == 0, (command, process.stdout, process.stderr)
        result = json.loads(process.stdout)
        assert result['status'] == 'PASS'
        commands.append(dict(command=command, scope=scope, result=result))
    live = read('campaign-code/theory364/review/runtime/changed-live-controls-receipt-v1.json')
    cli = read('campaign-code/theory364/review/runtime/cli-v1/documented-commands-receipt-v1.json')
    assert live['status'] == cli['status'] == 'PASS'
    assert len(cli['commands']) == 9 and cli['documented_native_positive_compatibility_executions'] == 1
    assert live['original63_Source_queries_replayed'] == 0 and live['native_rejection_checker_calls'] == 1
    for value in (successor, closing, frozen, receipt, book, live, cli, recent):
        zero(value)
    output = dict(schema='Theory364IndependentFinalContinuityAudit-v1', status='PASS',
                  created_utc=datetime.now(timezone.utc).isoformat(), automatic_promotions=0,
                  authority='Independent complete saved artifacts/chronology/coverage audit; root mathematics solely decides local admissions',
                  original_questions=63, inherited_historical_facet_ids=96, inherited_full_variants=166,
                  total_successor_facet_ids=len(new_variants), total_successor_full_variants=sum(map(len, new_variants.values())),
                  new_local_facet_ids=19, retained_author_alias_ids=3, first_registered_new_question_variants=19,
                  retained_candidate_packets=6, retained_cp_tests=9, retained_prym_tests=9, retained_projector_actions=5,
                  inherited_parent_fields_retained=preserved_fields, opening561_prefix_preserved=True,
                  substantive_current_attempts_after_latest_change=len(attempts), latest_change_sequence=latest_change,
                  actual_saved_current4_branches=170, current4_branches=dict(branches),
                  current4_full_original_contexts=63, Theory363_uncaptured_original63_branches='UNKNOWN',
                  source_queries_run_by_audit=0, mathematical_constructors_replayed=0,
                  actual_changed_current4_cli_commands=9, documented_native_compatibility_executions=1,
                  actual_current4_carried_source_card_native_rejection_checkers=1,
                  full_parent_closures=0, record_consistency_commands=commands,
                  inputs=[pin(path) for path in (OPEN, SUCCESSOR, CLOSURE,
                            'campaign-code/theory364/postchange/freeze.json', 'campaign-code/theory364/postchange/receipt.json',
                            'theory364-discovery-candidates-v2.json', 'campaign-code/theory364/review/runtime/changed-live-controls-receipt-v1.json',
                            'campaign-code/theory364/review/runtime/cli-v1/documented-commands-receipt-v1.json',
                            'campaign-code/theory364/review/continuity/final_audit_v1.py')])
    with (OWN / 'final-continuity-receipt-v1.json').open('x') as stream:
        stream.write(json.dumps(output, sort_keys=True, indent=2)+'\n')
    print(json.dumps({key: value for key, value in output.items() if key not in ('inputs', 'record_consistency_commands')}))


if __name__ == '__main__':
    main()
