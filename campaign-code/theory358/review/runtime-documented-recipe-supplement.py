"""Exact maintained manual-v2 read-only query/interface selectors."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def pin(path):
    return {'path': str(path), 'sha256': sha256((ROOT / path).read_bytes()).hexdigest()}


def save(name, value):
    p = OUT / name
    assert not p.exists()
    p.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return pin(p.relative_to(ROOT))


config = json.loads((ROOT / 'search-current.json').read_text())
commands = [
    ('query-context', ['query', 'actual SNC moment period torus', '--limit', '4']),
    ('query-paper-id', ['query', '2610.00335', '--limit', '4']),
    ('grammar-output-sort', ['grammar', '--output-sort', 'ActualSNCTripleTorusConstruction358', '--limit', '2']),
    ('coordinate-debt', ['coordinates', '--id', 'coord-t358a-period-weight-debt', '--limit', '2']),
    ('interfaces-supplied', ['interfaces', '--output-sort', 'ActualSNCTripleTorusConstruction358',
                             '--given', 'search-examples/t358-snc-triple-torus-inputs.json', '--limit', '2']),
    ('current-explicit-config', ['--config', 'theory358-search-current.json', 'info'])]
assert (ROOT / 'search-manual.md').read_bytes() == (ROOT / 'theory358-search-manual-v2.md').read_bytes()
save('runtime-documented-recipe-plan-v2.json', {
    'schema': 'Theory358DocumentedRecipeSupplementFrozenPlan-v2', 'commands': commands,
    'manual': pin('search-manual.md'), 'manual_snapshot': pin('theory358-search-manual-v2.md'),
    'config': pin('search-current.json'), 'script': pin('campaign-code/theory358/review/runtime-documented-recipe-supplement.py'),
    'native_positive_replays': 0, 'automatic_promotions': 0})
loader = [str(Path.home() / '.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2'),
          '--library-path', str(Path.home() / '.local/glibc-runtime/usr/lib/x86_64-linux-gnu')
          + ':' + str(Path.home() / '.local/sage-10.9/lib'), sys.executable]
results = []
for name, command in commands:
    process = subprocess.run(loader + [str(ROOT / config['entrypoint'])] + command,
                             cwd=ROOT, capture_output=True, text=True)
    assert process.returncode == 0, process.stderr[-1500:]
    result = json.loads(process.stdout)
    assert result['automatic_promotions'] == 0 and result['atlas_mutated'] is False
    ref = save('runtime-documented-' + name + '.json', result)
    results.append({'name': name, 'command': command, 'receipt': ref, 'exit_code': 0})
    print(json.dumps({'documented_recipe': name, 'status': 'PASS'}), flush=True)
save('runtime-documented-recipe-supplement-v2.json', {
    'schema': 'Theory358DocumentedRecipeSupplement-v2', 'results': results,
    'native_checker_calls': 0, 'automatic_promotions': 0,
    'other_recipe_receipts': ['runtime-cli-info.json', 'runtime-cli-mechanisms-corrected.json',
                            'runtime-cli-native-planning.json', 'runtime-cli-native-zero-budget.json'],
    'native_execution_boundary': 'The documented native input/request/goal were exercised with zero budget in CLI; their positive checker execution is already among the19 independent API profiles and is not replayed.'})
