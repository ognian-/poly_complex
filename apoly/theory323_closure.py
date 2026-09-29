"""Root-only closure after a complete validated publication has been committed."""
import json
import re
import subprocess

from theory257_adjudication import ROOT, install, json_data, file_sha
from theory323_publish import SPEC, FIRST_WORK


def read(path): return json.loads((ROOT / path).read_text())
def pin(path): return {'path': path, 'sha256': file_sha(ROOT / path)}
def git(*args): return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def close():
    validation = read('theory323-validation.json')
    for value in validation.values():
        if isinstance(value, dict) and 'path' in value and 'sha256' in value:
            assert pin(value['path']) == value, value['path']
    for row in validation['commands'] + validation['independent_reviews']:
        assert pin(row['path']) == row
    from theory323_services import verify
    verify()
    spec = read(SPEC); publication = read('theory323-publication-v1.json')
    assert (publication['work_addresses'], publication['grammar_added'], publication['coordinates_added']) == (
        len(spec['works']), len(spec['schemas']), len(spec['coordinates']))
    tests = read('theory323-tests.json')
    counts = [int(re.search(r'Ran (\d+) tests', row['output']).group(1)) for row in tests['runs']]
    assert counts == validation['Python_test_counts']
    assert all(row['exit_code'] == 0 and row['output'].rstrip().endswith('OK') for row in tests['runs'])
    formal = read('theory323-formal.json'); assert formal['kernel_count'] == 10
    if 'runs' in formal:
        assert all(row['exit_code'] == 0 and 'sorryAx' not in row['output'] for row in formal['runs'])
    else:
        assert formal['exit_code'] == 0 and len(formal['kernels']) == 10
        assert all('sorryAx' not in row['axioms'] for row in formal['kernels'])
    policy = read('theory323-policy.json'); assert not policy['training_enabled']
    probe = read('theory323-native-probes.json')
    assert probe['automatic_promotions'] == probe['source_record_bindings'] == 0
    head = git('rev-parse', 'HEAD')
    committed = subprocess.check_output(['git', 'show', head + ':theory323-validation.json'], cwd=ROOT)
    assert committed == (ROOT / 'theory323-validation.json').read_bytes(), 'commit validation before closure'
    names = subprocess.check_output(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=ROOT).decode().split('\0')
    final_work = FIRST_WORK + len(spec['works']) - 1
    def selected(path):
        if not path or path == 'theory323-closure.json' or '__pycache__' in path: return False
        if path in ('search-current.json', 'search-manual.md', 'global-relation-complex-roadmap.md'): return True
        if any(token in path for token in ('theory323', 'Theory323', 't323-')): return True
        match = re.fullmatch(r'work-(\d+)\.md', path)
        return bool(match and FIRST_WORK <= int(match[1]) <= final_work)
    pins = [pin(path) for path in sorted(set(names)) if selected(path) and (ROOT / path).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md', row['path'])) for row in pins) == len(spec['works'])
    result = {'schema': 'Theory323Closure-v1', 'baseline_commit': read('theory323-baseline.json')['commit'],
        'planning_commit': git('log', '-1', '--format=%H', '--', 'theory323-baseline.json'),
        'runtime_freeze_commit': git('log', '-1', '--format=%H', '--', 'theory323-runtime-dependencies.json'),
        'mathematics_commit':git('log','-1','--format=%H','--','theory323-specialization.md'),
        'validated_publication_commit': head, 'work_range': [FIRST_WORK, final_work], 'evidence_pins': pins,
        'publication': publication, 'Python_tests': {'campaign': counts[0], 'common_operator': counts[1], 'failures': 0},
        'Lean_kernels': 10, 'CLI_checks': len(validation['commands']),
        'native_constructed_results': len(probe['events']), 'native_hostiles_and_budget_stops': len(probe['hostile_events']),
        'active_policy_receipt': validation['policy'], 'active_trajectories': validation['trajectories'],
        'active_halo_receipt': validation['halo'],
        'adjudicated_components': [{'slug': slug, 'title': title, 'proof': pin(proof), 'receipt': pin(receipt),
            'lineages': lineages, 'remaining_guard_or_debt': debt}
            for slug, title, proof, receipt, lineages, debt in spec['components']],
        'recurring_lanes': {
            'blind_halo': validation['blind'], 'conditioned_halo': validation['halo'],
            'post_blind_readonly_corpus': validation['corpus'], 'independent_review': validation['independent_reviews'],
            'search': {'source_adjudication': validation['source_adjudication'], 'sketch_feedback': validation['sketch_feedback'],
                       'multiscale': 'inherited modes unchanged; new current-data chart smoke tested', 'new_primitives': 4, 'record_bindings': 0},
            'trajectory': {'episodes': policy['raw_episodes'], 'origins': policy['origin_family_count'],
                           'training': 'off; no independent learned temporal or lineage holdouts'},
            'runtime': pin('theory323-runtime-dependencies.json'), 'cache':validation['cache'], 'advisory_chart_snapshot':validation['chart_audit']},
        'authority': 'written proof, exact computation, source premises and selective formal kernels remain distinct; constructed analysis may be negative',
        'trace_topology_clarification': pin('theory323-specialization-clarification.md'),
        'final_publication_review': pin('theory323-publication-review.md'),
        'successor': 'theory323-successor-seed.md', 'all_fifteen_broad_obligations_open': True,
        'authorized_continuation_position': 'one requested extended campaign; no automatic successor',
        'formatting_note':'Four published helper files have an extra blank line at EOF; no trailing-space or mathematical/runtime failure. Frozen pins preserved rather than rewriting reviewed evidence for cosmetic cleanup.',
        'all_required_bounded_work_complete': True, 'automatic_promotions': 0}
    assert (ROOT / result['successor']).is_file()
    raw = json_data(result); path = ROOT / 'theory323-closure.json'
    assert not path.exists() or path.read_bytes() == raw, 'refuse to overwrite frozen closure'
    install('theory323-closure.json', raw)
    print('PASS Theory323 closure', len(pins), 'pins', flush=True)


if __name__ == '__main__': close()
