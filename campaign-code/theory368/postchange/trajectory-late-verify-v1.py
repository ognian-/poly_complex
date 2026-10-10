"""Independent stdlib-only reconstruction of the late reference append delta.

Does not import exporter, Source, backend, index, models or mathematical checkers.
Writes nothing; verifies frozen physical bytes and pointer-selected whole records.
"""
from pathlib import Path
import collections
import copy
import gzip
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
CHILD = ROOT / 'campaign-code/theory368/postchange'


def read(path):
    return (ROOT / path).read_bytes()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def load(path):
    return json.loads(read(path))


def check_pin(pin):
    data = read(pin['path'])
    assert sha(data) == pin['sha256'], ('changed pin', pin['path'])
    if 'bytes' in pin:
        assert len(data) == pin['bytes']
    return data


def pointer(value, location):
    if not location:
        return value
    assert location.startswith('/')
    for part in location[1:].split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


expected = load('campaign-code/theory368/postchange/trajectory-late-expected-v1.json')
manifest_path = 'campaign-code/theory368/postchange/trajectory-late-manifest-v1.json'
manifest = load(manifest_path)
dataset_bytes = check_pin(manifest['dataset'])
dataset = json.loads(gzip.decompress(dataset_bytes))
desc = json.loads(check_pin(expected['root_descriptor']))
admission = json.loads(check_pin(expected['root_question_admission']))
base = json.loads(gzip.decompress(check_pin(expected['immutable_base_dataset'])))
supp = json.loads(gzip.decompress(check_pin(expected['immutable_supplement_dataset'])))
previous = json.loads(check_pin(expected['previous_manifest']))
assert len(base['records']) == 355 and len(supp['records']) == 60
assert previous['dataset'] == expected['immutable_supplement_dataset']
assert previous['predecessor'] == expected['immutable_base_dataset']
assert manifest['previous_manifest'] == dataset['previous_manifest'] == expected['previous_manifest']
assert manifest['predecessor_datasets'] == dataset['predecessors'] == [
    expected['immutable_base_dataset'], expected['immutable_supplement_dataset']]
assert dataset['predecessor_records'] == 415 and dataset['logical_append_union_records'] == 437
assert dataset['old_records_rewritten'] == 0
assert manifest['base355_and_supplement60_preserved_exactly'] is True
assert dataset['version_pins'] == base['version_pins']
assert dataset['frozen_commit'] == base['records'][0]['frozen_commit']
assert len(desc['questions']) == admission['accepted_questions'] == 3
assert sum(len(q['parent_bindings']) for q in desc['questions']) == admission['accepted_parent_bindings'] == 16
QIDS = [
    't368-later-Nielsen-marked-connection-fullmetric-Gamma-intertwiner',
    't368-later-actual-ruled-surface-nonlinear-third-jet-quotient',
    't368-later-completed-Heisenberg-class3-augmentation-section-obstruction',
]
assert [q['id'] for q in desc['questions']] == QIDS
assert [len(q['parent_bindings']) for q in desc['questions']] == [6, 6, 4]
for q in desc['questions']:
    assert admission['accepted_lead_digests_utf8'][q['id']] == sha(canonical(q))
    assert q['status'] == 'pending' and q['authority_class'] == 'pending-research-question'
    assert q['semantic_executable'] is False and q['new_native_ports'] == q['automatic_promotions'] == 0
    assert q['full_parent_closed'] is False and q['source_theorem_imported'] is False
for artifact in manifest['verified_inputs']:
    check_pin(artifact)
for key in ['expected_goals', 'exporter', 'schema_reference', 'model_card',
            'evaluation_receipt', 'source_packet', 'independent_local_skeptic']:
    check_pin(manifest[key])
schema = json.loads(check_pin(manifest['schema_reference']))
card = json.loads(check_pin(manifest['model_card']))
evaluation = json.loads(check_pin(manifest['evaluation_receipt']))
old_ids = {r['trajectory_id'] for r in base['records'] + supp['records']}
KINDS = {
    'late-pending-whole-question-reference': 3,
    'late-parent-binding-context-reference': 16,
    'late-source-packet-reference': 1,
    'late-independent-local-skeptic-reference': 1,
    'late-root-pending-admission-reference': 1,
}
COHORTS = [
    'late-Nielsen-contact-Ricci-Gamma-algebraic-carrier',
    'late-ordinary-nonlinear-jets-actual-S-fold-EML',
    'late-class3-completed-Heisenberg-Work2-retained-choice',
]
families = {q['proof']['sha256'] for q in desc['questions']}
assert len(families) == 1
shared_family = 'late-orthogonal-shared-proof:' + next(iter(families))


def validate(candidate):
    records = candidate['records']
    assert len(records) == 22
    assert collections.Counter(r['record_kind'] for r in records) == KINDS
    ids = {r['trajectory_id'] for r in records}
    assert len(ids) == 22 and not ids.intersection(old_ids)
    assert candidate['effective_training_sample_size'] == candidate['automatic_promotions'] == 0
    assert candidate['readiness_gate'] is False
    assert candidate['current_Source293_publication_watch_closure_episodes_pending'] is True
    assert [c['cohort'] for c in candidate['dependency_cohorts']] == COHORTS
    q_records, b_records = {}, {}
    for r in records:
        assert all(key in r for key in schema['required_fields'])
        assert r['schema'] == 'AtlasTrajectoryLateReference-v1'
        assert r['version_pins'] == dataset['version_pins'] and r['frozen_commit'] == dataset['frozen_commit']
        assert r['initial_state_sha256'] == sha(canonical(r['initial_state']))
        assert r['origin_class'] == 'late-conditioned-completed-parent-feedback'
        assert r['mathematical_family'] == shared_family
        assert r['companion_not_independent_example'] is True
        assert r['automatic_promotions'] == r['model_calls'] == r['native_constructor_calls'] == r['Source_instances'] == 0
        assert r['model'] is None and r['learned_inference'] is False
        for flag in ['training_example_eligible', 'training_features_emitted', 'training_labels_emitted',
                     'actual_current_publication', 'actual_current_watch', 'actual_Source293_completion',
                     'actual_closure', 'benchmark_closed', 'source_theorem_imported']:
            assert r[flag] is False, flag
        assert r['checker_requests'] == r['checker_results'] == []
        action = r['construction_AST']
        assert action['tag'] == 'frozen-evidence-reference'
        assert action['not_executable_mathematical_AST'] is True
        assert r['actions'] == [action]
        ref = action['reference']
        actual = pointer(json.loads(check_pin(ref['artifact'])), ref['json_pointer'])
        assert sha(canonical(actual)) == ref['canonical_record_sha256']
        assert ref['full_record_preserved'] is True
        assert r['provenance']['reference'] == ref
        assert r['provenance']['later_feedback_not_first_origin'] is True
        assert r['provenance']['source_chronology'] == desc['chronology']
        assert r['provenance']['root_pending_question_admission'] == expected['root_question_admission']
        assert r['residual_AST']['full_parent_closed'] is False
        if r['record_kind'] == 'late-pending-whole-question-reference':
            assert r['question_id'] == actual['id']
            assert r['initial_state']['whole_question'] == actual
            assert r['retained_guards'] == actual['guards']
            assert r['initial_state']['remaining_debt'] == actual['remaining_debt']
            assert r['initial_state']['next_probe'] == actual['next_actual_probe']
            assert r['initial_state']['falsifier'] == actual['falsifier']
            assert r['initial_state']['effectivity'] == actual['guards']['effectivity']
            assert r['not_new_scientific_capsule'] is True
            assert r['terminal_class'] == 'conditional'
            q_records[r['question_id']] = r
        elif r['record_kind'] == 'late-parent-binding-context-reference':
            assert r['initial_state']['whole_binding'] == actual
            assert r['commitment_id'] == actual['commitment_id']
            assert r['retained_guards'] == actual['guards']
            assert r['initial_state']['next_probe'] == actual['next_probe']
            assert r['initial_state']['effectivity'] == actual['guards']['effectivity']
            assert r['full_parent_closed'] is r['actual_successor_execution'] is False
            assert r['terminal_class'] == 'not-explored'
            b_records[(r['question_id'], ref['json_pointer'])] = r
    assert set(q_records) == set(QIDS)
    for i, q in enumerate(desc['questions']):
        assert q_records[q['id']]['dependency_cohorts'] == [COHORTS[i]]
        for j, b in enumerate(q['parent_bindings']):
            r = b_records[(q['id'], '/questions/' + str(i) + '/parent_bindings/' + str(j))]
            assert r['dependency_cohorts'] == [COHORTS[i]]
            assert r['initial_state']['whole_binding'] == b
            assert r['initial_state']['remaining_debt'] == q['remaining_debt']
            assert r['initial_state']['falsifier'] == q['falsifier']
    return True


assert validate(dataset)
assert card['effective_training_sample_size'] == card['independent_statistical_families_claimed'] == 0
assert card['readiness_gate'] is card['RL'] is card['return_conditioning'] is False
assert card['raw_reference_records'] == card['canonical_reference_records'] == card['reference_action_steps'] == 22
assert card['native_action_steps'] == 0 and card['shared_proof_reference_families'] == 1
assert card['declared_receiver_dependency_cohorts'] == 3
assert card['model'] is card['weights'] is None
assert evaluation['state_hashes_verified'] == 22 and evaluation['policy_evaluations'] == 0
assert evaluation['actual_Source293_completion_episodes'] == evaluation['actual_current_watch_episodes'] == 0
assert evaluation['actual_publication_episodes'] == evaluation['actual_closure_episodes'] == 0
# Re-encode independently; deterministic gzip physical byte replay, not a proof replay.
assert gzip.compress(canonical(dataset), mtime=0) == dataset_bytes
hostiles = []
for name in ['dropped-question', 'missing-binding', 'mutated-guard', 'training-promotion',
             'fake-current-watch', 'duplicate-id', 'native-action']:
    changed = copy.deepcopy(dataset)
    if name == 'dropped-question':
        changed['records'] = changed['records'][1:]
    elif name == 'missing-binding':
        changed['records'] = [r for r in changed['records'] if r['trajectory_id'] != dataset['records'][1]['trajectory_id']]
    elif name == 'mutated-guard':
        changed['records'][0]['retained_guards']['effectivity'] = 'unguarded-sourcewide'
    elif name == 'training-promotion':
        changed['records'][0]['training_example_eligible'] = True
    elif name == 'fake-current-watch':
        changed['records'][0]['actual_current_watch'] = True
    elif name == 'duplicate-id':
        changed['records'][1]['trajectory_id'] = changed['records'][0]['trajectory_id']
    elif name == 'native-action':
        changed['records'][0]['construction_AST']['tag'] = 'native-construction'
    rejected = False
    try:
        validate(changed)
    except (AssertionError, KeyError):
        rejected = True
    assert rejected, ('hostile accepted', name)
    hostiles.append(name)

print(json.dumps({
    'status': 'PASS-independent-reference-integrity-only',
    'whole_questions': 3, 'parent_binding_contexts': 16, 'shared_packet_references': 3,
    'binding_counts': [6, 6, 4], 'new_reference_records': 22,
    'old_base_records_unchanged': 355, 'old_supplement_records_unchanged': 60,
    'logical_append_union_records': 437, 'verified_manifest_input_byte_pins': len(manifest['verified_inputs']),
    'exact_reference_pointer_hashes': 22, 'exact_state_hashes': 22,
    'deterministic_gzip_byte_replay': True,
    'hostile_reference_cases_rejected': hostiles,
    'new_policy_trials': 0, 'new_mathematical_gate_trials': 0,
    'effective_training_sample_size': 0, 'readiness_gate': False,
    'Source_instances': 0, 'native_constructor_calls': 0, 'automatic_promotions': 0,
}, sort_keys=True))
