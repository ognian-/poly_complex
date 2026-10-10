"""Independent exact local completion and producer residual accounting."""
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def read(p):
    return json.loads((ROOT / p).read_bytes())


def pin(p):
    b = (ROOT / p).read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=sha256(b).hexdigest())


def normalize_advisory_paths(x):
    if isinstance(x, list):
        return [normalize_advisory_paths(y) for y in x]
    if not isinstance(x, dict):
        return x
    out = {}
    for k, value in x.items():
        if k == 'path' and isinstance(value, str) and Path(value).is_absolute():
            p = Path(value).resolve()
            assert p.is_relative_to(ROOT.resolve()), value
            out[k] = str(p.relative_to(ROOT.resolve()))
        else:
            out[k] = normalize_advisory_paths(value)
    return out


def verify_pin(ref):
    assert not Path(ref['path']).is_absolute()
    assert (ROOT / ref['path']).resolve().is_relative_to(ROOT.resolve())
    assert pin(ref['path']) == {k: ref[k] for k in ['path', 'bytes', 'sha256']}


def main():
    records = read('atlas-deltas/theory372/reviewed-records-v1.json')['records']
    byid = {r['id']: r for r in records}
    inv = read('campaign-code/theory372/continuity-prep/operative-inventory-v1.json')
    inherited = {(r['commitment_id'], r['facet_id']): r for r in inv['incidences']}
    geometry = read('campaign-code/theory372/geometry/local-debt-transitions-v1.json')
    analytic = read('campaign-code/theory372/analytic/local-debt-transitions-v1.json')
    expected = {}
    for group in geometry['completed_local_facets']:
        assert group['old_completion_test_covered'] is True
        for binding in group['exact_old_bindings']:
            pair = (binding['commitment_id'], binding['facet_id'])
            assert pair not in expected
            expected[pair] = dict(binding=normalize_advisory_paths(binding),
                                  literal_old_remaining_operand=binding['old_remaining_operand'])
    assert len(expected) == 7
    for transition in analytic['transitions']:
        binding = transition['binding']
        if binding['facet_id'] == 't371-frontier-domination-log7-S-range-entropy':
            pair = (binding['commitment_id'], binding['facet_id'])
            assert pair not in expected
            expected[pair] = dict(binding=normalize_advisory_paths(binding),
                                  literal_old_remaining_operand=transition['literal_old_remaining_operand'])
    assert len(expected) == 10 and len({f for c, f in expected}) == 4
    lifecycle_path = 'campaign-code/theory372/root/local-debt-lifecycle-v1.json'
    lifecycle = read(lifecycle_path)
    assert lifecycle['adjudicated_by'] == 'root' and lifecycle['automatic_promotions'] == 0
    for k in ['all_broad_original_parents_pending', 'operative_exclusions_are_exact_completed_bindings', 'preserve_all_historical_contexts']:
        assert lifecycle[k] is True
    completed = {(r['commitment_id'], r['facet_id']): r for r in lifecycle['completed_bindings']}
    assert len(completed) == len(lifecycle['completed_bindings']) == 10 and set(completed) == set(expected)
    for pair, r in completed.items():
        assert pair in inherited
        assert r['full_original_binding'] == expected[pair]['binding'], pair
        assert r['literal_old_remaining_operand'] == expected[pair]['literal_old_remaining_operand'], pair
        assert r['status'] == 'completed-local-test' and r['broader_parent_closed'] is False
        assert r['remaining_comparison']
        producer = byid[r['new_scoped_producer']]
        assert producer['record_kind'] == 'scoped-result' and pair[0] in producer['parents']
        for p in r['evidence']:
            verify_pin(p)
    assert lifecycle['partial_transitions']
    for p in lifecycle['partial_transitions']:
        verify_pin(p)
    handoff_path = 'campaign-code/theory372/root/residual-handoff-v1.json'
    handoff = read(handoff_path)
    scoped = {r['id']: r for r in records if r['record_kind'] == 'scoped-result'}
    pending = {r['id']: r for r in records if r['record_kind'] == 'pending-question'}
    assert len(scoped) == 31 and len(pending) == 37
    assert len(handoff['rows']) == len({r['scoped_record'] for r in handoff['rows']}) == 31
    assert {r['scoped_record'] for r in handoff['rows']} == set(scoped)
    assert set(handoff['new_operative_records']) == set(pending) and len(handoff['new_operative_records']) == 37
    assert handoff['all_scoped_residuals_registered'] is True and handoff['automatic_promotions'] == 0
    for row in handoff['rows']:
        s = scoped[row['scoped_record']]
        p = pending[row['pending_record']]
        assert row['literal_remaining_operand'] == s['remaining_operand'] == p['remaining_operand']
        assert set(s['parents']) <= set(p['parents'])
        assert row['broad_parent_closed'] is False and p['full_parent_closed'] is False
    rel = read('campaign-code/theory372/root/local-discharge-relations-v1.json')
    assert len(rel['rows']) == 10 and rel['automatic_promotions'] == 0
    assert {(r['commitment_id'], r['target']) for r in rel['rows']} == set(completed)
    for r in rel['rows']:
        assert r['source'] == completed[(r['commitment_id'], r['target'])]['new_scoped_producer']
        assert r['evidence'] == pin(lifecycle_path)
    receipt = dict(schema='Theory372IndependentLocalLifecycleChecks-v1', status='PASS',
                   exact_completed_binding_pairs=10, exact_completed_distinct_facets=4,
                   geometry_completed_pairs=7, analytic_domination_completed_pairs=3,
                   all_partial_bindings_preserved=True, broader_parent_closures=0,
                   new_scoped_records_with_literal_residual_handoffs=31,
                   new_operative_pending_question_records=37,
                   lifecycle=pin(lifecycle_path), residual_handoff=pin(handoff_path),
                   automatic_promotions=0, native_ports_added=0, authoritative_mutations=0,
                   checker=pin(Path(__file__).relative_to(ROOT)),
                   qualification='Exact structural accounting of the root-selected local completions. Mathematical discharge is supported by separate fresh skeptical reviews and root adjudication.')
    target = OUT / 'local-lifecycle-checks-v1.json'
    assert not target.exists()
    target.write_text(json.dumps(receipt, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status='PASS', receipt=pin(target.relative_to(ROOT))), sort_keys=True))


if __name__ == '__main__':
    main()
