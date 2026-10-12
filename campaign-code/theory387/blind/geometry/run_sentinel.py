#!/usr/bin/env python3
"""Blind, read-only Theory386 geometry retrieval; outputs stay in this lane."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASELINE = '41e7f581721a6115b1001485f7c8d9141022e03d'
PYTHON = './campaign-code/theory361/run-python.sh'

def dump(name, value):
    p = OUT / name
    p.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n')
    return {'path': str(p.relative_to(ROOT)), 'sha256': sha256(p.read_bytes()).hexdigest(), 'bytes': p.stat().st_size}

def pin(path):
    p = ROOT / path
    raw = p.read_bytes()
    committed = subprocess.check_output(['git', 'show', BASELINE + ':' + path], cwd=ROOT)
    if raw != committed:
        raise ValueError('Baseline file changed: ' + path)
    return {'path': path, 'sha256': sha256(raw).hexdigest(), 'bytes': len(raw), 'equals_baseline': True}

pins = [pin(p) for p in [
    'AGENTS.md', 'SETUP.md', 'benchmark-halo-protocol.md', 'search-manual.md',
    'search-current.json', 'theory386-search-current-v1.json',
    'benchmark-clients/manifest.json', 'benchmark-clients/classical-hodge-v31.json',
    'benchmark-clients/categorical-kahler-v31.json',
    'halo-deltas/theory386/manifest.json',
    'atlas-deltas/theory386/atlas/manifest.json', 'atlas-deltas/theory386/grammar-manifest.json',
    'atlas-deltas/theory386/reviewed-records-v1.json',
    'atlas-deltas/theory386/reviewed-frontier-manifest-v1.json',
    'apoly/current_atlas_search_qualified.py', 'apoly/reviewed_frontier_qualified.py',
    'apoly/theory368_search.py', 'apoly/policy_bound_search.py',
    'atlas-deltas/theory368/atlas/manifest.json', 'atlas-deltas/theory368/grammar-manifest.json'
]]
config = json.loads((ROOT/'theory386-search-current-v1.json').read_text())
sys.path.insert(0, str(ROOT/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier

questions = [
    ('hodge-general', 'CycleClassMap AlgebraicCycleFamily FilteredPeriodComparison Hodge', 4),
    ('kahler-general', 'OffDiagonalResponse GeometricMorphism SameObjectComparison NonlinearMomentCorrespondence', 4),
    ('cm11-integral', 't386-geometry-cm11-A2-42-integral', 1),
    ('cm11-retraction', 't386-CM11-integral-signed-curve-polarization-retraction', 1),
    ('cm15-parity', 't386-geometry-CM15-reference-parity', 1),
    ('cm19-cover', 't386-geometry-CM19-ample-cover-parity', 1),
    ('brane-injection', 't386-geometry-brane-ambient-injection-fails', 1),
    ('derived-ghost', 't386-geometry-marked-derived-ghost', 1),
    ('flat-rees', 't386-geometry-base-blowup-flat-Rees', 1),
    ('k3-object', 't386-geometry-K3-actual-object-and-component', 1),
    ('ruled-jet', 'ruled third jet', 4),
]
receipts = []
owner = QualifiedReviewedFrontier(config, root=ROOT)
try:
    dump('reviewed-info-v1.json', owner.info())
    for key, question, limit in questions:
        start = time.monotonic()
        result = owner.query(question, limit)
        out = dump('trace-reviewed-' + key + '-v1.json', result)
        receipts.append({'kind': 'qualified-reviewed-retrieval', 'call': 'QualifiedReviewedFrontier.query',
                         'question': question, 'limit': limit, 'elapsed_seconds': time.monotonic()-start,
                         'output': out, 'matches': [m['id'] for m in result['matches']],
                         'eligible_records': result['eligible_records'], 'native_checker_calls': 0})
finally:
    owner.close()

sorts = ['CycleClassMap', 'AlgebraicCycleFamily', 'FilteredPeriodComparison',
         'OffDiagonalResponse', 'GeometricMorphism', 'SameObjectComparison', 'NonlinearMomentCorrespondence']
for sort in sorts:
    cmd = [PYTHON, 'apoly/current_atlas_search_qualified.py', '--config',
           'theory386-search-current-v1.json', 'grammar', '--output-sort', sort, '--limit', '16']
    start = time.monotonic()
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=120)
    result = {'argv': cmd, 'returncode': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr,
              'elapsed_seconds': time.monotonic()-start, 'native_checker_calls': 0}
    if p.returncode == 0:
        result['parsed'] = json.loads(p.stdout)
    output = dump('trace-grammar-' + sort + '-v1.json', result)
    receipts.append({'kind': 'exact-output-sort-grammar-retrieval', 'output_sort': sort,
                     'limit': 16, 'returncode': p.returncode, 'output': output,
                     'matched_before_cap': result.get('parsed', {}).get('result', {}).get('matched_before_cap')})

dump('empty-given-v1.json', [])
for sort in sorts:
    cmd = ['python3', 'apoly/policy_bound_search.py', 'run', '--directory',
           '../.poly-complex-theory386-search-view', '--', 'interfaces',
           '--output-sort', sort, '--given', str(OUT/'empty-given-v1.json'), '--limit', '16']
    start = time.monotonic()
    try:
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=120)
        result = {'argv': cmd, 'returncode': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr,
                  'elapsed_seconds': time.monotonic()-start, 'native_checker_calls': 0}
        if p.returncode == 0:
            result['parsed'] = json.loads(p.stdout)
    except subprocess.TimeoutExpired as error:
        result = {'argv': cmd, 'returncode': None, 'stdout': str(error.stdout or ''),
                  'stderr': str(error.stderr or ''), 'status': 'resource-stop-unexamined',
                  'timeout_seconds': 120, 'native_checker_calls': 0, 'no_path_claim': False}
    output = dump('trace-interface-' + sort + '-v1.json', result)
    receipts.append({'kind': 'native-exact-output-sort-interface-retrieval', 'output_sort': sort,
                     'limit': 16, 'returncode': result['returncode'], 'output': output,
                     'given': [], 'catalogue': False})
    if result.get('status') == 'resource-stop-unexamined':
        break

dump('execution-receipts-v1.json', {'schema': 'Theory387BlindGeometrySearchReceipts-v1',
     'baseline_commit': BASELINE, 'pins': pins, 'traces': receipts,
     'automatic_promotions': 0, 'atlas_mutated': False, 'native_checker_calls': 0,
     'bound': '11 qualified reviewed queries; seven exact output-sort grammar scans; up to seven native interface scans with no supplied objects and catalogue disabled, stopping after the first120-second resource stop; configured Theory368 declaration chain; display limits 1/4/16; no route execution. A later exact ruled-jet query is frozen separately.'})
print(json.dumps({'queries': len(questions), 'grammar_queries': len(sorts), 'outputs': len(receipts),
                  'grammar_results': [{k:r[k] for k in ['output_sort','returncode','matched_before_cap']}
                                      for r in receipts if r['kind'].startswith('exact')]}))
