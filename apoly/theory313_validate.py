"""Final new-publication checks; no historical mathematical trust replay."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory313_live_search_current import CURRENT
from theory312_live_search_current import CURRENT as PARENT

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

    publication = read('theory313-publication.json')
    check_pins(publication)
    check_pins(read('theory313-runtime-dependencies.json'))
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
    assert ng[:len(og)] == og and len(ng) == 45044
    for rule in ng[len(og):]:
        check_pins(rule)
    cm = read(CURRENT['coordinates'])
    check_pins(cm)
    assert cm['parent_count'] == 948 and cm['target_count'] == 958
    assert cm['jsonl_sha256'] == file_sha(ROOT / cm['jsonl'])
    assert cm['records'] == [json.loads(x) for x in (ROOT / cm['jsonl']).read_text().splitlines()]
    for record in cm['records']:
        core = {k: v for k, v in record.items() if k != 'semantic_hash'}
        assert digest_value(core) == record['semantic_hash']
    for live, frozen in [('search-current.json', 'theory313-current-config.json'),
                         ('search-manual.md', 'theory313-search-manual-snapshot-v2.md')]:
        assert (ROOT / live).read_bytes() == (ROOT / frozen).read_bytes(), live
    for n in range(40224, 40248):
        check_pins(read(f'evidence/Theory313-work-{n}-v1.json'))
        assert (ROOT / f'work-{n}.md').is_file()
    correction = read('theory313-policy-correction.json')
    check_pins(correction)
    halo = read(correction['active_halo_receipt']['path'])
    check_pins(halo)
    assert len(halo['clients']) == 4 and halo['all_fifteen_hard_gates_remain_open']
    gates = 0
    for client in halo['clients']:
        spec = read(client['spec_file']['path'])
        assert client['obligations'] == spec['hard_obligations']
        assert client['standing_residual_ASTs'] == spec['normalized_residuals']
        gates += len(client['obligations'])
    assert gates == 15
    policy = read(correction['active_policy_receipt']['path'])
    check_pins(policy)
    assert policy['training_enabled'] is False and policy['origin_family_count'] == 4
    assert policy['raw_episodes'] == 18 and policy['automatic_promotions'] == 0
    probe = read('theory313-native-probes.json')
    assert len(probe['events']) == 5 and len(probe['hostile_events']) == 13
    assert (probe['native_rules'], probe['native_interfaces'], probe['catalogue_objects']) == (183, 190, 54)
    commands = []
    for name in ('info', 'query', 'grammar', 'coordinates', 'chart', 'interfaces', 'native'):
        p = f'theory313-cli-{name}-v2.json'
        envelope = read(p)
        assert envelope['exit_code'] == 0, name
        result = envelope['response']
        assert result['backend'] == 'theory313_live_search_current'
        assert result['automatic_promotions'] == 0 and result['atlas_mutated'] is False
        commands.append(pin(p))
    native = read('theory313-cli-native-v2.json')['response']['result']
    assert native['result']['status'] == 'constructed'
    coordinate = read('theory313-cli-coordinates-v2.json')['response']['result']
    assert coordinate['matched_before_cap'] == 1
    assert coordinate['matches'][0]['declaration']['id'] == 'coord-t313-boundary-energy'
    grammar = read('theory313-cli-grammar-v2.json')['response']['result']
    assert any(r['declaration']['output_sort'] == 'NativeNonTateCrosswiseRecipe' for r in grammar['matches'])
    tests = read('theory313-tests.json')
    assert len(tests['runs']) == 2 and all(r['exit_code'] == 0 for r in tests['runs'])
    formal = read('theory313-formal.json')
    assert formal['exit_code'] == 0 and 'sorryAx' not in formal['output']
    assert formal['sha256'] == file_sha(ROOT / formal['path'])
    reviews = ['hodge-metric', 'hom', 'geometry', 'publication']
    for name in reviews:
        assert (ROOT / f'theory313-review-{name}.md').is_file()
        assert (ROOT / f'theory313-review-{name}.json').is_file()
        check_pins(read(f'theory313-review-{name}.json'))
    install('theory313-validation.json', json_data({
        'schema': 'Theory313Validation-v1', 'publication': pin('theory313-publication.json'),
        'mathematics_tests': pin('theory313-tests.json'), 'formal': pin('theory313-formal.json'),
        'policy': correction['active_policy_receipt'], 'commands': commands,
        'metadata_correction': pin('theory313-policy-correction.json'),
        'active_halo_receipt': correction['active_halo_receipt'],
        'active_trajectories': correction['active_trajectories'],
        'independent_reviews': [pin(f'theory313-review-{n}.md') for n in reviews],
        'runtime': pin('theory313-runtime-dependencies.json'),
        'reviewed_source_contacts': pin('theory313-contact-review.json'),
        'blind': pin('theory313-blind-halo.json'),
        'halo_interpretation': pin('theory313-conditioned-halo.md'),
        'pins_checked': len(checked), 'atlas_counts': publication['global_counts'],
        'grammar_count': len(ng), 'coordinate_count': cm['target_count'],
        'historical_prefixes_preserved': True, 'all_new_incidence_resolves': True,
        'configuration_and_manual_match_snapshots': True,
        'standing_benchmark_discharge': 0, 'automatic_promotions': 0}))
    print('PASS Theory313 final validation', len(checked), 'pins', flush=True)

if __name__ == '__main__':
    validate()
