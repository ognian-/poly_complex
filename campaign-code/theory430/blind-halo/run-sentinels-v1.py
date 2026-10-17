#!/usr/bin/env python3
"""Bounded blind reviewed-metadata probes; no native execution or promotion."""
from pathlib import Path
import datetime
import hashlib
import json
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
from reviewed_frontier_qualified_428 import QualifiedReviewedFrontier


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + '\n')


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def main():
    start = time.monotonic()
    config_path = 'theory429-search-current-v1.json'
    config = json.loads((ROOT / config_path).read_text())
    manifest = json.loads((ROOT / 'benchmark-clients/manifest.json').read_text())
    paths = ['AGENTS.md', 'benchmark-halo-protocol.md', config_path,
             'theory429-scoped-math-publication-v1.json',
             'theory429-search-manual-v1.md', 'search-manual.md',
             'benchmark-clients/manifest.json',
             'atlas-deltas/theory429/atlas/manifest.json',
             'atlas-deltas/theory429/grammar-manifest.json',
             'atlas-deltas/theory429/reviewed-records-v1.json',
             'apoly/reviewed_frontier_qualified_428.py',
             'campaign-code/theory430/blind-halo/run-sentinels-v1.py']
    paths += [r['path'] for r in manifest['clients']]
    for path in paths:
        target = OUT / 'snapshots' / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, target)
    pinned = [pin(p) for p in paths]
    write(OUT / 'frozen-input-manifest-v1.json', dict(
        schema='Theory430BlindHaloInputFreeze-v1',
        frozen_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        repository_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        scope='Theory430 preparation only; Theory429 mathematical publication is installed, canonical closure pending',
        forbidden_context_not_read=['next-campaign-after-theory429-v1.md', 'Theory430 plans', 'root successor priorities', 'literature suggestions'],
        automatic_promotions=0, inputs=pinned))
    queries = [
        ('hodge-exact', 'classical-hodge', 't429-geometry-octic', 1),
        ('hodge-search', 'classical-hodge', 'CycleClassMap FilteredPeriodComparison AlgebraicCycleFamily', 2),
        ('kahler-exact', 'categorical-kahler', 't429-geometry-moment-homotopy', 1),
        ('kahler-search', 'categorical-kahler', 'OffDiagonalResponse GeometricMorphism NonlinearMomentCorrespondence', 2),
        ('lie-exact', 'discrete-lie', 't429-integral-boundary', 1),
        ('lie-search', 'discrete-lie', 'MeasurableBoundaryMap GlobalBuildingMorphism EquivariantChainMap', 2),
        ('condensed-search', 'condensed-perfectoid', 'FiniteFreeCondensedComparison SolidBaseChange TensorLimitExchange PerfectoidRealization', 2),
        ('condensed-text', 'condensed-perfectoid', 'nonsplit v cover effective solid descent completed tensor perfectoid tower', 2),
    ]
    owner = QualifiedReviewedFrontier(config, root=ROOT)
    try:
        dependency_pins = sorted(owner._pins + [owner._manifest_ref], key=lambda p:p['path'])
        write(OUT / 'backend-verified-dependencies-v1.json', dict(
            schema='Theory430BlindHaloBackendDependencies-v1',
            inputs=dependency_pins, authority='Owner verified byte sizes and SHA256 before and after every query; input files remain in repository.'))
        rows = []
        for name, client, query, limit in queries:
            begin = time.monotonic()
            result = owner.query(query, limit)
            write(OUT / 'results' / (name + '.json'), result)
            row = dict(name=name, client=client, query=query, limit=limit,
                       actual_call='QualifiedReviewedFrontier(config, root=ROOT).query(query, limit)',
                       equivalent_cli=['python3', '-B', 'apoly/reviewed_frontier_qualified_428.py', '--config', config_path, 'query', query, '--limit', str(limit)],
                       elapsed_seconds=round(time.monotonic()-begin, 3),
                       result_path=str((OUT / 'results' / (name + '.json')).relative_to(ROOT)),
                       eligible_records=result['eligible_records'],
                       displayed_ids=[r['id'] for r in result['matches']],
                       automatic_promotions=result['automatic_promotions'],
                       native_checker_calls=result['native_checker_calls'])
            rows.append(row)
            write(OUT / 'commands-and-results-v1.json', dict(
                schema='Theory430BlindHaloProbeLog-v1',
                actual_command=['python3', '-B', 'campaign-code/theory430/blind-halo/run-sentinels-v1.py'],
                command_status='running', probes=rows))
            print(json.dumps(row), flush=True)
        owner.verify()
        after = [pin(p) for p in paths]
        assert after == pinned
        write(OUT / 'commands-and-results-v1.json', dict(
            schema='Theory430BlindHaloProbeLog-v1',
            actual_command=['python3', '-B', 'campaign-code/theory430/blind-halo/run-sentinels-v1.py'],
            command_status='PASS', probes=rows, pinned_inputs_unchanged=True,
            elapsed_seconds=round(time.monotonic()-start, 3),
            automatic_promotions=0, native_execution=False))
    finally:
        owner.close()


if __name__ == '__main__':
    main()
