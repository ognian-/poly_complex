#!/usr/bin/env python3
"""Freeze then run an advisory-only baseline sentinel; never consumes corpus."""
from pathlib import Path
import concurrent.futures
import datetime
import hashlib
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = '2b853d8aef25d522f9d224df51fee018d18729b2'
CLIENTS = ['classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid']
QUERIES = {
    'classical-hodge': 'Chow rational algebraic cycle filtered period comparison',
    'categorical-kahler': 'off diagonal response native geometric arrow nonlinear moment same carrier',
    'discrete-lie': 'equivariant chain building apartment measurable boundary rigidity action',
    'condensed-perfectoid': 'finite free condensed solid base change completed tensor limit perfectoid descent',
    'orthogonal-jones': 'Jones index conditional expectation basic construction relative commutant',
    'orthogonal-path-integral': 'path integral reflection positivity Wick probability reconstruction',
}

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def write(rel, data):
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')

def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha(raw))

def freeze():
    assert not (OUT / 'baseline-pins-v1.json').exists(), 'Freeze is append-only'
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    assert head == BASELINE
    cfg = json.loads((ROOT / 'search-current.json').read_text())
    paths = ['AGENTS.md', 'benchmark-halo-protocol.md', 'research-continuity-protocol.md',
             'search-current.json', 'search-manual.md', 'theory414-search-current-v1.json',
             'theory414-search-manual-v1.md', 'benchmark-clients/manifest.json',
             'benchmark-clients/manifest-v31.json', 'apoly/current_atlas_search_389.py',
             'apoly/theory368_search.py', 'apoly/reviewed_frontier_qualified.py',
             'campaign-code/theory361/run-python.sh']
    paths += ['benchmark-clients/' + c + '-v31.json' for c in CLIENTS]
    paths += list(cfg['data'].values())
    paths += [cfg[key]['path'] for key in ['current_written_atlas', 'current_written_grammar', 'current_written_coordinates']]
    paths += [cfg['reviewed_frontier'][key]['path'] for key in ['manifest', 'current_receiver_qualifications']]
    paths += [cfg['checked_source_services']['manifest']['path'], cfg['native_composition_extension']['admission']['path']]
    refs = []
    for path in dict.fromkeys(paths):
        raw = (ROOT / path).read_bytes()
        baseline_raw = subprocess.check_output(['git', 'show', BASELINE + ':' + path], cwd=ROOT)
        assert raw == baseline_raw, 'File differs from baseline: ' + path
        dest = OUT / 'snapshots' / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        refs.append(dict(pin(path), baseline_blob_verified=True, snapshot=str(dest.relative_to(ROOT))))
    specs = [json.loads((ROOT / ('benchmark-clients/' + c + '-v31.json')).read_text()) for c in CLIENTS]
    frozen_at = now()
    write('baseline-pins-v1.json', dict(schema='Theory415BlindBaselinePins-v1', baseline_commit=BASELINE,
          frozen_at=frozen_at, standing_clients=CLIENTS, pins=refs, corpus_reads=0,
          automatic_promotions=0, root_adjudicated=False,
          workspace_note='Root recorded clean live-remote equality before Theory415 files. Sentinel sees untracked campaign-code/theory415 only; every consumed baseline pin verified against git show.',
          current_source_backend=cfg['data'], reviewed_frontier=cfg['reviewed_frontier']['manifest'],
          current_written_atlas=cfg['current_written_atlas'], current_written_grammar=cfg['current_written_grammar'],
          blindness=dict(expected_Theory415_conclusions_received=False, successor_scope_read=False,
                         corpus_mirror_read=False, literature_queries_run=False,
                         prior_Theory414_blind_packet_content_read=False,
                         allowed_current_Theory414_manual_read=True)))
    write('questions-and-bounds-v1.json', dict(schema='Theory415BlindQuestionLedger-v1', baseline_commit=BASELINE,
          frozen_at=frozen_at, standing_clients=CLIENTS, corpus_reads=0, automatic_promotions=0,
          root_adjudicated=False, queries=QUERIES, query_limit=4, grammar_limit=16,
          command_timeout_seconds=180, concurrent_commands=2,
          typed_questions=[dict(client=s['client_id'], obligations=s['hard_obligations'],
                                initial_interfaces=s['initial_interfaces'], guards=s['type_guards'],
                                hostile_controls=s['hostile_controls'], forbidden_relaxations=s['forbidden_relaxations']) for s in specs],
          orthogonal_question='Do the frozen reviewed atlas and exact declaration layer expose a guarded historical Jones/conditional-expectation or path-integral receiver route without using corpus suggestions?',
          allowed_followups='At most two typed deep triggers, each requiring a named receiver and actual output/residual match; up to four exact-address retrieval refinements. No unsupported novelty inference.',
          authority_classes=['candidate-advisory', 'retrieved-root-reviewed-record', 'computational-declaration-scan'],
          nonclaims=['No benchmark discharge from retrieval or output-sort declarations.',
                     'No universal impossibility from any bounded miss.',
                     'No new proof from an inherited record.',
                     'No native composition from separately callable checked instances.'],
          reopening_conditions=['A changed exact output declaration or native receiver binding.',
                                'A supplied coefficient/domain-correct missing producer and commuting comparison.',
                                'A changed atlas/grammar or larger explicitly pinned search visibility/budget.']))
    write('freeze-seal-v1.json', dict(schema='Theory415BlindPrequerySeal-v1', sealed_at=now(),
          baseline_commit=BASELINE, automatic_promotions=0, root_adjudicated=False,
          files=[pin(str((OUT / n).relative_to(ROOT))) for n in ['baseline-pins-v1.json','questions-and-bounds-v1.json']]))
    print(json.dumps(dict(status='frozen-before-probes', baseline_commit=BASELINE, files=len(refs), corpus_reads=0)))

def run_one(job):
    name, args = job
    command = ['./campaign-code/theory361/run-python.sh', 'apoly/current_atlas_search_389.py',
               '--config', 'theory414-search-current-v1.json'] + args
    started = now()
    tick = time.monotonic()
    result = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=180)
    for stream, raw in [('stdout', result.stdout), ('stderr', result.stderr)]:
        target = OUT / 'outputs' / (name + '.' + stream + '.txt')
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
    receipt = dict(schema='Theory415BlindCommandReceipt-v1', baseline_commit=BASELINE,
                   command=command, cwd=str(ROOT), started_at=started, ended_at=now(),
                   elapsed_seconds=round(time.monotonic()-tick, 6), exit_code=result.returncode,
                   stdout=pin(str((OUT/'outputs'/(name+'.stdout.txt')).relative_to(ROOT))),
                   stderr=pin(str((OUT/'outputs'/(name+'.stderr.txt')).relative_to(ROOT))),
                   corpus_reads=0, automatic_promotions=0, root_adjudicated=False)
    write('receipts/' + name + '.json', receipt)
    print(json.dumps(dict(name=name, exit_code=result.returncode, seconds=receipt['elapsed_seconds'])), flush=True)
    return receipt

def run():
    assert (OUT / 'freeze-seal-v1.json').exists()
    assert not (OUT / 'commands-v1.json').exists(), 'Do not overwrite command evidence'
    jobs = [('info', ['info'])]
    jobs += [('query-' + name, ['query', query, '--reviewed-only', '--limit', '4']) for name, query in QUERIES.items()]
    for c in CLIENTS:
        spec = json.loads((OUT / 'snapshots' / 'benchmark-clients' / (c + '-v31.json')).read_text())
        jobs += [('grammar-' + o['id'].lower(), ['grammar', '--output-sort', o['expected_type'], '--limit', '16']) for o in spec['hard_obligations']]
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        receipts = list(pool.map(run_one, jobs))
    write('commands-v1.json', dict(schema='Theory415BlindCommandIndex-v1', baseline_commit=BASELINE,
          receipts=receipts, corpus_reads=0, automatic_promotions=0, root_adjudicated=False))

if __name__ == '__main__':
    {'freeze':freeze, 'run':run}[sys.argv[1]]()
