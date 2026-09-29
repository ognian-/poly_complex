"""Main-invoked focused tests, selective Lean and actual documented CLI recipes."""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from time import perf_counter

from theory257_adjudication import ROOT, install, json_data, file_sha


def read(path):
    return json.loads((ROOT / path).read_text())


def publish_once(path, value):
    raw = json_data(value)
    if (ROOT / path).exists() and (ROOT / path).read_bytes() != raw:
        raise ValueError('refuse to overwrite validation evidence: ' + path)
    install(path, raw)


def tests_and_formal():
    runs = []
    for pattern in ('test_theory319*.py', 'test_search_manual.py'):
        cmd = [sys.executable, '-m', 'unittest', 'discover', '-s', str(ROOT / 'tests'), '-p', pattern, '-v']
        start = perf_counter()
        result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
        runs.append({'command': cmd, 'exit_code': result.returncode,
                     'wall_seconds': perf_counter() - start, 'output': result.stdout + result.stderr})
        assert result.returncode == 0, runs[-1]
    publish_once('theory319-tests.json', {'schema': 'Theory319Tests-v1', 'runs': runs, 'automatic_promotions': 0})
    path = 'env-lean/EnvLean/Theory319Metric.lean'
    formal = []
    cmd = [str(ROOT / 'lean-env.sh'), 'lake', 'env', 'lean', 'EnvLean/Theory319Metric.lean']
    start = perf_counter()
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    output = result.stdout + result.stderr
    assert result.returncode == 0 and 'sorryAx' not in output, output
    formal.append({'command': cmd, 'path': path, 'sha256': file_sha(ROOT / path),
                   'exit_code': result.returncode, 'wall_seconds': perf_counter() - start, 'output': output})
    publish_once('theory319-formal.json', {'schema': 'Theory319Formal-v1', 'runs': formal, 'kernel_count': 4,
        'scope': 'weighted SOS, lower bound, zero stratum and Chern twist; not full analytic box theorem, geometry or source formalization',
        'automatic_promotions': 0})
    print('PASS focused tests and four Lean kernels', flush=True)


def cli_cases():
    from theory319_interfaces import SPECS
    from theory319_publish import SPEC
    spec = read(SPEC)
    coordinate = 'coord-t319-integral-Smith'
    assert any(row[0] == 'integral-Smith' for row in spec['coordinates'])
    def ex(name, suffix): return str(ROOT / f'search-examples/t319-{name}-{suffix}.json')
    cases = [('info', ['info']),
        ('query', ['query', 'module cohomology ruler quartic overlap', '--limit', '2']),
        ('grammar', ['grammar', '--output-sort', 'NativeStratifiedModuleAnalysis', '--limit', '2']),
        ('coordinates', ['coordinates', '--id', coordinate, '--limit', '2']),
        ('chart', ['chart', '--request', str(ROOT / 'search-examples/t319-chart.json')]),
        ('interfaces', ['interfaces', '--output-sort', 'NativeStratifiedModuleAnalysis',
                        '--given', ex('weighted-stratified-totalization', 'inputs'), '--limit', '2'])]
    for name, _, _, _ in SPECS:
        cases.append(('native-' + name, ['native', '--request', ex(name, 'request'),
            '--given', ex(name, 'inputs'), '--execute', '--goal', ex(name, 'goal'),
            '--reviewer', 'Theory319 main', '--evidence', 'reviewed literal receiver; negative flags retained',
            '--checker-budget', '1']))
    return cases


def cli(names=None):
    base = [sys.executable, str(ROOT / 'apoly/atlas_search.py'), '--config', str(ROOT / 'theory319-current-config-v2.json')]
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
        try: data['response'] = json.loads(result.stdout)
        except json.JSONDecodeError: data['stdout'] = result.stdout
        assert result.returncode == 0, (name, result.stdout[:1500], result.stderr[-1500:])
        publish_once(f'theory319-cli-{name}-v1.json', data)
        print(name, result.returncode, flush=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(run, cases))
    print('PASS', len(cases), 'actual current CLI recipes', flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--tests-formal']: tests_and_formal()
    elif sys.argv[1:] == ['--cli']: cli()
    elif sys.argv[1:2] == ['--cli-only'] and sys.argv[2:]: cli(sys.argv[2:])
    else: tests_and_formal(); cli()
