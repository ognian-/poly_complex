#!/usr/bin/env python3
"""Fresh blind benchmark sentinels; advisory only, no native execution."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime, timezone
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASE = '6e04859b0da77072b5a6586200d7df9f1c240467'
CONFIG = 'theory377-search-current-v1.json'
CLI = ['./campaign-code/theory361/run-python.sh', 'apoly/current_atlas_search.py', '--config', CONFIG]
QUESTIONS = {
    'classical-hodge': 'rational Chow cycle class proper flat full target span filtered period same smooth projective carrier',
    'categorical-kahler': 'off diagonal response identity native geometric morphism same carrier natural nonlinear moment comparison',
    'discrete-lie': 'equivariant chain map incidence augmentation measurable boundary apartment overlap opposition lattice field rigidity',
    'condensed-perfectoid': 'finite free condensed comparison solid base change completed tensor infinite limit effective descent perfectoid tower',
}

def utc():
    return datetime.now(timezone.utc).isoformat()

def pin(path):
    path = str(path)
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def save(path, value):
    with (OUT / path).open('x') as stream:
        json.dump(value, stream, sort_keys=True, indent=2)
        stream.write('\n')

def rel(path):
    return str(path.relative_to(ROOT))

def prepare():
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    assert head == BASE, head
    paths = ['AGENTS.md', 'benchmark-halo-protocol.md', 'search-manual.md', 'search-current.json', CONFIG,
             'theory377-search-manual-v1.md', 'theory368-search-manual-v3.md', 'benchmark-clients/manifest.json',
             'benchmark-clients/manifest-v31.json', 'atlas-deltas/theory377/atlas/manifest.json',
             'atlas-deltas/theory377/grammar-manifest.json', 'atlas-deltas/theory377/reviewed-frontier-manifest-v1.json',
             'theory377-coordinate-delta.json', 'atlas-deltas/theory368/atlas/manifest.json',
             'atlas-deltas/theory368/grammar-manifest.json', 'theory368-coordinate-delta.json',
             'theory368-search-data-dependencies-v1.json', 'apoly/current_atlas_search.py',
             'apoly/reviewed_frontier_search.py', 'apoly/theory368_search.py',
             'apoly/theory368_live_search_current.py', 'campaign-code/theory361/run-python.sh',
             'campaign-code/theory358/run-python.sh', rel(OUT / 'run_blind_v1.py')]
    registry = json.loads((ROOT / 'benchmark-clients/manifest.json').read_text())
    config = json.loads((ROOT / CONFIG).read_text())
    paths.extend(config['data'].values())
    clients, probes = [], []
    save('given-empty-v1.json', [])
    for client in registry['clients']:
        spec = json.loads((ROOT / client['path']).read_text())
        paths.append(client['path'])
        clients.append({k: spec[k] for k in ['client_id', 'spec_version', 'digest', 'hard_obligations',
                                           'normalized_residuals', 'type_guards', 'forbidden_relaxations',
                                           'hostile_controls', 'initial_interfaces', 'target_interface']})
        cid = client['client_id']
        probes.append(dict(id=cid + '--written', client_id=cid, mode='reviewed-only',
                           question=QUESTIONS[cid], argv=CLI + ['query', QUESTIONS[cid], '--reviewed-only', '--limit', '4'],
                           hypothesis='A guarded written record may narrow a named residual or identify a literal receiver-valid producer.',
                           falsifier='Changed receiver, missing input, mismatched coefficient or target sort, or merely analogous evidence.'))
        for obligation in spec['hard_obligations']:
            probes.append(dict(id=cid + '--' + obligation['expected_type'], client_id=cid,
                               mode='native-interface-visibility-empty-given', obligation=obligation,
                               public_API='AtlasObjectBoundSearch(given=[],use_catalogue=False,config=data).interfaces(exact_output_sort,16)',
                               equivalent_CLI=CLI + ['interfaces', '--output-sort', obligation['expected_type'], '--given', rel(OUT / 'given-empty-v1.json'), '--limit', '16'],
                               hypothesis='An installed exact-output producer may be visible, subject to declared operands and receiver guards.',
                               falsifier='Absent producer or absent supplied binding; absence is bounded to this installed registry and literal input set.'))
    probes.append(dict(id='current-info', mode='current-version', argv=CLI + ['info']))
    for probe in probes:
        (OUT / probe['id']).mkdir()
    (OUT / 'native-batch').mkdir()
    save('question-manifest-v1.json', dict(
        schema='Theory378BlindQuestions-v1', frozen_utc=utc(), baseline_commit=head,
        role='fresh blind sentinel and skeptical receiver reviewer',
        blindness='Only standing specifications, current operational docs/config/code, and prior blind runner invocation mechanics read. No Theory378 plans, discussion supplements, eventual conclusions, corpus papers or literature suggestions read.',
        source_pins=[pin(p) for p in dict.fromkeys(paths)], clients=clients, probes=probes,
        native_batch_argv=['./campaign-code/theory361/run-python.sh', rel(OUT / 'run_blind_v1.py'), 'native'],
        bounds=dict(reviewed_queries=4, reviewed_display_limit=4, native_interface_queries=15,
                    native_display_limit=16, native_given=[], catalogue=False, native_checker_budget=0,
                    native_execution_requested=False, native_route_depth=None, subprocess_timeout_seconds=180,
                    native_batch_timeout_seconds=300, native_owners=1),
        hypotheses_are_advisory=True,
        nonclaims=['No native path synthesis or checker execution occurs.',
                   'Written/source-scoped retrieval does not supply a native operand or constructor.',
                   'An empty selector result is not mathematical impossibility; a timeout is unknown.',
                   'No campaign-conditioned effect or source theorem is inferred from this blind baseline.'],
        automatic_promotions=0))
    save('question-proposal-seal-v1.json', dict(schema='Theory378BlindQuestionSeal-v1', sealed_utc=utc(),
        question_manifest=pin(rel(OUT / 'question-manifest-v1.json')), automatic_promotions=0))
    print(json.dumps(pin(rel(OUT / 'question-proposal-seal-v1.json'))))

def written():
    plan = json.loads((OUT / 'question-manifest-v1.json').read_text())
    assert all(pin(p['path']) == p for p in plan['source_pins'])
    receipts = []
    for probe in plan['probes']:
        if 'argv' not in probe:
            continue
        started, clock = utc(), time.monotonic()
        try:
            run = subprocess.run(probe['argv'], cwd=ROOT, capture_output=True, timeout=180)
            status, output, error = run.returncode, run.stdout, run.stderr
        except subprocess.TimeoutExpired as exc:
            status, output, error = 124, exc.stdout or b'', exc.stderr or b''
        (OUT / probe['id'] / 'stdout.json').write_bytes(output)
        (OUT / probe['id'] / 'stderr.txt').write_bytes(error)
        receipt = dict(id=probe['id'], argv=probe['argv'], started_utc=started, completed_utc=utc(),
                       elapsed_seconds=time.monotonic()-clock, returncode=status,
                       stdout=pin(rel(OUT / probe['id'] / 'stdout.json')),
                       stderr=pin(rel(OUT / probe['id'] / 'stderr.txt')))
        save(probe['id'] + '/receipt-v1.json', receipt)
        receipts.append(receipt)
    save('written-execution-v1.json', dict(schema='Theory378BlindWrittenExecution-v1',
        completed_utc=utc(), runs=receipts, automatic_promotions=0))
    print(json.dumps(dict(runs=len(receipts), returncodes=[r['returncode'] for r in receipts])))

def native():
    import theory368_search as api
    plan = json.loads((OUT / 'question-manifest-v1.json').read_text())
    assert all(pin(p['path']) == p for p in plan['source_pins'])
    config, ref = api.load_config(CONFIG)
    started, clock, owner, receipts = utc(), time.monotonic(), None, []
    try:
        owner = api.load_backend(config).AtlasObjectBoundSearch(given=[], use_catalogue=False, config=config['data'])
        for probe in plan['probes']:
            if probe['mode'] != 'native-interface-visibility-empty-given':
                continue
            beginning, per_clock = utc(), time.monotonic()
            try:
                result = owner.interfaces(probe['obligation']['expected_type'], 16)
                result = api.attach_declaration_cautions(result, SimpleNamespace(command='interfaces'), config)
                status = 'completed'
                save(probe['id'] + '/stdout.json', result)
            except Exception as exc:
                status = 'unknown-runtime-rejection'
                save(probe['id'] + '/stdout.json', dict(exception=type(exc).__name__, error=str(exc)))
            receipt = dict(id=probe['id'], started_utc=beginning, completed_utc=utc(),
                           elapsed_seconds=time.monotonic()-per_clock, status=status,
                           public_API=probe['public_API'], equivalent_CLI=probe['equivalent_CLI'],
                           actual_batch_argv=plan['native_batch_argv'],
                           stdout=pin(rel(OUT / probe['id'] / 'stdout.json')), automatic_promotions=0)
            save(probe['id'] + '/receipt-v1.json', receipt)
            receipts.append(receipt)
        owner.verify()
    finally:
        if owner is not None:
            owner.close()
    pins_after = [pin(p['path']) for p in plan['source_pins']]
    save('native-batch/execution-v1.json', dict(schema='Theory378BlindNativeInterfaceExecution-v1',
        started_utc=started, completed_utc=utc(), elapsed_seconds=time.monotonic()-clock,
        argv=plan['native_batch_argv'], backend=config['backend'], configuration=ref,
        public_API='AtlasObjectBoundSearch.interfaces', given=[], catalogue=False,
        native_checker_calls=0, native_execution_requested=False, owner_closed=True, runs=receipts,
        pins_after=pins_after, pins_unchanged=pins_after==plan['source_pins'], automatic_promotions=0))
    print(json.dumps(dict(runs=len(receipts), elapsed_seconds=time.monotonic()-clock,
                         owner_closed=True, pins_unchanged=pins_after==plan['source_pins'])))

if __name__ == '__main__':
    {'prepare': prepare, 'written': written, 'native': native}[sys.argv[1]]()
