"""Main-only closure after a complete validated publication has been committed.

Importing this module does not close, activate, publish, or create a receipt.
The main agent must provide the authoritative validation and final reviews.
"""
import json
import re
import subprocess

from theory257_adjudication import ROOT, install, json_data, file_sha
from theory327_publish import SPEC, FIRST_WORK
from theory327_validation_run import FORMAL_KERNELS, NATIVE_CASE_NAMES, TEST_SUITES


def read(path):
    return json.loads((ROOT/path).read_text())


def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT/path)}


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True).strip()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_pins(value):
    """Check nested pin records and recognized maps without assuming flat rows."""
    if isinstance(value, dict):
        if 'path' in value and 'sha256' in value:
            require(file_sha(ROOT/value['path']) == value['sha256'], 'changed pin: '+value['path'])
        for key in ('pins', 'source_pins', 'code_pins', 'artifacts', 'files'):
            mapping = value.get(key)
            if isinstance(mapping, dict):
                for path, digest in mapping.items():
                    if isinstance(digest, str) and re.fullmatch('[0-9a-f]{64}', digest):
                        require(file_sha(ROOT/path) == digest, 'changed mapped pin: '+path)
        if 'reviewed_path' in value and 'reviewed_sha256' in value:
            require(file_sha(ROOT/value['reviewed_path']) == value['reviewed_sha256'],
                    'changed reviewed pin: '+value['reviewed_path'])
        if 'automatic_promotions' in value:
            require(value['automatic_promotions'] == 0, 'automatic promotion detected')
        for child in value.values():
            check_pins(child)
    elif isinstance(value, list):
        for child in value:
            check_pins(child)


def close():
    validation = read('theory327-validation.json')
    require(validation['schema'] == 'Theory327Validation-v1', 'wrong authoritative validation schema')
    require(validation['automatic_promotions'] == 0 and validation['standing_benchmark_discharge'] == 0,
            'standing authority boundary changed')
    check_pins(validation)
    from theory327_services import verify
    verify()
    for path in ('theory327-publication-review.md', 'theory327-completion-audit.md'):
        require((ROOT/path).is_file(), 'final review/audit required before closure: '+path)
    spec, publication = read(SPEC), read('theory327-publication-v1.json')
    require((len(spec['works']), len(spec['schemas']), len(spec['coordinates'])) == (34, 21, 17),
            'campaign scope differs from reviewed 34-work/21-schema/17-coordinate inventory')
    require((validation['work_count'], validation['schema_count'], validation['coordinates_added'],
             validation['formal_kernel_count']) == (34, 21, 17, 8),
            'authoritative validation scope differs from reviewed inventory')
    require((publication['work_addresses'], publication['grammar_added'], publication['coordinates_added']) ==
            (len(spec['works']), len(spec['schemas']), len(spec['coordinates'])),
            'publication and specification counts differ')
    check_pins(publication)
    tests = read('theory327-tests.json')
    require(tests['schema'] == 'Theory327Tests-v1', 'wrong tests receipt schema')
    counts = []
    for row in tests['runs']:
        match = re.search(r'Ran (\d+) tests?\b', row['output'])
        require(match is not None, 'actual unittest count absent')
        counts.append(int(match.group(1)))
        require(row['exit_code'] == 0 and row['output'].rstrip().endswith('OK'),
                'failed actual test run: '+row['name'])
    require(counts == [count for _, count in TEST_SUITES]+[11] == validation['Python_test_counts'],
            'actual test counts differ from reviewed suites or authoritative validation')
    check_pins(tests)
    formal = read('theory327-formal.json')
    require(formal['schema'] == 'Theory327Formal-v1' and formal['kernel_count'] == 8,
            'wrong selective formal receipt')
    require(tuple(formal['kernel_names']) == FORMAL_KERNELS, 'formal kernel inventory differs')
    require(formal['runs'] and all(row['exit_code'] == 0 and 'sorryAx' not in row['output']
                and all('Theory327.'+name in row['output'] for name in FORMAL_KERNELS)
                for row in formal['runs']), 'formal kernel reports failed or incomplete')
    check_pins(formal)
    policy = read('theory327-policy-v2.json')
    require(policy['schema'] == 'Theory327Policy-v2' and policy['readiness'] == 'closed',
            'policy schema or readiness differs from reviewed recurring lane')
    require(all(policy[key] is False for key in ('training_enabled', 'reinforcement_learning_enabled',
                'return_conditioning_enabled', 'weights_written')),
            'unapproved training or weight mutation')
    check_pins(policy)
    check_pins(read('theory327-trajectory-correction.json'))
    require(policy['origin_family_count'] == 5 and policy['raw_origin_tag_count'] == 10,
            'conservative companion origin grouping absent')
    probe = read('theory327-native-probes.json')
    require(probe['automatic_promotions'] == probe['source_record_bindings'] == 0,
            'native probes exceeded the authority boundary')
    require(probe['new_primitives'] == probe['new_interfaces'] == len(NATIVE_CASE_NAMES) == 8,
            'native interface inventory changed')
    check_pins(probe)
    names_expected = ('info', 'query', 'grammar', 'coordinates', 'chart', 'interfaces') + tuple(
        'native-'+name for name in NATIVE_CASE_NAMES)
    require([row['path'] for row in validation['commands']] == [
        f'theory327-cli-{name}-v1.json' for name in names_expected],
        'authoritative validation lacks the fourteen reviewed CLI recipes')
    head = git('rev-parse', 'HEAD')
    committed = subprocess.check_output(['git', 'show', head+':theory327-validation.json'], cwd=ROOT)
    require(committed == (ROOT/'theory327-validation.json').read_bytes(),
            'commit authoritative validation before closure')
    names = subprocess.check_output(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'],
                                    cwd=ROOT).decode().split('\0')
    final_work = FIRST_WORK+len(spec['works'])-1
    require((FIRST_WORK, final_work) == (40719, 40752), 'wrong continued work range')

    def selected(path):
        if not path or path == 'theory327-closure.json' or '__pycache__' in path:
            return False
        if path in ('search-current.json', 'search-manual.md', 'global-relation-complex-roadmap.md'):
            return True
        if any(token in path for token in ('theory327', 'Theory327', 't327-')):
            return True
        match = re.fullmatch(r'work-(\d+)\.md', path)
        return bool(match and FIRST_WORK <= int(match[1]) <= final_work)

    pins = [pin(path) for path in sorted(set(names)) if selected(path) and (ROOT/path).is_file()]
    require(sum(bool(re.fullmatch(r'work-\d+\.md', row['path'])) for row in pins) == len(spec['works']),
            'work recovery layer incomplete')
    baseline = read('theory327-baseline.json')
    require(baseline['data']['atlas'].endswith('theory326/atlas/manifest.json')
            and baseline['data']['grammar'].endswith('theory326/grammar-manifest.json')
            and baseline['data']['coordinates'] == 'theory326-coordinate-delta.json',
            'closure does not preserve the explicitly pinned Theory326 parent')
    result = {
        'schema': 'Theory327Closure-v1', 'baseline_commit': baseline['commit'],
        'planning_commit': git('log', '-1', '--format=%H', '--', 'theory327-baseline.json'),
        'runtime_freeze_commit': git('log', '-1', '--format=%H', '--', 'theory327-runtime-dependencies.json'),
        'mathematics_commit': git('log', '-1', '--format=%H', '--', 'theory327-spectral.md'),
        'validated_publication_commit': head, 'work_range': [FIRST_WORK, final_work], 'evidence_pins': pins,
        'publication': publication,
        'Python_tests': {'campaign': sum(counts[:5]), 'common_operator': counts[5], 'failures': 0},
        'Lean_kernels': 8, 'CLI_checks': len(validation['commands']),
        'native_constructed_results': len(probe['events']),
        'native_hostiles_and_budget_stops': len(probe['hostile_events']),
        'active_policy_receipt': validation['policy'], 'active_trajectories': validation['trajectories'],
        'active_halo_receipt': validation['halo'],
        'adjudicated_components': [
            {'slug': slug, 'title': title, 'proof': pin(proof), 'receipt': pin(receipt),
             'lineages': lineages, 'remaining_guard_or_debt': debt}
            for slug, title, proof, receipt, lineages, debt in spec['components']],
        'recurring_lanes': {
            'blind_halo': validation['blind'], 'conditioned_halo': validation['halo'],
            'post_blind_readonly_corpus': validation['corpus'],
            'independent_review': validation['independent_reviews'],
            'search': {'source_adjudication': validation['source_adjudication'],
                       'sketch_feedback': validation['sketch_feedback'],
                       'multiscale': 'inherited modes unchanged; new current-data chart smoke tested',
                       'new_primitives': 8, 'record_bindings': 0},
            'trajectory': {'episodes': policy['raw_episodes'], 'origins': policy['origin_family_count'],
                           'training': 'off; no independent learned temporal or lineage holdouts'},
            'runtime': pin('theory327-runtime-dependencies.json'),
            'advisory_chart_snapshot': validation['inherited_chart_audit'], 'bounded_cache': validation['cache']},
        'authority': 'written proof, exact computation, source premises and selective formal kernels remain distinct; '
                     'constructed analysis may be negative',
        'final_publication_review': pin('theory327-publication-review.md'),
        'final_completion_audit': pin('theory327-completion-audit.md'),
        'trajectory_correction': pin('theory327-trajectory-correction.json'),
        'sketch_question_clarification': pin('theory327-sketch-question-clarification.json'),
        'successor': 'theory327-successor.md', 'all_fifteen_broad_obligations_open': True,
        'authorized_continuation_position': 'one requested extended campaign; no automatic successor',
        'evidence_version_note': 'New append-only Theory327 publication preserves parent Theory326. '
            'Literal-annulus binding correction precedes runtime freeze and retains v1 bytes/evidence. '
            'Portable mechanism identifiers are Theory327 from first publication; no mechanism-ID correction. '
            'QuestionQ8 and conservative trajectory origin groups corrected append-only; original receipts retained. '
            'Actual probes preserve negative findings and native realization debts.',
        'all_required_bounded_work_complete': True, 'automatic_promotions': 0,
    }
    require((ROOT/result['successor']).is_file(), 'successor synthesis required before closure')
    raw, path = json_data(result), ROOT/'theory327-closure.json'
    require(not path.exists() or path.read_bytes() == raw, 'refuse to overwrite frozen closure')
    install('theory327-closure.json', raw)
    print('PASS Theory327 closure', len(pins), 'pins', flush=True)


if __name__ == '__main__':
    close()
