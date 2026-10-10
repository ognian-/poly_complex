"""Independent final Theory372 successor, ledger and recurrent-lane audit.

Only these review receipts are written. Registered commands already completed
by root are checked against their actual frozen stdout rather than replayed.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from functools import lru_cache
import gzip
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def canonical(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def digest(x):
    return sha256(canonical(x)).hexdigest()


def pin(p):
    b = (ROOT / p).read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=sha256(b).hexdigest())


@lru_cache(maxsize=32)
def read(p):
    raw = (ROOT / p).read_bytes()
    return json.loads(gzip.decompress(raw) if raw.startswith(b'\x1f\x8b') else raw)


def verify_pin(ref):
    assert not Path(ref['path']).is_absolute(), ref['path']
    assert (ROOT / ref['path']).resolve().is_relative_to(ROOT.resolve()), ref['path']
    assert pin(ref['path']) == {k: ref[k] for k in ['path', 'bytes', 'sha256']}, ref['path']


def pointer(value, path):
    assert path.startswith('/')
    for seg in path[1:].split('/'):
        seg = seg.replace('~1', '/').replace('~0', '~')
        value = value[int(seg)] if isinstance(value, list) else value[seg]
    return value


def checked_pointer(ref):
    verify_pin(ref)
    return pointer(read(ref['path']), ref['json_pointer'])


SCOPE_PATH = 'campaign-code/theory372/execution-scope-v1.json'
SUCCESSOR_PATH = 'planning/after-theory372/scope-v1.json'
RECORD_PATH = 'atlas-deltas/theory372/reviewed-records-v1.json'


def complete_root_coverage():
    inv = read('campaign-code/theory372/continuity-prep/operative-inventory-v1.json')
    contexts = read('campaign-code/theory372/continuity-prep/all-context-occurrences-v1.json')['contexts']
    expected = {(r['commitment_id'], r['facet_id']): r for r in inv['incidences']}
    coverage_path = 'campaign-code/theory372/root/complete-receiver-coverage-v1.json'
    coverage = read(coverage_path)
    actual = {(r['commitment_id'], r['facet_id']): r for r in coverage['rows']}
    assert len(actual) == len(coverage['rows']) == 1609 and set(actual) == set(expected)
    for pair, row in actual.items():
        wanted = [contexts[i] for i in expected[pair]['context_indices']]
        assert row['all_literal_context_refs'] == wanted, pair
        assert row['root_adjudicated'] is row['new_receiver_or_source_investigation'] is True
        assert row['original_target_execution_inferred'] is False and row['automatic_promotions'] == 0
        advisory = checked_pointer(row['full_advisory_pass'])
        bound = advisory.get('binding', advisory.get('original_operative_row', advisory))
        assert (bound['commitment_id'], bound['facet_id']) == pair
        assert advisory.get('all_context_refs', advisory.get('complete_context_occurrence_refs')) == wanted
    assert sum(len(r['all_literal_context_refs']) for r in actual.values()) == 4525
    actions = read('campaign-code/theory372/continuity-prep/all-literal-source-actions-v1.json')['source_actions']
    sourcepasses = coverage['source_action_passes']
    assert len(sourcepasses) == 46 and {r['global_literal_action_index'] for r in sourcepasses} == set(range(46))
    for row in sourcepasses:
        old = actions[row['global_literal_action_index']]
        assert row['commitment_id'] == old['commitment_id']
        assert row['full_literal_action_ref'] == old['full_action_ref']
        assert row['literal_action_closed'] is False and row['automatic_promotions'] == 0
        advisory = checked_pointer(row['actual_adjudicated_pass'])
        assert advisory['commitment_id'] == old['commitment_id']
        assert row['source_extent_qualified'] == ('review-integral/' in row['actual_adjudicated_pass']['path'])
    for field in ['root_mathematics', 'reviews', 'independent_complete_coverage']:
        verify_pin(coverage[field])
    assert read(coverage['independent_complete_coverage']['path'])['status'] == 'PASS'
    return dict(root_adjudicated_pairs=1609, literal_full_contexts=4525, root_adjudicated_source_action_addresses=46,
                full_current_advisory_pointer_bindings_checked=True, coverage=pin(coverage_path))


def successor_and_lifecycle():
    before = read(SCOPE_PATH)
    successor = read(SUCCESSOR_PATH)
    records = read(RECORD_PATH)['records']
    byid = {r['id']: r for r in records}
    pending = {r['id']: r for r in records if r['record_kind'] == 'pending-question'}
    scoped = {r['id']: r for r in records if r['record_kind'] == 'scoped-result'}
    oldparents = {q['commitment_id']: q for q in before['questions']}
    newparents = {q['commitment_id']: q for q in successor['questions']}
    assert set(oldparents) == set(newparents) and len(newparents) == len(successor['questions']) == 63
    old_contexts = 0
    new_attachments = Counter()
    literal_q_fields = 0
    oldpairs = set()
    historicalpairs = set()
    for cid, old in oldparents.items():
        new = newparents[cid]
        for key, value in old.items():
            literal_q_fields += 1
            if key == 'current_facet_receiver_interpretations':
                assert new[key][:len(value)] == value, (cid, 'literal historical context prefix')
                old_contexts += len(value)
            else:
                assert new[key] == value, (cid, key, 'old question field changed')
        oldpairs.update((cid, f['facet_id']) for f in old['current_facet_receiver_interpretations'])
        historicalpairs.update((cid, f['facet_id']) for f in new['current_facet_receiver_interpretations'])
        added = new['current_facet_receiver_interpretations'][len(old['current_facet_receiver_interpretations']):]
        attached = {i: r for i, r in pending.items() if cid in r['parents']}
        assert len(added) == len(attached) and {f['facet_id'] for f in added} == set(attached)
        for f in added:
            row = attached[f['facet_id']]
            new_attachments[(cid, row['id'])] += 1
            assert f['current_remaining_operand'] == f['literal_registered_completion_test'] == row['remaining_operand']
            assert f['explicit_prospective_request'] == row['statement']
            assert f['literal_registered_guards'] == row['guards']
            assert f['original_parent_question'] == old['question'] and f['original_parent_completion_test'] == old['completion_test']
            assert f['original_facet_or_broader_parent_closed'] is f['native_receiver_inferred'] is False
            assert f['automatic_promotions'] == 0
            ref = f['full_root_selected_record_ref']
            verify_pin(ref['manifest'])
            assert ref['manifest']['path'] == RECORD_PATH
            assert pointer(records, ref['json_pointer'].removeprefix('/records')) == row
        result = new['root_theory372_result']
        assert result['status'] == 'partial' and result['original_completion_test_not_closed'] is True
        assert set(result['current_scoped_record_ids']) == {i for i, r in scoped.items() if cid in r['parents']}
        assert set(result['new_pending_question_ids']) == set(attached)
    assert old_contexts == 4525 and len(oldpairs) == 1609
    wanted = Counter((p, r['id']) for r in pending.values() for p in r['parents'])
    assert new_attachments == wanted and sum(wanted.values()) == 135
    assert sum(len(q['current_facet_receiver_interpretations']) for q in successor['questions']) == 4660
    assert len(historicalpairs) == 1744 and len({f for c, f in historicalpairs}) == 439
    lifecycle = read('campaign-code/theory372/root/local-debt-lifecycle-v1.json')
    completed = {(r['commitment_id'], r['facet_id']) for r in lifecycle['completed_bindings']}
    assert len(completed) == 10 and completed <= oldpairs
    view_ref = successor['operative_binding_view']
    verify_pin(view_ref)
    view = read(view_ref['path'])
    assert [list(p) for p in sorted(historicalpairs)] == view['all_historical_pairs']
    assert [list(p) for p in sorted(completed)] == view['completed_local_pairs']
    operative = historicalpairs - completed
    assert [list(p) for p in sorted(operative)] == view['operative_pairs']
    assert len(operative) == 1734 and len({f for c, f in operative}) == 435
    assert set(view['pending_record_ids']) == set(pending) and view['scoped_results_are_inputs'] is True
    assert view['historical_contexts_preserved'] is True and view['automatic_promotions'] == 0
    for key in ['residual_handoff', 'local_lifecycle']:
        verify_pin(view[key])
    assert successor['complete_theory372_record_catalog'] == pin(RECORD_PATH)
    assert len(byid) == 68 and len(pending) == 37 and len(scoped) == 31
    bounds = successor['actual_theory372_successor_freeze']
    assert bounds['operative_facets'] == 435 and bounds['operative_bindings'] == 1734
    assert bounds['historical_bindings'] == 1744 and bounds['full_context_occurrences'] == 4660
    assert bounds['completed_local_bindings'] == 10 and bounds['source_actions'] == 46
    assert bounds['all63originalparents_pending'] is bounds['all_old_context_prefixes_preserved'] is True
    assert successor['successor_opened'] is False
    assert pin(SUCCESSOR_PATH)['bytes'] < 100_000_000
    return dict(original_parents=63, literal_old_question_fields=literal_q_fields,
                preserved_literal_old_contexts=4525, exact_new_pending_attachments=135, total_literal_contexts=4660,
                historical_facets=439, historical_pairs=1744, exact_local_completed_pairs=10,
                operative_facets=435, operative_pairs=1734, scoped_inputs=31, new_pending_questions=37,
                successor=pin(SUCCESSOR_PATH), successor_growth_from_opening_bytes=pin(SUCCESSOR_PATH)['bytes']-pin(SCOPE_PATH)['bytes'],
                all_original_source_actions_literally_preserved=True)


def ledger_and_official_receipts():
    scope = read(SCOPE_PATH)
    successor = read(SUCCESSOR_PATH)
    oldparents = {q['commitment_id']: q for q in scope['questions']}
    raw = (ROOT / 'discovery-frontier/commitments-v1.jsonl').read_bytes()
    bound = scope['opening_prefix']
    assert sha256(raw[:bound['bytes']]).hexdigest() == bound['sha256']
    assert len(raw[:bound['bytes']].splitlines()) == scope['opening_event_count'] == 1155
    rows = [json.loads(b) for b in raw.splitlines()]
    assert len(rows) == 1219 and [r['sequence'] for r in rows[1155:]] == list(range(1156, 1220))
    added = rows[1155:]
    assert len(added) == 64 and added[0]['event'] == 'change'
    assert added[0]['scope_id'] == scope['scope_id'] and added[0]['automatic_promotions'] == 0
    attempts = added[1:]
    assert len(attempts) == 63 and {r['commitment_id'] for r in attempts} == set(oldparents)
    assert set(added[0]['changes']['commitment_ids']) == set(oldparents)
    assert set(added[0]['changes']['lines']) == {l for q in oldparents.values() for l in q['lines']}
    for row in attempts:
        old = oldparents[row['commitment_id']]
        assert row['event'] == 'attempt' and row['scope_id'] == scope['scope_id']
        assert row['question_addressed'] == old['question'] and row['original_completion_test'] == old['completion_test']
        assert row['outcome'] == 'partial' and row['full_parent_closed'] is False
        assert row['automatic_promotions'] == 0 and row['adjudicated_by'] == 'root'
        assert row['evidence'] and row['next_action']['original_next_action_retained'] == old['next_action']
        assert row['result']['original_completion_test_not_closed'] is True
        assert row['changes'] == dict(lines=[], inputs=[], commitment_ids=[])
        for ref in row['evidence']:
            checked = checked_pointer(ref)
            assert checked['commitment_id'] == row['commitment_id'] and checked['root_adjudicated'] is True
    assert successor['opening_event_count'] == 1219
    assert successor['opening_prefix'] == dict(bytes=len(raw), sha256=sha256(raw).hexdigest())
    closure_path = 'campaign-code/theory372/root/official-closure-check-v1.json'
    validation_path = 'campaign-code/theory372/root/official-successor-validation-v1.json'
    closure = read(closure_path)
    validation = read(validation_path)
    assert closure['status'] == validation['status'] == 'PASS'
    assert closure['automatic_promotions'] == validation['automatic_promotions'] == 0
    assert closure['attempted'] == 63 and set(closure['pending']) == set(oldparents) and len(closure['pending']) == 63
    assert closure['authority'] == 'coverage only; root mathematics decides conclusions'
    assert validation['pending'] == 63 and validation['commitments'] == 78
    assert validation['all_pending_in_scope'] is True and validation['campaign_executed'] is False
    executed = read('campaign-code/theory372/executed-scope-v1.json')
    assert executed['questions'] == scope['questions']
    assert executed['closure_evidence']['successor_scope'] == [pin(SUCCESSOR_PATH)]
    return dict(preserved_ledger_events=1155, current_events=1219, new_change_events=1,
                later_root_partial_attempts=63, original_parent_closures=0,
                official_stdout=[pin(closure_path), pin(validation_path)], official_statuses=['PASS', 'PASS'],
                ledger=pin('discovery-frontier/commitments-v1.jsonl'),
                qualification='Root ran the registered commands to completion; actual frozen stdout and its exact scope/ledger are independently verified, with no redundant command replay.')


def work_halo_source_and_trajectory():
    records = read(RECORD_PATH)['records']
    byid = {r['id']: r for r in records}
    workmanifest = read('theory372-work-evidence-manifest-v1.json')
    verify_pin(workmanifest['parent'])
    allwork = []
    for ref in workmanifest['works']:
        verify_pin(ref)
        n = int(Path(ref['path']).stem.split('-')[1])
        e = read(f'evidence/Theory372-work-{n}-v1.json')
        allwork += e['records']
        assert e['all_broad_original_parents_pending'] is True and e['automatic_promotions'] == 0
        verify_pin(e['admission'])
        for pinref in e['evidence']:
            verify_pin(pinref)
    assert Counter(allwork) == Counter(byid.keys())
    blind = read('campaign-code/theory372/blind/freeze-v1.json')
    clientpins = [r for r in blind['pins'] if r['path'].startswith('benchmark-clients/')]
    for ref in clientpins:
        verify_pin(ref)
        assert (ROOT / ref['path']).read_bytes() == (ROOT / ref['frozen_path']).read_bytes()
    gates = read('campaign-code/theory372/blind/client-gates-v1.json')
    halo = read('halo-deltas/theory372/manifest.json')
    assert len(gates['clients']) == len(halo['clients']) == 4
    assert gates['hard_obligation_count'] == halo['hard_gates'] == 15
    assert halo['hard_gates_closed'] == 0 and halo['original_ASTs_unchanged'] is True
    assert halo['automatic_promotions'] == 0 and halo['adjudicated_by'] == 'root'
    for ref in [halo['blind'], halo['blind_adjudication'], *halo['conditioned']]:
        verify_pin(ref)
    source = read('theory372-source-context-manifest-v1.json')
    assert source['mirrors_read_only'] is source['after_feedback_retained_in_advisories'] is True
    assert source['automatic_promotions'] == 0
    for ref in [*source['source_before_constructor'], source['current_fullpool_metadata'],
                source['integral_source_extent_qualification'], source['corrected_source_action_bindings']]:
        verify_pin(ref)
    trajectory = read('campaign-code/theory372/trajectory/manifest-v1.json')
    verify_pin(trajectory['dataset'])
    verify_pin(trajectory['model_card'])
    model = read(trajectory['model_card']['path'])
    verify_pin(model['current_evaluation'])
    data = read(trajectory['dataset']['path'])
    assert len(data['rows']) == len(byid) == 68 and {r['record_id'] for r in data['rows']} == set(byid)
    for r in data['rows']:
        assert r['evaluation_only'] is True
        assert r['independent_training_episode'] is r['native_transition_inferred'] is False
        assert r['evidence'] == byid[r['record_id']]['evidence']
    assert trajectory['ESS'] == model['admissible_training_ESS'] == 0
    assert trajectory['prototype_ESS'] == model['prototype_family_ESS'] == 1
    assert trajectory['readiness_gate'] is model['readiness_gate'] is False
    for k in ['training', 'learned_inference', 'RL', 'return_conditioning']:
        assert model[k] is False
    return dict(work_records_exactly_once=68, work_files=len(workmanifest['works']),
                standing_clients=4, hard_gates_preserved_open=15, blind_client_pin_files=len(clientpins),
                source_qualification_pins_checked=True, reference_only_trajectory_records=68,
                admissible_training_ESS=0, prototype_family_ESS=1, readiness_gate=False,
                learned_or_equal_budget_gain_inferred=False)


def main():
    checks = []
    for name, fn in [('exact-root-advisory-pointer-and-full-context-coverage', complete_root_coverage),
                     ('literal-full-successor-and-exact-lifecycle-exclusions', successor_and_lifecycle),
                     ('append-only-ledger-and-completed-official-stdout', ledger_and_official_receipts),
                     ('work-four-client-source-and-trajectory-accounting', work_halo_source_and_trajectory)]:
        try:
            checks.append(dict(id=name, status='PASS', facts=fn()))
        except Exception as e:
            checks.append(dict(id=name, status='FAIL', error=type(e).__name__ + ': ' + str(e)))
        print(name, checks[-1]['status'], flush=True)
    receipt = dict(schema='Theory372IndependentFinalContinuityChecks-v1',
                   status='PASS' if all(r['status'] == 'PASS' for r in checks) else 'FAIL', checks=checks,
                   checker=pin(Path(__file__).relative_to(ROOT)), automatic_promotions=0,
                   Source_instances=0, authoritative_mutations=0, git_mutations=0, mirror_mutations=0,
                   qualification='Actual publication and continuity outputs are checked; the mathematical result reviews remain separate, and actual clean synthesis commit is still a root closure duty.')
    target = OUT / 'final-continuity-checks-v1.json'
    assert not target.exists()
    target.write_text(json.dumps(receipt, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status=receipt['status'], receipt=pin(target.relative_to(ROOT)),
                         failures=[r['id'] for r in checks if r['status'] != 'PASS']), sort_keys=True))
    raise SystemExit(0 if receipt['status'] == 'PASS' else 1)


if __name__ == '__main__':
    main()
