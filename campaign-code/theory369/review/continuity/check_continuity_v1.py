"""Independent exact preservation reconstruction; semantic judgments are separate."""
import collections
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
CACHE = {}
PINS = {}


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':')).encode()


def pin(path):
    p = Path(path)
    if not p.is_absolute():
        p = ROOT / p
    raw = p.read_bytes()
    label = str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p)
    result = {'path': label, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
    PINS[label] = result
    return result


def document(path):
    p = str(Path(path).resolve())
    if p not in CACHE:
        raw = Path(p).read_bytes()
        if p.endswith('.gz'):
            raw = gzip.decompress(raw)
        CACHE[p] = json.loads(raw)
    return CACHE[p]


def pointer(value, address):
    for key in address.lstrip('/').split('/') if address else []:
        key = key.replace('~1', '/').replace('~0', '~')
        value = value[int(key)] if isinstance(value, list) else value[key]
    return value


def resolve(ref):
    manifest = ref.get('manifest', ref)
    actual = pin(manifest['path'])
    assert actual['bytes'] == manifest['bytes'], (actual, manifest)
    assert actual['sha256'] == manifest['sha256'], (actual, manifest)
    value = pointer(document(manifest['path']), ref.get('json_pointer', ''))
    if 'canonical_sha256' in ref:
        assert hashlib.sha256(canonical(value)).hexdigest() == ref['canonical_sha256']
    return value


def decode_if_json(value):
    if isinstance(value, str):
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            pass
    return value


inventory_path = 'campaign-code/theory369/root/operative-inventory-v1.json'
scope_path = 'campaign-code/theory369/execution-scope-v1.json'
geom_path = 'campaign-code/theory369/geometry/coverage-addendum/individual-coverage-feedback-v1.json'
integral_path = 'campaign-code/theory369/integral-history/coverage-addendum/individual-facet-feedback-v1.json'
integral_bindings_path = 'campaign-code/theory369/integral-history/coverage-addendum/operative-parent-facet-feedback-v1.json'
analytic_path = 'campaign-code/theory369/analytic/coverage-addendum/individual-coverage-feedback-v1.json'
scope = document(scope_path)
inventory = document(inventory_path)
geom = document(geom_path)
integral = document(integral_path)
integral_bindings = document(integral_bindings_path)
analytic = document(analytic_path)
for path in [scope_path, inventory_path, geom_path, integral_path,
             integral_bindings_path, analytic_path]:
    pin(path)

opening = resolve(inventory['complete_parent_scope'])
assert {q['commitment_id'] for q in opening['questions']} == {
    q['commitment_id'] for q in scope['questions']}
parents = {q['commitment_id']: q for q in scope['questions']}
old_parent_field_checks = []
for q in opening['questions']:
    for key, value in q.items():
        assert key in parents[q['commitment_id']]
        assert parents[q['commitment_id']][key] == value
    old_parent_field_checks.append(
        {'parent': q['commitment_id'], 'all_original_fields_equal': True,
         'original_field_count': len(q),
         'original_parent_canonical_sha256': hashlib.sha256(canonical(q)).hexdigest()})
expected = {(r['commitment_id'], r['facet_id']): r for r in inventory['incidences']}
actual = []
bind_records = []
for facet in geom['facets']:
    for b in facet['bindings']:
        pair = b['commitment_id'], facet['facet_id']
        original = expected[pair]
        assert hashlib.sha256(canonical(original)).hexdigest() == b['operative_canonical_sha256']
        assert decode_if_json(original['guards']) == b['exact_full_operative_guard']
        assert original['remaining_operand'] == b['exact_full_operative_remaining_operand']
        q = parents[pair[0]]
        assert q['question'] == b['exact_registered_parent_question']
        assert q['completion_test'] == b['original_completion_test']
        actual.append(pair)
        bind_records.append({'lane': 'geometry', 'parent': pair[0], 'facet': pair[1],
                             'original_canonical_sha256': hashlib.sha256(canonical(original)).hexdigest(),
                             'individual_ref': geom_path + '#/facets/' + str(geom['facets'].index(facet)),
                             'full_original_guard_and_question_preserved': True})
for b in integral_bindings['records']:
    pair = b['parent'], b['facet_id']
    original = expected[pair]
    assert original == b['full_original_operative_incidence']
    assert parents[pair[0]]['question'] == b['original_parent_question']
    assert parents[pair[0]]['completion_test'] == b['full_parent_completion_test']
    assert b['original_native_parent_bridge_executed'] is False
    assert b['parent_closure_authorized'] is False
    assert resolve(b['individual_substantive_facet_pass_ref'])['facet_id'] == pair[1]
    actual.append(pair)
    bind_records.append({'lane': 'integral-history', 'parent': pair[0], 'facet': pair[1],
                         'original_canonical_sha256': hashlib.sha256(canonical(original)).hexdigest(),
                         'individual_ref': b['individual_substantive_facet_pass_ref'],
                         'full_original_guard_and_question_preserved': True})
for b in analytic['operative_parent_facet_feedback']:
    pair = b['commitment_id'], b['facet_id']
    original = expected[pair]
    assert original == b['full_inherited_binding']
    assert parents[pair[0]]['question'] == b['full_original_parent_question']
    assert parents[pair[0]]['completion_test'] == b['full_original_completion_test']
    facet = analytic['individual_facets'][b['individual_facet_pass_index']]
    assert facet['facet_id'] == pair[1]
    assert b['full_parent_closed'] is False and b['full_facet_closed'] is False
    actual.append(pair)
    bind_records.append({'lane': 'analytic', 'parent': pair[0], 'facet': pair[1],
                         'original_canonical_sha256': hashlib.sha256(canonical(original)).hexdigest(),
                         'individual_ref': b['individual_facet_pass_ref'],
                         'full_original_guard_and_question_preserved': True})
counter = collections.Counter(actual)
assert len(counter) == len(actual) == 1035
assert set(counter) == set(expected)
assert len({p for p, f in actual}) == 63
assert len({f for p, f in actual}) == 228

# Mechanism records are checked against the literal frozen corpus JSONL, not
# accepted merely because the advisory claims they were read.
sources_path = 'campaign-code/theory369/integral-history/coverage-addendum/individual-source-hypotheses-v1.json'
sources = document(sources_path)
pin(sources_path)
source_checks = []
for i, r in enumerate(integral['records']):
    frozen = sources[i]
    assert frozen['facet_id'] == r['facet_id']
    original = frozen['selected_full_original_source']
    corpus_pin = pin(original['file']['path'])
    assert corpus_pin == original['file']
    line = Path(original['file']['path']).read_bytes().splitlines()[original['line'] - 1]
    assert hashlib.sha256(line).hexdigest() == original['line_sha256']
    assert json.loads(line) == original['source']
    assert r['selected_mechanism_id'] == original['source']['mechanism_id']
    registry = resolve(r['guarded_successor_missing_producer_ref'])
    assert registry['existing_facet_registration']['full_context_sha256'] == (
        r['full_actual_context_ref']['full_context_sha256'])
    assert registry['prospective_probe'] == r['question_proposal_probe_feedback']['probe']
    assert registry['supplied'] is False
    source_checks.append({'facet': r['facet_id'], 'mechanism_id': r['selected_mechanism_id'],
                          'corpus_line_sha256': original['line_sha256'],
                          'frozen_original_record_equal': True,
                          'primary_text_reconstructed_by_this_checker': False})

# All46 carried source actions must retain their literal originals; every new
# addendum remains pending. Exact action proofs are in the semantic review.
expected_actions = {}
for parent, q in parents.items():
    for action in q['accepted_pending_source_actions_from_theory368']:
        original = resolve(action['full_original_source_action_ref'])
        digest = hashlib.sha256(canonical(original)).hexdigest()
        expected_actions[parent, digest] = action
action_checks = []
geom_old_path = 'campaign-code/theory369/geometry/complete-adapter-feedback-v1.json'
for p in document(geom_old_path)['parents']:
    for action in p['accepted_source_action_passes']:
        digest = hashlib.sha256(canonical(action['full_original_action'])).hexdigest()
        assert action['original_action_canonical_sha256'] == digest
        assert (p['commitment_id'], digest) in expected_actions
        assert action['full_action_completed'] is False
        action_checks.append({'lane': 'geometry', 'parent': p['commitment_id'],
                              'original_action_sha256': digest, 'pending': True})
pin(geom_old_path)
analytic_actions_path = 'campaign-code/theory369/analytic/accepted-source-action-feedback-v2.json'
for action in document(analytic_actions_path)['feedback']:
    parent = action['commitment_id']
    original_wrapper = action['full_original_accepted_action_preserved']
    assert original_wrapper in parents[parent]['accepted_pending_source_actions_from_theory368']
    original = resolve(original_wrapper['full_original_source_action_ref'])
    digest = hashlib.sha256(canonical(original)).hexdigest()
    assert (parent, digest) in expected_actions
    assert action['full_original_action_closed'] is False
    action_checks.append({'lane': 'analytic', 'parent': parent,
                          'original_action_sha256': digest, 'pending': True})
pin(analytic_actions_path)
integral_actions_path = 'campaign-code/theory369/integral-history/coverage-addendum/accepted-source-action-addendum-v1.json'
for action in document(integral_actions_path)['records']:
    old_advice = action['full_original_action_and_prior_advisory']
    assert old_advice == resolve(action['original_action_ref'])
    parent = action['parent']
    wrapper = resolve(old_advice['full_original_action_context_ref'])
    assert wrapper in parents[parent]['accepted_pending_source_actions_from_theory368']
    original = resolve(old_advice['full_original_source_action_ref'])
    digest = hashlib.sha256(canonical(original)).hexdigest()
    assert (parent, digest) in expected_actions
    assert action['accepted_source_action_remains_pending'] is True
    action_checks.append({'lane': 'integral-history', 'parent': parent,
                          'original_action_sha256': digest, 'pending': True,
                          'individual_pass_refs': [x['individual_investigation_ref']
                                                   for x in action['new_source_hypothesis_investigations_and_guarded_probes']]})
pin(integral_actions_path)
action_pairs = {(r['parent'], r['original_action_sha256']) for r in action_checks}
assert len(action_checks) == len(action_pairs) == len(expected_actions) == 46
assert action_pairs == set(expected_actions)

receipt = {'schema': 'Theory369IndependentContinuityPreservationReconstruction-v1',
           'status': 'PASS', 'pins': sorted(PINS.values(), key=lambda r: r['path']),
           'original_parent_count': 63, 'original_unique_facets': 228,
           'exact_pair_count': 1035, 'missing_pairs': [], 'extra_pairs': [],
           'duplicate_pairs': [], 'binding_reconstruction': bind_records,
           'source_mechanism_literal_checks': source_checks,
           'accepted_source_action_count': 46, 'accepted_source_actions': action_checks,
           'old_parent_field_checks': old_parent_field_checks,
           'historical_variants_authority': 'Original complete scope is pinned and retained; this is not execution of every historical prototype.',
           'mathematical_soundness_decided_by_this_script': False,
           'original_parent_constructors_executed_by_this_script': False,
           'original_parent_closure_authorized': False,
           'Source_instances': 0, 'native_checker_calls': 0,
           'authoritative_mutations': 0, 'automatic_promotions': 0}
(HERE / 'preservation-reconstruction-v1.json').write_text(
    json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': 'PASS', 'parents': 63, 'facets': 228, 'pairs': 1035,
                  'source_actions': 46, 'source_mechanisms': len(source_checks)}))
