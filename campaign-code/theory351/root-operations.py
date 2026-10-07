"""Root-invoked record operations after explicit mathematical adjudication.

This serializer does not decide mathematical authority. Each activation requires
the root-written adjudication, independently frozen PASS and exact source sorts.
Historical files are immutable; only the maintained current pointer/manual move.
"""
import argparse
import ast
from hashlib import sha256
import importlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))


def read(p): return json.loads((ROOT / p).read_text())
def pin(p): return {'path': p, 'sha256': sha256((ROOT / p).read_bytes()).hexdigest()}
def write(p, value):
    raw = (json.dumps(value, sort_keys=True, indent=2) + '\n').encode()
    target = ROOT / p
    assert not target.exists() or target.read_bytes() == raw, 'frozen record ' + p
    target.write_bytes(raw)


def activate(n):
    t = f'theory{n}'
    manifest = read(t + '-runtime-dependencies.json')
    for row in manifest['pins']:
        assert pin(row['path']) == row, row['path']
    review = read(t + '-independent-review.json')
    assert str(review.get('status', '')).startswith('PASS') and review['automatic_promotions'] == 0
    spec = read(t + '-publication-spec.json')
    assert spec['main_review'] == pin(t + '-main-integration.md')
    service_path = 'apoly/' + t + '_services.py'
    assert pin(service_path) == manifest['reviewed_unactivated_service']
    source = (ROOT / service_path).read_text()
    assigns = [node for node in ast.parse(source).body if isinstance(node, ast.Assign)
               and any(isinstance(x, ast.Name) and x.id == 'DEPENDENCY_SHA' for x in node.targets)]
    assert len(assigns) == 1 and assigns[0].value.value == 'PENDING'
    for schema in spec['schemas']:
        assert schema['executor'] and len(schema['inputs']) == 1
    old = "\nDEPENDENCY_SHA = 'PENDING'\n"
    assert source.count(old) == 1
    h = pin(t + '-runtime-dependencies.json')['sha256']
    (ROOT / service_path).write_text(source.replace(old, "\nDEPENDENCY_SHA = '" + h + "'\n", 1))
    service = importlib.import_module(t + '_services'); service.verify()
    interfaces = importlib.import_module(t + '_interfaces')
    declarations = interfaces.SPECS
    for schema in spec['schemas']:
        matches = [r for r in declarations if r[0] == schema['executor']]
        assert len(matches) == 1 and [matches[0][1]] == schema['inputs'] and matches[0][2] == schema['output']
    write(t + '-runtime-activation.json', {
        'schema': f'Theory{n}RootRuntimeActivation-v1', 'automatic_promotions': 0,
        'decision': 'explicit root activation after frozen independent PASS and literal sort checks',
        'change': 'sole assignment PENDING to reviewed digest; remaining bytes identical',
        'pins_rehashed': len(manifest['pins']),
        'reviewed_unactivated_service': manifest['reviewed_unactivated_service'],
        'activated_service': pin(service_path), 'runtime_manifest': pin(t + '-runtime-dependencies.json'),
        'mathematical_review': pin(t + '-independent-review.json'), 'producer': pin(str(Path(__file__).relative_to(ROOT)))})


def current(n):
    t = f'theory{n}'; spec = read(t + '-publication-spec.json'); pub = read(t + '-publication.json')
    probes = read(t + '-native-probes.json')
    config = read(t + '-baseline-search-current.json')
    config.update(backend=t + '_live_search_current', entrypoint='apoly/' + t + '_search.py',
                  data=pub['current'], status=spec['title'] + '; scoped native constructions; all15standing gates open')
    (ROOT / 'search-current.json').write_text(json.dumps(config, sort_keys=True, indent=2) + '\n')
    write(t + '-search-current.json', config)
    table = '\n'.join('| ' + s['executor'] + ' | ' + s['inputs'][0] + ' | ' + s['output'] + ' |'
                      for s in spec['schemas'])
    examples = '\n'.join('`search-examples/t' + str(n) + '-' + r['family'] + '-' + r['mode'] + '-{inputs,request,goal}.json`'
                         for r in probes['executions'])
    guards = '\n'.join('- ' + g for g in spec['guards'])
    header = f'''# Search operator manual

Current native extension: **Theory{n}**. Entrypoint `apoly/{t}_search.py`;
versioned configuration `{t}-search-current.json`, active pointer `search-current.json`.
Inventory:{probes['rules']}rules,{probes['interfaces']}interfaces,
{pub['grammar_total']}declarations and{pub['coordinate_total']}coordinates.

| Interface | Input sort | Output sort |
|---|---|---|
{table}

The reviewed scope and full derivations are in [{t}-main-integration.md]({t}-main-integration.md).
Execution requires supplied literal operands and retains these receiver guards:

{guards}

Actual tested example triples:

{examples}

Use the read-only installed Python/SymPy loader for this backend:

```bash
search{n}_repo=/home/ogi-agent/github/poly_complex
search{n}_loader=/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2
search{n}_libs=/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu:/home/ogi-agent/.local/sage-10.9/lib
search{n}_python=/home/ogi-agent/.local/sage-10.9/bin/python
search{n}() {{
  PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$search{n}_repo/apoly:$search{n}_repo/tests" \\
    "$search{n}_loader" --library-path "$search{n}_libs" "$search{n}_python" \\
    "$search{n}_repo/apoly/{t}_search.py" "$@"
}}
search{n} info
search{n} query "{spec['title']}" --limit 2
search{n} grammar --output-sort {spec['schemas'][-1]['output']} --limit 2
search{n} coordinates --id coord-t{n}-{spec['coordinates'][0]['slug']} --limit 2
search{n} --config "$search{n}_repo/{t}-search-current.json" info
```

The exact native/discovery/planning command arguments and outputs are frozen in
`{t}-search-recipes.json`; each native example uses explicit `--request`,
`--given`, `--execute`, `--goal`, reviewer/evidence and checker-budget1.
Caches are disposable derived data under `/tmp/poly-complex-theory{n}/atlas-v2`.
Historical versions and their original scopes follow with their frozen recipes.

'''
    historical = (ROOT / (t + '-baseline-search-manual.md')).read_text()
    manual = header + historical
    (ROOT / 'search-manual.md').write_text(manual)
    target = ROOT / (t + '-search-manual.md')
    assert not target.exists() or target.read_text() == manual
    target.write_text(manual)


def checkpoint(n, mathematics, publication, message):
    t = f'theory{n}'; spec = read(t + '-publication-spec.json')
    validation = read(t + '-validation.json'); assert validation['status'] == 'PASS'
    for h in (mathematics, publication):
        subprocess.check_call(['git', 'merge-base', '--is-ancestor', h, 'HEAD'], cwd=ROOT)
    write(t + '-checkpoint.json', {
        'schema': f'Theory{n}Checkpoint-v1', 'automatic_promotions': 0,
        'campaign_number': n - 349, 'campaigns_requested': 5,
        'status': 'scoped campaign complete after validation', 'baseline_commit': read(t + '-baseline.json')['commit'],
        'phase_commits': [{'phase': 'mathematics', 'commit': mathematics}, {'phase': 'atlas/runtime/search', 'commit': publication}],
        'closure_commit': {'expected_message': message, 'resolution': ['git','log','--diff-filter=A','--format=%H','-1','--',t+'-checkpoint.json'],
                           'reason': 'self-addressed; actual hash pinned by successor baseline and final five-campaign audit'},
        'validation': pin(t + '-validation.json'), 'synthesis': pin(t + '-closure.md'),
        'current_search': pin(t + '-search-current.json'), 'successor': pin('next-campaign-after-' + t + '.md'),
        'work_addresses': {'first': spec['first_work'], 'last': spec['first_work'] + len(spec['works']) - 1},
        'standing_open_gates': 15, 'training_enabled': False,
        'five_campaign_goal': 'active; ' + str(354-n) + ' successor campaigns remain' if n < 354 else 'five scopes complete; final cross-campaign audit pending'})


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('operation', choices=['activate','current','checkpoint']); p.add_argument('theory',type=int)
    p.add_argument('args',nargs='*'); a=p.parse_args()
    if a.operation == 'activate': activate(a.theory)
    elif a.operation == 'current': current(a.theory)
    else: checkpoint(a.theory,*a.args)
