"""Main-invoked, append-only Theory327 integration validator.

Authoring this file is not an execution receipt.  ``--pending`` only reports
missing artifacts; validate() runs only when the integrator invokes it.  The
frozen baseline selects parent326 explicitly.  Historical spectral v1 pins
resolve only through the two exact archived-byte pairs in the correction;
they never excuse a changed current v2 pin.  No atlas or grammar is mutated.
"""
import json
import re
import sys
from hashlib import sha256

from theory257_adjudication import ROOT, install, json_data, file_sha


MECHANISMS = 'theory327-mechanism-contracts.json'
CORRECTION = 'theory327-spectral-correction.json'
POLICY = 'theory327-policy-v2.json'
TRAJECTORIES = 'theory327-trajectories-v2.jsonl'
QUESTION_CORRECTION = 'theory327-sketch-question-clarification.json'
TRAJECTORY_CORRECTION = 'theory327-trajectory-correction.json'
REVIEWS = (
    'theory327-review-root.md',
    'theory327-independent-hodge-geometric-review.md',
    'theory327-independent-tropical-review.md',
    'theory327-independent-spectral-artin-review.md',
    'theory327-runtime-review.md',
)
MATHEMATICAL_EVIDENCE = (
    'theory327-tropical-evidence.json', 'theory327-hodge-evidence.json',
    'theory327-spectral-evidence.json', 'theory327-spectral-evidence-v2.json',
    'theory327-artin-evidence.json', 'theory327-geometric-evidence.json',
)
NATIVE_CASE_NAMES = (
    'incident-segment-synthesis', 'theta-isogeny-lift',
    'regular-coherent-receiver', 'mixed-cluster-response',
    'noncyclic-cover-logarithm', 'vector-cubic-correction',
    'derived-Artin-transport', 'boundary-stack-current',
)
EXPECTED_SUITES = (('tropical', 7), ('hodge', 9), ('spectral', 12),
                   ('artin', 5), ('geometric', 16), ('search-manual', 11))
REQUIRED_ARTIFACTS = (
    'theory327-baseline.json', 'theory327-publication-spec.json',
    'theory327-publication-v1.json', 'theory327-runtime-dependencies.json',
    'theory327-activation.json', 'theory327-current-config.json',
    'theory327-search-manual-snapshot.md', 'theory327-conditioned-halo.json',
    'theory327-policy.json', 'theory327-trajectories.jsonl', POLICY, TRAJECTORIES,
    QUESTION_CORRECTION, TRAJECTORY_CORRECTION, 'theory327-search-questions.json',
    'theory327-native-probes.json', 'theory327-sketch-feedback.json',
    'theory327-tests.json', 'theory327-formal.json',
    'theory327-source-adjudication.json', 'theory327-source-probes.json',
    'theory327-corpus.json', 'theory327-blind-halo.json',
    'theory327-main-integration.md', 'theory327-cache-final.json',
    'theory326-conditioned-halo.json',
    'theory324-chart-validation-v1.json', 'theory324-chart-code-pins-v1.json',
    'apoly/theory327_validation_run.py', CORRECTION, MECHANISMS,
) + MATHEMATICAL_EVIDENCE + REVIEWS


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads((ROOT/path).read_text())


def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT/path)}


def json_value(value):
    return json.loads(json.dumps(value))


def pending_artifacts():
    """Do not import or activate unfinished runtime modules to report debt."""
    names = ('info', 'query', 'grammar', 'coordinates', 'chart', 'interfaces')
    names += tuple('native-'+name for name in NATIVE_CASE_NAMES)
    required = set(REQUIRED_ARTIFACTS)
    required.update(f'theory327-cli-{name}-v1.json' for name in names)
    publication_path = ROOT/'theory327-publication-v1.json'
    if publication_path.is_file():
        for row in read('theory327-publication-v1.json').get('work_records', []):
            required.add(row['path'])
            required.add(row['evidence']['path'])
    return sorted(path for path in required if not (ROOT/path).is_file())


def validate():
    missing = pending_artifacts()
    require(not missing, 'pending integration artifacts (not validated): '+', '.join(missing))
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory327_publish import CURRENT, SPEC, FIRST_WORK
    from theory327_campaign import COMPONENTS, WORKS, COORDS, schemas
    from theory327_interfaces import SPECS
    from theory327_services import verify, DEPENDENCY_SHA
    from theory327_validation_run import (
        cli_cases, validate_cli_response, FORMAL_KERNELS, TEST_SUITES,
        NATIVE_CASE_NAMES as RUNNER_NATIVE_CASE_NAMES, test_count,
    )
    checked = set()
    correction = read(CORRECTION)
    expected_archives = {
        'apoly/theory327_spectral.py': 'apoly/history/theory327_spectral-v1.py',
        'apoly/test_theory327_spectral.py': 'apoly/history/test_theory327_spectral-v1.py',
    }
    require(len(correction['archives']) == len(expected_archives)
            and {row['historical_path'] for row in correction['archives']} == set(expected_archives),
            'spectral archive mapping scope changed')
    historical = {}
    for row in correction['archives']:
        archive = row['archive']
        require(archive['path'] == expected_archives[row['historical_path']]
                and archive['sha256'] == row['historical_sha256'],
                'historical spectral pin is not the identical archived byte sequence')
        historical[(row['historical_path'], row['historical_sha256'])] = archive['path']
    corpus = read('theory327-corpus.json')
    source_pins = corpus['source_pins']

    def source_matches(family, suffix, digest):
        require(isinstance(family, str), 'relative source pin lacks declared family')
        family = family.replace('/', '-')
        bases = {family, re.sub(r'v\d+$', '', family)}
        return [path for path, value in source_pins.items()
                if value == digest and path.endswith('/'+suffix)
                and any('/sources/arxiv/'+base+'/' in path for base in bases)]

    def check_pin(path, digest, source_family=None, historical_allowed=False):
        require(isinstance(path, str) and isinstance(digest, str)
                and re.fullmatch('[0-9a-f]{64}', digest), 'malformed evidence pin')
        actual = historical.get((path, digest), path) if historical_allowed else path
        if path.startswith('source/'):
            matches = source_matches(source_family, path, digest)
            require(len(matches) == 1, 'relative source pin lacks unique corpus binding: '+path)
            actual = matches[0]
        require((ROOT/actual).is_file() and file_sha(ROOT/actual) == digest,
                'changed or missing pin: '+path)
        checked.add(actual)

    def check(value, source_family=None, historical_allowed=False, named_data=None):
        named_data = CURRENT if named_data is None else named_data
        if isinstance(value, dict):
            family = value.get('arxiv', source_family)
            if 'path' in value and 'sha256' in value:
                check_pin(value['path'], value['sha256'], family, historical_allowed)
            if 'path' in value and 'raw_sha256' in value:
                check_pin(value['path'], value['raw_sha256'], family, historical_allowed)
            for key in ('pins', 'source_pins', 'code_pins', 'artifacts', 'files'):
                if isinstance(value.get(key), dict):
                    for path, digest in value[key].items():
                        if isinstance(digest, str) and re.fullmatch('[0-9a-f]{64}', digest):
                            named = {
                                'atlas_manifest_sha256': named_data['atlas'],
                                'grammar_manifest_sha256': named_data['grammar'],
                                'coordinate_meta_sha256': named_data['coordinates'],
                                'reviewed_library_sha256': 'theory257-techniques-v2.json',
                            }
                            check_pin(named.get(path, path), digest, family, historical_allowed)
            if 'reviewed_path' in value and 'reviewed_sha256' in value:
                check_pin(value['reviewed_path'], value['reviewed_sha256'], family)
            if 'source_archive_sha256' in value:
                matches = source_matches(family, 'source.tar', value['source_archive_sha256'])
                require(len(matches) == 1, 'source archive lacks unique corpus binding')
                check_pin(matches[0], value['source_archive_sha256'])
            if 'main_tex_sha256' in value:
                matches = source_matches(family, 'source/main.tex', value['main_tex_sha256'])
                require(len(matches) == 1, 'source main.tex lacks unique corpus binding')
                check_pin(matches[0], value['main_tex_sha256'])
            if 'automatic_promotions' in value:
                require(value['automatic_promotions'] == 0, 'automatic promotion detected')
            for child in value.values():
                check(child, family, historical_allowed, named_data)
        elif isinstance(value, list):
            for child in value:
                check(child, source_family, historical_allowed, named_data)

    check(correction)
    require(correction['old_receipt']['path'] == 'theory327-spectral-evidence.json'
            and correction['current_receipt']['path'] == 'theory327-spectral-evidence-v2.json',
            'spectral correction receipts changed identity')
    spectral_v1 = read(correction['old_receipt']['path'])
    spectral_v2 = read(correction['current_receipt']['path'])
    check(spectral_v1, historical_allowed=True)
    check(spectral_v2)
    require(spectral_v2['previous_receipt'] == correction['old_receipt']
            and spectral_v2['correction'] == correction['scope'], 'spectral correction provenance lost')
    restored = json_value(spectral_v2)
    restored.pop('previous_receipt')
    restored.pop('correction')
    restored['schema'] = spectral_v1['schema']
    restored['validation'] = spectral_v1['validation']
    for (path, digest), archive in historical.items():
        require(spectral_v1['files'].get(path) == digest, 'v1 receipt does not pin its archived code')
        require(spectral_v2['files'].get(path) == file_sha(ROOT/path), 'v2 receipt does not pin current code')
        restored['files'][path] = digest
    require(restored == spectral_v1, 'spectral correction silently changed a mathematical packet or other evidence')
    require(spectral_v2['schema'] == 'Theory327SpectralEvidence-v2'
            and spectral_v2['validation']['exit_code'] == 0
            and test_count(spectral_v2['validation']['output']) == spectral_v2['validation']['tests'] == 17,
            'spectral v2 correction lacks its actual focused receipt')

    baseline = read('theory327-baseline.json')
    parent = baseline['data']
    baseline_exceptions = {'search-current.json', 'search-manual.md'}
    for row in baseline['pins']:
        if row['path'] not in baseline_exceptions:
            check(row)
    baseline_pins = {row['path']: row['sha256'] for row in baseline['pins']}
    require(set(parent.values()) <= set(baseline_pins), 'baseline lacks explicit parent-data pins')
    for path in parent.values():
        check_pin(path, baseline_pins[path])
    require(parent['atlas'] == 'atlas-deltas/theory326/atlas/manifest.json'
            and parent['grammar'] == 'atlas-deltas/theory326/grammar-manifest.json'
            and parent['coordinates'] == 'theory326-coordinate-delta.json', 'wrong baseline parent generation')

    spec, publication = read(SPEC), read('theory327-publication-v1.json')
    require(spec['components'] == json_value(COMPONENTS), 'components differ from main-owned campaign')
    require(spec['works'] == json_value(WORKS), 'work list differs from campaign')
    require(spec['coordinates'] == json_value(COORDS), 'coordinates differ from campaign')
    require(spec['schemas'] == json_value(schemas()), 'schemas differ from campaign')
    work_count, coordinate_count, schema_count = len(WORKS), len(COORDS), len(spec['schemas'])
    require((work_count, coordinate_count, schema_count, len(SPECS)) == (34, 17, 21, 8),
            'Theory327 scoped publication size changed without a reviewed validator update')
    require(tuple(row[0] for row in SPECS) == NATIVE_CASE_NAMES == tuple(RUNNER_NATIVE_CASE_NAMES),
            'new native interfaces differ from reviewed eight ports')
    check(publication)
    require(publication['current'] == CURRENT, 'publication current paths mismatch')
    require({key: row['path'] for key, row in publication['parent'].items()} == parent, 'publication parent mismatch')
    require(publication['work_addresses'] == work_count and publication['coordinates_added'] == coordinate_count
            and publication['grammar_added'] == schema_count, 'publication counts differ from specification')
    dependencies = read('theory327-runtime-dependencies.json')
    check(dependencies)
    require(set(REVIEWS) <= {row['path'] for row in dependencies['pins']}, 'runtime closure omits a source/runtime review')
    verify()
    activation = read('theory327-activation.json')
    check(activation)
    require(DEPENDENCY_SHA == file_sha(ROOT/'theory327-runtime-dependencies.json'), 'runtime not activated to this closure')
    service = (ROOT/'apoly/theory327_services.py').read_text()
    pending_service, replacements = re.subn(r"(DEPENDENCY_SHA\s*=\s*)(['\"])([0-9a-f]{64})\2",
        lambda match: match.group(1)+match.group(2)+'PENDING'+match.group(2), service)
    require(replacements == 1 and sha256(pending_service.encode()).hexdigest() == activation['reviewed_pending_draft_sha256'],
            'activation changed more than the reviewed PENDING digest assignment')

    old, new = fast_materialize(parent['atlas']), fast_materialize(CURRENT['atlas'])
    require(FIRST_WORK == old['work']+1, 'work numbering does not continue pinned parent')
    require(digest_value(new) == read(CURRENT['atlas'])['target_semantic_digest'], 'atlas target digest mismatch')
    collections = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
    for collection in collections:
        require(new[collection][:len(old[collection])] == old[collection], 'changed historical prefix: '+collection)
        require(len(new[collection]) == publication['global_counts'][collection], 'global atlas count mismatch')
        require(len(new[collection])-len(old[collection]) == publication['new_counts'][collection], 'delta count mismatch')
        require(len({row['id'] for row in new[collection]}) == len(new[collection]), 'duplicate atlas identity')
        for row in new[collection][len(old[collection]):]:
            check(row)
    nodes, edges = {row['id'] for row in new['nodes']}, {row['id'] for row in new['edges']}
    require(all(row['source'] in nodes and row['target'] in nodes for row in new['edges'][len(old['edges']):]),
            'unresolved edge endpoint')
    require(all(set(row['incidence']) <= edges for row in new['higher_cells'][len(old['higher_cells']):]),
            'unresolved higher incidence')
    old_grammar, new_grammar = reconstruct_grammar(parent['grammar']), reconstruct_grammar(CURRENT['grammar'])
    require(new_grammar[:len(old_grammar)] == old_grammar and len(new_grammar)-len(old_grammar) == schema_count,
            'grammar prefix or delta count mismatch')
    added = new_grammar[len(old_grammar):]
    require({row['executor'] for row in added if row['semantic_executable']} == set(NATIVE_CASE_NAMES),
            'native grammar executor mismatch')
    require(sum(bool(row['semantic_executable']) for row in added) == len(SPECS), 'wrong executable grammar count')
    for row in added:
        check(row)

    coordinates = read(CURRENT['coordinates'])
    check(coordinates)
    require(coordinates['parent_manifest']['path'] == parent['coordinates'], 'wrong coordinate parent')
    require(coordinates['parent_count'] == read(parent['coordinates'])['target_count'], 'coordinate parent count mismatch')
    require(coordinates['new_count'] == coordinate_count
            and coordinates['target_count'] == coordinates['parent_count']+coordinate_count, 'coordinate delta count mismatch')
    require(coordinates['jsonl_sha256'] == file_sha(ROOT/coordinates['jsonl']), 'coordinate JSONL digest mismatch')
    require(coordinates['records'] == [json.loads(line) for line in (ROOT/coordinates['jsonl']).read_text().splitlines()],
            'coordinate rows mismatch')
    require(len(coordinates['records']) == coordinate_count
            and len({row['id'] for row in coordinates['records']}) == coordinate_count, 'duplicate or missing new coordinate')
    for row in coordinates['records']:
        require(digest_value({key: value for key, value in row.items() if key != 'semantic_hash'}) == row['semantic_hash'],
                'coordinate semantic hash mismatch')
        require(len(row['axes']) == len(row['shape'])
                and all(len(axis['labels']) == size for axis, size in zip(row['axes'], row['shape'])),
                'coordinate labels do not match shape')
    for live, snapshot in (('search-current.json', 'theory327-current-config.json'),
                           ('search-manual.md', 'theory327-search-manual-snapshot.md')):
        require((ROOT/live).read_bytes() == (ROOT/snapshot).read_bytes(), 'live/snapshot mismatch: '+live)
    config = read('theory327-current-config.json')
    require(config['backend'] == 'theory327_live_search_current' and config['data'] == CURRENT,
            'current config differs from publication')
    for number in range(FIRST_WORK, FIRST_WORK+work_count):
        evidence = read(f'evidence/Theory327-work-{number}-v1.json')
        require(evidence['work'] == number, 'work evidence address mismatch')
        check(evidence)
        require((ROOT/f'work-{number}.md').is_file(), 'missing work recovery record')

    halo, parent_halo = read('theory327-conditioned-halo.json'), read('theory326-conditioned-halo.json')
    check(halo)
    parent_clients = {client['client_id']: client for client in parent_halo['clients']}
    require(len(halo['clients']) == len(parent_clients) == 4
            and {client['client_id'] for client in halo['clients']} == set(parent_clients)
            and halo['all_fifteen_hard_gates_remain_open'] is True, 'standing halo scope changed')
    obligation_count = 0
    for client in halo['clients']:
        previous = parent_clients[client['client_id']]
        benchmark = read(client['spec_file']['path'])
        require(client['spec_file'] == previous['spec_file'], 'standing benchmark source changed')
        require(client['obligations'] == previous['obligations'] == benchmark['hard_obligations'], 'standing obligations changed')
        require(client['standing_residual_ASTs'] == previous['standing_residual_ASTs'] == benchmark['normalized_residuals'],
                'standing hard-gate ASTs differ from exact parent326/spec')
        require(client['standing_residual_after'] == previous['standing_residual_after'] == client['standing_residual_ASTs'],
                'standing residual after-state rewrote a hard gate')
        require(client['standing_obligation_ASTs_unchanged'] is True and client['hard_gate_status'] == 'unchanged-open'
                and all(row['status'] == 'open' for row in client['obligations']), 'a standing hard gate was promoted')
        require(client['typed_trigger_outcome'] == client['delta']
                and client['baseline_typed_trigger_outcome'] == previous['typed_trigger_outcome'],
                'blind/conditioned parent trigger provenance absent')
        obligation_count += len(client['obligations'])
    require(obligation_count == 15, 'wrong standing hard-gate total')
    condensed = next(client for client in halo['clients'] if client['client_id'] == 'condensed-perfectoid')
    require(condensed['scoped_discharge'] == parent_clients['condensed-perfectoid']['scoped_discharge'],
            'Theory271 scoped all-solid exchange was rewritten')
    previous_transitions = old.get('residual_transitions', [])
    require(new['residual_transitions'][:len(previous_transitions)] == previous_transitions, 'historical residual transitions changed')
    for slug, kind in (('rdic', 'partial-discharge'), ('specialization', 'partial-discharge'),
                       ('relative', 'repair-and-separator'), ('Hodge', 'partial-discharge')):
        matches = [row for row in new['residual_transitions'] if row.get('id') == 'T327-transition-'+slug]
        require(len(matches) == 1, 'missing or duplicate Theory327 residual transition: '+slug)
        transition = matches[0]
        require(transition['kind'] == kind and transition['previous'] == 'T326-RESIDUAL-'+slug,
                'wrong residual predecessor')
        check(transition)

    probe, sketch, policy = read('theory327-native-probes.json'), read('theory327-sketch-feedback.json'), read(POLICY)
    for receipt in (probe, sketch, policy):
        check(receipt)
    prior_native = old['active_search']
    require(probe['native_rules'] == prior_native['supplied_native_rules']+len(SPECS)
            and probe['native_interfaces'] == prior_native['supplied_native_interfaces']+len(SPECS), 'native extension counts mismatch')
    require(probe['catalogue_objects'] == prior_native['literal_catalogue_objects'], 'catalogue unexpectedly changed')
    require(probe['new_primitives'] == probe['new_interfaces'] == len(SPECS), 'new native declaration count mismatch')
    require(len(probe['events']) == 13 and len(probe['hostile_events']) == 9, 'missing native or hostile probes')
    require(all(event['probe']['status'] == 'constructed' for event in probe['events']), 'good native probe not constructed')
    unknown = [event for event in probe['hostile_events'] if event['hostile_class'] == 'unknown-field']
    stopped = [event for event in probe['hostile_events'] if event['hostile_class'] == 'budget-stop']
    require(len(unknown) == len(SPECS) and len(stopped) == 1
            and all(event['probe']['status'] == 'no-certificate' for event in unknown)
            and stopped[0]['probe']['status'] == 'budget-stop', 'hostile input or zero budget acquired a certificate')
    require({event['question']['interface'] for event in unknown} == set(NATIVE_CASE_NAMES),
            'unknown-field hostiles do not cover all eight interfaces')
    require(probe['source_record_bindings'] == probe['automatic_promotions'] == 0
            and probe['first_origin_discoveries_from_these_executions'] == 0, 'source cast, promotion or post-proof first-origin claim')
    families = sketch['families']
    require(len(families) == sketch['exact_receiver_probes'] == 8, 'incomplete sketch lanes')
    require(len({row['family'] for row in families}) == len(families), 'duplicate sketch family')
    require(all(0 <= row['total_recursive_calls'] <= 64 and row['record_binding'] is False
                and isinstance(row['coefficient_profile'], str) and row['coefficient_profile'] for row in families),
            'sketch bound, coefficient or binding violation')
    require(sketch['first_origin_discoveries'] == 0, 'post-proof AST relabeled first-origin discovery')
    question_correction = read(QUESTION_CORRECTION)
    trajectory_correction = read(TRAJECTORY_CORRECTION)
    original_policy = read('theory327-policy.json')
    for receipt in (question_correction, trajectory_correction, original_policy):
        check(receipt)
    expected_questions = {
        'incident-compiler': 'Q1', 'algebraic-isogeny': 'Q2', 'global-membrane': 'Q3',
        'all-arity-repair': 'Q4', 'mixed-response': 'Q5', 'noncyclic-log': 'Q8',
        'derived-variance': 'Q7', 'smooth-Green': 'Q10',
    }
    require({row['family'] for row in families} == set(expected_questions), 'sketch family/question coverage changed')
    require(question_correction['schema'] == 'Theory327SketchQuestionClarification-v1'
            and question_correction['original'] == pin('theory327-sketch-feedback.json')
            and question_correction['question_deck'] == pin('theory327-search-questions.json')
            and question_correction['family'] == 'noncyclic-log'
            and question_correction['recorded_question'] == 'Q6'
            and question_correction['corrected_question'] == 'Q8', 'question clarification is not the single frozen link repair')
    deck = {row['id']: row for row in read('theory327-search-questions.json')['questions']}
    require(question_correction['corrected_question_text'] == deck['Q8']['question'], 'clarification does not address frozen Q8')
    for row in families:
        recorded = 'Q6' if row['family'] == 'noncyclic-log' else expected_questions[row['family']]
        require(row['frozen_question'] == recorded, 'original sketch question link changed: '+row['family'])
    raw_trajectories = [json.loads(line) for line in (ROOT/'theory327-trajectories.jsonl').read_text().splitlines()]
    trajectories = [json.loads(line) for line in (ROOT/TRAJECTORIES).read_text().splitlines()]
    origin_groups = {
        'filling': 'tropical', 'theta': 'tropical', 'tropical': 'tropical',
        'hodge': 'hodge-relative', 'relative': 'hodge-relative',
        'spectral': 'spectral-trace', 'trace': 'spectral-trace', 'correction': 'spectral-trace',
        'artin': 'artin', 'geometric': 'geometric',
    }
    require(trajectory_correction['schema'] == 'Theory327TrajectoryCorrection-v1'
            and trajectory_correction['original_export'] == pin('theory327-trajectories.jsonl')
            and trajectory_correction['original_policy'] == pin('theory327-policy.json')
            and trajectory_correction['active_export'] == pin(TRAJECTORIES)
            and trajectory_correction['active_policy'] == pin(POLICY)
            and trajectory_correction['question_clarification'] == pin(QUESTION_CORRECTION)
            and trajectory_correction['raw_origin_to_group'] == origin_groups
            and trajectory_correction['raw_origin_tag_count'] == 10
            and trajectory_correction['corrected_origin_group_count'] == 5
            and trajectory_correction['future_training_must_use_corrected_groups'] is True
            and trajectory_correction['new_mathematical_discovery'] is False,
            'active trajectory correction lacks exact historical/active pins or conservative groups')
    episode_count = len(probe['events'])+len(probe['hostile_events'])+len(families)
    require(len(raw_trajectories) == len(trajectories) == policy['raw_episodes'] == episode_count == 30,
            'trajectory count mismatch')
    require(len({row['id'] for row in trajectories}) == episode_count, 'duplicate trajectory episode')
    require(len({row['origin_family'] for row in raw_trajectories}) == original_policy['origin_family_count'] == 10
            and {row['origin_family'] for row in raw_trajectories} == set(origin_groups), 'raw origin tags were not preserved')
    require(len({row['origin_family'] for row in trajectories}) == policy['origin_family_count'] == 5,
            'origin family grouping mismatch')
    repaired_rows = 0
    for original, row in zip(raw_trajectories, trajectories):
        check(original)
        check(row)
        expected = json_value(original)
        expected['raw_origin_family'] = original['origin_family']
        expected['origin_family'] = origin_groups[original['origin_family']]
        expected['original_export'] = trajectory_correction['original_export']
        if original['id'] == 't327-sketch-noncyclic-log':
            require(original['question'] == 'Q6', 'original noncyclic sketch link was rewritten')
            expected['recorded_question'] = original['question']
            expected['question'] = 'Q8'
            expected['question_clarification'] = pin(QUESTION_CORRECTION)
            repaired_rows += 1
        require(row == expected, 'trajectory correction changed more than grouping/question provenance: '+original['id'])
    require(repaired_rows == 1, 'missing or repeated noncyclic question correction')
    expected_policy = json_value(original_policy)
    expected_policy.update(schema='Theory327Policy-v2', previous_receipt=pin('theory327-policy.json'),
        trajectories=pin(TRAJECTORIES), question_clarification=pin(QUESTION_CORRECTION),
        raw_origin_tag_count=10, raw_origin_to_group=origin_groups, origin_family_count=5,
        grouping=policy['grouping'])
    require(policy == expected_policy, 'policy correction changed an unrelated measurement or authority boundary')
    expected_feedback = [event for event in probe['events'] if 'feedback_parent' in event]
    feedback_rows = [row for row in trajectories if 'parent_episode_id' in row]
    require(len(expected_feedback) == len(feedback_rows) == policy['preserved_feedback_parent_count'] == 1,
            'spectral corrective feedback parent link lost')
    by_id = {row['id']: row for row in trajectories}
    for row in feedback_rows:
        require(row['parent_episode_id'] in by_id, 'feedback references missing parent episode')
        matches = [event for event in expected_feedback if event['feedback_parent'] == row.get('feedback_parent')]
        require(len(matches) == 1 and row['probe'] == matches[0]['probe'], 'feedback link does not match native event')
        parents = [event for event in probe['events'] if event['example_prefix'] == row['feedback_parent']]
        require(len(parents) == 1 and by_id[row['parent_episode_id']]['probe'] == parents[0]['probe'],
                'feedback was attached to the wrong native parent')
    require(policy['deterministic_hostile_or_budget_rejections'] == len(probe['hostile_events'])
            and policy['hostile_classes'] == {'unknown_field': len(unknown), 'budget_stop': len(stopped)},
            'policy hostile summary differs from exact probe classes')
    for field in ('training_enabled', 'reinforcement_learning_enabled', 'return_conditioning_enabled',
                  'weights_written', 'temporal_learned_holdout', 'whole_lineage_holdout'):
        require(policy[field] is False, 'unearned learned-lane claim: '+field)
    for field in ('effective_independent_sample_size', 'equal_checker_learned_gain', 'learned_hostile_abstention'):
        require(policy[field] is None, 'unmeasured result assigned a value: '+field)
    contracts = read(MECHANISMS)
    check(contracts)
    require(len(contracts['contracts']) == schema_count
            and len({row['id'] for row in contracts['contracts']}) == schema_count
            and all(row['id'].startswith('T327-mechanism-') and row['default_record_binding'] is False
                    for row in contracts['contracts']), 'mechanism contracts do not match new schemas or guarded IDs')

    commands = []
    cases = cli_cases()
    require(len(cases) == 14 and {name[7:] for name, _ in cases if name.startswith('native-')} == set(NATIVE_CASE_NAMES),
            'CLI coverage mismatch')
    for name, args in cases:
        path = f'theory327-cli-{name}-v1.json'
        receipt = read(path)
        check(receipt)
        require(receipt['exit_code'] == 0 and receipt['command'][-len(args):] == args, 'CLI command failed or differs from recipe: '+name)
        response = receipt['response']
        validate_cli_response(name, response, config)
        require(response['configuration']['sha256'] == file_sha(ROOT/'theory327-current-config.json'), 'CLI config digest mismatch')
        commands.append(pin(path))
    coordinate_response = read('theory327-cli-coordinates-v1.json')['response']['result']
    require(coordinate_response['matched_before_cap'] == 1, 'CLI coordinate recipe is not a uniquely addressed new coordinate')

    tests, formal = read('theory327-tests.json'), read('theory327-formal.json')
    check(tests)
    current_test_paths = [f'apoly/test_theory327_{name}.py' for name, _ in TEST_SUITES]+['tests/test_search_manual.py']
    require(tests['test_sources'] == [pin(path) for path in current_test_paths],
            'current test receipt must pin current sources, not historical aliases')
    check(formal)
    require(tuple(TEST_SUITES)+(('search-manual', 11),) == EXPECTED_SUITES, 'focused suite declaration changed')
    require(len(tests['runs']) == len(EXPECTED_SUITES), 'missing focused test run')
    counts = []
    for row, (name, expected) in zip(tests['runs'], EXPECTED_SUITES):
        require(row['name'] == name and row['exit_code'] == 0 and row['output'].rstrip().endswith('OK'),
                'test run failed or mislabeled')
        observed = test_count(row['output'])
        require(observed == row['observed_tests'] == row['expected_tests'] == expected, 'test count mismatch')
        counts.append(observed)
    require(formal['kernel_count'] == len(FORMAL_KERNELS) == 8 and formal['kernel_names'] == list(FORMAL_KERNELS),
            'wrong selective formal kernel set')
    require(formal['runs'] and all(row['exit_code'] == 0 and 'sorryAx' not in row['output'] for row in formal['runs']),
            'formal run failed or contains sorryAx')
    formal_output = '\n'.join(row['output'] for row in formal['runs'])
    require(all('Theory327.'+name in formal_output for name in FORMAL_KERNELS), 'kernel axiom report missing')

    require(read('theory327-source-probes.json')['configuration'] == parent,
            'prospective source questions did not use the frozen parent configuration')
    for path in MATHEMATICAL_EVIDENCE+('theory327-source-adjudication.json', 'theory327-source-probes.json',
                                     'theory327-corpus.json', 'theory327-blind-halo.json',
                                     'theory324-chart-validation-v1.json', 'theory324-chart-code-pins-v1.json'):
        check(read(path), historical_allowed=path == 'theory327-spectral-evidence.json',
              named_data=parent if path == 'theory327-source-probes.json' else CURRENT)
    require(corpus['mirror_read_only'] is True and corpus['mirror_downloads_or_changes'] == 0
            and corpus['blind_before_conditioned'] is True and len(corpus['primary_preprint_families']) == 8,
            'corpus authority, chronology or bounded primary intake changed')
    source_review = read('theory327-source-adjudication.json')
    require(len(source_review['contacts']) == 60
            and all(row['underlying_proof_recertified'] is False and row['native_record_binding'] is False
                    for row in source_review['contacts']), 'declaration relevance triage acquired historical proof/source-cast authority')
    cache = read('theory327-cache-final.json')
    require(cache['logical_bytes'] <= cache['max_bytes'] == 2*1024**3
            and cache['snapshot_count'] <= cache['max_snapshots'] == 3
            and cache['under_tmp'] is False and cache['canonical_files_deleted'] is False, 'bounded cache guard failed')
    references = {key: pin(path) for key, path in (
        ('publication', 'theory327-publication-v1.json'), ('mathematics_tests', 'theory327-tests.json'),
        ('formal', 'theory327-formal.json'), ('policy', POLICY), ('trajectories', TRAJECTORIES),
        ('historical_policy', 'theory327-policy.json'), ('historical_trajectories', 'theory327-trajectories.jsonl'),
        ('trajectory_correction', TRAJECTORY_CORRECTION), ('sketch_question_clarification', QUESTION_CORRECTION),
        ('halo', 'theory327-conditioned-halo.json'), ('runtime', 'theory327-runtime-dependencies.json'), ('mechanisms', MECHANISMS),
        ('source_adjudication', 'theory327-source-adjudication.json'), ('blind', 'theory327-blind-halo.json'),
        ('corpus', 'theory327-corpus.json'), ('main_integration', 'theory327-main-integration.md'),
        ('inherited_chart_audit', 'theory324-chart-validation-v1.json'), ('inherited_chart_closure', 'theory324-chart-code-pins-v1.json'),
        ('sketch_feedback', 'theory327-sketch-feedback.json'), ('activation', 'theory327-activation.json'),
        ('cache', 'theory327-cache-final.json'), ('spectral_annulus_correction', CORRECTION),
        ('spectral_current_receipt', 'theory327-spectral-evidence-v2.json'),
        ('spectral_historical_receipt', 'theory327-spectral-evidence.json'),
    )}
    output = json_data({'schema': 'Theory327Validation-v1', **references,
        'independent_reviews': [pin(path) for path in REVIEWS], 'commands': commands,
        'pins_checked': len(checked), 'Python_test_counts': counts, 'formal_kernel_count': len(FORMAL_KERNELS),
        'work_count': work_count, 'schema_count': schema_count, 'coordinates_added': coordinate_count,
        'atlas_counts': publication['global_counts'], 'grammar_count': len(new_grammar),
        'coordinate_count': coordinates['target_count'], 'trajectory_episode_count': episode_count,
        'historical_spectral_archives': [row['archive'] for row in correction['archives']],
        'spectral_v1_bytes_preserved_and_v2_current_pins_checked': True,
        'raw_trajectory_tags_preserved_and_five_conservative_origin_groups_checked': True,
        'one_frozen_sketch_question_link_clarified_without_rewriting_original': True,
        'historical_prefixes_preserved': True, 'parent_data_selected_from_frozen_baseline': True,
        'intentionally_advanced_baseline_live_paths': sorted(baseline_exceptions),
        'all_new_incidence_resolves': True, 'configuration_and_manual_match_snapshots': True,
        'inherited_chart_algorithm_reused_without_new_claim': True,
        'all_fifteen_hard_gate_ASTs_equal_parent326_and_specs': True,
        'Theory271_scoped_exchange_preserved': True,
        'standing_benchmark_discharge': 0, 'automatic_promotions': 0})
    path = ROOT/'theory327-validation.json'
    require(not path.exists() or path.read_bytes() == output, 'refuse to overwrite frozen validation')
    install('theory327-validation.json', output)
    print('PASS Theory327 integration validation', len(checked), 'pins', counts, 'tests', flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--pending']:
        print(json.dumps({'validation_executed': False, 'pending_artifacts': pending_artifacts()}, indent=2))
    elif not sys.argv[1:]:
        validate()
    else:
        raise SystemExit('usage: theory327_validate.py [--pending]')
