"""Main-invoked append-only publication, execution and authority validation."""
import json
import re

from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from theory320_live_search_current import CURRENT as PARENT
from theory321_live_search_current import CURRENT
from theory321_publish import SPEC, FIRST_WORK


def read(path): return json.loads((ROOT / path).read_text())
def pin(path): return {'path': path, 'sha256': file_sha(ROOT / path)}


def validate():
    checked = set()
    def check(value):
        if isinstance(value, dict):
            if 'path' in value and 'sha256' in value:
                assert file_sha(ROOT / value['path']) == value['sha256'], value['path']
                checked.add(value['path'])
            for key in ('pins', 'source_pins'):
                if isinstance(value.get(key), dict):
                    for path, digest in value[key].items():
                        if isinstance(digest, str) and re.fullmatch('[0-9a-f]{64}', digest):
                            assert file_sha(ROOT / path) == digest, path
                            checked.add(path)
            if 'reviewed_path' in value and 'reviewed_sha256' in value:
                assert file_sha(ROOT / value['reviewed_path']) == value['reviewed_sha256']
                checked.add(value['reviewed_path'])
            for child in value.values(): check(child)
        elif isinstance(value, list):
            for child in value: check(child)

    spec = read(SPEC); publication = read('theory321-publication-v1.json'); check(publication)
    check(read('theory321-runtime-dependencies-v2.json'))
    from theory321_services import verify
    verify()
    old, new = fast_materialize(PARENT['atlas']), fast_materialize(CURRENT['atlas'])
    assert digest_value(new) == read(CURRENT['atlas'])['target_semantic_digest']
    for collection in ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures'):
        assert new[collection][:len(old[collection])] == old[collection]
        assert len(new[collection]) == publication['global_counts'][collection]
        assert len({row['id'] for row in new[collection]}) == len(new[collection])
        for row in new[collection][len(old[collection]):]: check(row)
    nodes = {row['id'] for row in new['nodes']}; edges = {row['id'] for row in new['edges']}
    assert all(row['source'] in nodes and row['target'] in nodes for row in new['edges'][len(old['edges']):])
    assert all(set(row['incidence']) <= edges for row in new['higher_cells'][len(old['higher_cells']):])
    og, ng = reconstruct_grammar(PARENT['grammar']), reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)] == og and len(ng) == len(og) + len(spec['schemas'])
    from theory321_interfaces import SPECS
    executable = {row[0] for row in SPECS}
    added = ng[len(og):]
    assert {row['executor'] for row in added if row['semantic_executable']} == executable
    assert sum(bool(row['semantic_executable']) for row in added) == 6
    for row in added: check(row)
    cm = read(CURRENT['coordinates']); check(cm)
    assert cm['parent_count'] == read(PARENT['coordinates'])['target_count']
    assert cm['new_count'] == len(spec['coordinates'])
    assert cm['target_count'] == cm['parent_count'] + cm['new_count']
    assert cm['jsonl_sha256'] == file_sha(ROOT / cm['jsonl'])
    assert cm['records'] == [json.loads(line) for line in (ROOT / cm['jsonl']).read_text().splitlines()]
    for row in cm['records']:
        assert digest_value({key: value for key, value in row.items() if key != 'semantic_hash'}) == row['semantic_hash']
    for live, frozen in [('search-current.json', 'theory321-current-config-v1.json'),
                         ('search-manual.md', 'theory321-search-manual-snapshot-v1.md')]:
        assert (ROOT / live).read_bytes() == (ROOT / frozen).read_bytes()
    for number in range(FIRST_WORK, FIRST_WORK + len(spec['works'])):
        check(read(f'evidence/Theory321-work-{number}-v1.json'))
        assert (ROOT / f'work-{number}.md').is_file()

    halo = read('theory321-conditioned-halo.json'); check(halo)
    assert len(halo['clients']) == 4 and halo['all_fifteen_hard_gates_remain_open']
    obligations = 0
    for client in halo['clients']:
        benchmark = read(client['spec_file']['path'])
        assert client['obligations'] == benchmark['hard_obligations']
        assert client['standing_residual_ASTs'] == benchmark['normalized_residuals']
        obligations += len(client['obligations'])
    assert obligations == 15
    assert all(c['typed_trigger_outcome']==c['delta'] and 'baseline_typed_trigger_outcome' in c for c in halo['clients'])
    for slug,old_slug in [('trace-image','rdic'),('collision','joint'),('period-realization','fold')]:
        transition=next(r for r in new['residual_transitions'] if r.get('id')=='T321-transition-'+slug)
        assert transition['kind']=='partial-discharge' and transition['previous']=='T320-RESIDUAL-'+old_slug
        check(transition)
    policy = read('theory321-policy.json'); check(policy)
    assert not policy['training_enabled'] and policy['effective_independent_sample_size'] is None
    trajectories = [json.loads(line) for line in (ROOT / 'theory321-trajectories.jsonl').read_text().splitlines()]
    assert len(trajectories) == policy['raw_episodes']
    assert len({row['origin_family'] for row in trajectories}) == policy['origin_family_count']
    probe = read('theory321-native-probes.json'); check(probe)
    assert (probe['native_rules'], probe['native_interfaces'], probe['catalogue_objects']) == (249, 261, 54)
    assert len(probe['events']) == 9 and len(probe['hostile_events']) == 13
    assert all(event['probe']['status'] == 'constructed' for event in probe['events'])
    assert all(event['probe']['status'] != 'constructed' for event in probe['hostile_events'])
    assert probe['source_record_bindings'] == probe['automatic_promotions'] == 0
    sketch = read('theory321-sketch-feedback.json'); check(sketch)
    assert len(sketch['families']) == 6 and sketch['exact_receiver_probes'] == 6
    assert all(row['total_recursive_calls'] <= 64 for row in sketch['families'])
    assert sketch['first_origin_discoveries'] == 0

    from theory321_validation_run import cli_cases
    commands = []
    for name, _ in cli_cases():
        path = f'theory321-cli-{name}-v1.json'; result = read(path)
        assert result['exit_code'] == 0, name
        response = result['response']
        assert response['backend'] == 'theory321_live_search_current'
        assert response['automatic_promotions'] == 0 and response['atlas_mutated'] is False
        if name.startswith('native-'): assert response['result']['result']['status'] == 'constructed'
        commands.append(pin(path))
    coordinates = read('theory321-cli-coordinates-v1.json')['response']['result']
    assert coordinates['matched_before_cap'] == 1
    assert coordinates['matches'][0]['declaration']['id'] == 'coord-t321-CM-profile'
    grammar = read('theory321-cli-grammar-v1.json')['response']['result']
    assert any(row['declaration']['output_sort'] == 'NativeActualTraceSpectral' for row in grammar['matches'])
    tests = read('theory321-tests.json'); assert len(tests['runs']) == 2
    assert all(row['exit_code'] == 0 and row['output'].rstrip().endswith('OK') for row in tests['runs'])
    counts = [int(re.search(r'Ran (\d+) tests', row['output']).group(1)) for row in tests['runs']]
    assert counts[0] >= 35 and counts[1] == 11, counts
    formal = read('theory321-formal.json'); check(formal)
    assert formal['kernel_count'] == 8
    if 'runs' in formal:
        assert all(row['exit_code'] == 0 and 'sorryAx' not in row['output'] for row in formal['runs'])
    else:
        assert formal['exit_code'] == 0 and len(formal['kernels']) == 8
        assert all('sorryAx' not in row['axioms'] for row in formal['kernels'])
    reviews = ['theory321-review-'+n+'.md' for n in ('root','rdic','hodge-joint','metric-atomic','runtime','publication')]
    assert all((ROOT/path).is_file() for path in reviews)
    for path in ('theory321-source-adjudication.json', 'theory321-corpus.json',
                 'theory321-mechanism-contracts.json', 'theory321-blind-halo.json'):
        check(read(path))
    references = {key: pin('theory321-' + name) for key, name in (
        ('publication', 'publication-v1.json'), ('mathematics_tests', 'tests.json'), ('formal', 'formal.json'),
        ('policy', 'policy.json'), ('trajectories', 'trajectories.jsonl'), ('halo', 'conditioned-halo.json'),
        ('runtime', 'runtime-dependencies-v2.json'), ('mechanisms', 'mechanism-contracts.json'),
        ('source_adjudication', 'source-adjudication.json'), ('blind', 'blind-halo.json'), ('corpus', 'corpus.json'),
        ('main_integration', 'main-integration.md'),
        ('sketch_feedback', 'sketch-feedback.json'))}
    output = json_data({'schema': 'Theory321Validation-v1', **references,
        'independent_reviews': [pin(path) for path in reviews], 'commands': commands,
        'pins_checked': len(checked), 'Python_test_counts': counts,
        'atlas_counts': publication['global_counts'], 'grammar_count': len(ng), 'coordinate_count': cm['target_count'],
        'historical_prefixes_preserved': True, 'all_new_incidence_resolves': True,
        'configuration_and_manual_match_snapshots': True, 'standing_benchmark_discharge': 0, 'automatic_promotions': 0})
    path = ROOT / 'theory321-validation.json'
    assert not path.exists() or path.read_bytes() == output, 'refuse to overwrite frozen validation'
    install('theory321-validation.json', output)
    print('PASS Theory321 validation', len(checked), 'pins', counts, 'tests', flush=True)


if __name__ == '__main__': validate()
