"""Lossless private successor proposal; root supplies ledger and actual closure."""
import copy
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCOPE = Path('campaign-code/theory369/execution-scope-v1.json')
BACKLOG = Path('theory369-discovery-backlog-v2.json')
RECORD_FILES = [
    Path('atlas-deltas/theory369/reviewed-records-v1.json'),
    Path('atlas-deltas/theory369/reviewed-records-supplement-v1.json'),
    Path('atlas-deltas/theory369/reviewed-records-qualification-v1.json')]
PIN_CACHE = {}


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':')).encode()


def pin(path):
    path = Path(path)
    key = str(path)
    if key not in PIN_CACHE:
        raw = path.read_bytes()
        PIN_CACHE[key] = {'path': key, 'bytes': len(raw),
                          'sha256': hashlib.sha256(raw).hexdigest()}
    return dict(PIN_CACHE[key])


def fullref(path, address, obj):
    return {'manifest': pin(path), 'json_pointer': address,
            'canonical_sha256': hashlib.sha256(canonical(obj)).hexdigest(),
            'full_record_preserved': True}


def load(path):
    return json.loads(Path(path).read_bytes())


def rank_mod(rows, p):
    rows = [list(r) for r in rows]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col] % p), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][col] % p, -1, p)
        rows[rank] = [(v * inverse) % p for v in rows[rank]]
        for i in range(len(rows)):
            if i != rank:
                coefficient = rows[i][col] % p
                rows[i] = [(a - coefficient * b) % p
                           for a, b in zip(rows[i], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


scope = load(SCOPE)
original_parent_digests = {
    q['commitment_id']: hashlib.sha256(canonical(q)).hexdigest()
    for q in scope['questions']}
records = {}
recordrefs = {}
for file in RECORD_FILES:
    for i, r in enumerate(load(file)['records']):
        assert r['id'] not in records
        records[r['id']] = r
        recordrefs[r['id']] = fullref(file, '/records/' + str(i), r)
assert len(records) == 62
backlog = load(BACKLOG)
facets = list(backlog['new_facets'])
qualified = load(RECORD_FILES[-1])['records'][0]
assert qualified['id'] not in {f['facet_id'] for f in facets}
facets.append({
    'facet_id': qualified['id'], 'parents': qualified['parents'],
    'question': qualified['remaining_operand'],
    'completion_test': qualified['remaining_operand'],
    'scope_of_completed_local_result': qualified['statement'],
    'guards': qualified['guards'], 'evidence': qualified['evidence'],
    'status': 'pending', 'broad_parent_closed': False,
    'automatic_promotions': 0})
assert len(facets) == 62 and sum(len(f['parents']) for f in facets) == 194
parents = {q['commitment_id']: q for q in scope['questions']}
assert len(parents) == 63
old_pairs = {(q['commitment_id'], f['facet_id'])
             for q in scope['questions']
             for f in q['current_facet_receiver_interpretations']}
assert len(old_pairs) == 1035 and len({f for _, f in old_pairs}) == 228
new_pairs = set()
for i, q in enumerate(scope['questions']):
    q['whole_original_parent_record_from_theory369_opening'] = {
        'manifest': pin(SCOPE), 'json_pointer': '/questions/' + str(i),
        'canonical_sha256': original_parent_digests[q['commitment_id']],
        'full_record_preserved': True,
        'reconstruction': 'Remove appended new fields and restore the original interpretation-array prefix.'}
    assert 'complete_theory369_new_discovery_questions' not in q
    assert 'accepted_actual_math_facets_from_theory369' not in q
    q['complete_theory369_new_discovery_questions'] = []
    q['accepted_actual_math_facets_from_theory369'] = []
for f in facets:
    r = records[f['facet_id']]
    assert f['guards'] == r['guards']
    assert f['parents'] == r['parents']
    assert f['question'] == r['remaining_operand']
    assert r['automatic_promotions'] == 0
    assert r['full_parent_closed'] is False
    for parent in f['parents']:
        assert parent in parents
        pair = parent, f['facet_id']
        assert pair not in old_pairs and pair not in new_pairs
        new_pairs.add(pair)
        q = parents[parent]
        question = {
            'facet_id': f['facet_id'], 'question': f['question'],
            'completion_test': f['completion_test'],
            'guards': copy.deepcopy(f['guards']),
            'remaining_operand': r['remaining_operand'],
            'status': 'pending', 'broader_parent_status': 'pending',
            'authority_class': r['authority_class'],
            'record_kind': r['record_kind'],
            'full_frozen_discovery_facet': copy.deepcopy(f),
            'full_authoritative_record_ref': recordrefs[f['facet_id']],
            'original_parent_question': q['question'],
            'original_parent_completion_test': q['completion_test'],
            'local_example_closes_broader_parent': False,
            'automatic_promotions': 0}
        q['complete_theory369_new_discovery_questions'].append(question)
        q['accepted_actual_math_facets_from_theory369'].append({
            'facet_id': f['facet_id'], 'adjudicated_by': 'root',
            'authority_class': r['authority_class'],
            'record_kind': r['record_kind'],
            'local_result_claimed': r['record_kind'] == 'scoped-result',
            'full_literal_authoritative_record': copy.deepcopy(r),
            'full_authoritative_record_ref': recordrefs[f['facet_id']],
            'question_and_completion_test': copy.deepcopy(question),
            'full_parent_closed': False, 'status': 'pending-original-receiver-obligation',
            'semantic_executable': False, 'native_receiver_inferred': False,
            'automatic_promotions': 0})
        q['current_facet_receiver_interpretations'].append({
            'facet_id': f['facet_id'], 'explicit_prospective_request': f['question'],
            'current_remaining_operand': r['remaining_operand'],
            'literal_registered_guards': copy.deepcopy(f['guards']),
            'literal_registered_completion_test': f['completion_test'],
            'scope_of_completed_local_result': (
                r['statement'] if r['record_kind'] == 'scoped-result' else None),
            'pending_question_statement': (
                r['statement'] if r['record_kind'] == 'pending-question' else None),
            'full_raw_facet_preserved': True,
            'full_frozen_discovery_facet': copy.deepcopy(f),
            'full_authoritative_record_ref': recordrefs[f['facet_id']],
            'full_literal_authoritative_record': copy.deepcopy(r),
            'original_parent_question': q['question'],
            'original_parent_completion_test': q['completion_test'],
            'source_or_written_authority_is_not_native_execution': True,
            'original_facet_or_broader_parent_closed': False,
            'prospective_original_constructor_executed': False,
            'semantic_executable': False, 'automatic_promotions': 0})
assert len(new_pairs) == 194
assert len(old_pairs | new_pairs) == 1229
assert len({f for _, f in old_pairs | new_pairs}) == 290

geometry_path = Path('campaign-code/theory369/geometry/coverage-addendum/individual-coverage-feedback-v1.json')
geometry = load(geometry_path)
integral_path = Path('campaign-code/theory369/integral-history/coverage-addendum/followup-leads-v1.json')
integral = load(integral_path)
goodprime_path = Path('campaign-code/theory369/geometry/coverage-addendum/additional-source-guard-v1.json')
goodprime = load(goodprime_path)
seeds_path = Path('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json')
seeds = load(seeds_path)
outside = []
directrix = []
for i, seed in enumerate(seeds['all_full_chart_lifts']):
    assert seed['good'] is True
    rows, p = seed['reduction_RREF'], seed['p']
    assert rank_mod(rows, p) == 3
    e3, e4 = [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 1, 0]
    contains = rank_mod(rows + [e3, e4], p) == 3
    entry = {'full_literal_seed': copy.deepcopy(seed),
             'full_seed_ref': fullref(seeds_path, '/all_full_chart_lifts/' + str(i), seed),
             'directrix_containment_independently_checked': contains,
             'higher_or_ramified_lift_constructed': False,
             'characteristic_zero_cycle_constructed': False,
             'next_actual_test': 'Compute all higher compatible Hensel equations in the full nine-coordinate open chart; test ramified branches separately. An actual characteristic-zero cycle still needs an independently marked residual modulo V.'}
    (directrix if contains else outside).append(entry)
assert len(outside) == 7 and len(directrix) == 1
assert sum(e['full_literal_seed']['p'] == 2 for e in outside) == 3
assert sum(e['full_literal_seed']['p'] == 3 for e in outside) == 4
scope['complete_theory369_new_discovery_catalog'] = {
    'backlog_before_qualification': pin(BACKLOG),
    'all62_full_pending_receiver_facets': facets,
    'all62_full_authoritative_written_or_pending_records': list(records.values()),
    'all_record_file_pins': [pin(p) for p in RECORD_FILES],
    'new_parent_facet_bindings': 194, 'new_distinct_facets': 62,
    'new_broader_parent_closures': 0, 'automatic_promotions': 0}
scope['complete_theory369_successor_lead_catalog'] = {
    'ten_original_geometry_leads': [
        {'full_original_lead': copy.deepcopy(r),
         'full_origin_ref': fullref(geometry_path, '/ten_original_accepted_followup_leads/' + str(i), r)}
        for i, r in enumerate(geometry['ten_original_accepted_followup_leads'])],
    'three_append_only_geometry_qualifications': [
        {'full_qualification': copy.deepcopy(r),
         'full_origin_ref': fullref(geometry_path, '/append_only_followup_qualifications/' + str(i), r)}
        for i, r in enumerate(geometry['append_only_followup_qualifications'])],
    'two_new_integral_followup_leads': [
        {'full_literal_lead': copy.deepcopy(r),
         'full_origin_ref': fullref(integral_path, '/records/' + str(i), r)}
        for i, r in enumerate(integral['records'])],
    'good_prime_saturated_CM11_stabilizer': {
        'full_literal_advisory': copy.deepcopy(goodprime),
        'full_origin_ref': fullref(goodprime_path, '', goodprime),
        'root_registered_record_ref': recordrefs['369-frontier-CM11-good-prime-saturated-stabilizer']},
    'all_seven_outside_directrix_Hensel_seeds': outside,
    'separately_preserved_F2_directrix_first_order_lift': directrix,
    'full_all_eight_lift_advisory_ref': fullref(seeds_path, '', seeds),
    'all_old_fixed_cell_obstructions_remain_bounded': True,
    'no_characteristic_zero_conclusion': True,
    'automatic_promotions': 0}
qualifications_path = Path('campaign-code/theory369/review/continuity/mathematical-qualifications-v1.md')
scope['append_only_theory369_semantic_qualifications'] = {
    'full_qualification_text': qualifications_path.read_text(),
    'full_qualification_pin': pin(qualifications_path),
    'original_rows_not_rewritten': True,
    'root_qualification_record_ref': recordrefs[qualified['id']]}
scope['theory369_lossless_successor_draft_recipe'] = {
    'original_execution_scope': pin(SCOPE),
    'all63_original_question_records_recoverable': True,
    'unchanged_original_fields_equal': True,
    'interpretation_arrays_original_prefix_equal': True,
    'new_fields_and_appended_records_only': True,
    'original46_source_action_arrays_unchanged': True,
    'root_finalization_pending': True,
    'actual_new_ledger_opening_count': None, 'actual_new_ledger_prefix': None,
    'actual_clean_closure_or_successor_execution_claimed': False,
    'automatic_promotions': 0}
scope['draft_successor_metadata_from_theory369'] = {
    'status': 'PRIVATE-DRAFT-ROOT-FINALIZATION-PENDING',
    'intended_successor_campaign': 'Theory370',
    'intended_public_successor_path': 'planning/after-theory369/scope-v1.json',
    'inherited_top_level_scope_metadata_is_historical': True,
    'actual_new_ledger_count_and_prefix_not_set': True,
    'original_parent_count': 63, 'distinct_operative_facets': 290,
    'operative_parent_facet_pairs': 1229,
    'inherited_historical_variants_not_dropped': 1508,
    'carried_source_actions_unchanged': 46,
    'automatic_promotions': 0,
    'coverage_rule': 'Every original parent, every operative facet and every accepted source action receives a substantive new source/construction/probe pass each campaign. Priority batches sequence the entire scope and never discard a line or broad parent.',
    'connected_priority_questions': [
        'Can the actual primitive CM11 source yield a saturated full character-kernel and rational all-power divisor compiler, while retaining arithmetic twists, physical markings and actual cubic/KS target-map obligations?',
        'What do higher compatible and ramified Hensel equations establish for ALL seven outside-directrix seeds on the literal cubic329, followed by actual characteristic-zero realization and marked residual modulo V when justified?',
        'Can the constructed signed rank7 finite-quotient CP/Gamma channel enter an actual standing algebra through a bimodule/state/expectation/core correspondence with quotient and unsigned-reference controls?',
        'How do minimal and duplicate-output algebraic graphs transport their retained embedding choices, metric tensors, volume densities and explicit priors through the original object-per-dimension/EML compiler?',
        'Can the bounded quantitative and all-normal qualitative entropy interfaces, finite-Gamma-sum Mellin producer and independent damped jump tests supply actual original81/law/selection adapters with explicit tails and normalizers?',
        'Can full95 marked naturality, character-indexed powers, higher integral fillings, corrected density/connection brackets and filtered Lie producers be connected by actual original maps without discarding coefficient or retained-choice obstructions?',
        'Can complete Fold/recorder histories and native prism maps enter an initialized prescribed-force observation receiver with a genuine parabolic norm and the correct adjoint obstruction?'],
    'fresh_blind_benchmark_packet_required_before_conditioning': True,
    'all_four_clients_receive_sentinel': True,
    'fresh_corpus_and_orthogonal_surprise_roles_required': True,
    'ATS_ranking_remains_verifier_constrained_and_nonpromoting': True,
    'model_training_readiness_not_inferred': True,
    'expected_conclusions_copied_as_success_criteria': False,
    'parent_closures': 0}
draft = HERE / 'successor-draft-v1.json'
raw = canonical(scope) + b'\n'
assert len(raw) < 100_000_000
draft.write_bytes(raw)
print(json.dumps({'status': 'PRIVATE-DRAFT', 'draft': pin(draft),
                  'parents': 63, 'facets': 290, 'pairs': 1229,
                  'new_facets': 62, 'new_bindings': 194,
                  'outside_seeds': 7, 'ledger_finalization': 'pending-root'}))
