"""Read-only independent publication audit; print a receipt, never promote.

Uses the established materializers to audit the newly changed data. Does not
import the publication author, replay retrieval, or present finite checks as
proofs of analytic/MHS/solid assertions. The reviewer authored the Hodge and
halo packets; their mathematical acceptance is delegated to the separately
pinned independent reviews, not relabelled independent here.
"""
from collections import Counter, defaultdict
from hashlib import sha256
from math import comb, prod
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
COLLECTIONS = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
BASELINE = '56c4207159f7116aa81ad7d44ff27d1cbebd8709'


def read(path):
    return json.loads((ROOT / path).read_text())


def lines(path):
    return [json.loads(line) for line in (ROOT / path).read_text().splitlines()]


def file_hash(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


def value_hash(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':'),
                             ensure_ascii=True).encode('ascii')).hexdigest()


def pin(path):
    return {'path': path, 'sha256': file_hash(path)}


def cards(halo):
    fields = ('id', 'expected_type', 'discharge_test', 'status')
    return sorted([dict(client_id=c['client_id'], **{k: o[k] for k in fields})
                   for c in halo['clients'] for o in c['obligations']], key=lambda c: c['id'])


def chord_reference(matrix, weights, N):
    """Independent Fourier reference for N=3,4; rows are pullback forms."""
    chords = {3: (0, 3, 3), 4: (0, 2, 4, 2)}[N]
    a, b = matrix
    values = []
    fibers = Counter()
    for x in range(N):
        for y in range(N):
            u, v = (a[0]*x+a[1]*y) % N, (b[0]*x+b[1]*y) % N
            fibers[u, v] += 1
            values.append(chords[u]**weights[0] * chords[v]**weights[1]
                          * chords[(u+v) % N]**weights[2])
    nonzero = [v for v in values if v]
    # Descending coefficients of the monic characteristic polynomial.
    coeffs = [1]
    for v in values:
        out = [0]*(len(coeffs)+1)
        for i, c in enumerate(coeffs):
            out[i] += c
            out[i+1] -= v*c
        coeffs = out
    return dict(rank=len(nonzero), pdet=str(prod(nonzero)),
                characteristic_polynomial=coeffs,
                image=[list(p) for p in sorted(fibers)],
                fiber_cardinality=N*N//len(fibers), fiber_counts=list(fibers.values()))


def audit():
    from theory154_atlas import fast_materialize
    from theory111_closure import reconstruct_grammar
    from theory278_native import engine, torus_fold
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
        'theory278-hodge-review.json', 'theory278-solid-review.json',
        'theory278-spectral-review.json', 'theory278-native-review.json',
        'theory278-search-review.json', 'theory278-search-adjudication.json',
        'theory278-corpus.json', 'theory278-formal.json',
        'theory278-conditioned-halo.json', 'theory278-policy.json',
        'theory278-publication.json', 'halo-deltas/theory278/manifest.json',
    ]
    for path in review_files:
        pins_valid(read(path))
    publication = read('theory278-publication.json')
    current = publication['current']
    manifest = read(current['atlas'])
    atlas = fast_materialize(current['atlas'])
    parent = fast_materialize(publication['parent']['atlas']['path'])
    assert value_hash(atlas) == manifest['target_semantic_digest']
    assert value_hash(parent) == manifest['parent_semantic_digest']
    counts, new = {}, {}
    for name in COLLECTIONS:
        prior = parent[name]
        assert atlas[name][:len(prior)] == prior, name
        rows = atlas[name][len(prior):]
        delta = manifest['deltas'][name]
        assert file_hash(delta['path']) == delta['file_sha256']
        literal = lines(delta['path'])
        assert [r['ordinal'] for r in literal] == list(range(len(prior), len(atlas[name])))
        assert all(r['collection'] == name for r in literal)
        assert [r['payload'] for r in literal] == rows
        assert len(rows) == publication['new_counts'][name] == delta['record_count']
        assert len({r['id'] for r in atlas[name]}) == len(atlas[name])
        assert value_hash(atlas[name]) == manifest['collections'][name]['target_collection_digest']
        pins_valid(rows)
        counts[name], new[name] = len(atlas[name]), rows
    assert counts == publication['global_counts'] and sum(counts.values()) == 237300
    assert sum(map(len, new.values())) == 74
    assert {k: len(v) for k, v in new.items()} == dict(nodes=21, edges=28, higher_cells=3, proof_routes=11, residual_signatures=11)
    node_ids = {r['id'] for r in atlas['nodes']}
    edge_ids = {r['id'] for r in atlas['edges']}
    assert all(r['source'] in node_ids and r['target'] in node_ids for r in new['edges'])
    assert all(set(r['incidence']) <= edge_ids for r in new['higher_cells'])
    assert all(r.get('semantic_executable') is False for r in new['nodes'])
    cells = {r['id']: r for r in new['higher_cells']}
    assert cells['t278-cell-native-action-and-cofiber']['incidence'] == ['t278-e-solid', 't278-e-recurrence']
    assert cells['t278-cell-root-law-and-cover']['incidence'] == ['t278-e-spectral', 't278-e-covers', 't278-e-formal']
    assert 'shifted-twisted-TS-and-source-guard' in {r['kind'] for r in new['edges']}

    grammar = reconstruct_grammar(current['grammar'])
    old_grammar = reconstruct_grammar(publication['parent']['grammar']['path'])
    assert grammar[:len(old_grammar)] == old_grammar
    added = grammar[len(old_grammar):]
    gm = read(current['grammar'])
    assert len(added) == 10 and len(grammar) == 44534
    assert value_hash(grammar) == gm['target_digest']
    assert file_hash(gm['delta_path']) == gm['delta_sha256']
    assert [r['ordinal'] for r in lines(gm['delta_path'])] == list(range(len(old_grammar), len(grammar)))
    assert [r['payload'] for r in lines(gm['delta_path'])] == added
    executable = [r for r in added if r['semantic_executable']]
    assert len(executable) == 1
    declaration = executable[0]
    assert (declaration['name'], declaration['executor'], declaration['input_sorts'], declaration['output_sort']) == (
        'Theory278[TorusFoldExact]', 'torus-fold-exact', ['TorusFoldInput'], 'TorusFoldExactCertificate')
    assert all(r['automatic_promotions'] == 0 for r in added)
    assert all(r['executor'] is None for r in added if not r['semantic_executable'])
    pins_valid(added)
    native = engine([])
    assert (len(native._rules), len(native._interfaces), len(catalogue())) == (81, 87, 54)
    rule = native._rules['torus-fold-exact']
    assert (list(rule.inputs), rule.output) == (declaration['input_sorts'], declaration['output_sort'])
    native_cases = []
    for A, w, N in [([[1, 0], [0, 3]], [1, 1, 1], 3),
                    ([[1, 1], [0, 2]], [1, 2, 1], 4),
                    ([[1, 0], [1, 2]], [1, 2, 1], 4)]:
        exact = torus_fold([dict(matrix=A, weights=w, N=N, coefficient='Z')])
        assert exact['status'] == 'constructed'
        value = exact['value']
        reference = chord_reference(A, w, N)
        for key in ('rank', 'pdet', 'characteristic_polynomial'):
            assert value['pulled'][key] == reference[key], (A, key)
        assert value['finite_image'] == reference['image']
        assert value['finite_fiber_cardinality'] == reference['fiber_cardinality']
        assert len(set(reference['fiber_counts'])) == 1
        assert value['infinite_law_proved_by_execution'] is False
        assert value['native_geometric_binding'] is False
        native_cases.append(dict(matrix=A, weights=w, N=N, reference=reference))
    assert native_cases[0]['reference']['rank'] == 0
    assert [r['reference']['pdet'] for r in native_cases[1:]] == ['16777216', '1048576']
    hostiles = [dict(weights=[True, 1, 1]), dict(weights=[1.0, 1, 1]),
                dict(weights=[0, 1, 1]), dict(N=True), dict(N=5), dict(coefficient='Q'),
                dict(matrix=[[1, 2], [1, 2]]), dict(matrix=[[1, 0], [0, True]]),
                dict(matrix=[[1, 0], [0, 4]]), dict(extra=1)]
    for hostile in hostiles:
        inp = dict(matrix=[[1, 0], [0, 3]], weights=[1, 1, 1], N=3, coefficient='Z')
        inp.update(hostile)
        try:
            torus_fold([inp])
        except GuardError:
            pass
        else:
            raise AssertionError(('hostile accepted', hostile))

    coords = read(current['coordinates'])
    assert (coords['parent_count'], coords['new_count'], coords['target_count']) == (608, 9, 617)
    assert value_hash({k: v for k, v in coords.items() if k != 'digest'}) == coords['digest']
    assert file_hash(coords['jsonl']) == coords['jsonl_sha256']
    assert file_hash(coords['parent_delta']) == coords['parent_delta_sha256']
    assert lines(coords['jsonl']) == coords['records']
    moments = []
    for third in ((1, 1), (2, 1)):
        boundary = defaultdict(int)
        for i in range(2):
            for j in range(3):
                for k in range(2):
                    boundary[i+third[0]*k, j+third[1]*k] += (-1)**(i+j+k)*comb(2, j)
        moments.append(sum(c*c for c in boundary.values()))
    assert moments == [16, 24]
    expected = {'affine-betti': [1, 0, 0, 49, 882], 'cycle-receiver': [882, 12, 6, 2],
                'quartic-weights': [12, 6], 'companion-ranks': [2, 4, 6], 'mixed-place': [1, -1],
                'arrangement-moments': moments, 'critical-coefficient': [1, '1/sqrt(2)'],
                'fold-rank': [2, 0], 'formal': [3]}
    assert chord_reference([[1, 0], [0, 1]], [1, 1, 1], 3)['rank'] == 2
    for row in coords['records']:
        slug = row['id'].removeprefix('coord-t278-')
        assert row['values'] == expected[slug], slug
        assert row['raw_value_hash'] == value_hash(row['values'])
        assert row['shape_hash'] == value_hash(row['shape'])
        typed = {k: row[k] for k in ('carrier', 'coefficient', 'coordinate_type', 'values', 'axes', 'receiver_scope')}
        assert row['typed_value_hash'] == value_hash(typed)
        assert row['semantic_hash'] == value_hash({k: v for k, v in row.items() if k != 'semantic_hash'})
        pins_valid(row)

    halo = read('halo-deltas/theory278/manifest.json')
    old_halo = read(halo['parent_manifest']['path'])
    obligations = halo['conditioned_obligation_cards']
    assert obligations == old_halo['conditioned_obligation_cards']
    assert len(obligations) == 15 and all(c['status'] == 'open' for c in obligations)
    assert value_hash(obligations) == halo['target_obligation_digest'] == halo['parent_obligation_digest']
    blind, conditioned = read('theory278-blind-halo.json'), read('theory278-conditioned-halo.json')
    assert obligations == cards(blind) == cards(conditioned)
    assert blind['baseline_commit'] == BASELINE
    for c in conditioned['clients']:
        spec = read(f"benchmark-clients/{c['client_id']}-v31.json")
        assert c['standing_residual_ASTs'] == c['residual_before'] == spec['normalized_residuals']
        assert c['unchanged_spec_digest'] == spec['digest']
    policy = read('theory278-policy.json')
    assert (policy['canonical_records'], policy['families'], policy['action_steps']) == (4, 4, 26)
    assert sum(len(t['construction_records']) for t in policy['trajectories']) == 26
    for trajectory in policy['trajectories']:
        assert trajectory['canonical_digest'] == value_hash(trajectory['canonical_features'])
        for step in trajectory['construction_records']:
            assert step['state_hash'] == value_hash(step['curated_state'])
    readiness = policy['learning_readiness']
    assert readiness['gate'] == 'closed'
    assert all(readiness[k] is False for k in ('training_enabled', 'reinforcement_learning_enabled', 'return_conditioning_enabled', 'weights_written', 'temporal_holdout', 'whole_lineage_holdout'))
    assert policy['effective_independent_sample_size'] is None

    freeze = read('theory278-search-freeze-001.json')
    correction = read('theory278-search-probe-correction-freeze.json')
    for frozen in (freeze, correction):
        for path, expected_hash in frozen['files'].items():
            assert file_hash(path) == expected_hash, path
    assert len(freeze['files']) == 1502 and len(correction['files']) == 5
    search = read('theory278-search-attempt-001.json')
    first, second = read('theory278-search-probe-attempt-001.json'), read('theory278-search-probe-attempt-002.json')
    assert freeze['time_unix'] < search['started'] < first['started'] < correction['time_unix'] < second['started']
    assert search['freeze_sha256'] == first['freeze_sha256'] == file_hash('theory278-search-freeze-001.json')
    assert second['correction_freeze_sha256'] == file_hash('theory278-search-probe-correction-freeze.json')
    assert first['status'] == 'failed-retained' and second['inherited_native_calls'] == 2
    assert correction['inputs_goals_and_budgets_changed'] is False and correction['replay_completed_cases'] is False
    event_paths = ['theory278-search-attempt-001.jsonl', 'theory278-search-probe-attempt-001.jsonl', 'theory278-search-probe-attempt-002.jsonl']
    event_groups = []
    for path, receipt, count in zip(event_paths, (search, first, second), (12, 2, 13)):
        assert file_hash(path) == receipt['events_sha256']
        events = lines(path)
        assert len(events) == count
        for event in events:
            assert value_hash({k: v for k, v in event.items() if k != 'event_sha256'}) == event['event_sha256']
            assert event['automatic_promotions'] == 0
        event_groups.append(events)
    groups = defaultdict(list)
    for event in event_groups[0]:
        assert event['native_checker_calls'] == 0
        groups[event['question']['id']].append(event)
    assert len(groups) == 6
    assert all(len(g) == 2 and g[0]['request'] == g[1]['request'] for g in groups.values())
    assert correction['observed_events_before_correction'] == [e['event_sha256'] for e in event_groups[1]]
    assert second['inherited_event_sha256'] == first['events_sha256']
    native_events = event_groups[1]+event_groups[2]
    assert sum(e.get('checker_calls', 0) for e in native_events) == 7
    assert sum(e.get('native_attempts', 0) for e in native_events) == 7
    assert sum(bool(e.get('detector')) for e in native_events) == 2
    assert sum(e['status'] == 'constructed' for e in native_events) == 5
    adjudication = read('theory278-search-adjudication.json')
    assert len(adjudication['reservations']) == 24
    assert len({i for r in adjudication['reservations'] for i in r['ids']}) == 23
    assert all(r['native_binding'] is False for r in adjudication['reservations'])
    separate = policy['separate_native_constructor']
    assert separate['search_frozen_rule_interface_counts'] == [80, 86]
    assert separate['later_rule_interface_counts'] == [81, 87] and separate['search_origin'] is False
    assert (ROOT/'search-current.json').read_bytes() == (ROOT/'theory278-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes() == (ROOT/'theory278-search-manual-snapshot.md').read_bytes()
    assert read('theory278-search-config.json')['backend'] == 'theory277_live_search_current'
    assert read('theory278-current-config.json')['backend'] == 'theory278_live_search_current'
    assert read('theory278-current-config.json')['data'] == current

    works = manifest['top_level_overlay']['phase_grouped_work_records']
    assert (works['first'], works['last'], works['count']) == (39067, 39094, 28)
    pins_valid(works)
    for work in works['records']:
        pins_valid(read(work['evidence']['path']))
    corpus = read('theory278-corpus.json')
    assert corpus['mirror_read_only'] and corpus['mirror_mutations'] == corpus['downloads'] == []
    formal = read('theory278-formal.json')
    assert formal['returncode'] == 0 and formal['general_variable_theorems'] == 3
    assert formal['deep_geometry_formalized'] is False
    return dict(
        schema='Theory278IndependentIntegrationReview-v1', baseline_commit=BASELINE,
        authority='advisory independent publication audit; separate independent mathematical reviews retained',
        verdict='accept scoped integration; no blocking defect found', blocking_findings=[], automatic_promotions=0,
        review=pin('theory278-integration-review.md'), reviewer_code=pin('apoly/theory278_integration_review.py'),
        inputs=[pin(p) for p in review_files+event_paths+['theory278-main-integration.md', 'theory278.md',
            'apoly/theory278_publication.py', 'theory278-search-freeze-001.json',
            'theory278-search-probe-correction-freeze.json', 'theory278-search-config.json',
            'theory278-current-config.json', 'theory278-search-manual-snapshot.md']+list(current.values())],
        path_sha_pairs_checked=len(checked_pins), distinct_path_sha_pairs_checked=len(set(checked_pins)),
        frozen_dependency_hashes_checked=1502, correction_dependency_hashes_checked=5,
        atlas_roundtrip=True, parent_collection_prefixes_unchanged=True, atlas_counts=counts,
        atlas_total=237300, atlas_added=74, grammar_count=44534, grammar_added=10,
        new_executable_grammar_rows=[declaration['id']], native_rules=81, native_interfaces=87, catalogue_objects=54,
        native_binding_positive_cases=native_cases, native_binding_hostile_cases=len(hostiles),
        coordinate_count=617, coordinate_values_and_guards_checked=expected,
        finite_coordinates_reconstructed=['arrangement-moments', 'fold-rank'], work_addresses=28,
        standing_obligations_identical=15, standing_obligations_discharged=0,
        policy_families=4, curated_action_steps=26, learning_enabled=False,
        search_events_rehashed_not_replayed=27, equal_parent_request_pairs=6,
        search_native_calls=7, exact_detector_probes=2, fixed_review_reservations=24, distinct_reserved_ids=23,
        retained_failed_attempt_and_no_replay_continuation=True,
        native_constructor_separate_from_frozen_search_origin=True, manual_config_snapshots_match=True,
        prepublication_findings_resolved=['formal finite-fold incidence excluded from solid cofiber relation',
                                        'TS source edge names current source dependence'],
        reviewer_role_boundary='Reviewer authored Hodge/corpus/halo; those mathematics rely on separate Hodge and source review, not self-independent certification.',
        source_mirror_writes=0, search_replays=0,
        not_certified_here=['actual Hodge cycle coordinates', 'global Chow or projective endpoint',
                            'general arithmetic-place decomposition', 'geometric perfectoid realization',
                            'nonabelian building globalization', 'learned policy gain', 'global benchmark gates'])


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2, sort_keys=True))
