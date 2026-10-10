#!/usr/bin/env python3
"""Freeze and execute four blind written sentinels; no Source construction."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def utc():
    return datetime.now(timezone.utc).isoformat()


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def write(path, value):
    path.write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + '\n')


def main():
    if (OUT / 'question-manifest-v1.json').exists():
        raise RuntimeError('Frozen v1 already exists; do not overwrite evidence')
    baseline = json.loads((ROOT / 'theory375-baseline.json').read_text())
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    if head != baseline['repository_commit']:
        raise RuntimeError('Commit differs from blind baseline')
    paths = ['theory375-baseline.json', 'AGENTS.md', 'benchmark-halo-protocol.md',
             'search-current.json', 'theory374-search-current-v1.json',
             'theory374-search-manual-v1.md', 'benchmark-clients/manifest-v31.json',
             'apoly/current_atlas_search.py', 'apoly/reviewed_frontier_search.py',
             'apoly/theory368_search.py', 'campaign-code/theory361/run-python.sh',
             'campaign-code/theory358/run-python.sh',
             baseline['written_atlas']['path'], baseline['written_grammar']['path'],
             baseline['reviewed_library']['path']]
    clients = ['classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid']
    tails = {
        'classical-hodge': 'rational Hodge Chow cycle algebraic filtered period smooth projective coefficients',
        'categorical-kahler': 'off diagonal response nonlinear moment native geometric same carrier naturality',
        'discrete-lie': 'equivariant lattice action building boundary apartment panels stabilizers rigidity',
        'condensed-perfectoid': 'finite free condensed solid completed tensor limit perfectoid tower effective descent',
    }
    questions = []
    for client in clients:
        path = 'benchmark-clients/' + client + '-v31.json'
        paths.append(path)
        spec = json.loads((ROOT / path).read_text())
        types = spec['initial_interfaces'] + [o['expected_type'] for o in spec['hard_obligations']]
        question = ' '.join(types + [spec['target_interface'], tails[client]])
        args = ['./campaign-code/theory361/run-python.sh', 'apoly/current_atlas_search.py',
                '--config', 'search-current.json', 'query', question,
                '--reviewed-only', '--limit', '4']
        questions.append(dict(client_id=client, client_spec_pin=pin(path),
                              source_operand_types=spec['initial_interfaces'],
                              requested_target_type=spec['target_interface'],
                              hard_obligations=spec['hard_obligations'],
                              receiver_guards=spec['type_guards'],
                              question=question, argv=args, display_limit=4,
                              rationale='Independently derived from this client spec hard operands and receiver guards; no campaign frontier or corpus supplied.',
                              supplied_literal_native_inputs=[],
                              native_input_absence='The specification declares interface types but supplies no named literal receiver objects, algebraic variety/cycles, categorical carrier/arrows, lattice/building action, or solid ring/perfectoid tower.'))
    pins = [pin(p) for p in paths]
    frozen = dict(schema='Theory375BlindQuestions-v1', frozen_utc=utc(),
                  campaign='Theory375', repository_commit=head, pins=pins,
                  questions=questions, automatic_promotions=0,
                  blind_exposure='Only baseline, standing v31 specs, operating protocol and current callable recipe/code; no campaign scope, delta, other packets or corpus.',
                  mode='written-reviewed-only', budget={'queries':4,'display_limit_per_query':4,'Source_boots':0,'native_checker_calls':0},
                  nonclaims=['Retrieval is not typed construction, native guard execution, proof, promotion or global impossibility.',
                             'Literal token rank is advisory and carries no receiver binding.',
                             'No benchmark gate closes without independent receiver-local discharge evidence.'])
    write(OUT / 'question-manifest-v1.json', frozen)
    def run(q):
        start = utc()
        then = time.monotonic()
        result = subprocess.run(q['argv'], cwd=ROOT, text=True, capture_output=True)
        end = utc()
        prefix = OUT / q['client_id']
        (prefix.with_name(prefix.name + '-stdout-v1.json')).write_text(result.stdout)
        (prefix.with_name(prefix.name + '-stderr-v1.txt')).write_text(result.stderr)
        response = json.loads(result.stdout) if result.returncode == 0 else None
        actual = (response or {}).get('result', {}).get('reviewed_frontier', {})
        receipt = dict(schema='Theory375BlindActualRun-v1', client_id=q['client_id'],
                       start_utc=start, end_utc=end, elapsed_seconds=time.monotonic()-then,
                       returncode=result.returncode, argv=q['argv'],
                       stdout=pin(str(prefix.with_name(prefix.name + '-stdout-v1.json').relative_to(ROOT))),
                       stderr=pin(str(prefix.with_name(prefix.name + '-stderr-v1.txt').relative_to(ROOT))),
                       library_records=actual.get('library_records'),
                       eligible_records=actual.get('eligible_records'),
                       displayed_ids=[m['id'] for m in actual.get('matches',[])],
                       Source_instances=actual.get('Source_instances'),
                       native_checker_calls=actual.get('native_checker_calls'),
                       native_input_inferred=actual.get('native_input_inferred'),
                       receiver_scope_binding=actual.get('receiver_scope_binding'),
                       automatic_promotions=actual.get('automatic_promotions'),
                       atlas_mutations=actual.get('atlas_mutations'))
        write(prefix.with_name(prefix.name + '-run-v1.json'), receipt)
        return receipt
    with ThreadPoolExecutor(max_workers=4) as pool:
        runs = list(pool.map(run, questions))
    after = [pin(p) for p in paths]
    if after != pins:
        raise RuntimeError('Pinned dependencies changed during sentinel')
    write(OUT / 'execution-manifest-v1.json', dict(schema='Theory375BlindExecution-v1',
          completed_utc=utc(), question_manifest=pin(str((OUT/'question-manifest-v1.json').relative_to(ROOT))),
          runs=runs, pinned_dependencies_unchanged=True, pins_after=after,
          Source_boots=sum(r['Source_instances'] or 0 for r in runs),
          native_checker_calls=sum(r['native_checker_calls'] or 0 for r in runs),
          successful_runs=sum(r['returncode']==0 for r in runs), automatic_promotions=0))
    print(json.dumps({'successful_runs':sum(r['returncode']==0 for r in runs), 'runs':runs},indent=2))


if __name__ == '__main__':
    main()
