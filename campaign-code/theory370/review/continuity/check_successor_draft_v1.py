"""Independent literal projection audit of the private Theory370 successor.

This only reads inherited evidence and reconstructs record views. It performs no
mathematical trust replay, native constructor call, promotion, or ledger write.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import gzip
import json

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
B = 'campaign-code/theory370/'
PATHS = {}
PINS = {}


def canon(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode()


def pin(p):
    p = str(Path(p).relative_to(ROOT)) if Path(p).is_absolute() else str(p)
    if p not in PINS:
        raw = (ROOT / p).read_bytes()
        PINS[p] = dict(path=p, bytes=len(raw), sha256=sha256(raw).hexdigest())
    return PINS[p]


def read(p):
    p = str(Path(p).relative_to(ROOT)) if Path(p).is_absolute() else str(p)
    if p not in PATHS:
        raw = (ROOT / p).read_bytes()
        PATHS[p] = json.loads(gzip.decompress(raw) if p.endswith('.gz') else raw)
    return PATHS[p]


def at(x, address):
    for k in address.strip('/').split('/') if address.strip('/') else []:
        k = k.replace('~1', '/').replace('~0', '~')
        x = x[int(k)] if isinstance(x, list) else x[k]
    return x


def resolve(ref):
    p = ref.get('manifest', ref)
    assert pin(p['path']) == p
    x = at(read(p['path']), ref.get('json_pointer', ''))
    if 'canonical_sha256' in ref:
        assert sha256(canon(x)).hexdigest() == ref['canonical_sha256']
    return x


original = read(B + 'execution-scope-v1.json')
draft_path = B + 'review/continuity/successor-draft-v1.json'
draft = read(draft_path)
selected_path = B + 'root/selected-records-input-v1.json'
selected = read(selected_path)['records']
inventory_path = B + 'root/operative-inventory-v1.json'
inventory = read(inventory_path)
coverage_path = B + 'review/continuity/complete-receiver-coverage-draft-v1.json'
coverage = read(coverage_path)
index_path = B + 'review/continuity/expected-inventory-index-v1.json'
index = read(index_path)
assert index['exact_original_incidence_prefix'] == inventory['incidences']
assert index['successor_draft'] == pin(draft_path)
assert coverage['operative_inventory'] == pin(inventory_path)
assert coverage['scope'] == pin(B + 'execution-scope-v1.json')
before = {q['commitment_id']: q for q in original['questions']}
after = {q['commitment_id']: q for q in draft['questions']}
assert len(before) == len(after) == 63 and set(before) == set(after)
assert [q['commitment_id'] for q in original['questions']] == [q['commitment_id'] for q in draft['questions']]
for k, v in original.items():
    if k != 'questions':
        assert draft[k] == v, k
records = {r['id']: r for r in selected}
assert len(records) == len(selected)
expected_pairs = {(p, r['id']) for r in selected for p in set(r['parents'])}
actual_contexts, question_pairs, admission_pairs = [], [], []
inherited_occurrences, source_actions, field_checks = 0, 0, []
for cid, q in before.items():
    successor = after[cid]
    recovered = {}
    for k, v in q.items():
        recovered[k] = (successor[k][:len(v)]
                        if k == 'current_facet_receiver_interpretations' else successor[k])
    assert recovered == q, cid
    assert resolve(successor['whole_original_parent_record_from_theory370_opening']) == q
    inherited_occurrences += len(q['current_facet_receiver_interpretations'])
    source_actions += len(q['accepted_pending_source_actions_from_theory368'])
    field_checks.append(dict(commitment_id=cid, inherited_field_count=len(q),
        inherited_parent_canonical_sha256=sha256(canon(q)).hexdigest(),
        complete_reconstructed_parent_equal=True,
        interpretation_prefix_length=len(q['current_facet_receiver_interpretations'])))
    additions = successor['current_facet_receiver_interpretations'][len(q['current_facet_receiver_interpretations']):]
    for f in additions:
        pair = cid, f['facet_id']; r = records[pair[1]]
        assert pair in expected_pairs
        assert f['full_literal_root_selected_record'] == r
        assert resolve(f['full_root_selected_record_ref']) == r
        assert f['literal_registered_guards'] == r['guards']
        assert f['current_remaining_operand'] == r['remaining_operand']
        assert f['original_parent_question'] == q['question']
        assert f['original_parent_completion_test'] == q['completion_test']
        assert f['prospective_original_constructor_executed'] is False
        assert f['original_facet_or_broader_parent_closed'] is False
        actual_contexts.append(pair)
    for f in successor['complete_theory370_new_discovery_questions']:
        pair = cid, f['facet_id']; r = records[pair[1]]
        assert f['full_literal_root_selected_record'] == r
        assert f['question'] == f['completion_test'] == r['remaining_operand']
        assert f['guards'] == r['guards']
        assert f['local_example_closes_broader_parent'] is False
        question_pairs.append(pair)
    for f in successor['accepted_actual_math_facets_from_theory370']:
        pair = cid, f['facet_id']
        assert f['full_literal_root_selected_record'] == records[pair[1]]
        assert f['full_parent_closed'] is False
        assert f['root_finalization_pending'] is True
        admission_pairs.append(pair)
    parent_passes = [r for r in coverage['rows'] if r['commitment_id'] == cid]
    actual_passes = [resolve(ref) for ref in successor['actual_theory370_advisory_receiver_pass_refs']]
    assert actual_passes == parent_passes
for values in [actual_contexts, question_pairs, admission_pairs]:
    assert set(values) == expected_pairs
    assert len(values) == len(set(values)) == len(expected_pairs)
assert inherited_occurrences == 4141 and source_actions == 46
assert draft['complete_theory370_new_discovery_catalog']['all_full_root_selected_records'] == selected

expected = {(r['commitment_id'], r['facet_id']): r for r in inventory['incidences']}
observed = []
for i, row in enumerate(coverage['rows']):
    pair = row['commitment_id'], row['facet_id']
    assert row['expected_inventory_index'] == i
    assert resolve(row['exact_original_binding']) == inventory['incidences'][i] == expected[pair]
    resolve(row['full_binding_feedback'])
    f = resolve(row['full_individual_facet_feedback'])
    assert f['facet_id'] == pair[1]
    assert row['receiver_local_result']['frozen_packet_feedback_must_be_read_with_qualifications'] is True
    for ref in row['receiver_local_result']['final_review_qualification_refs']:
        resolve(ref)
    for ref in row['receiver_qualifications']:
        assert pin(ref['path']) == ref
    assert row['next_probe'] and row['missing_operand']
    assert row['prospective_original_constructor_executed'] is False
    assert row['original_question_or_target_completed'] is False
    assert row['full_parent_closed'] is False
    assert row['source_target_mathematical_relevance_certified_by_coverage'] is False
    observed.append(pair)
assert len(observed) == len(set(observed)) == len(expected) == 1229
assert set(observed) == set(expected)
assert len({p for p, _ in observed}) == 63 and len({f for _, f in observed}) == 290
assert len(coverage['source_action_rows']) == 46
for a in coverage['source_action_rows']:
    resolve(a['literal_original_action'])
    resolve(a['full_individual_feedback'])
    assert a['original_source_action_pending'] is True
    assert a['original_source_action_executed_by_assembly'] is False

actual_new_index = []
for i, row in enumerate(index['appended_expected_incidences']):
    pair = row['commitment_id'], row['facet_id']
    assert row['expected_inventory_index'] == 1229 + i
    f = at(draft, row['draft_receiver_json_pointer'])
    assert f['facet_id'] == pair[1]
    assert f['full_literal_root_selected_record'] == records[pair[1]]
    assert row['guards'] == records[pair[1]]['guards']
    assert row['remaining_operand'] == records[pair[1]]['remaining_operand']
    actual_new_index.append(pair)
assert Counter(actual_new_index) == Counter(actual_contexts)
pending_ids = [r['id'] for r in selected if r['record_kind'] == 'pending-question']
assert len(selected) == 62 and len(pending_ids) == 21 and len(expected_pairs) == 188
assert '370-frontier-CM15-other-exceptional-weighted-descent' in pending_ids
meta = draft['draft_successor_metadata_from_theory370']
assert meta['actual_pending_question_ids'] == pending_ids
assert meta['expected_distinct_facets'] == 352
assert meta['expected_exact_bindings'] == 1417
assert index['expected_distinct_facets'] == 352 and index['expected_exact_bindings'] == 1417
assert meta['root_must_bind_actual_final_ledger_configuration_and_manual'] is True
assert draft['theory370_lossless_successor_draft_recipe']['actual_new_ledger_count'] is None
assert draft['theory370_lossless_successor_draft_recipe']['actual_final_search_configuration'] is None
assert draft['theory370_lossless_successor_draft_recipe']['actual_final_manual'] is None
receipt = dict(schema='Theory370IndependentSuccessorLiteralProjectionReceipt-v1', status='PASS',
    original_scope=pin(B + 'execution-scope-v1.json'), successor_draft=pin(draft_path),
    root_selected_records=pin(selected_path), complete_receiver_coverage=pin(coverage_path),
    expected_inventory_index=pin(index_path), parent_reconstruction_checks=field_checks,
    inherited_parents=63, inherited_facets=290, inherited_bindings=1229,
    inherited_current_interpretation_occurrences=inherited_occurrences,
    inherited_all_fields_preserved=True, inherited_array_prefixes_preserved=True,
    all46_literal_source_actions_preserved=True,
    new_records=len(selected), new_distinct_parent_facet_bindings=len(expected_pairs),
    new_full_literal_contexts=len(actual_contexts), pending_question_records=len(pending_ids),
    pending_question_ids=pending_ids, expected_facets=352, expected_bindings=1417,
    literal_selected_parent_array_duplicates_retained=True,
    duplicate_selected_parent_literal_occurrences=sum(len(r['parents']) - len(set(r['parents'])) for r in selected),
    only_distinct_pairs_create_operative_bindings=True,
    missing_pairs=[], extra_pairs=[], duplicate_context_pairs=[],
    final_ledger_configuration_and_manual_binding_pending=True,
    mathematical_relevance_or_soundness_decided_by_this_checker=False,
    old_mathematical_producers_reexecuted=False, original_target_execution_claimed=False,
    automatic_promotions=0)
p = HERE / 'independent-draft-conservation-receipt-v1.json'
raw = canon(receipt) + b'\n'; assert len(raw) < 100_000_000
p.write_bytes(raw)
print(json.dumps(dict(status='PASS', inherited_parents=63, inherited_facets=290,
    inherited_bindings=1229, source_actions=46, new_records=62, pending_questions=21,
    new_context_bindings=188, expected_facets=352, expected_bindings=1417)))
