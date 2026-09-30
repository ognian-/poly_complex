"""Main-invoked integration validator for the append-only Theory326 campaign.

No validation result exists until validate() runs on published artifacts.
The baseline's explicit parent paths are authoritative; inherited Python
CURRENT defaults are not used to choose the parent.  No atlas is mutated.
"""
import json
import re
import sys
from hashlib import sha256

from theory257_adjudication import ROOT, install, json_data, file_sha

MECHANISMS = 'theory326-mechanism-contracts-v2.json'
REVIEWS = ('theory326-review-root.md', 'theory326-independent-tropical-review.md',
           'theory326-independent-hodge-review.md', 'theory326-independent-wave41-review.md',
           'theory326-runtime-review.md', 'theory326-validation-scaffold-review.md',
           'theory326-publication-review.md')
REQUIRED_ARTIFACTS = (
    'theory326-baseline.json', 'theory326-publication-spec.json',
    'theory326-publication-v1.json', 'theory326-runtime-dependencies.json',
    'theory326-activation.json', 'theory326-current-config.json',
    'theory326-search-manual-snapshot.md', 'theory326-conditioned-halo.json',
    'theory326-policy.json', 'theory326-trajectories.jsonl',
    'theory326-native-probes.json', 'theory326-sketch-feedback.json',
    'theory326-tests.json', 'theory326-formal.json', 'theory326-source-adjudication.json',
    'theory326-corpus.json', 'theory326-blind-halo.json', 'theory326-main-integration.md',
    'theory326-cache-final.json', 'theory324-chart-validation-v1.json',
    'theory324-chart-code-pins-v1.json', MECHANISMS,
) + REVIEWS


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
    from theory326_validation_run import NATIVE_CASE_NAMES
    names = ('info', 'query', 'grammar', 'coordinates', 'chart', 'interfaces') + tuple('native-'+n for n in NATIVE_CASE_NAMES)
    required = list(REQUIRED_ARTIFACTS)+[f'theory326-cli-{name}-v1.json' for name in names]
    return sorted(path for path in required if not (ROOT/path).is_file())


def validate():
    missing = pending_artifacts()
    require(not missing, 'pending integration artifacts (not validated): '+', '.join(missing))
    from atlas_delta_adapter import digest_value
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory326_publish import CURRENT, SPEC, FIRST_WORK
    from theory326_campaign import COMPONENTS, WORKS, COORDS, schemas
    from theory326_interfaces import SPECS
    from theory326_services import verify, DEPENDENCY_SHA
    from theory326_validation_run import cli_cases, FORMAL_KERNELS, TEST_SUITES, test_count
    checked = set()

    def check(value):
        if isinstance(value, dict):
            if 'path' in value and 'sha256' in value:
                require(file_sha(ROOT/value['path']) == value['sha256'], 'changed pin: '+value['path'])
                checked.add(value['path'])
            for key in ('pins', 'source_pins', 'code_pins', 'artifacts'):
                if isinstance(value.get(key), dict):
                    for path, digest in value[key].items():
                        if isinstance(digest, str) and re.fullmatch('[0-9a-f]{64}', digest):
                            require(file_sha(ROOT/path) == digest, 'changed mapped pin: '+path)
                            checked.add(path)
            if 'reviewed_path' in value and 'reviewed_sha256' in value:
                require(file_sha(ROOT/value['reviewed_path']) == value['reviewed_sha256'], 'changed reviewed path')
                checked.add(value['reviewed_path'])
            if 'automatic_promotions' in value:
                require(value['automatic_promotions'] == 0, 'automatic promotion detected')
            for child in value.values():
                check(child)
        elif isinstance(value, list):
            for child in value:
                check(child)

    baseline = read('theory326-baseline.json')
    parent = baseline['data']
    # Live config/manual intentionally advance; their frozen baseline hashes remain historical evidence.
    baseline_exceptions = {'search-current.json', 'search-manual.md'}
    for row in baseline['pins']:
        if row['path'] not in baseline_exceptions:
            check(row)
    baseline_pins = {row['path']: row['sha256'] for row in baseline['pins']}
    require(set(parent.values()) <= set(baseline_pins), 'baseline lacks an explicit parent-data pin')
    for path in parent.values():
        require(file_sha(ROOT/path) == baseline_pins[path], 'frozen parent manifest changed: '+path)
    require(parent['atlas'].endswith('theory325/atlas/manifest.json')
            and parent['grammar'].endswith('theory325/grammar-manifest.json')
            and parent['coordinates'] == 'theory325-coordinate-delta.json', 'wrong baseline parent generation')

    spec, publication = read(SPEC), read('theory326-publication-v1.json')
    require(spec['components'] == json_value(COMPONENTS), 'published components differ from main-owned campaign')
    require(spec['works'] == json_value(WORKS), 'published work list differs from campaign')
    require(spec['coordinates'] == json_value(COORDS), 'published coordinates differ from campaign')
    require(spec['schemas'] == json_value(schemas()), 'published schemas differ from campaign')
    work_count, coordinate_count, schema_count = len(WORKS), len(COORDS), len(spec['schemas'])
    check(publication)
    require(publication['current'] == CURRENT, 'publication current paths mismatch')
    require({key: row['path'] for key, row in publication['parent'].items()} == parent, 'publication parent mismatch')
    require(publication['work_addresses'] == work_count and publication['coordinates_added'] == coordinate_count
            and publication['grammar_added'] == schema_count, 'publication counts differ from specification')
    check(read('theory326-runtime-dependencies.json'))
    verify()
    activation = read('theory326-activation.json')
    check(activation)
    require(DEPENDENCY_SHA == file_sha(ROOT/'theory326-runtime-dependencies.json'), 'runtime not activated to this closure')
    service = (ROOT/'apoly/theory326_services.py').read_text()
    restored, replacements = re.subn(r"(DEPENDENCY_SHA\s*=\s*)(['\"])([0-9a-f]{64})\2",
        lambda m: m.group(1)+m.group(2)+'PENDING'+m.group(2), service)
    require(replacements == 1 and sha256(restored.encode()).hexdigest() == activation['reviewed_pending_draft_sha256'],
            'activation changed more than the reviewed PENDING digest assignment')

    old, new = fast_materialize(parent['atlas']), fast_materialize(CURRENT['atlas'])
    require(FIRST_WORK == old['work']+1, 'work numbering is not a continuation of the pinned parent')
    require(digest_value(new) == read(CURRENT['atlas'])['target_semantic_digest'], 'atlas target digest mismatch')
    collections = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
    for collection in collections:
        require(new[collection][:len(old[collection])] == old[collection], 'changed historical prefix: '+collection)
        require(len(new[collection]) == publication['global_counts'][collection], 'global atlas count mismatch')
        require(len(new[collection])-len(old[collection]) == publication['new_counts'][collection], 'delta count mismatch')
        require(len({row['id'] for row in new[collection]}) == len(new[collection]), 'duplicate atlas identity')
        for row in new[collection][len(old[collection]):]:
            check(row)
    nodes, edges = {r['id'] for r in new['nodes']}, {r['id'] for r in new['edges']}
    require(all(r['source'] in nodes and r['target'] in nodes for r in new['edges'][len(old['edges']):]), 'unresolved edge endpoint')
    require(all(set(r['incidence']) <= edges for r in new['higher_cells'][len(old['higher_cells']):]), 'unresolved higher incidence')
    og, ng = reconstruct_grammar(parent['grammar']), reconstruct_grammar(CURRENT['grammar'])
    require(ng[:len(og)] == og and len(ng)-len(og) == schema_count, 'grammar prefix or delta count mismatch')
    added = ng[len(og):]
    executable = {row[0] for row in SPECS}
    require({r['executor'] for r in added if r['semantic_executable']} == executable, 'native grammar executor mismatch')
    require(sum(bool(r['semantic_executable']) for r in added) == len(SPECS), 'wrong executable grammar count')
    for row in added:
        check(row)

    cm = read(CURRENT['coordinates'])
    check(cm)
    require(cm['parent_manifest']['path'] == parent['coordinates'], 'wrong coordinate parent')
    require(cm['parent_count'] == read(parent['coordinates'])['target_count'], 'coordinate prefix count mismatch')
    require(cm['new_count'] == coordinate_count and cm['target_count'] == cm['parent_count']+coordinate_count,
            'coordinate delta count mismatch')
    require(cm['jsonl_sha256'] == file_sha(ROOT/cm['jsonl']), 'coordinate JSONL digest mismatch')
    require(cm['records'] == [json.loads(line) for line in (ROOT/cm['jsonl']).read_text().splitlines()], 'coordinate rows mismatch')
    for row in cm['records']:
        require(digest_value({k: v for k, v in row.items() if k != 'semantic_hash'}) == row['semantic_hash'], 'coordinate semantic hash mismatch')
        require(len(row['axes']) == len(row['shape']) and all(len(axis['labels']) == size for axis, size in zip(row['axes'], row['shape'])),
                'coordinate labels do not match shape')
    for live, snapshot in (('search-current.json', 'theory326-current-config.json'),
                           ('search-manual.md', 'theory326-search-manual-snapshot.md')):
        require((ROOT/live).read_bytes() == (ROOT/snapshot).read_bytes(), 'live/snapshot mismatch: '+live)
    config = read('theory326-current-config.json')
    require(config['backend'] == 'theory326_live_search_current' and config['data'] == CURRENT, 'current config differs from publication')
    for number in range(FIRST_WORK, FIRST_WORK+work_count):
        check(read(f'evidence/Theory326-work-{number}-v1.json'))
        require((ROOT/f'work-{number}.md').is_file(), 'missing work recovery record')

    halo = read('theory326-conditioned-halo.json')
    check(halo)
    require(len(halo['clients']) == 4 and halo['all_fifteen_hard_gates_remain_open'], 'standing halo scope changed')
    obligation_count = 0
    for client in halo['clients']:
        benchmark = read(client['spec_file']['path'])
        require(client['obligations'] == benchmark['hard_obligations'], 'standing obligations changed')
        require(client['standing_residual_ASTs'] == benchmark['normalized_residuals'], 'standing residual ASTs changed')
        require(client['typed_trigger_outcome'] == client['delta'] and 'baseline_typed_trigger_outcome' in client,
                'blind/conditioned trigger provenance absent')
        obligation_count += len(client['obligations'])
    require(obligation_count == 15, 'wrong standing obligation total')
    previous_condensed = next(c for c in read('theory325-conditioned-halo.json')['clients'] if c['client_id'] == 'condensed-perfectoid')
    condensed = next(c for c in halo['clients'] if c['client_id'] == 'condensed-perfectoid')
    require(condensed['scoped_discharge'] == previous_condensed['scoped_discharge'], 'Theory271 scoped exchange was rewritten')
    previous_transitions = old.get('residual_transitions', [])
    require(new['residual_transitions'][:len(previous_transitions)] == previous_transitions, 'historical residual transitions changed')
    for slug, kind in (('rdic', 'partial-discharge'), ('specialization', 'partial-discharge'),
                       ('relative', 'repair-and-separator'), ('Hodge', 'partial-discharge')):
        transition = next(r for r in new['residual_transitions'] if r.get('id') == 'T326-transition-'+slug)
        require(transition['kind'] == kind and transition['previous'] == 'T325-RESIDUAL-'+('fold' if slug == 'relative' else slug), 'wrong residual predecessor')
        check(transition)

    probe, sketch, policy = read('theory326-native-probes.json'), read('theory326-sketch-feedback.json'), read('theory326-policy.json')
    for receipt in (probe, sketch, policy):
        check(receipt)
    prior_native = old['active_search']
    require(probe['native_rules'] == prior_native['supplied_native_rules']+len(SPECS)
            and probe['native_interfaces'] == prior_native['supplied_native_interfaces']+len(SPECS), 'native extension counts mismatch')
    require(probe['catalogue_objects'] == prior_native['literal_catalogue_objects'], 'catalogue unexpectedly changed')
    require(probe['new_primitives'] == probe['new_interfaces'] == len(SPECS), 'new native declaration count mismatch')
    require(len(probe['events']) == 14 and len(probe['hostile_events']) == 8, 'missing native or hostile probes')
    require(all(e['probe']['status'] == 'constructed' for e in probe['events']), 'good native probe not constructed')
    require(sum(e['probe']['status'] == 'budget-stop' for e in probe['hostile_events']) == 1
            and sum(e['probe']['status'] == 'no-certificate' for e in probe['hostile_events']) == 7,
            'hostile input or budget became a constructed output')
    require(probe['source_record_bindings'] == probe['automatic_promotions'] == 0, 'source cast or promotion detected')
    require(len(sketch['families']) == sketch['exact_receiver_probes'] == 6, 'incomplete sketch lanes')
    require(all(r['total_recursive_calls'] <= 64 and r['record_binding'] is False for r in sketch['families']), 'sketch bound/binding violation')
    require(sketch['first_origin_discoveries'] == 0, 'post-proof AST relabeled first-origin discovery')
    require([r['coefficient_profile'] for r in sketch['families']] == ['Q','Q-to-C','Q','R-to-C','F2','Q-to-C'], 'sketch coefficient profiles changed')
    trajectories = [json.loads(line) for line in (ROOT/'theory326-trajectories.jsonl').read_text().splitlines()]
    episode_count = len(probe['events'])+len(probe['hostile_events'])+len(sketch['families'])
    require(len(trajectories) == policy['raw_episodes'] == episode_count == 28, 'trajectory count mismatch')
    require(len({r['origin_family'] for r in trajectories}) == policy['origin_family_count'] == 8, 'origin family grouping mismatch')
    require(sum('parent_episode_id' in r for r in trajectories) == policy['preserved_feedback_parent_count'] == 1, 'feedback parent link lost')
    for field in ('training_enabled', 'reinforcement_learning_enabled', 'return_conditioning_enabled', 'weights_written',
                  'temporal_learned_holdout', 'whole_lineage_holdout'):
        require(policy[field] is False, 'unearned learned-lane claim: '+field)
    for field in ('effective_independent_sample_size', 'equal_checker_learned_gain', 'learned_hostile_abstention'):
        require(policy[field] is None, 'unmeasured result assigned a value: '+field)
    contracts = read(MECHANISMS)
    check(contracts)
    require(len(contracts['contracts']) == schema_count and all(r['id'].startswith('T326-mechanism-') for r in contracts['contracts']),
            'portable mechanism contracts do not match schemas')
    correction = read('theory326-mechanism-correction.json')
    check(correction)
    prior_contracts = read(correction['previous']['path'])
    restored_contracts = json_value(contracts)
    for row in restored_contracts['contracts']:
        row['id'] = row['id'].replace('T326-mechanism-', 'T325-mechanism-', 1)
    require(restored_contracts == prior_contracts and correction['current']['path'] == MECHANISMS,
            'mechanism correction changed more than stale IDs')

    commands = []
    cases = cli_cases()
    require(len(cases) == 13 and sum(name.startswith('native-') for name, _ in cases) == len(SPECS), 'CLI coverage mismatch')
    for name, _ in cases:
        path = f'theory326-cli-{name}-v1.json'
        receipt = read(path)
        response = receipt['response']
        require(receipt['exit_code'] == 0 and response['backend'] == config['backend'] and response['data'] == CURRENT,
                'CLI did not use actual current configuration: '+name)
        require(response['configuration']['sha256'] == file_sha(ROOT/'theory326-current-config.json'), 'CLI config digest mismatch')
        require(response['automatic_promotions'] == 0 and response['atlas_mutated'] is False, 'CLI authority boundary failed')
        if name.startswith('native-'):
            require(response['result']['result']['status'] == 'constructed', 'native CLI lacks certificate')
        commands.append(pin(path))
    coordinates = read('theory326-cli-coordinates-v1.json')['response']['result']
    require(coordinates['matched_before_cap'] == 1 and coordinates['matches'][0]['declaration']['id'] == 'coord-t326-moment-grades',
            'CLI coordinate recipe did not address actual moment-grades coordinate')
    grammar = read('theory326-cli-grammar-v1.json')['response']['result']
    require(any(r['declaration']['output_sort'] == 'NativeTropicalMomentCycle' for r in grammar['matches']), 'CLI grammar recipe did not find tropical port')

    tests, formal = read('theory326-tests.json'), read('theory326-formal.json')
    expected_suites = list(TEST_SUITES)+[('search-manual', 11)]
    require(len(tests['runs']) == len(expected_suites), 'missing focused test run')
    counts = []
    for row, (name, expected) in zip(tests['runs'], expected_suites):
        require(row['name'] == name and row['exit_code'] == 0 and row['output'].rstrip().endswith('OK'), 'test run failed or mislabeled')
        observed = test_count(row['output'])
        require(observed == row['observed_tests'] == expected, 'test count mismatch')
        counts.append(observed)
    check(formal)
    require(formal['kernel_count'] == len(FORMAL_KERNELS) == 7 and formal['kernel_names'] == list(FORMAL_KERNELS), 'wrong formal kernel set')
    require(all(r['exit_code'] == 0 and 'sorryAx' not in r['output'] for r in formal['runs']), 'formal run failed or contains sorryAx')
    formal_output = '\n'.join(r['output'] for r in formal['runs'])
    require(all('Theory326.'+name in formal_output for name in FORMAL_KERNELS), 'kernel axiom report missing')

    for path in ('theory326-source-adjudication.json', 'theory326-corpus.json', 'theory326-blind-halo.json',
                 'theory324-chart-validation-v1.json', 'theory324-chart-code-pins-v1.json'):
        check(read(path))
    for source in read('theory326-corpus.json')['source_mechanisms']:
        require(file_sha(ROOT/source['file']) == source['sha256'], 'external source bytes changed: '+source['paper'])
        checked.add(source['file'])
    cache = read('theory326-cache-final.json')
    require(cache['logical_bytes'] <= cache['max_bytes'] == 2*1024**3
            and cache['snapshot_count'] <= cache['max_snapshots'] == 3
            and cache['under_tmp'] is False and cache['canonical_files_deleted'] is False,
            'bounded cache guard failed')
    references = {key: pin(path) for key, path in (
        ('publication', 'theory326-publication-v1.json'), ('mathematics_tests', 'theory326-tests.json'),
        ('formal', 'theory326-formal.json'), ('policy', 'theory326-policy.json'), ('trajectories', 'theory326-trajectories.jsonl'),
        ('halo', 'theory326-conditioned-halo.json'), ('runtime', 'theory326-runtime-dependencies.json'), ('mechanisms', MECHANISMS),
        ('source_adjudication', 'theory326-source-adjudication.json'), ('blind', 'theory326-blind-halo.json'),
        ('corpus', 'theory326-corpus.json'), ('main_integration', 'theory326-main-integration.md'),
        ('inherited_chart_audit', 'theory324-chart-validation-v1.json'), ('inherited_chart_closure', 'theory324-chart-code-pins-v1.json'),
        ('sketch_feedback', 'theory326-sketch-feedback.json'), ('activation', 'theory326-activation.json'), ('cache', 'theory326-cache-final.json'),
        ('mechanism_identifier_correction', 'theory326-mechanism-correction.json'),
    )}
    output = json_data({'schema': 'Theory326Validation-v1', **references,
        'independent_reviews': [pin(path) for path in REVIEWS], 'commands': commands, 'pins_checked': len(checked),
        'Python_test_counts': counts, 'formal_kernel_count': len(FORMAL_KERNELS),
        'work_count': work_count, 'schema_count': schema_count, 'coordinates_added': coordinate_count,
        'atlas_counts': publication['global_counts'], 'grammar_count': len(ng), 'coordinate_count': cm['target_count'],
        'historical_prefixes_preserved': True, 'parent_data_selected_from_frozen_baseline': True,
        'intentionally_advanced_baseline_live_paths': sorted(baseline_exceptions),
        'all_new_incidence_resolves': True, 'configuration_and_manual_match_snapshots': True,
        'inherited_chart_algorithm_reused_without_new_claim': True,
        'standing_benchmark_discharge': 0, 'automatic_promotions': 0})
    path = ROOT/'theory326-validation.json'
    require(not path.exists() or path.read_bytes() == output, 'refuse to overwrite frozen validation')
    install('theory326-validation.json', output)
    print('PASS Theory326 integration validation', len(checked), 'pins', counts, 'tests', flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--pending']:
        print(json.dumps({'validation_executed': False, 'pending_artifacts': pending_artifacts()}, indent=2))
    elif not sys.argv[1:]:
        validate()
    else:
        raise SystemExit('usage: theory326_validate.py [--pending]')
