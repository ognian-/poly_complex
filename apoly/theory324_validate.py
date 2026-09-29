"""Main-invoked append-only publication, execution and authority validation."""
import json
import re

from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from theory323_live_search_current import CURRENT as PARENT
from theory324_publish_v2 import CURRENT, SPEC, FIRST_WORK


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT / path)}


def validate():
    checked = set()

    def check(value):
        if isinstance(value, dict):
            if 'path' in value and 'sha256' in value:
                assert file_sha(ROOT / value['path']) == value['sha256'], value['path']
                checked.add(value['path'])
            for key in ('pins', 'source_pins', 'code_pins'):
                if isinstance(value.get(key), dict):
                    for path, digest in value[key].items():
                        if isinstance(digest, str) and re.fullmatch('[0-9a-f]{64}', digest):
                            assert file_sha(ROOT / path) == digest, path
                            checked.add(path)
            if 'reviewed_path' in value and 'reviewed_sha256' in value:
                assert file_sha(ROOT / value['reviewed_path']) == value['reviewed_sha256']
                checked.add(value['reviewed_path'])
            for child in value.values():
                check(child)
        elif isinstance(value, list):
            for child in value:
                check(child)

    spec = read(SPEC)
    publication = read('theory324-publication-v2.json')
    check(publication)
    check(read('theory324-runtime-dependencies.json'))
    from theory324_services import verify
    verify()
    assert FIRST_WORK == 40620 and len(spec['works']) == 30
    assert len(spec['coordinates']) == publication['coordinates_added'] == 12
    assert publication['work_addresses'] == 30

    old, new = fast_materialize(PARENT['atlas']), fast_materialize(CURRENT['atlas'])
    assert digest_value(new) == read(CURRENT['atlas'])['target_semantic_digest']
    for collection in ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures'):
        assert new[collection][:len(old[collection])] == old[collection]
        assert len(new[collection]) == publication['global_counts'][collection]
        assert len({row['id'] for row in new[collection]}) == len(new[collection])
        for row in new[collection][len(old[collection]):]:
            check(row)
    nodes = {row['id'] for row in new['nodes']}
    edges = {row['id'] for row in new['edges']}
    assert all(row['source'] in nodes and row['target'] in nodes for row in new['edges'][len(old['edges']):])
    assert all(set(row['incidence']) <= edges for row in new['higher_cells'][len(old['higher_cells']):])

    og, ng = reconstruct_grammar(PARENT['grammar']), reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)] == og and len(ng) == len(og) + len(spec['schemas'])
    from theory324_interfaces import SPECS
    executable = {row[0] for row in SPECS}
    assert len(executable) == 4
    added = ng[len(og):]
    assert {row['executor'] for row in added if row['semantic_executable']} == executable
    assert sum(bool(row['semantic_executable']) for row in added) == 4
    for row in added:
        check(row)

    cm = read(CURRENT['coordinates'])
    check(cm)
    assert cm['parent_count'] == read(PARENT['coordinates'])['target_count']
    assert cm['new_count'] == len(spec['coordinates']) == 12
    assert cm['target_count'] == cm['parent_count'] + cm['new_count']
    assert cm['jsonl_sha256'] == file_sha(ROOT / cm['jsonl'])
    assert cm['records'] == [json.loads(line) for line in (ROOT / cm['jsonl']).read_text().splitlines()]
    for row in cm['records']:
        assert digest_value({key: value for key, value in row.items() if key != 'semantic_hash'}) == row['semantic_hash']
    for live, frozen in [('search-current.json', 'theory324-current-config-v2.json'),
                         ('search-manual.md', 'theory324-search-manual-snapshot-v2.md')]:
        assert (ROOT / live).read_bytes() == (ROOT / frozen).read_bytes()
    for number in range(FIRST_WORK, FIRST_WORK + len(spec['works'])):
        check(read(f'evidence/Theory324-work-{number}-v1.json'))
        assert (ROOT / f'work-{number}.md').is_file()

    halo = read('theory324-conditioned-halo.json')
    check(halo)
    assert len(halo['clients']) == 4 and halo['all_fifteen_hard_gates_remain_open']
    obligations = 0
    for client in halo['clients']:
        benchmark = read(client['spec_file']['path'])
        assert client['obligations'] == benchmark['hard_obligations']
        assert client['standing_residual_ASTs'] == benchmark['normalized_residuals']
        obligations += len(client['obligations'])
    assert obligations == 15
    assert all(c['typed_trigger_outcome'] == c['delta'] and 'baseline_typed_trigger_outcome' in c
               for c in halo['clients'])
    previous_transitions = old.get('residual_transitions', [])
    assert new['residual_transitions'][:len(previous_transitions)] == previous_transitions
    transitions = (
        ('rdic', 'rdic', 'partial-discharge'),
        ('specialization', 'specialization', 'partial-discharge'),
        ('fold', 'fold', 'separator-and-new-comparison'),
        ('Hodge', 'Hodge', 'changed-receiver'),
    )
    for slug, old_slug, kind in transitions:
        transition = next(r for r in new['residual_transitions'] if r.get('id') == 'T324-transition-' + slug)
        assert transition['kind'] == kind and transition['previous'] == 'T323-RESIDUAL-' + old_slug
        check(transition)

    policy = read('theory324-policy.json')
    check(policy)
    assert not policy['training_enabled'] and policy['effective_independent_sample_size'] is None
    trajectories = [json.loads(line) for line in (ROOT / 'theory324-trajectories.jsonl').read_text().splitlines()]
    assert len(trajectories) == policy['raw_episodes']
    assert len({row['origin_family'] for row in trajectories}) == policy['origin_family_count']
    probe = read('theory324-native-probes.json')
    check(probe)
    assert (probe['native_rules'], probe['native_interfaces'], probe['catalogue_objects']) == (261, 273, 54)
    assert probe['new_primitives'] == probe['new_interfaces'] == 4
    assert len(probe['events']) == 7 and len(probe['hostile_events']) == 9
    assert all(event['probe']['status'] == 'constructed' for event in probe['events'])
    assert all(event['probe']['status'] != 'constructed' for event in probe['hostile_events'])
    assert probe['source_record_bindings'] == probe['automatic_promotions'] == 0
    sketch = read('theory324-sketch-feedback.json')
    check(sketch)
    assert len(sketch['families']) == 4 and sketch['exact_receiver_probes'] == 4
    assert all(row['total_recursive_calls'] <= 64 for row in sketch['families'])
    assert sketch['first_origin_discoveries'] == 0
    assert len({f['coefficient_profile'] for f in sketch['families']}) == 4
    assert sum('parent_episode_id' in r for r in trajectories) == 1
    assert all(r['id'].startswith('T324-mechanism-') for r in read('theory324-mechanism-contracts-v2.json')['contracts'])

    from theory324_validation_run import cli_cases, FORMAL_KERNELS
    cases = cli_cases()
    assert len(cases) == 10 and sum(name.startswith('native-') for name, _ in cases) == 4
    commands = []
    for name, _ in cases:
        path = f'theory324-cli-{name}-v1.json'
        result = read(path)
        assert result['exit_code'] == 0, name
        response = result['response']
        assert response['backend'] == 'theory324_live_search_current'
        assert response['data'] == CURRENT
        assert response['configuration']['sha256'] == file_sha(ROOT/'theory324-current-config-v2.json')
        assert response['automatic_promotions'] == 0 and response['atlas_mutated'] is False
        if name.startswith('native-'):
            assert response['result']['result']['status'] == 'constructed'
        commands.append(pin(path))
    coordinates = read('theory324-cli-coordinates-v1.json')['response']['result']
    assert coordinates['matched_before_cap'] == 1
    assert coordinates['matches'][0]['declaration']['id'] == 'coord-t324-K3-boundary-square'
    grammar = read('theory324-cli-grammar-v1.json')['response']['result']
    assert any(row['declaration']['output_sort'] == 'NativeSpectralResponse' for row in grammar['matches'])

    tests = read('theory324-tests.json')
    assert len(tests['runs']) == 2
    assert all(row['exit_code'] == 0 and row['output'].rstrip().endswith('OK') for row in tests['runs'])
    counts = [int(re.search(r'Ran (\d+) tests', row['output']).group(1)) for row in tests['runs']]
    assert counts[0] >= 55 and counts[1] == 11, counts
    formal = read('theory324-formal.json')
    check(formal)
    assert formal['kernel_count'] == len(FORMAL_KERNELS) == 8
    if 'runs' in formal:
        assert all(row['exit_code'] == 0 and 'sorryAx' not in row['output'] for row in formal['runs'])
        output = '\n'.join(row['output'] for row in formal['runs'])
        assert all('Theory324.' + name in output for name in FORMAL_KERNELS)
    else:
        assert formal['exit_code'] == 0 and len(formal['kernels']) == 8
        assert all('sorryAx' not in row['axioms'] for row in formal['kernels'])

    reviews = ['theory324-review-root.md','theory324-rdic-review.md','theory324-fold-review.md',
               'theory324-specialization-review.md','theory324-runtime-review.md','theory324-publication-review.md']
    assert all((ROOT / path).is_file() for path in reviews)
    for path in ('theory324-source-adjudication.json', 'theory324-corpus.json', 'theory324-chart-validation-v1.json', 'theory324-chart-code-pins-v1.json',
                 'theory324-mechanism-contracts-v2.json', 'theory324-blind-halo.json',
                 'theory324-activation.json', 'theory324-metadata-supersession.json'):
        check(read(path))
    references = {key: pin('theory324-' + name) for key, name in (
        ('publication', 'publication-v2.json'), ('mathematics_tests', 'tests.json'), ('formal', 'formal.json'),
        ('policy', 'policy.json'), ('trajectories', 'trajectories.jsonl'), ('halo', 'conditioned-halo.json'),
        ('runtime', 'runtime-dependencies.json'), ('mechanisms', 'mechanism-contracts-v2.json'),
        ('source_adjudication', 'source-adjudication.json'), ('blind', 'blind-halo.json'), ('corpus', 'corpus.json'),
        ('main_integration', 'main-integration.md'), ('chart_audit','chart-validation-v1.json'), ('sketch_feedback', 'sketch-feedback.json'),
        ('metadata_supersession','metadata-supersession.json'),('activation','activation.json'),('cache','cache-final.json'),
    )}
    output = json_data({
        'schema': 'Theory324Validation-v1', **references,
        'independent_reviews': [pin(path) for path in reviews], 'commands': commands,
        'pins_checked': len(checked), 'Python_test_counts': counts,
        'atlas_counts': publication['global_counts'], 'grammar_count': len(ng), 'coordinate_count': cm['target_count'],
        'historical_prefixes_preserved': True, 'all_new_incidence_resolves': True,
        'configuration_and_manual_match_snapshots': True,
        'standing_benchmark_discharge': 0, 'automatic_promotions': 0,
    })
    path = ROOT / 'theory324-validation.json'
    assert not path.exists() or path.read_bytes() == output, 'refuse to overwrite frozen validation'
    install('theory324-validation.json', output)
    print('PASS Theory324 validation', len(checked), 'pins', counts, 'tests', flush=True)


if __name__ == '__main__':
    validate()
