"""Independent read-only T277 integration audit; emits a receipt, never promotes."""
from collections import Counter, defaultdict
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from math import comb, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
COLLECTIONS = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
BASELINE = 'c94227d06f53c51fafcf741b5cd1ff0f49ddc5b5'


def read(path):
    return json.loads((ROOT / path).read_text())


def file_hash(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


def value_hash(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                             ensure_ascii=True).encode('ascii')).hexdigest()


def pin(path):
    return {'path': path, 'sha256': file_hash(path)}


def audit():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory277_native import engine, weighted_root
    from theory258_constructors import GuardError
    from theory269_live_search import catalogue

    checked_pins = []

    def pins_valid(value):
        if isinstance(value, dict):
            if isinstance(value.get('path'), str) and isinstance(value.get('sha256'), str):
                assert file_hash(value['path']) == value['sha256'], value['path']
                checked_pins.append((value['path'], value['sha256']))
            for child in value.values():
                pins_valid(child)
        elif isinstance(value, list):
            for child in value:
                pins_valid(child)

    review_files = [
        'theory277-hodge-review.json', 'theory277-solid-review.json',
        'theory277-spectral-review.json', 'theory277-search-review.json',
        'theory277-corpus.json', 'theory277-formal.json',
        'theory277-conditioned-halo.json', 'theory277-policy.json',
        'theory277-publication.json', 'halo-deltas/theory277/manifest.json',
    ]
    for path in review_files:
        pins_valid(read(path))

    publication = read('theory277-publication.json')
    current = publication['current']
    atlas_manifest = read(current['atlas'])
    atlas = fast_materialize(current['atlas'])
    parent = fast_materialize(publication['parent']['atlas']['path'])
    assert value_hash(atlas) == atlas_manifest['target_semantic_digest']
    counts = {}
    new_records = []
    for name in COLLECTIONS:
        prior = parent[name]
        assert atlas[name][:len(prior)] == prior
        rows = atlas[name][len(prior):]
        delta = atlas_manifest['deltas'][name]
        assert file_hash(delta['path']) == delta['file_sha256']
        literal = [json.loads(line) for line in (ROOT / delta['path']).read_text().splitlines()]
        assert [row['ordinal'] for row in literal] == list(range(len(prior), len(atlas[name])))
        assert [row['payload'] for row in literal] == rows
        assert len(rows) == publication['new_counts'][name] == delta['record_count']
        assert len({row['id'] for row in atlas[name]}) == len(atlas[name])
        assert value_hash(atlas[name]) == atlas_manifest['collections'][name]['target_collection_digest']
        pins_valid(rows)
        counts[name] = len(atlas[name])
        new_records.extend(rows)
    assert counts == publication['global_counts'] and sum(counts.values()) == 237226
    node_ids = {row['id'] for row in atlas['nodes']}
    edge_ids = {row['id'] for row in atlas['edges']}
    new_edges = atlas['edges'][len(parent['edges']):]
    assert all(row['source'] in node_ids and row['target'] in node_ids for row in new_edges)
    assert all(set(row['incidence']) <= edge_ids for row in atlas['higher_cells'][len(parent['higher_cells']):])
    assert all(row.get('semantic_executable') is False for row in atlas['nodes'][len(parent['nodes']):])

    grammar = reconstruct_grammar(current['grammar'])
    old_grammar = reconstruct_grammar(publication['parent']['grammar']['path'])
    assert grammar[:len(old_grammar)] == old_grammar
    added = grammar[len(old_grammar):]
    assert len(added) == 9 and len(grammar) == 44524
    assert value_hash(grammar) == read(current['grammar'])['target_digest']
    executable = [row for row in added if row['semantic_executable']]
    assert len(executable) == 1
    row = executable[0]
    assert (row['name'], row['executor'], row['input_sorts'], row['output_sort']) == (
        'Theory277[WeightedRootExact]', 'weighted-root-exact',
        ['WeightedRootInput'], 'WeightedRootExactCertificate')
    assert all(row['automatic_promotions'] == 0 for row in added)
    pins_valid(added)
    native = engine([])
    assert (len(native._rules), len(native._interfaces), len(catalogue())) == (80, 86, 54)
    rule = native._rules['weighted-root-exact']
    assert (list(rule.inputs), rule.output) == (row['input_sorts'], row['output_sort'])
    exact = weighted_root([{'weights': [3, 2, 1], 'N': 3, 'coefficient': 'Z'}])
    assert exact['status'] == 'constructed'
    assert exact['value']['group_trace_first_moment'] == 120
    assert exact['value']['finite_normalized_first_moment'] == 162
    assert exact['value']['pdet'] == '531441'
    assert exact['value']['analytic_law_proved_by_this_execution'] is False
    assert exact['value']['native_building_or_Chow_binding'] is False
    hostiles = [{'weights': [True, 1, 1]}, {'weights': [0, 1, 1]},
                {'weights': [7, 1, 1]}, {'N': True}, {'N': 6},
                {'coefficient': 'Q'}, {'extra': 1}]
    for hostile in hostiles:
        inp = {'weights': [3, 2, 1], 'N': 3, 'coefficient': 'Z', **hostile}
        try:
            weighted_root([inp])
        except GuardError:
            pass
        else:
            raise AssertionError(('hostile accepted', hostile))

    coords = read(current['coordinates'])
    assert coords['parent_count'] == 600 and coords['new_count'] == 8 and coords['target_count'] == 608
    assert value_hash({k: v for k, v in coords.items() if k != 'digest'}) == coords['digest']
    assert file_hash(coords['jsonl']) == coords['jsonl_sha256']
    assert file_hash(coords['parent_delta']) == coords['parent_delta_sha256']
    rows = [json.loads(line) for line in (ROOT / coords['jsonl']).read_text().splitlines()]
    assert rows == coords['records']
    expected = {'residual-cover': [4], 'jet-order': [1, 2, 3], 'formal': [3]}
    triples = [(2, 2, 2), (3, 2, 1), (4, 1, 1)]
    expected['root-exponent'] = [str(Fraction(1, max(sum(w), 2 * max(w)))) for w in triples]
    expected['root-log'] = [int(sum(w) == 2 * max(w)) for w in triples]
    moments, traces, spectra = [], [], []
    for a, b, c in triples:
        boundary = defaultdict(int)
        for i in range(a + 1):
            for j in range(b + 1):
                for k in range(c + 1):
                    boundary[i + k, j + k] += (-1 if (i + j + k) % 2 else 1) * comb(a, i) * comb(b, j) * comb(c, k)
        moments.append(sum(x * x for x in boundary.values()))
        chords = (0, 2, 4, 2)
        vals = [chords[x] ** a * chords[y] ** b * chords[(x + y) % 4] ** c
                for x in range(4) for y in range(4)]
        traces.append(sum(vals) // 16)
        spectrum = sorted(x for x in vals if x)
        assert len(spectrum) == 6 and prod(spectrum) == 4 ** 24
        spectra.append(dict(Counter(spectrum)))
    expected['root-moment'] = moments
    expected['cover-pdet'] = [3 ** (2 * sum(w)) for w in triples]
    expected['cover-four-trace'] = traces
    for row in rows:
        slug = row['id'].removeprefix('coord-t277-')
        assert row['values'] == expected[slug]
        assert row['raw_value_hash'] == value_hash(row['values'])
        assert row['shape_hash'] == value_hash(row['shape'])
        typed = {k: row[k] for k in ('carrier', 'coefficient', 'coordinate_type', 'values', 'axes', 'receiver_scope')}
        assert row['typed_value_hash'] == value_hash(typed)
        assert row['semantic_hash'] == value_hash({k: v for k, v in row.items() if k != 'semantic_hash'})
        pins_valid(row)

    halo = read('halo-deltas/theory277/manifest.json')
    old_halo = read(halo['parent_manifest']['path'])
    cards = halo['conditioned_obligation_cards']
    assert cards == old_halo['conditioned_obligation_cards']
    assert len(cards) == 15 and all(card['status'] == 'open' for card in cards)
    assert value_hash(cards) == halo['target_obligation_digest'] == halo['parent_obligation_digest']
    blind = read('theory277-blind-halo.json')
    assert cards == blind['inherited_obligation_cards']
    assert blind['baseline_commit'] == BASELINE
    policy = read('theory277-policy.json')
    assert (policy['canonical_records'], policy['families'], policy['action_steps']) == (4, 4, 23)
    assert sum(len(t['construction_records']) for t in policy['trajectories']) == 23
    readiness = policy['learning_readiness']
    assert readiness['gate'] == 'closed'
    assert all(readiness[k] is False for k in ('training_enabled', 'reinforcement_learning_enabled', 'return_conditioning_enabled', 'weights_written', 'temporal_holdout', 'whole_lineage_holdout'))
    assert policy['effective_independent_sample_size'] is None

    freeze = read('theory277-search-freeze-001.json')
    for path, expected_hash in freeze['files'].items():
        assert file_hash(path) == expected_hash, path
    correction = read('theory277-search-probe-correction-freeze.json')
    for path, expected_hash in correction['files'].items():
        assert file_hash(path) == expected_hash, path
    first = read('theory277-search-probe-inputs.json')
    revised = read('theory277-search-probe-inputs-v2.json')
    permitted = deepcopy(first)
    permitted['goal']['accepted_statuses'] = ['constructed', 'obstructed']
    assert permitted == revised
    search = read('theory277-search-attempt-001.json')
    probes = read('theory277-search-probe-attempt-001.json')
    assert freeze['time_unix'] < search['started'] < correction['time_unix'] < probes['started']
    assert search['freeze_sha256'] == file_hash('theory277-search-freeze-001.json')
    assert file_hash(search['events']) == search['events_sha256']
    assert file_hash(probes['events']) == probes['events_sha256']
    events = [json.loads(line) for line in (ROOT / search['events']).read_text().splitlines()]
    assert len(events) == 18
    for event in events:
        assert value_hash({k: v for k, v in event.items() if k != 'event_sha256'}) == event['event_sha256']
        assert event['automatic_promotions'] == event['native_checker_calls'] == 0
    groups = defaultdict(list)
    for event in events:
        groups[event['question']['id']].append(event)
    assert len(groups) == 6
    for group in groups.values():
        assert len(group) == 3 and len({event['request_sha256'] for event in group}) == 1
    sections = read('theory277-search-full-sections.json')
    assert all(q['arms']['t276-mixed']['canonical_new_vs_every_returned_record'] == [] for q in sections['questions'])
    probes_summary = read('theory277-search-probes.json')
    assert (probes_summary['native_attempts'], probes_summary['checker_calls'], probes_summary['detector_probes']) == (12, 9, 6)
    assert probes_summary['new_native_interfaces'] == probes_summary['new_record_to_port_bindings'] == 0
    separate = policy['separate_native_constructor']
    assert separate['search_frozen_rule_interface_counts'] == [79, 85]
    assert separate['later_rule_interface_counts'] == [80, 86] and separate['search_origin'] is False
    assert (ROOT / 'search-current.json').read_bytes() == (ROOT / 'theory277-search-config.json').read_bytes()
    assert (ROOT / 'search-manual.md').read_bytes() == (ROOT / 'theory277-search-manual-snapshot.md').read_bytes()

    works = atlas_manifest['top_level_overlay']['phase_grouped_work_records']
    assert (works['first'], works['last'], works['count']) == (39041, 39066, 26)
    pins_valid(works)
    for work in works['records']:
        pins_valid(read(work['evidence']['path']))
    corpus = read('theory277-corpus.json')
    assert corpus['mirror_read_only'] and corpus['mirror_mutations'] == corpus['downloads'] == []
    assert corpus['primary_source']['whole_paper_verified'] is False
    formal = read('theory277-formal.json')
    assert formal['returncode'] == 0 and formal['general_variable_theorems'] == 3
    assert formal['deep_geometry_formalized'] is False

    return {
        'schema': 'Theory277IndependentIntegrationReview-v1', 'baseline_commit': BASELINE,
        'authority': 'advisory independent integration review; main admission and validation separate',
        'verdict': 'accept scoped integration; no blocking defect found', 'blocking_findings': [],
        'automatic_promotions': 0, 'review': pin('theory277-integration-review.md'),
        'reviewer_code': pin('apoly/theory277_integration_review.py'),
        'inputs': [pin(path) for path in review_files + [
            'theory277-main-integration.md', 'theory277.md', 'theory277-search-freeze-001.json',
            'theory277-search-probe-correction-freeze.json', 'theory277-search-attempt-001.jsonl',
            'theory277-search-probe-attempt-001.jsonl', 'theory277-search-config.json',
            'theory277-search-manual-snapshot.md'] + list(current.values())],
        'path_sha_pairs_checked': len(checked_pins), 'distinct_path_sha_pairs_checked': len(set(checked_pins)),
        'frozen_dependency_hashes_checked': len(freeze['files']),
        'atlas_roundtrip': True, 'parent_collection_prefixes_unchanged': True,
        'atlas_counts': counts, 'atlas_total': sum(counts.values()),
        'grammar_count': len(grammar), 'grammar_added': len(added),
        'new_executable_grammar_rows': [executable[0]['id']],
        'native_rules': 80, 'native_interfaces': 86, 'catalogue_objects': 54,
        'native_binding_positive_cases': 1, 'native_binding_hostile_cases': len(hostiles),
        'coordinate_count': 608, 'coordinate_values_reconstructed': expected,
        'N4_nonzero_spectra': spectra, 'work_addresses': 26,
        'standing_obligations_identical': 15, 'standing_obligations_discharged': 0,
        'policy_families': 4, 'curated_action_steps': 23, 'learning_enabled': False,
        'search_runs_rehashed_not_replayed': 18, 'search_full_section_ingredient_gain': 0,
        'corrected_input_diff_only_accepted_statuses': True,
        'native_constructor_separate_from_frozen_search_origin': True,
        'manual_config_snapshots_match': True, 'source_mirror_writes': 0,
        'scope': 'new publication roundtrip, exact finite coordinates, native interface guards, and retained evidence integrity; no historical mathematics or expensive search replay',
        'not_certified_here': ['whole Saito proof', 'inherited solid foundation', 'ambient Hodge nonvanishing',
            'geometric perfectoid realization', 'arbitrary root arrangements', 'global benchmark gates'],
    }


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2, sort_keys=True))
