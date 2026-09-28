"""Resume completed validation checkpoints after the independent review arrives.

The first validator completed atlas materialization, ten CLI calls and tests;
it stopped on the then-missing review. Preserve that event and its receipts.
Only closure flag plumbing changed subsequently; no mathematical code changed.
"""
import json
import re
import sys
from theory304_validate import ROOT, read, pin, run, install, json_data, file_sha


def finalize():
    from theory304_live_search_current import CURRENT
    publication = read('theory304-publication.json')
    structure = read('theory304-validation-structure.json')
    assert structure['parent_prefixes_preserved'] and structure['atlas_roundtrip']
    assert structure['atlas_counts'] == publication['global_counts']
    assert structure['grammar'] == publication['grammar_total'] == 44934
    assert structure['coordinates'] == publication['coordinate_total'] == 882
    assert structure['native'] == [147, 153, 54]
    assert (ROOT/'search-current.json').read_bytes() == (ROOT/'theory304-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes() == (ROOT/'theory304-search-manual-snapshot.md').read_bytes()

    old_tests = read('theory304-current-tests.json')
    closure = 'apoly/theory304_closure.py'
    archive = 'development-evidence/theory304-validation-checkpoint/theory304_closure.py'
    for path, digest in old_tests['pins'].items():
        assert file_sha(ROOT/(archive if path == closure else path)) == digest, path
    old_source = (ROOT/archive).read_text()
    expected = old_source.replace("review['publication'].get(k)", "review.get(k)")
    assert (ROOT/closure).read_text() == expected
    assert read('theory304-validation-failure-1.json')['error'].endswith(
        "FileNotFoundError: [Errno 2] No such file or directory: '/home/ogi-agent/github/poly_complex/theory304-review-search.json'\n")

    checked = set()
    def inspect(value):
        if isinstance(value, dict):
            if isinstance(value.get('path'), str):
                for key in ('sha256', 'file_sha256'):
                    if isinstance(value.get(key), str):
                        p = value['path']
                        assert file_sha(ROOT/p) == value[key], p
                        checked.add(p)
            for key, item in value.items():
                if isinstance(key, str) and key.endswith(('.md', '.py', '.json', '.lean', '.gz', '.jsonl')) and isinstance(item, str) and re.fullmatch('[0-9a-f]{64}', item):
                    assert file_sha(ROOT/key) == item, key
                    checked.add(key)
                inspect(item)
        elif isinstance(value, list):
            for item in value:
                inspect(item)

    review_paths = [f'theory304-review-{name}.json' for name in ('metric', 'native', 'geometry', 'search')]
    for path in review_paths:
        inspect(read(path))
    search_review = read(review_paths[-1])
    assert search_review['passed'] and not search_review['blocking_issues']
    assert all(search_review.get(k) is True for k in ('default_configuration_checked', 'publisher_checked', 'manual_checked'))
    inspect(publication)
    atlas = read(CURRENT['atlas'])
    inspect(atlas)
    assert file_sha(ROOT/atlas['parent_manifest']) == atlas['parent_manifest_sha256']
    assert {k: v['target_length'] for k, v in atlas['collections'].items()} == structure['atlas_counts']
    grammar = read(CURRENT['grammar'])
    assert file_sha(ROOT/grammar['parent_manifest']) == grammar['parent_manifest_sha256']
    assert file_sha(ROOT/grammar['delta_path']) == grammar['delta_sha256']
    coords = read(CURRENT['coordinates'])
    inspect(coords)
    assert file_sha(ROOT/coords['jsonl']) == coords['jsonl_sha256']
    assert file_sha(ROOT/coords['parent_delta']) == coords['parent_delta_sha256']

    command_pins = []
    expected_modes = ['info', 'grammar', 'query', 'coordinates', 'chart', 'interfaces'] + ['native']*4
    for i, mode in enumerate(expected_modes, 1):
        path = f'theory304-validation-command-{i}.json'
        command = read(path)
        assert command['command'][2] == mode and command['exit_code'] == 0
        out = json.loads(command['stdout'])
        assert out['backend'] == 'theory304_live_search_current' and out['data'] == CURRENT
        assert out['automatic_promotions'] == 0 and out['atlas_mutated'] is False
        if mode == 'native':
            assert out['result']['result']['status'] == 'constructed'
        elif mode == 'interfaces':
            assert len(out['result']['requests']) == 1 and out['result']['checker_calls'] == 0
        elif mode == 'grammar':
            assert len(out['result']['matches']) == 1
        elif mode == 'coordinates':
            assert out['result']['matches'][0]['declaration']['values'] == coords['records'][0]['values']
        command_pins.append(pin(path))

    # Recheck the cheap focused suites after the administrative closure repair.
    math = run([sys.executable, '-m', 'unittest', 'discover', '-s', str(ROOT/'apoly'), '-p', 'test_theory304_*.py', '-v'])
    math['test_count'] = int(re.search(r'Ran (\d+) tests', math['stderr']).group(1))
    assert math['test_count'] == 55
    math['pins'] = {str(p.relative_to(ROOT)): file_sha(p) for pattern in ('apoly/theory304_*.py', 'apoly/test_theory304_*.py') for p in ROOT.glob(pattern)}
    install('theory304-final-tests.json', json_data(math))
    operator = run([sys.executable, '-m', 'unittest', 'discover', '-s', str(ROOT/'tests'), '-p', 'test_search_manual.py', '-v'])
    assert int(re.search(r'Ran (\d+) tests', operator['stderr']).group(1)) == 11
    from theory304_source_tests import receipt
    assert receipt() == read('theory304-source-receivers.json')
    formal = read('theory304-formal.json')
    assert formal['compile']['exit_code'] == 0 and len(formal['theorems']) == 4
    assert formal['source'] == pin('env-lean/EnvLean/Theory304Core.lean')
    probes = read('theory304-native-probes.json')
    assert [len(probes[k]) for k in ('events', 'hostile_events', 'hostile_controls')] == [4, 8, 16]
    assert probes['source_record_bindings'] == 0
    inspect(probes)
    reviewed = read('theory304-search-reviewed.json')
    assert len(reviewed['source_occurrences']) == 48
    inspect(reviewed)
    resolution = read('theory304-review-resolution.json')
    assert resolution['all_findings_resolved']
    for row in resolution['historical_files']:
        assert file_sha(ROOT/row['archived']['path']) == row['historical_sha256']
        assert row['current'] == pin(row['original'])
    halo = read('theory304-conditioned-halo.json')
    obligations = [o for c in halo['clients'] for o in c['obligations']]
    assert len(obligations) == 15 and all(o['status'] == 'open' for o in obligations)
    policy = read('theory304-policy.json')
    assert len(policy['trajectories']) == 6 and policy['training_enabled'] is False
    assert policy['effective_independent_sample_size'] is None
    assert len(read('theory304-sketch.json')['results']) == 16
    install('theory304-validation.json', json_data({
        'schema': 'Theory304Validation-v1', **structure,
        'commands': command_pins, 'mathematics_tests': pin('theory304-final-tests.json'),
        'mathematics_test_count': 55, 'operator_tests': operator, 'operator_test_count': 11,
        'formal': pin('theory304-formal.json'),
        'independent_reviews': [pin(p) for p in review_paths] + [pin('theory304-review-quotient.json'), pin('theory304-review-resolution.json')],
        'reviewed_unique_pins_checked': len(checked), 'configuration_snapshot_matches': True,
        'manual_snapshot_matches': True, 'publication': pin('theory304-publication.json'),
        'policy': pin('theory304-policy.json'), 'global_benchmark_discharge': 0,
        'checkpoint_resume': {
            'structure': pin('theory304-validation-structure.json'),
            'completed_first_tests': pin('theory304-current-tests.json'),
            'retained_development_event': pin('theory304-validation-failure-1.json'),
            'old_closure': pin(archive), 'current_closure': pin(closure),
            'finalizer': pin('apoly/theory304_finalize_validation.py'),
            'explanation': 'Review arrived after first validation; only closure review flags moved to actual top-level schema. Mathematical files and tested CLI sources unchanged. Materialization/CLI checkpoints reused with source-pin checks, not claimed reexecuted here.'},
        'automatic_promotions': 0}))
    print('PASS: 55 mathematics tests, 11 operator tests, 10 verified CLI checkpoints, four Lean kernels; final review integrated')


if __name__ == '__main__':
    finalize()
