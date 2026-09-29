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
    for pattern in ('test_theory317*.py', 'test_search_manual.py'):
        cmd = [sys.executable, '-m', 'unittest', 'discover', '-s', str(ROOT / 'tests'), '-p', pattern, '-v']
        start = perf_counter()
        result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
        runs.append({'command': cmd, 'exit_code': result.returncode,
                     'wall_seconds': perf_counter() - start, 'output': result.stdout + result.stderr})
        assert result.returncode == 0, runs[-1]
    publish_once('theory317-tests.json', {'schema': 'Theory317Tests-v1', 'runs': runs, 'automatic_promotions': 0})
    path = 'env-lean/EnvLean/Theory317Kernels.lean'
    if (ROOT / 'theory317-formal.json').exists():
        # Root already compiled this exact source; do not replay as a trust ritual.
        formal = read('theory317-formal.json')
        assert formal['path'] == path and formal['sha256'] == file_sha(ROOT / path)
        assert formal['exit_code'] == 0 and formal['kernel_count'] == 4
        assert len(formal['kernels']) == 4
        assert all('sorryAx' not in kernel['axioms'] for kernel in formal['kernels'])
        print('PASS focused tests; exact root-owned four-kernel receipt reused', flush=True)
        return
    formal = []
    cmd = [str(ROOT / 'lean-env.sh'), 'lake', 'env', 'lean', 'EnvLean/Theory317Kernels.lean']
    start = perf_counter()
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    output = result.stdout + result.stderr
    assert result.returncode == 0 and 'sorryAx' not in output, output
    formal.append({'command': cmd, 'path': path, 'sha256': file_sha(ROOT / path),
                   'exit_code': result.returncode, 'wall_seconds': perf_counter() - start, 'output': output})
    publish_once('theory317-formal.json', {'schema': 'Theory317Formal-v1', 'runs': formal, 'kernel_count': 4,
        'scope': 'split projection, gauge cocycle, Hermitian transport and nonzero-period kernels; not full geometry or analysis',
        'automatic_promotions': 0})
    print('PASS focused tests and four Lean kernels', flush=True)


def cli_cases():
    from theory317_interfaces import SPECS
    from theory317_publish import SPEC
    spec = read(SPEC)
    coordinate = 'coord-t317-integral-period'
    assert any(row[0] == 'integral-period' for row in spec['coordinates'])
    def ex(name, suffix): return str(ROOT / f'search-examples/t317-{name}-{suffix}.json')
    cases = [('info', ['info']),
        ('query', ['query', 'chart overlap period weighted law', '--limit', '2']),
        ('grammar', ['grammar', '--output-sort', 'NativeProjectiveChartTransport', '--limit', '2']),
        ('coordinates', ['coordinates', '--id', coordinate, '--limit', '2']),
        ('chart', ['chart', '--request', str(ROOT / 'search-examples/t317-chart.json')]),
        ('interfaces', ['interfaces', '--output-sort', 'NativeWeightSpectralFamily',
                        '--given', ex('weight-law-spectral-family', 'inputs'), '--limit', '2'])]
    for name, _, _, _ in SPECS:
        cases.append(('native-' + name, ['native', '--request', ex(name, 'request'),
            '--given', ex(name, 'inputs'), '--execute', '--goal', ex(name, 'goal'),
            '--reviewer', 'Theory317 main', '--evidence', 'reviewed literal receiver; negative flags retained',
            '--checker-budget', '1']))
    return cases


def cli(names=None):
    base = [sys.executable, str(ROOT / 'apoly/atlas_search.py'), '--config', str(ROOT / 'theory317-current-config.json')]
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
        publish_once(f'theory317-cli-{name}-v1.json', data)
        print(name, result.returncode, flush=True)
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(run, cases))
    print('PASS', len(cases), 'actual current CLI recipes', flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--tests-formal']: tests_and_formal()
    elif sys.argv[1:] == ['--cli']: cli()
    elif sys.argv[1:2] == ['--cli-only'] and sys.argv[2:]: cli(sys.argv[2:])
    else: tests_and_formal(); cli()
