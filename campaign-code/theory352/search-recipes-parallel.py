"""Test current CLI recipes with two read-only workers after one cache warmup.

Existing shared cache leases support cooperating local processes; all mathematical
publication and activation remains sequential and root-owned. Freeze full argv
and stdout/stderr digests in the original command order.
"""
import argparse
from hashlib import sha256
import importlib
import json
import os
from pathlib import Path
import subprocess
from concurrent.futures import ThreadPoolExecutor
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
LOADER = '/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2'
LIBS = '/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu:/home/ogi-agent/.local/sage-10.9/lib'
PYTHON = '/home/ogi-agent/.local/sage-10.9/bin/python'


def recipes(n, ports):
    tag = f'theory{n}'
    spec = json.loads((ROOT / (tag + '-publication-spec.json')).read_text())
    config = json.loads((ROOT / 'search-current.json').read_text())
    family, _ = ports[-1]
    module = importlib.import_module(tag + '_' + family)
    prefix = f'search-examples/t{n}-{family}-{module.MODES[0]}'
    cmds = [('current-info', ['info']), ('advisory-query', ['query', spec['title'], '--limit', '2']),
            ('declarations', ['grammar', '--output-sort', module.OUTPUT_SORT, '--limit', '2']),
            ('interface-discovery', ['interfaces', '--output-sort', module.OUTPUT_SORT,
               '--given', str(ROOT / (prefix + '-inputs.json')), '--limit', '2']),
            ('coordinate', ['coordinates', '--id', f'coord-t{n}-' + spec['coordinates'][0]['slug'], '--limit', '2'])]
    for fam, _ in ports:
        mod = importlib.import_module(tag + '_' + fam)
        pre = f'search-examples/t{n}-{fam}-{mod.MODES[0]}'
        cmds.append((fam + '-native', ['native', '--request', str(ROOT / (pre + '-request.json')),
            '--given', str(ROOT / (pre + '-inputs.json')), '--execute', '--goal', str(ROOT / (pre + '-goal.json')),
            '--reviewer', f'Theory{n} root', '--evidence', 'actual receiver, written proof and independent reconstruction', '--checker-budget', '1']))
    cmds.append(('planning-only', ['native', '--request', str(ROOT / (prefix + '-request.json')),
                 '--given', str(ROOT / (prefix + '-inputs.json'))]))
    cmds.append(('versioned-info', ['--config', str(ROOT / (tag + '-search-current.json')), 'info']))
    environment = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1',
                   'PYTHONPATH': str(ROOT / 'apoly') + ':' + str(ROOT / 'tests')}
    def execute(command):
        name, args = command
        argv = [LOADER, '--library-path', LIBS, PYTHON, str(ROOT / ('apoly/' + tag + '_search.py')), *args]
        out = subprocess.run(argv, cwd=ROOT, env=environment, capture_output=True, timeout=180)
        assert out.returncode == 0, (name, out.stderr.decode())
        response = json.loads(out.stdout)
        assert response['backend'] == tag + '_live_search_current' and response['data'] == config['data']
        assert response['automatic_promotions'] == 0 and response['atlas_mutated'] is False
        result = response['result']
        summary = {'result_keys': sorted(result), 'backend': response['backend']}
        if name in ('current-info', 'versioned-info'):
            assert result['backend_declared_current'] == config['data']
            summary['backend_declared_current'] = result['backend_declared_current']
        if name in ('declarations', 'coordinate'):
            assert result['matches']; summary['matched_ids'] = [r.get('id') for r in result['matches']]
        if name == 'interface-discovery':
            assert result['matched_interfaces']; summary['matched_interfaces'] = result['matched_interfaces']
        if name.endswith('-native'):
            assert result['envelope']['translation']['status'] == 'bound'
            assert result['result']['status'] in ('constructed', 'obstructed')
            assert result['result']['checker_calls'] == 1
            summary.update(status=result['result']['status'], checker_calls=1)
        if name == 'planning-only':
            assert result['mode'] == 'planning-only' and result['envelope']['translation']['status'] == 'bound'
            summary['mode'] = result['mode']
        row = {'recipe': name, 'argv': argv, 'cwd': str(ROOT), 'exit_code': out.returncode,
            'environment': {k: environment[k] for k in ('PYTHONDONTWRITEBYTECODE', 'PYTHONPATH')},
            'stdout_bytes': len(out.stdout), 'stdout_sha256': sha256(out.stdout).hexdigest(),
            'stderr_bytes': len(out.stderr), 'stderr_sha256': sha256(out.stderr).hexdigest(), 'summary': summary}
        print('PASS recipe ' + name, flush=True)
        return row
    # Warm the shared digest cache once; existing snapshots allow shared leases.
    first = execute(cmds[0])
    with ThreadPoolExecutor(max_workers=2) as pool:
        rows = [first, *pool.map(execute, cmds[1:])]
    pin = lambda p: {'path': p, 'sha256': sha256((ROOT / p).read_bytes()).hexdigest()}
    receipt = {'schema': f'Theory{n}SearchRecipes-v1', 'status': 'PASS', 'automatic_promotions': 0,
        'atlas_mutated': False, 'recipes': rows, 'producer': pin(str(Path(__file__).relative_to(ROOT))),
        'manual': pin('search-manual.md'), 'manual_snapshot': pin(tag + '-search-manual.md'),
        'configuration': pin('search-current.json'), 'configuration_snapshot': pin(tag + '-search-current.json'),
        'authority': 'tested operational entrypoints; retrieval supplies no native input', 'training_enabled': False}
    target = ROOT / (tag + '-search-recipes.json')
    assert not target.exists(), 'refuse frozen recipe replay'
    target.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('theory', type=int); p.add_argument('ports')
    a = p.parse_args(); recipes(a.theory, json.loads(a.ports))
