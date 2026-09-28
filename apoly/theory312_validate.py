"""Final new-publication checks; no historical mathematical trust replay."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory312_live_search_current import CURRENT
from theory311_live_search_current import CURRENT as PARENT

def read(p):
    return json.loads((ROOT / p).read_text())

def pin(p):
    return {'path': p, 'sha256': file_sha(ROOT / p)}

def validate():
    checked = set()
    def check_pins(value):
        if isinstance(value, dict):
            if 'path' in value and 'sha256' in value:
                p = value['path']
                assert file_sha(ROOT / p) == value['sha256'], p
                checked.add(p)
            for child in value.values():
                check_pins(child)
        elif isinstance(value, list):
            for child in value:
                check_pins(child)

    publication = read('theory312-publication.json')
    check_pins(publication)
    check_pins(read('theory312-runtime-dependencies.json'))
    old, new = fast_materialize(PARENT['atlas']), fast_materialize(CURRENT['atlas'])
    assert digest_value(new) == read(CURRENT['atlas'])['target_semantic_digest']
    for col in ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures'):
        assert new[col][:len(old[col])] == old[col], col
        assert len(new[col]) == publication['global_counts'][col], col
        assert len({r['id'] for r in new[col]}) == len(new[col]), col
        for record in new[col][len(old[col]):]:
            check_pins(record)
    nodes, edges = {r['id'] for r in new['nodes']}, {r['id'] for r in new['edges']}
    for edge in new['edges'][len(old['edges']):]:
        assert edge['source'] in nodes and edge['target'] in nodes
    for cell in new['higher_cells'][len(old['higher_cells']):]:
        assert set(cell['incidence']) <= edges
    og, ng = reconstruct_grammar(PARENT['grammar']), reconstruct_grammar(CURRENT['grammar'])
    assert ng[:len(og)] == og and len(ng) == 45033
    for rule in ng[len(og):]:
        check_pins(rule)
    cm = read(CURRENT['coordinates'])
    check_pins(cm)
    assert cm['parent_count'] == 940 and cm['target_count'] == 948
    assert cm['jsonl_sha256'] == file_sha(ROOT / cm['jsonl'])
    assert cm['records'] == [json.loads(x) for x in (ROOT / cm['jsonl']).read_text().splitlines()]
    for record in cm['records']:
        core = {k: v for k, v in record.items() if k != 'semantic_hash'}
        assert digest_value(core) == record['semantic_hash']
    for live, frozen in [('search-current.json', 'theory312-current-config.json'),
                         ('search-manual.md', 'theory312-search-manual-snapshot-v2.md')]:
        assert (ROOT / live).read_bytes() == (ROOT / frozen).read_bytes(), live
    for n in range(40204, 40224):
        check_pins(read(f'evidence/Theory312-work-{n}-v1.json'))
        assert (ROOT / f'work-{n}.md').is_file()
    halo = read('theory312-conditioned-halo.json')
    check_pins(halo)
    assert len(halo['clients']) == 4 and halo['all_fifteen_hard_gates_remain_open']
    gates = 0
    for client in halo['clients']:
        spec = read(client['spec_file']['path'])
        assert client['obligations'] == spec['hard_obligations']
        assert client['standing_residual_ASTs'] == spec['normalized_residuals']
        gates += len(client['obligations'])
    assert gates == 15
    policy = read('theory312-policy.json')
    check_pins(policy)
    assert policy['training_enabled'] is False and policy['origin_family_count'] == 4
    assert policy['raw_episodes'] == 20 and policy['automatic_promotions'] == 0
    probe = read('theory312-native-probes.json')
    assert len(probe['events']) == 6 and len(probe['hostile_events']) == 14
    assert (probe['native_rules'], probe['native_interfaces'], probe['catalogue_objects']) == (179, 185, 54)
    commands = []
    for name in ('info', 'query', 'grammar', 'coordinates', 'chart', 'interfaces', 'native'):
        p = f'theory312-cli-{name}-v2.json'
        envelope = read(p)
        assert envelope['exit_code'] == 0, name
        result = envelope['response']
        assert result['backend'] == 'theory312_live_search_current'
        assert result['automatic_promotions'] == 0 and result['atlas_mutated'] is False
        commands.append(pin(p))
    native = read('theory312-cli-native-v2.json')['response']['result']
    assert native['result']['status'] == 'constructed'
    coordinate = read('theory312-cli-coordinates-v2.json')['response']['result']
    assert coordinate['matched_before_cap'] == 1
    assert coordinate['matches'][0]['declaration']['id'] == 'coord-t312-nested-glue'
    grammar = read('theory312-cli-grammar-v2.json')['response']['result']
    assert any(r['declaration']['output_sort'] == 'NativeVaryingGraphRecipe' for r in grammar['matches'])
    tests = read('theory312-tests.json')
    assert len(tests['runs']) == 2 and all(r['exit_code'] == 0 for r in tests['runs'])
    formal = read('theory312-formal.json')
    assert formal['exit_code'] == 0 and 'sorryAx' not in formal['output']
    assert formal['sha256'] == file_sha(ROOT / formal['path'])
    reviews = ['rank-graph', 'geometry-metric', 'publication']
    for name in reviews:
        assert (ROOT / f'theory312-review-{name}.md').is_file()
        assert (ROOT / f'theory312-review-{name}.json').is_file()
    install('theory312-validation.json', json_data({
        'schema': 'Theory312Validation-v1', 'publication': pin('theory312-publication.json'),
        'mathematics_tests': pin('theory312-tests.json'), 'formal': pin('theory312-formal.json'),
        'policy': pin('theory312-policy.json'), 'commands': commands,
        'independent_reviews': [pin(f'theory312-review-{n}.md') for n in reviews],
        'runtime': pin('theory312-runtime-dependencies.json'),
        'reviewed_source_contacts': pin('theory312-contact-review.json'),
        'blind': pin('theory312-blind-halo.json'),
        'halo_interpretation': pin('theory312-halo-interpretation.md'),
        'pins_checked': len(checked), 'atlas_counts': publication['global_counts'],
        'grammar_count': len(ng), 'coordinate_count': cm['target_count'],
        'historical_prefixes_preserved': True, 'all_new_incidence_resolves': True,
        'configuration_and_manual_match_snapshots': True,
        'standing_benchmark_discharge': 0, 'automatic_promotions': 0}))
    print('PASS Theory312 final validation', len(checked), 'pins', flush=True)

if __name__ == '__main__':
    validate()
