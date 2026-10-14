"""Bounded blind Theory404 sentinels; writes advisory query receipts only."""
from __future__ import annotations
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
CONFIG = 'theory403-search-current-v1.json'
QUERIES = [
    ('classical-hodge', 'Chow rational algebraic cycle filtered period comparison'),
    ('categorical-kahler', 'off diagonal response same object nonlinear moment geometric arrow'),
    ('discrete-lie', 'equivariant chain map building apartment globalization stabilizer'),
    ('condensed-perfectoid', 'solid completed tensor inverse limit finite free perfectoid comparison'),
]

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def write(p, x):
    p.write_text(json.dumps(x, indent=2, sort_keys=True) + '\n')

def run_query(slug, question):
    command = ['./campaign-code/theory361/run-python.sh',
               'apoly/current_atlas_search_389.py', '--config', CONFIG,
               'query', question, '--reviewed-only', '--limit', '4']
    start = time.monotonic()
    proc = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=90)
    path = OUT / 'queries' / (slug + '-v1.json')
    receipt = dict(schema='Theory404BlindActualQuery-v1', command=command,
                   returncode=proc.returncode, elapsed_seconds=time.monotonic()-start,
                   stdout=json.loads(proc.stdout) if proc.stdout.strip() else None,
                   stderr=proc.stderr, automatic_promotions=0,
                   checker_calls=0, native_execution=False)
    write(path, receipt)
    print(json.dumps({'query': slug, 'returncode': proc.returncode,
                      'receipt_sha256': digest(path)}, sort_keys=True), flush=True)
    return receipt

if __name__ == '__main__':
    if len(sys.argv)>1:
        run_query(sys.argv[1],sys.argv[2])
    else:
        pins = ['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md',
                'search-manual.md', CONFIG, 'theory403-search-manual-v1.md',
                'benchmark-clients/manifest.json','apoly/current_atlas_search_389.py',
                'apoly/reviewed_frontier_qualified.py','apoly/theory368_search.py',
                'campaign-code/theory361/run-python.sh',
                'campaign-code/theory358/run-python.sh']
        manifest=json.loads((ROOT/'benchmark-clients/manifest.json').read_text())
        pins += [r['path'] for r in manifest['clients']]
        config=json.loads((ROOT/CONFIG).read_text())
        pins += list(config['data'].values())
        pins += [config[k]['path'] for k in ['current_written_atlas','current_written_grammar']]
        pins += [config['reviewed_frontier']['manifest']['path'],
                 config['reviewed_frontier']['current_receiver_qualifications']['path']]
        baseline='a422971a8a9454d7eb0282a2e448d67731021dd6'
        pin_rows=[]
        for name in pins:
            current=(ROOT/name).read_bytes()
            historical=subprocess.run(['git','show',baseline+':'+name],cwd=ROOT,capture_output=True,check=True).stdout
            assert current==historical, ('baseline mismatch',name)
            pin_rows.append(dict(path=name,bytes=len(current),sha256=hashlib.sha256(current).hexdigest()))
        write(OUT/'baseline-pins-v1.json',dict(schema='Theory404BlindHaloBaseline-v1',
            repository_commit=baseline, files=pin_rows,
            visibility='stable client specs, baseline current search/manual and retrieved admitted records only',
            forbidden_inputs=['planning/after-theory403','campaign expectations','corpus suggestions','other Theory404 agent packets'],
            queries=[dict(client_id=s,question=q,limit=4) for s,q in QUERIES],
            automatic_promotions=0))
        (OUT/'search-manual-baseline-v1.md').write_bytes((ROOT/'search-manual.md').read_bytes())
        (OUT/'search-current-baseline-v1.json').write_bytes((ROOT/CONFIG).read_bytes())
        for slug, question in QUERIES:
            run_query(slug, question)
