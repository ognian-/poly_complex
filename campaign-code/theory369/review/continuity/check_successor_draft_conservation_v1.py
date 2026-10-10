"""Independent reconstruction of the private draft's append-only conservation."""
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = Path('campaign-code/theory369/execution-scope-v1.json')
DRAFT = HERE / 'successor-draft-v1.json'


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':')).encode()


def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    try:
        label = str(path.resolve().relative_to(Path.cwd()))
    except ValueError:
        label = str(path)
    return {'path': label, 'bytes': len(raw),
            'sha256': hashlib.sha256(raw).hexdigest()}


base = json.loads(BASE.read_bytes())
draft = json.loads(DRAFT.read_bytes())
original = {q['commitment_id']: q for q in base['questions']}
current = {q['commitment_id']: q for q in draft['questions']}
assert len(base['questions']) == len(draft['questions']) == len(original) == 63
assert set(original) == set(current)
records = {}
source_files = [
    Path('atlas-deltas/theory369/reviewed-records-v1.json'),
    Path('atlas-deltas/theory369/reviewed-records-supplement-v1.json'),
    Path('atlas-deltas/theory369/reviewed-records-qualification-v1.json')]
for p in source_files:
    for r in json.loads(p.read_bytes())['records']:
        assert r['id'] not in records
        records[r['id']] = r
assert len(records) == 62
expected_new_pairs = {(p, r['id']) for r in records.values() for p in r['parents']}
assert len(expected_new_pairs) == sum(len(r['parents']) for r in records.values()) == 194
old_pairs = {(p, f['facet_id']) for p, q in original.items()
             for f in q['current_facet_receiver_interpretations']}
assert len(old_pairs) == 1035
checks = []
new_context_pairs = []
new_question_pairs = []
new_admission_pairs = []
old_source_action_count = 0
for parent, before in original.items():
    after = current[parent]
    for key, value in before.items():
        assert key in after
        if key == 'current_facet_receiver_interpretations':
            assert after[key][:len(value)] == value
        else:
            assert after[key] == value, (parent, key)
    reconstructed = {k: after[k] for k in before}
    reconstructed['current_facet_receiver_interpretations'] = (
        after['current_facet_receiver_interpretations'][
            :len(before['current_facet_receiver_interpretations'])])
    assert reconstructed == before
    ref = after['whole_original_parent_record_from_theory369_opening']
    assert ref['canonical_sha256'] == hashlib.sha256(canonical(before)).hexdigest()
    expected_i = next(i for i, q in enumerate(base['questions'])
                      if q['commitment_id'] == parent)
    assert ref['json_pointer'] == '/questions/' + str(expected_i)
    assert ref['manifest'] == pin(BASE)
    actions = before['accepted_pending_source_actions_from_theory368']
    assert after['accepted_pending_source_actions_from_theory368'] == actions
    old_source_action_count += len(actions)
    appended = after['current_facet_receiver_interpretations'][
        len(before['current_facet_receiver_interpretations']):]
    for facet in appended:
        pair = parent, facet['facet_id']
        assert pair in expected_new_pairs
        r = records[facet['facet_id']]
        assert facet['full_literal_authoritative_record'] == r
        assert facet['literal_registered_guards'] == r['guards']
        assert facet['current_remaining_operand'] == r['remaining_operand']
        assert facet['explicit_prospective_request'] == r['remaining_operand']
        assert facet['original_parent_question'] == before['question']
        assert facet['original_parent_completion_test'] == before['completion_test']
        assert facet['original_facet_or_broader_parent_closed'] is False
        assert facet['prospective_original_constructor_executed'] is False
        assert facet['automatic_promotions'] == 0
        new_context_pairs.append(pair)
    for facet in after['complete_theory369_new_discovery_questions']:
        pair = parent, facet['facet_id']
        assert pair in expected_new_pairs
        r = records[facet['facet_id']]
        assert facet['guards'] == r['guards']
        assert facet['remaining_operand'] == r['remaining_operand']
        assert facet['original_parent_question'] == before['question']
        assert facet['local_example_closes_broader_parent'] is False
        new_question_pairs.append(pair)
    for facet in after['accepted_actual_math_facets_from_theory369']:
        pair = parent, facet['facet_id']
        assert pair in expected_new_pairs
        r = records[facet['facet_id']]
        assert facet['full_literal_authoritative_record'] == r
        assert facet['record_kind'] == r['record_kind']
        assert facet['local_result_claimed'] == (r['record_kind'] == 'scoped-result')
        assert facet['full_parent_closed'] is False
        assert facet['automatic_promotions'] == 0
        new_admission_pairs.append(pair)
    checks.append({
        'parent': parent, 'original_fields_reconstructed_equal': True,
        'original_interpretation_prefix_equal': True,
        'every_untouched_original_field_equal': True,
        'original_completion_and_full_question_equal': True,
        'all_original_source_actions_equal': True,
        'whole_original_parent_canonical_sha256': hashlib.sha256(canonical(before)).hexdigest(),
        'new_facet_attachments': sorted(f['facet_id'] for f in appended)})
assert old_source_action_count == 46
for pairs in [new_context_pairs, new_question_pairs, new_admission_pairs]:
    assert len(pairs) == len(set(pairs)) == 194
    assert set(pairs) == expected_new_pairs
final_pairs = {(p, f['facet_id']) for p, q in current.items()
               for f in q['current_facet_receiver_interpretations']}
assert final_pairs == old_pairs | expected_new_pairs
assert len(final_pairs) == 1229
assert len({f for p, f in final_pairs}) == 290
for key, value in base.items():
    if key != 'questions':
        assert draft[key] == value, key
assert draft['opening_event_count'] == base['opening_event_count']
assert draft['opening_prefix'] == base['opening_prefix']
recipe = draft['theory369_lossless_successor_draft_recipe']
assert recipe['root_finalization_pending'] is True
assert recipe['actual_new_ledger_opening_count'] is None
assert recipe['actual_new_ledger_prefix'] is None
assert recipe['actual_clean_closure_or_successor_execution_claimed'] is False
catalog = draft['complete_theory369_successor_lead_catalog']
geometry_path = Path('campaign-code/theory369/geometry/coverage-addendum/individual-coverage-feedback-v1.json')
geometry = json.loads(geometry_path.read_bytes())
assert [r['full_original_lead'] for r in catalog['ten_original_geometry_leads']] == (
    geometry['ten_original_accepted_followup_leads'])
assert len(catalog['ten_original_geometry_leads']) == 10
assert [r['full_qualification'] for r in catalog['three_append_only_geometry_qualifications']] == (
    geometry['append_only_followup_qualifications'])
assert len(catalog['three_append_only_geometry_qualifications']) == 3
integral_path = Path('campaign-code/theory369/integral-history/coverage-addendum/followup-leads-v1.json')
integral = json.loads(integral_path.read_bytes())
assert [r['full_literal_lead'] for r in catalog['two_new_integral_followup_leads']] == integral['records']
goodprime_path = Path('campaign-code/theory369/geometry/coverage-addendum/additional-source-guard-v1.json')
assert catalog['good_prime_saturated_CM11_stabilizer']['full_literal_advisory'] == (
    json.loads(goodprime_path.read_bytes()))
outside = catalog['all_seven_outside_directrix_Hensel_seeds']
assert len(outside) == 7
assert Counter(r['full_literal_seed']['p'] for r in outside) == {2: 3, 3: 4}
assert all(r['directrix_containment_independently_checked'] is False for r in outside)
assert all(r['characteristic_zero_cycle_constructed'] is False for r in outside)
assert len(catalog['separately_preserved_F2_directrix_first_order_lift']) == 1
assert DRAFT.stat().st_size < 100_000_000
receipt = {
    'schema': 'Theory369IndependentLosslessSuccessorDraftConservation-v1',
    'status': 'PASS-PRIVATE-DRAFT-ROOT-FINALIZATION-PENDING',
    'baseline': pin(BASE), 'draft': pin(DRAFT),
    'authoritative_record_inputs': [pin(p) for p in source_files],
    'original_parents': 63, 'old_operative_facets': 228,
    'new_facets': 62, 'complete_operative_facets': 290,
    'old_operative_pairs': 1035, 'new_parent_facet_pairs': 194,
    'complete_operative_pairs': 1229,
    'all_untouched_original_parent_fields_equal': True,
    'appended_arrays_original_prefix_equal': True,
    'whole_original_parent_records_exactly_reconstructable': True,
    'all_old_top_level_fields_equal_except_appended_question_records': True,
    'all46_source_actions_unchanged': True,
    'all62_guard_and_remaining_operand_full_records_preserved': True,
    'geometry_old_leads': 10, 'geometry_append_only_qualifications': 3,
    'new_integral_leads': 2, 'goodprime_full_advisory_carried': True,
    'all_seven_outside_seeds_carried': True, 'mod4_seeds': 3, 'mod9_seeds': 4,
    'excluded_successful_directrix_seed_separately_preserved': True,
    'new_ledger_opening_count_and_prefix_set': False,
    'inherited_ledger_fields_are_historical_only': True,
    'campaign_or_parent_closure_claimed': False, 'parent_checks': checks,
    'Source_instances': 0, 'native_checker_calls': 0,
    'authoritative_mutations': 0, 'automatic_promotions': 0}
out = HERE / 'successor-conservation-receipt-v1.json'
out.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': receipt['status'], 'receipt': pin(out),
                  'draft_bytes': DRAFT.stat().st_size,
                  'complete_facets': 290, 'complete_pairs': 1229}))
