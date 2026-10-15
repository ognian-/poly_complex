"""Theory419 source-independent blind sentinels; advisory, never promotion."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import shlex
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
VIEW = ROOT.parent / 'poly_complex-theory419-blind-policy-view-v1'
CONFIG = 'theory418-search-current-v1.json'
WRAPPER = 'apoly/policy_bound_search_417.py'
CLIENTS = ['classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid']
QUERIES = dict(zip(CLIENTS, ['t418-root-octic-77', 't418-geometry-81', 't418-root-marking-83', 't418-integral-history-42']))
SORTS = dict(zip(CLIENTS, ['CycleClassMap', 'SameObjectComparison', 'EquivariantChainMap', 'FiniteFreeCondensedComparison']))

def now():
    return datetime.now(timezone.utc).isoformat()

def write(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')

def pin(path):
    path = Path(path)
    raw = (ROOT / path).read_bytes()
    return dict(path=str(path), bytes=len(raw), sha256=sha256(raw).hexdigest())

def execute(name, argv):
    start = now()
    clock = time.monotonic()
    proc = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True,
                          env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), timeout=240)
    stdout = OUT / 'runs' / (name + '.stdout.json')
    stderr = OUT / 'runs' / (name + '.stderr.txt')
    stdout.write_text(proc.stdout)
    stderr.write_text(proc.stderr)
    receipt = dict(name=name, argv=argv, literal_command=shlex.join(argv), cwd=str(ROOT),
                   started_utc=start, finished_utc=now(), elapsed_seconds=round(time.monotonic()-clock, 3),
                   returncode=proc.returncode, stdout=pin(stdout.relative_to(ROOT)), stderr=pin(stderr.relative_to(ROOT)),
                   automatic_promotions=0)
    write(OUT / 'runs' / (name + '.receipt.json'), receipt)
    print(json.dumps(dict(name=name, returncode=proc.returncode, bytes=len(proc.stdout), elapsed=receipt['elapsed_seconds'])), flush=True)
    return receipt

def main():
    (OUT / 'runs').mkdir(exist_ok=True)
    (OUT / 'snapshots').mkdir(exist_ok=True)
    paths = ['AGENTS.md', 'benchmark-halo-protocol.md', 'search-manual.md', 'search-current.json', CONFIG,
             WRAPPER, 'apoly/current_atlas_search_417.py', 'apoly/theory368_search.py',
             'benchmark-clients/manifest-v31.json', 'atlas-deltas/theory418/atlas/manifest.json',
             'atlas-deltas/theory418/atlas/nodes.jsonl', 'atlas-deltas/theory418/grammar-manifest.json',
             'atlas-deltas/theory418/grammar.jsonl', 'halo-deltas/theory418/manifest.json']
    paths += [f'benchmark-clients/{c}-v31.json' for c in CLIENTS]
    paths += ['campaign-code/theory419/blind-halo/run_blind_v1.py']
    pins = [pin(p) for p in paths]
    for p in ['search-manual.md', 'search-current.json', CONFIG, 'benchmark-clients/manifest-v31.json'] + [f'benchmark-clients/{c}-v31.json' for c in CLIENTS]:
        (OUT / 'snapshots' / p.replace('/', '__')).write_bytes((ROOT / p).read_bytes())
    commands = [('info', ['info'])]
    for c in CLIENTS:
        commands.append((c+'-reviewed', ['query', QUERIES[c], '--reviewed-only', '--limit', '1']))
        commands.append((c+'-grammar', ['grammar', '--output-sort', SORTS[c], '--limit', '4']))
    commands.append(('orthogonal-unbounded-representation', ['query', 't418-analytic-12', '--reviewed-only', '--limit', '1']))
    commands.append(('orthogonal-historical-reopening', ['query', 'nonclosable bounded compression extension', '--reviewed-only', '--limit', '2']))
    ledger = dict(schema='Theory419BlindProspectiveLedger-v1', campaign='Theory419', role='fresh blind four-client sentinel plus historical-reopening skeptic',
                  frozen_utc=now(), baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
                  inputs=pins, clients=CLIENTS, commands=commands, configuration=CONFIG, policy_view=str(VIEW),
                  source_independent=True, literature_consumed=False, theory419_plans_consumed=False,
                  preparation_boundary='Only mechanical hardlink view preparation may see untracked filenames; no419 mathematical content read.',
                  bounds=dict(reviewed_limit_per_client=1, grammar_limit_per_sort=4, orthogonal_limits=[1,2], mathematical_checker_calls=0),
                  non_claims=['No broad gate discharge', 'No theorem from lexical retrieval', 'No global impossibility from absent declarations', 'No replay of historical proofs'],
                  automatic_promotions=0)
    write(OUT / 'prospective-ledger-v1.json', ledger)
    write(OUT / 'prospective-seal-v1.json', dict(schema='Theory419BlindProspectiveSeal-v1', frozen_utc=now(), ledger=pin((OUT/'prospective-ledger-v1.json').relative_to(ROOT)), automatic_promotions=0))
    prepared = execute('prepare', ['python3', '-B', WRAPPER, 'prepare', '--directory', str(VIEW), '--config', CONFIG])
    if prepared['returncode']:
        raise SystemExit('Policy view preparation rejected; inspect saved output.')
    prefix = ['python3','-B',WRAPPER,'run','--directory',str(VIEW),'--']
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(lambda item:execute(item[0],prefix+item[1]), commands))
    write(OUT/'execution-index-v1.json',dict(schema='Theory419BlindExecutionIndex-v1', completed_utc=now(), receipts=[prepared]+results,
          all_passed=all(x['returncode']==0 for x in results), automatic_promotions=0))

if __name__ == '__main__':
    main()
