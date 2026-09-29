"""Main-invoked validation scaffold; never activates or publishes the runtime.

Authoring this module is not an execution receipt.  Tests, Lean and the ten
CLI recipes run only after an explicit invocation by the integrator.  Missing
publication inputs are reported as pending, never treated as successful tests.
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
    'mul_assoc', 'right_unit', 'differential_square', 'graded_leibniz',
    'parity_product', 'log_square', 'log_kills_boundary', 'log_is_closed',
    'idempotent_gauge_guard',
)
TEST_SUITES = (('specialization', 12), ('rdic', 8), ('fold', 10), ('hodge', 10))
NATIVE_CASE_NAMES = ('geometric-cyclic-trace', 'isolated-crossing-cluster',
                     'multiplicative-relative-cone', 'two-fibre-period-obstruction')
CONFIG = 'theory325-current-config.json'
MANUAL = 'theory325-search-manual-snapshot.md'
CHART_REQUEST = 'search-examples/t324-chart.json'  # Existing guarded chart, new data.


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


def tests_and_formal():
    """Direct stdlib math tests; the invoking Sage Python runs search-manual tests."""
    paths = [f'apoly/test_theory325_{name}.py' for name, _ in TEST_SUITES]
    require_files(paths + ['tests/test_search_manual.py', 'lean-env.sh',
                           'env-lean/EnvLean/Theory325Core.lean'])
    requested = os.environ.get('THEORY325_STDLIB_PYTHON', '/usr/bin/python3')
    stdlib_python = shutil.which(requested)
    require(stdlib_python is not None, 'stdlib Python executable unavailable: ' + requested)
    env = dict(os.environ)
    env['PYTHONPATH'] = str(ROOT/'apoly') + (os.pathsep+env['PYTHONPATH'] if env.get('PYTHONPATH') else '')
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
        require(result.returncode == 0 and output.rstrip().endswith('OK'),
                name+' failed:\n'+output)
        observed = test_count(output)
        require(observed == expected, f'{name}: expected {expected} tests, observed {observed}')
        runs.append({'name': name, 'runner_scope': kind, 'command': cmd,
                     'exit_code': result.returncode, 'wall_seconds': perf_counter()-start,
                     'output': output, 'observed_tests': observed, 'expected_tests': expected})
    publish_once('theory325-tests.json', {'schema': 'Theory325Tests-v1', 'runs': runs,
                 'stdlib_python': stdlib_python, 'search_manual_python': sys.executable,
                 'automatic_promotions': 0})

    path = 'env-lean/EnvLean/Theory325Core.lean'
    cmd = [str(ROOT/'lean-env.sh'), 'lake', 'env', 'lean', 'EnvLean/Theory325Core.lean']
    start = perf_counter()
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    output = result.stdout+result.stderr
    require(result.returncode == 0 and 'sorryAx' not in output, 'Lean verification failed:\n'+output)
    require(all('Theory325.'+name in output for name in FORMAL_KERNELS),
            'one or more requested kernel axiom reports missing')
    publish_once('theory325-formal.json', {
        'schema': 'Theory325Formal-v1', 'kernel_count': len(FORMAL_KERNELS),
        'kernel_names': list(FORMAL_KERNELS),
        'runs': [{'command': cmd, 'path': path, 'sha256': file_sha(ROOT/path),
                  'exit_code': result.returncode, 'wall_seconds': perf_counter()-start, 'output': output}],
        'scope': 'finite relative right-cone multiplication, graded differential, log action and idempotent gauge algebra only; '
                 'not all-arity bar geometry, Kummer period/exactness, analytic spectra or continuum logarithmic limits',
        'automatic_promotions': 0,
    })
    print('PASS five focused test runs and nine selective Lean kernels', flush=True)


def cli_cases():
    from theory325_interfaces import SPECS
    require(tuple(row[0] for row in SPECS) == NATIVE_CASE_NAMES, 'native CLI cases differ from reviewed interfaces')
    specification = read('theory325-publication-spec.json')
    require(any(row[0] == 'period-disk' for row in specification['coordinates']), 'period-disk coordinate not published')

    def ex(name, suffix):
        return str(ROOT/f'search-examples/t325-{name}-{suffix}.json')

    cases = [
        ('info', ['info']),
        ('query', ['query', 'effective matching period relative multiplication geometric trace isolated cluster', '--limit', '2']),
        ('grammar', ['grammar', '--output-sort', 'NativeIsolatedCrossingCluster', '--limit', '2']),
        ('coordinates', ['coordinates', '--id', 'coord-t325-period-disk', '--limit', '2']),
        ('chart', ['chart', '--request', str(ROOT/CHART_REQUEST)]),
        ('interfaces', ['interfaces', '--output-sort', 'NativeIsolatedCrossingCluster',
                        '--given', ex('isolated-crossing-cluster', 'inputs'), '--limit', '2']),
    ]
    for name, _, _, _ in SPECS:
        cases.append(('native-'+name, ['native', '--request', ex(name, 'request'),
            '--given', ex(name, 'inputs'), '--execute', '--goal', ex(name, 'goal'),
            '--reviewer', 'Theory325 main', '--evidence',
            'reviewed literal receiver; negative/source-scoped flags and independent goal retained',
            '--checker-budget', '1']))
    require(len(cases) == 10, 'expected ten actual CLI recipes')
    return cases


def cli(names=None):
    required = [CONFIG, MANUAL, 'search-current.json', 'search-manual.md',
                'theory325-publication-spec.json', 'theory325-publication-v1.json',
                'theory325-runtime-dependencies.json', 'theory325-activation.json', CHART_REQUEST]
    required += [f'search-examples/t325-{name}-{suffix}.json'
                 for name in NATIVE_CASE_NAMES for suffix in ('request', 'inputs', 'goal')]
    require_files(required)
    require((ROOT/'search-current.json').read_bytes() == (ROOT/CONFIG).read_bytes(), 'current config differs from snapshot')
    require((ROOT/'search-manual.md').read_bytes() == (ROOT/MANUAL).read_bytes(), 'current manual differs from snapshot')
    configuration = read(CONFIG)
    require(configuration['backend'] == 'theory325_live_search_current', 'wrong current backend')
    require_files(configuration['data'].values())
    from theory325_services import verify
    verify()
    cases = cli_cases()
    if names is not None:
        require(set(names) <= {name for name, _ in cases}, 'unknown CLI validation case')
        cases = [(name, args) for name, args in cases if name in names]
    base = [sys.executable, str(ROOT/'apoly/theory325_search.py'), '--config', str(ROOT/CONFIG)]

    def run(item):
        name, args = item
        start = perf_counter()
        result = subprocess.run(base+args, cwd=ROOT, text=True, capture_output=True)
        require(result.returncode == 0, name+' CLI failed:\n'+result.stdout+'\n'+result.stderr)
        response = json.loads(result.stdout)
        require(response['backend'] == configuration['backend'] and response['data'] == configuration['data'],
                name+' did not execute the published current configuration')
        require(response['automatic_promotions'] == 0 and response['atlas_mutated'] is False,
                name+' violated the authority boundary')
        if name.startswith('native-'):
            require(response['result']['result']['status'] == 'constructed', name+' lacked native certificate')
        publish_once(f'theory325-cli-{name}-v1.json', {
            'command': base+args, 'exit_code': result.returncode,
            'wall_seconds': perf_counter()-start, 'stderr': result.stderr, 'response': response})
        print(name, result.returncode, flush=True)

    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(run, cases))
    print('PASS', len(cases), 'actual current CLI recipes', flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--tests-formal']:
        tests_and_formal()
    elif sys.argv[1:] == ['--cli']:
        cli()
    elif sys.argv[1:2] == ['--cli-only'] and sys.argv[2:]:
        cli(sys.argv[2:])
    elif not sys.argv[1:]:
        tests_and_formal()
        cli()
    else:
        raise SystemExit('usage: theory325_validation_run.py [--tests-formal | --cli | --cli-only NAME ...]')
