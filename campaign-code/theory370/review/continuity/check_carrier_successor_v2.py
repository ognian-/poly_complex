"""Independent read-only reconstruction of the private carrier-qualified scope."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json

R = Path(__file__).resolve().parents[4]
H = Path(__file__).resolve().parent
B = 'campaign-code/theory370/'
S = 'planning/after-theory370/scope-v1.json'
D = B + 'review/continuity/successor-draft-v2.json'
OLDID = 't370-CM15-primitive-integral-rational-exceptional-Hodge-target'
NEWID = 't370-CM15-full-Jacobian-mixed-factor-carrier-qualification'
PINS = {}


def canon(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def pin(p):
    p = str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p)
    if p not in PINS:
        b = (R / p).read_bytes(); PINS[p] = dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
    return PINS[p]


def read(p):
    return json.loads((R / p).read_bytes())


def at(x, address):
    for k in address.strip('/').split('/') if address.strip('/') else []:
        k = k.replace('~1', '/').replace('~0', '~')
        x = x[int(k)] if isinstance(x, list) else x[k]
    return x


base = read(S); draft = read(D)
selectedpath = B + 'root/selected-records-input-v2.json'
records = {r['id']: r for r in read(selectedpath)['records']}
assert len(records) == 63
parents = {q['commitment_id']: q for q in base['questions']}
assert len(parents) == len(draft['questions']) == 63
for k, value in base.items():
    if k != 'questions':
        assert draft[k] == value, k
contexts = []
question_pairs = []
admission_pairs = []
original_counts = 0; new_counts = 0; actions = 0
for old, q in zip(base['questions'], draft['questions']):
    assert old['commitment_id'] == q['commitment_id']
    for key, value in old.items():
        if isinstance(value, list):
            assert q[key][:len(value)] == value, (q['commitment_id'], key)
        else:
            assert q[key] == value, (q['commitment_id'], key)
    original_counts += len(old['current_facet_receiver_interpretations'])
    new_counts += len(q['current_facet_receiver_interpretations'])
    actions += len(q['accepted_pending_source_actions_from_theory368'])
    for f in q['current_facet_receiver_interpretations'][len(old['current_facet_receiver_interpretations']):]:
        pair = q['commitment_id'], f['facet_id']
        assert f['facet_id'] in {OLDID, NEWID}
        assert f['full_literal_root_selected_record'] == records[f['facet_id']]
        assert f['literal_registered_guards'] == records[f['facet_id']]['guards']
        assert f['current_remaining_operand'] == records[f['facet_id']]['remaining_operand']
        assert f['original_parent_question'] == old['question']
        assert f['original_parent_completion_test'] == old['completion_test']
        assert f['semantic_qualification_appends_to_existing_facet'] == (f['facet_id'] == OLDID)
        assert f['new_distinct_operative_facet'] == (f['facet_id'] == NEWID)
        assert f['prospective_original_constructor_executed'] is False
        contexts.append(pair)
    for f in q['complete_theory370_new_discovery_questions'][len(old['complete_theory370_new_discovery_questions']):]:
        assert f['full_literal_root_selected_record'] == records[f['facet_id']]
        assert f['local_example_closes_broader_parent'] is False
        question_pairs.append((q['commitment_id'], f['facet_id']))
    for f in q['accepted_actual_math_facets_from_theory370'][len(old['accepted_actual_math_facets_from_theory370']):]:
        assert f['full_literal_root_selected_record'] == records[f['facet_id']]
        assert f['full_parent_closed'] is False
        admission_pairs.append((q['commitment_id'], f['facet_id']))
expected = {(p, fid) for fid in [OLDID, NEWID] for p in set(records[fid]['parents'])}
assert set(contexts) == expected and len(contexts) == len(expected) == 8
assert Counter(contexts) == Counter(question_pairs) == Counter(admission_pairs)
assert original_counts == 4329 and new_counts == 4337 and actions == 46
original_pairs = {(q['commitment_id'], f['facet_id']) for q in base['questions'] for f in q['current_facet_receiver_interpretations']}
draft_pairs = {(q['commitment_id'], f['facet_id']) for q in draft['questions'] for f in q['current_facet_receiver_interpretations']}
assert len(original_pairs) == 1417 and len({f for _, f in original_pairs}) == 352
assert len(draft_pairs) == 1421 and len({f for _, f in draft_pairs}) == 353
assert draft_pairs - original_pairs == {(p, NEWID) for p in records[NEWID]['parents']}
catalog = draft['current_theory370_qualified_record_catalog_v2']
assert catalog['all_full_current_root_selected_records'] == read(selectedpath)['records']
assert catalog['pending_questions'] == 21 and catalog['scoped_results'] == 42
assert '370-frontier-CM15-other-exceptional-weighted-descent' in records
qual = catalog['semantic_qualification']
assert qual['tau15_factor_multidegree'] == [2, 1, 1]
assert qual['other_exceptional_orbit_multidegree'] == [2, 0, 2]
assert qual['rational_isogeny_is_not_integral_product_marking'] is True

indexpath = B + 'review/continuity/expected-inventory-index-v2.json'
index = read(indexpath)
priorindex = read(B + 'review/continuity/expected-inventory-index-v1.json')
assert index['complete1417_incidence_prefix'] == priorindex['exact_original_incidence_prefix'] + priorindex['appended_expected_incidences']
assert len(index['complete1417_incidence_prefix']) == 1417
assert len(index['appended_new_qualifier_incidences']) == 4
assert index['successor_draft'] == pin(D)
for i, row in enumerate(index['appended_new_qualifier_incidences']):
    assert row['expected_inventory_index'] == 1417 + i
    f = at(draft, row['draft_receiver_json_pointer'])
    assert f['facet_id'] == NEWID
    assert f['full_literal_root_selected_record'] == records[NEWID]
assert len(index['existing_four_facet_semantic_overlays']) == 4

auditpath = B + 'review/continuity/postqualification-all1229-coverage-draft-v2.json'
audit = read(auditpath)
prior = read(B + 'root/complete-receiver-coverage-v1.json')
inventory = read(B + 'root/operative-inventory-v1.json')
assert len(audit['rows']) == 1229 and len(audit['parent_rows']) == 63
assert audit['source_action_rows'] == prior['source_action_rows']
for i, row in enumerate(audit['rows']):
    oldrow = prior['rows'][i]; binding = inventory['incidences'][i]
    assert row['expected_inventory_index'] == i
    assert (row['commitment_id'], row['facet_id']) == (oldrow['commitment_id'], oldrow['facet_id'])
    assert row['original_guards'] == binding['guards']
    assert row['original_remaining_operand'] == binding['remaining_operand']
    assert row['original_prior_receiver'] == binding['prior_receiver']
    assert row['original_question'] == oldrow['original_question']
    assert row['original_completion_test'] == oldrow['original_completion_test']
    assert row['next_probe'] == oldrow['next_probe']
    assert row['missing_operand'] == oldrow['missing_operand']
    assert row['receiver_local_result']['original_receiver_feedback'] == oldrow['receiver_local_result']
    assert row['prospective_original_constructor_executed'] is False
    assert row['old_mathematical_producer_reexecuted'] is False
    assert row['full_parent_closed'] is False
for p in audit['parent_rows']:
    q = parents[p['commitment_id']]
    assert p['original_question'] == q['question']
    assert p['original_completion_test'] == q['completion_test']
    assert p['full_parent_closed'] is False
    assert p['postqualification_pass_indices']
recipe = draft['theory370_carrier_qualification_successor_draft_recipe_v2']
assert recipe['actual_new_ledger_count'] is None and recipe['actual_new_ledger_prefix'] is None
assert recipe['root_finalization_pending'] is True
receipt = dict(schema='Theory370IndependentCarrierQualifiedContinuityReceipt-v2', status='PASS',
    public_v1_scope=pin(S), successor_v2_draft=pin(D), selected_records_v2=pin(selectedpath),
    audit_all1229=pin(auditpath), expected_inventory_v2=pin(indexpath),
    all_v1_top_level_fields_preserved=True, all_parent_fields_and_array_prefixes_preserved=True,
    old_interpretation_occurrences=4329, qualified_interpretation_occurrences=4337,
    corrected_existing_contexts=4, new_qualifier_contexts=4,
    prior_bindings=1417, prior_facets=352, expected_bindings=1421, expected_facets=353,
    original_binding_audits=1229, original_parent_audits=63, source_actions=46,
    selected_records=63, scoped_results=42, pending_questions=21,
    exact_prior1417_prefix_preserved=True, original_guards_and_tests_preserved=True,
    final_ledger_configuration_binding_pending=True, old_mathematical_producers_reexecuted=False,
    mathematical_relevance_decided_by_counts=False, native_execution_claimed=False,
    automatic_promotions=0)
p = H / 'independent-carrier-successor-conservation-v2.json'
b = canon(receipt) + b'\n'; assert len(b) < 100_000_000
p.write_bytes(b)
print(json.dumps(dict(status='PASS', old_occurrences=4329, new_occurrences=4337,
    original_parent_audits=63, original_binding_audits=1229,
    expected_facets=353, expected_bindings=1421, source_actions=46)))
