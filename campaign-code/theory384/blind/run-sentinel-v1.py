#!/usr/bin/env python3
"""Fresh blind four-client retrieval; writes only this packet directory."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = '918eebaeb7f1dac3f7d63c2eb8b85b85b600ddef'
CONFIG = 'theory383-search-current-v1.json'
CLIENTS = ['classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid']

def now():
    return datetime.now(timezone.utc).isoformat()

def write(name, value):
    (OUT / name).write_text(json.dumps(value, sort_keys=True, indent=2) + '\n')

def pin(path):
    path = Path(path)
    raw = (ROOT / path).read_bytes()
    return dict(path=str(path), bytes=len(raw), sha256=sha256(raw).hexdigest())

def verify(ref):
    assert pin(ref['path']) == ref, ref['path']

def main():
    assert not (OUT / 'prospective-questions-v1.json').exists(), 'Append-only packet already started'
    config = json.loads((ROOT / CONFIG).read_text())
    manifest = json.loads((ROOT / 'benchmark-clients/manifest.json').read_text())
    specs = {c: json.loads((ROOT / f'benchmark-clients/{c}-v31.json').read_text()) for c in CLIENTS}
    questions = {
        'classical-hodge': 'CycleClassMap AlgebraicCycleFamily FilteredPeriodComparison rational Chow cycle algebraicity effectivity',
        'categorical-kahler': 'OffDiagonalResponse GeometricMorphism SameObjectComparison NonlinearMomentCorrespondence off diagonal response native naturality',
        'discrete-lie': 'EquivariantChainMap MeasurableBoundaryMap GlobalBuildingMorphism RigidityRealization equivariant building lattice action',
        'condensed-perfectoid': 'FiniteFreeCondensedComparison SolidBaseChange TensorLimitExchange PerfectoidRealization completed tensor inverse limit descent'
    }
    initial = ['AGENTS.md', 'benchmark-halo-protocol.md', CONFIG, 'theory383-search-manual-v1.md',
               'benchmark-clients/manifest.json', 'theory227-halo-registry.json',
               'apoly/current_atlas_search.py', 'apoly/reviewed_frontier_search.py', 'apoly/theory368_search.py',
               'apoly/theory368_live_search_current.py', 'campaign-code/theory361/run-python.sh',
               'campaign-code/theory358/run-python.sh', *config['data'].values(),
               *[f'benchmark-clients/{c}-v31.json' for c in CLIENTS]]
    pins = {p: pin(p) for p in initial}
    for key in ['current_written_atlas', 'current_written_grammar', 'current_written_coordinates', 'data_dependency']:
        ref = config[key]
        verify(ref)
        pins[ref['path']] = ref
    for ref in [config['reviewed_frontier']['manifest'], config['checked_source_services']['manifest'],
                config['checked_source_services']['dispatcher'], *config['reviewed_frontier']['operator_dependencies']]:
        verify(ref)
        pins[ref['path']] = ref
    # Inspect only evidence-pin structure before query; no mathematical record text is exposed.
    reviewed = json.loads((ROOT / config['reviewed_frontier']['manifest']['path']).read_text())
    for library in reviewed['libraries']:
        for key in ['admission', 'records']:
            ref = library[key]
            verify(ref)
            pins[ref['path']] = ref
        records = json.loads((ROOT / library['records']['path']).read_text())
        for row in records['records']:
            for ref in row['evidence']:
                verify(ref)
                pins[ref['path']] = ref
    for client in manifest['clients']:
        assert specs[client['client_id']]['digest'] == client['digest']
    write('input-pins-v1.json', dict(schema='Theory384BlindInputPins-v1',
          repository_commit=BASELINE, repository_commit_authority='assigned verified baseline; this agent runs no Git commands',
          frozen_at_utc=now(), configuration=pin(CONFIG), pins=sorted(pins.values(), key=lambda p:p['path']),
          reviewed_evidence_handling='Transitive bytes hashed for pin validation only before queries; no corpus sources opened for reading.',
          automatic_promotions=0))
    plan = dict(schema='Theory384BlindProspectiveQuestions-v1', frozen_at_utc=now(),
        repository_commit=BASELINE, input_pins=pin(OUT.relative_to(ROOT) / 'input-pins-v1.json'),
        conditioned_exposure=False, literature_exposure=False, display_limit=4, query_count=4,
        native_Source_instances=0, native_payload_executions=0, automatic_promotions=0,
        questions=[dict(client_id=c, question=questions[c],
          prequery_question='Does bounded reviewed retrieval expose a receiver-correct producer for one of the standing named output types?',
          proposal='Retrieve literal target types and stress-test terms; compare returned guard and residual statements to the unchanged client spec.',
          expected_type=[o['expected_type'] for o in specs[c]['hard_obligations']],
          falsifiers=specs[c]['hostile_controls'], guards=specs[c]['type_guards'],
          rejection_policy='A retrieved written entry is not native execution, and display absence proves no mathematical absence.') for c in CLIENTS])
    write('prospective-questions-v1.json', plan)
    frozen_plan = pin(OUT.relative_to(ROOT) / 'prospective-questions-v1.json')
    actual = []
    for c in CLIENTS:
        cmd = ['./campaign-code/theory361/run-python.sh', 'apoly/current_atlas_search.py', '--config', CONFIG,
               'query', questions[c], '--reviewed-only', '--limit', '4']
        started = now()
        t = time.monotonic()
        result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, timeout=60)
        elapsed = time.monotonic()-t
        (OUT / f'{c}-query-v1.json').write_text(result.stdout)
        (OUT / f'{c}-stderr-v1.txt').write_text(result.stderr)
        actual.append(dict(client_id=c, command=cmd, cwd=str(ROOT), started_at_utc=started,
            elapsed_seconds=elapsed, exit_code=result.returncode,
            stdout=pin(OUT.relative_to(ROOT) / f'{c}-query-v1.json'),
            stderr=pin(OUT.relative_to(ROOT) / f'{c}-stderr-v1.txt')))
        assert result.returncode == 0, result.stderr
        r = json.loads(result.stdout)['result']['reviewed_frontier']
        assert r['native_checker_calls'] == r['Source_instances'] == r['automatic_promotions'] == 0
        print(c, r['library_records'], r['eligible_records'], [m['id'] for m in r['matches']], flush=True)
    verify(frozen_plan)
    write('actual-queries-v1.json', dict(schema='Theory384BlindActualQueries-v1',
          prospective_pin=frozen_plan, prospective_before_queries=True, queries=actual, automatic_promotions=0))
    for ref in pins.values():
        verify(ref)

if __name__ == '__main__':
    main()
