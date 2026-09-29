"""Main-invoked focused tests, eight all-rank algebraic Lean kernels and ten CLI recipes.

This scaffold performs work only when explicitly invoked by the main agent.
Receipts are append-only: a different result never overwrites frozen evidence.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from time import perf_counter

from theory257_adjudication import ROOT, install, json_data, file_sha


FORMAL_KERNELS = ('star_assoc','star_comm','star_unit','evaluation_mul','central_square_zero','base_change_mul','rank_one_correction','kernel_mass')


def read(path):
    return json.loads((ROOT / path).read_text())


def publish_once(path, value):
    raw = json_data(value)
    if (ROOT / path).exists() and (ROOT / path).read_bytes() != raw:
        raise ValueError('refuse to overwrite validation evidence: ' + path)
    install(path, raw)


def tests_and_formal():
    runs = []
    for pattern in ('test_theory324*.py', 'test_search_manual.py'):
        cmd = [sys.executable, '-m', 'unittest', 'discover', '-s', str(ROOT / 'tests'), '-p', pattern, '-v']
        start = perf_counter()
        result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
        runs.append({'command': cmd, 'exit_code': result.returncode,
                     'wall_seconds': perf_counter() - start, 'output': result.stdout + result.stderr})
        assert result.returncode == 0, runs[-1]
    publish_once('theory324-tests.json', {'schema': 'Theory324Tests-v1', 'runs': runs, 'automatic_promotions': 0})

    path = 'env-lean/EnvLean/Theory324Core.lean'
    cmd = [str(ROOT / 'lean-env.sh'), 'lake', 'env', 'lean', 'EnvLean/Theory324Core.lean']
    start = perf_counter()
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    output = result.stdout + result.stderr
    assert result.returncode == 0 and 'sorryAx' not in output, output
    assert all('Theory324.' + name in output for name in FORMAL_KERNELS), output
    formal = [{'command': cmd, 'path': path, 'sha256': file_sha(ROOT / path),
               'exit_code': result.returncode, 'wall_seconds': perf_counter() - start, 'output': output}]
    publish_once('theory324-formal.json', {
        'schema': 'Theory324Formal-v1', 'runs': formal, 'kernel_count': len(FORMAL_KERNELS),
        'kernel_names': list(FORMAL_KERNELS),
        'scope': 'all-rank star multiplication, evaluation, square-zero/base-change and trace algebra only; '
                 'not geometric Chow/regulator theorems, analytic spectra or filtered comparison',
        'automatic_promotions': 0,
    })
    print('PASS focused tests and eight all-rank algebraic Lean kernels', flush=True)


def cli_cases():
    from theory324_interfaces import SPECS
    from theory324_publish_v2 import SPEC
    spec = read(SPEC)
    coordinate = 'coord-t324-K3-boundary-square'
    assert any(row[0] == 'K3-boundary-square' for row in spec['coordinates'])
    assert len(SPECS) == 4

    def ex(name, suffix):
        return str(ROOT / f'search-examples/t324-{name}-{suffix}.json')

    cases = [
        ('info', ['info']),
        ('query', ['query', 'projected degeneration relative gauge metric spectral', '--limit', '2']),
        ('grammar', ['grammar', '--output-sort', 'NativeSpectralResponse', '--limit', '2']),
        ('coordinates', ['coordinates', '--id', coordinate, '--limit', '2']),
        ('chart', ['chart', '--request', str(ROOT / 'search-examples/t324-chart.json')]),
        ('interfaces', ['interfaces', '--output-sort', 'NativeSpectralResponse',
                        '--given', ex('spectral-response-certificate', 'inputs'), '--limit', '2']),
    ]
    for name, _, _, _ in SPECS:
        cases.append(('native-' + name, [
            'native', '--request', ex(name, 'request'), '--given', ex(name, 'inputs'),
            '--execute', '--goal', ex(name, 'goal'), '--reviewer', 'Theory324 main',
            '--evidence', 'reviewed literal receiver; negative and source-scoped flags retained',
            '--checker-budget', '1',
        ]))
    assert len(cases) == 10
    return cases


def cli(names=None):
    base = [sys.executable, str(ROOT / 'apoly/theory324_search.py'), '--config', str(ROOT / 'theory324-current-config-v2.json')]
    cases = cli_cases()
    if names is not None:
        assert set(names) <= {n for n, _ in cases}, 'unknown CLI validation case'
        cases = [(n, args) for n, args in cases if n in names]

    def run(item):
        name, args = item
        start = perf_counter()
        result = subprocess.run(base + args, cwd=ROOT, text=True, capture_output=True)
        data = {'command': base + args, 'exit_code': result.returncode,
                'wall_seconds': perf_counter() - start, 'stderr': result.stderr}
        try:
            data['response'] = json.loads(result.stdout)
        except json.JSONDecodeError:
            data['stdout'] = result.stdout
        assert result.returncode == 0, (name, result.stdout[:1500], result.stderr[-1500:])
        publish_once(f'theory324-cli-{name}-v1.json', data)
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
    else:
        tests_and_formal()
        cli()
