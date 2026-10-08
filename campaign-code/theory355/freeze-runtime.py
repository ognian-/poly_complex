"""Theory355 successor freezer, derived from pinned generic freeze_runtime.py.

Adds official local standard premises and exact owner validation/alias records.
Freezes once after independent/root adjudication; never activates itself.
"""
import argparse
import ast
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def pin(path):
    return {'path': path, 'sha256': sha256((ROOT / path).read_bytes()).hexdigest()}


def freeze(n, families):
    tag = f'theory{n}'
    parent = f'theory{n-1}-runtime-dependencies.json'
    inherited = json.loads((ROOT / parent).read_text())
    pins = {row['path']: row['sha256'] for row in inherited['pins']}
    for path, expected in pins.items():
        assert pin(path)['sha256'] == expected, 'changed inherited dependency ' + path
    pending = 'apoly/' + tag + '_services.py'
    draft = (ROOT / pending).read_text()
    assignments = [node for node in ast.parse(draft).body if isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == 'DEPENDENCY_SHA' for t in node.targets)]
    assert len(assignments) == 1 and isinstance(assignments[0].value, ast.Constant)
    assert assignments[0].value.value == 'PENDING'
    paths = [f'apoly/{tag}_{fam}.py' for fam in families]
    paths += [f'apoly/{tag}_interfaces.py', f'apoly/{tag}_live_search_current.py', f'apoly/{tag}_search.py',
              f'apoly/theory{n-1}_services.py', f'apoly/theory{n-1}_interfaces.py',
              f'apoly/theory{n-1}_live_search_current.py', parent]
    seen = set()
    queue = paths + [pending]
    while queue:
        path = queue.pop()
        if path in seen: continue
        seen.add(path)
        if not path.endswith('.py'): continue
        tree = ast.parse((ROOT / path).read_text())
        for node in ast.walk(tree):
            names = [a.name.split('.')[0] for a in node.names] if isinstance(node, ast.Import) else (
                [node.module.split('.')[0]] if isinstance(node, ast.ImportFrom) and node.module else [])
            for name in names:
                local = 'apoly/' + name + '.py'
                if (ROOT / local).is_file() and local not in seen: queue.append(local)
    paths += [p for p in seen if p != pending]
    paths += [tag + suffix for suffix in ('-baseline.json', '-scope.md', '-blind-halo.json',
        '-source-packet.json', '-source-reading.md', '-main-integration.md', '-independent-review.json',
        '-independent-review.md', '-publication-spec.json', '-publication.json', '-closure.md',
        '-mathematical-tests.json', '-mechanism-contracts.json', '-policy-lane.json',
        '-conditioned-halo.json')]
    paths += [f'halo-deltas/{tag}/manifest.json', f'next-campaign-after-{tag}.md']
    for fam in families:
        paths += [tag + '-' + fam + '.md', tag + '-' + fam + '-evidence.json',
                  f'tests/test_{tag}_{fam}.py']
    # Successor-specific exact inputs supplement the immutable generic freezer.
    assert n == 355 and families == ['geometry', 'entropy']
    paths += ['theory355-entropy.json', 'theory355-entropy-validation.json',
              'theory355-entropy-validation-advisory-v1.json',
              'theory355-entropy-evidence-alias.json', 'theory355-standard-premise-supplement.json',
              'campaign-code/theory355/geometry-validation.json', 'theory355-blind-halo.md']
    paths += [str(p.relative_to(ROOT)) for p in
              (ROOT / 'campaign-code/theory355/primary-sources').iterdir() if p.is_file()]
    # Source provenance remains a live integrity guard, including read-only
    # mirrored paper source/metadata/archive bytes, rather than only packet hashes.
    review = json.loads((ROOT / 'theory355-independent-review.json').read_text())
    assert review['status'] == 'PASS' and review['automatic_promotions'] == 0
    for row in review['pins']:
        assert pin(row['path']) == row, 'changed independently reviewed byte ' + row['path']
        assert row['path'] != pending, 'PENDING service is separately normalized at activation'
        paths.append(row['path'])
    paths += list(json.loads((ROOT / (tag + '-publication.json')).read_text())['current'].values())
    paths += [str(p.relative_to(ROOT)) for p in (ROOT / 'campaign-code/five-after349').glob('*.py')]
    paths += [str(p.relative_to(ROOT)) for p in (ROOT / ('campaign-code/' + tag)).glob('*.py')]
    for path in sorted(set(paths)):
        row = pin(path)
        if path in pins: assert row['sha256'] == pins[path], 'inherited conflict ' + path
        pins[path] = row['sha256']
    manifest = {'schema': f'Theory{n}ReviewedRuntimeDependencies-v1', 'automatic_promotions': 0,
        'pins': [{'path': p, 'sha256': h} for p, h in sorted(pins.items())],
        'previous_runtime_manifest': pin(parent), 'main_review': pin(tag + '-main-integration.md'),
        'independent_review': pin(tag + '-independent-review.json'),
        'reviewed_unactivated_service': pin(pending),
        'allowed_activation': 'root sole PENDING-to-reviewed-digest after independent review and literal output sort adjudication',
        'inherited_corrections': 'forcing-chart rejection and declaration cautions retained',
        'not_a_malicious_code_sandbox': True}
    path = ROOT / (tag + '-runtime-dependencies.json')
    assert not path.exists(), 'refuse frozen dependency replay'
    path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    print('FROZEN pending root activation:', pin(str(path.relative_to(ROOT))), len(pins), 'pins')


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('theory', type=int); p.add_argument('families', nargs='+')
    a = p.parse_args(); freeze(a.theory, a.families)
