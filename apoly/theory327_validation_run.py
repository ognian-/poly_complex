"""Main-invoked validation scaffold; never activates or publishes the runtime.

Authoring this module is not an execution receipt. Tests, Lean and the fourteen
CLI recipes run only after explicit integrator invocation. Missing publication
inputs are pending, not successful checks. Frozen receipts are never replaced.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from time import perf_counter

from theory257_adjudication import ROOT, install, json_data, file_sha


FORMAL_KERNELS = (
    'incident_boundary_telescopes', 'tensor_rank_two_obstruction',
    'gram_determinant', 'complementary_gram', 'marked_isogeny_adjugate',
    'genus_fold_residual', 'nonsplit_tangent_two', 'nonsplit_tangent_three',
)
TEST_SUITES = (('tropical', 7), ('hodge', 9), ('spectral', 12),
               ('artin', 5), ('geometric', 16))
NATIVE_CASE_NAMES = (
    'incident-segment-synthesis', 'theta-isogeny-lift',
    'regular-coherent-receiver', 'mixed-cluster-response',
    'noncyclic-cover-logarithm', 'vector-cubic-correction',
    'derived-Artin-transport', 'boundary-stack-current',
)
SELECTED_OUTPUT_SORT = 'NativeIncidentSegmentCertificate'
SELECTED_INTERFACE = NATIVE_CASE_NAMES[0]
SELECTED_COORDINATE = 'moment-grades'
CONFIG = 'theory327-current-config.json'
MANUAL = 'theory327-search-manual-snapshot.md'
CHART_REQUEST = 'search-examples/t324-chart.json'  # Existing guarded chart, new data.
FORMAL_PATH = 'env-lean/EnvLean/Theory327Core.lean'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads((ROOT/path).read_text())


def require_files(paths):
    missing = sorted({str(path) for path in paths if not (ROOT/path).is_file()})
    require(not missing, 'pending required validation artifacts: ' + ', '.join(missing))


def publish_once(path, value):
    raw = json_data(value)
    require(not (ROOT/path).exists() or (ROOT/path).read_bytes() == raw,
            'refuse to overwrite frozen validation evidence: ' + path)
    install(path, raw)


def test_count(output):
    match = re.search(r'Ran (\d+) tests?\b', output)
    require(match is not None, 'unittest count missing from actual output')
    return int(match.group(1))


def require_current_data(configuration):
    """Equal snapshots are insufficient if both accidentally name old data."""
    from theory327_live_search_current import CURRENT
    require(configuration['backend'] == 'theory327_live_search_current', 'wrong current backend')
    require(configuration['data'] == CURRENT,
            'current data paths differ from the reviewed Theory327 backend CURRENT')


def snapshot_check():
    """Require root's installed configuration/manual before any validation run."""
    require_files([CONFIG, MANUAL, 'search-current.json', 'search-manual.md'])
    require((ROOT/'search-current.json').read_bytes() == (ROOT/CONFIG).read_bytes(),
            'current config differs from snapshot')
    require((ROOT/'search-manual.md').read_bytes() == (ROOT/MANUAL).read_bytes(),
            'current manual differs from snapshot')
    configuration = read(CONFIG)
    require_current_data(configuration)
    require_files(configuration['data'].values())
    return configuration


def snapshot_pins():
    return [{'path': path, 'sha256': file_sha(ROOT/path)} for path in (CONFIG, MANUAL)]


def tests_and_formal():
    """Five direct stdlib suites; invoking Sage Python runs search-manual tests."""
    snapshot_check()
    paths = [f'apoly/test_theory327_{name}.py' for name, _ in TEST_SUITES]
    require_files(paths + ['tests/test_search_manual.py', 'lean-env.sh', FORMAL_PATH])
    requested = os.environ.get('THEORY327_STDLIB_PYTHON', '/usr/bin/python3')
    stdlib_python = shutil.which(requested)
    require(stdlib_python is not None, 'stdlib Python executable unavailable: ' + requested)
    env = dict(os.environ)
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    env['PYTHONPATH'] = str(ROOT/'apoly') + (os.pathsep+env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
    source_pins = [{'path': path, 'sha256': file_sha(ROOT/path)}
                   for path in paths + ['tests/test_search_manual.py']]
    before_snapshots = snapshot_pins()
    commands = [(name, [stdlib_python, str(ROOT/path), '-v'], count, 'direct-stdlib-file')
                for (name, count), path in zip(TEST_SUITES, paths)]
    commands.append(('search-manual', [sys.executable, '-m', 'unittest', 'discover',
                     '-s', str(ROOT/'tests'), '-p', 'test_search_manual.py', '-v'], 11,
                     'invoking-Sage-Python'))
    runs = []
    for name, cmd, expected, kind in commands:
        start = perf_counter()
        result = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
        output = result.stdout+result.stderr
        require(result.returncode == 0 and output.rstrip().endswith('OK'), name+' failed:\n'+output)
        observed = test_count(output)
        require(observed == expected, f'{name}: expected {expected} tests, observed {observed}')
        runs.append({'name': name, 'runner_scope': kind, 'command': cmd,
                     'exit_code': result.returncode, 'wall_seconds': perf_counter()-start,
                     'output': output, 'observed_tests': observed, 'expected_tests': expected})
    require(snapshot_pins() == before_snapshots, 'snapshots changed during test execution')
    require(source_pins == [{'path': row['path'], 'sha256': file_sha(ROOT/row['path'])}
                            for row in source_pins], 'test sources changed during execution')
    publish_once('theory327-tests.json', {
        'schema': 'Theory327Tests-v1', 'runs': runs,
        'stdlib_python': stdlib_python, 'search_manual_python': sys.executable,
        'snapshots': snapshot_pins(),
        'test_sources': source_pins,
        'automatic_promotions': 0,
    })
    print('PASS six focused test runs (60 tests)', flush=True)
    formal_only()


def formal_only():
    """Resume Lean after a partial run without rewriting timed test receipts."""
    snapshot_check()
    require_files(['lean-env.sh', FORMAL_PATH])
    before_snapshots = snapshot_pins()
    before_formal = file_sha(ROOT/FORMAL_PATH)
    cmd = [str(ROOT/'lean-env.sh'), 'lake', 'env', 'lean', 'EnvLean/Theory327Core.lean']
    start = perf_counter()
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    output = result.stdout+result.stderr
    require(result.returncode == 0 and 'sorryAx' not in output, 'Lean verification failed:\n'+output)
    require(all('Theory327.'+name in output for name in FORMAL_KERNELS),
            'one or more requested kernel axiom reports missing')
    require(snapshot_pins() == before_snapshots and file_sha(ROOT/FORMAL_PATH) == before_formal,
            'formal input or snapshots changed during verification')
    publish_once('theory327-formal.json', {
        'schema': 'Theory327Formal-v1', 'kernel_count': len(FORMAL_KERNELS),
        'kernel_names': list(FORMAL_KERNELS), 'snapshots': snapshot_pins(),
        'runs': [{'command': cmd, 'path': FORMAL_PATH, 'sha256': file_sha(ROOT/FORMAL_PATH),
                  'exit_code': result.returncode, 'wall_seconds': perf_counter()-start, 'output': output}],
        'scope': 'finite incident-boundary and tensor-rank identities, Gram/complementary-index algebra, '
                 'one marked isogeny integer identity, genus arithmetic and two nonsplit-tangent separators; '
                 'not general incident synthesis, analytic theta degeneration or algebraic lifting, '
                 'the global Kummer membrane, all-arity relative bar construction, infinite operator '
                 'or trace-log limits, derived Artin realization, or global source theorems',
        'automatic_promotions': 0,
    })
    print('PASS eight selective Lean kernels', flush=True)


def cli_cases():
    from theory327_interfaces import SPECS
    require(tuple(row[0] for row in SPECS) == NATIVE_CASE_NAMES,
            'native CLI cases differ from reviewed interfaces')
    specification = read('theory327-publication-spec.json')
    require(any(row[0] == SELECTED_COORDINATE for row in specification['coordinates']),
            'selected coordinate not published: '+SELECTED_COORDINATE)
    require(next(row[2] for row in SPECS if row[0] == SELECTED_INTERFACE) == SELECTED_OUTPUT_SORT,
            'selected CLI output differs from reviewed native interface')

    def ex(name, suffix):
        return str(ROOT/f'search-examples/t327-{name}-{suffix}.json')

    cases = [
        ('info', ['info']),
        ('query', ['query', 'incident segment theta isogeny primitive cut bar mixed cluster noncyclic logarithm derived Artin stack Green',
                   '--limit', '2']),
        ('grammar', ['grammar', '--output-sort', SELECTED_OUTPUT_SORT, '--limit', '2']),
        ('coordinates', ['coordinates', '--id', 'coord-t327-'+SELECTED_COORDINATE, '--limit', '2']),
        ('chart', ['chart', '--request', str(ROOT/CHART_REQUEST)]),
        ('interfaces', ['interfaces', '--output-sort', SELECTED_OUTPUT_SORT,
                        '--given', ex(SELECTED_INTERFACE, 'inputs'), '--limit', '2']),
    ]
    for name, _, _, _ in SPECS:
        cases.append(('native-'+name, ['native', '--request', ex(name, 'request'),
            '--given', ex(name, 'inputs'), '--execute', '--goal', ex(name, 'goal'),
            '--reviewer', 'Theory327 main', '--evidence',
            'reviewed literal receiver; negative/source-scoped flags and independent goal retained',
            '--checker-budget', '1']))
    require(len(cases) == 14, 'expected fourteen actual CLI recipes')
    return cases


def validate_cli_response(name, response, configuration):
    """Validate selected hits, not only a successful current-data envelope."""
    require(response['backend'] == configuration['backend'] and response['data'] == configuration['data'],
            name+' did not execute the published current configuration')
    require(response['automatic_promotions'] == 0 and response['atlas_mutated'] is False,
            name+' violated the authority boundary')
    result = response['result']
    if name.startswith('native-'):
        require(result['mode'] == 'explicit-native-execution' and result['result']['status'] == 'constructed',
                name+' lacked explicit native certificate')
    elif name == 'info':
        require(result['backend_declared_current'] == configuration['data'],
                'info backend CURRENT differs from configured data')
        require(result['default_execution'] is False and result['catalogue_default'] is False,
                'info changed explicit execution/catalogue defaults')
    elif name == 'grammar':
        require(any(row.get('declaration', {}).get('output_sort') == SELECTED_OUTPUT_SORT
                    for row in result.get('matches', [])),
                'grammar lacks the selected NativeIncidentSegmentCertificate declaration')
    elif name == 'coordinates':
        require(any(row.get('declaration', {}).get('id') == 'coord-t327-'+SELECTED_COORDINATE
                    for row in result.get('matches', [])),
                'coordinates lacks the selected coord-t327-moment-grades record')
    elif name == 'interfaces':
        require(result.get('output_sort') == SELECTED_OUTPUT_SORT
                and SELECTED_INTERFACE in result.get('matched_interfaces', []),
                'interfaces lacks the selected incident-segment-synthesis interface')
        require(any(row.get('request', {}).get('interface') == SELECTED_INTERFACE
                    and row.get('translation', {}).get('status') == 'bound'
                    and row.get('translation', {}).get('goal', {}).get('output_type') == SELECTED_OUTPUT_SORT
                    for row in result.get('requests', [])),
                'interfaces lacks a bound request for the selected native output')
        require(result.get('checker_calls') == 0, 'interface discovery executed a native checker')


def cli(names=None):
    required = [CONFIG, MANUAL, 'search-current.json', 'search-manual.md',
                'theory327-publication-spec.json', 'theory327-publication-v1.json',
                'theory327-runtime-dependencies.json', 'theory327-activation.json', CHART_REQUEST]
    required += [f'search-examples/t327-{name}-{suffix}.json'
                 for name in NATIVE_CASE_NAMES for suffix in ('request', 'inputs', 'goal')]
    require_files(required)
    configuration = snapshot_check()
    before_snapshots = snapshot_pins()
    from theory327_services import verify
    verify()
    cases = cli_cases()
    if names is not None:
        require(set(names) <= {name for name, _ in cases}, 'unknown CLI validation case')
        cases = [(name, args) for name, args in cases if name in names]
    base = [sys.executable, str(ROOT/'apoly/theory327_search.py'), '--config', str(ROOT/CONFIG)]

    def run(item):
        name, args = item
        start = perf_counter()
        result = subprocess.run(base+args, cwd=ROOT, text=True, capture_output=True)
        require(result.returncode == 0, name+' CLI failed:\n'+result.stdout+'\n'+result.stderr)
        response = json.loads(result.stdout)
        validate_cli_response(name, response, configuration)
        require(snapshot_pins() == before_snapshots, name+' snapshots changed during CLI execution')
        verify()
        publish_once(f'theory327-cli-{name}-v1.json', {
            'command': base+args, 'exit_code': result.returncode,
            'wall_seconds': perf_counter()-start, 'stderr': result.stderr,
            'snapshots': snapshot_pins(), 'response': response})
        print(name, result.returncode, flush=True)

    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(run, cases))
    print('PASS', len(cases), 'actual current CLI recipes', flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--tests-formal']:
        tests_and_formal()
    elif sys.argv[1:] == ['--formal-only']:
        formal_only()
    elif sys.argv[1:] == ['--cli']:
        cli()
    elif sys.argv[1:2] == ['--cli-only'] and sys.argv[2:]:
        cli(sys.argv[2:])
    elif not sys.argv[1:]:
        tests_and_formal()
        cli()
    else:
        raise SystemExit('usage: theory327_validation_run.py [--tests-formal | --formal-only | --cli | --cli-only NAME ...]')
