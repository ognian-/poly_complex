#!/usr/bin/env python3
"""Bounded blind Theory431 sentinel; writes only its owned output directory."""
import concurrent.futures
import datetime
import hashlib
import json
import pathlib
import subprocess
import time

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = pathlib.Path(__file__).resolve().parent
CONFIG = 'theory430-search-current-v2.json'

def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + '\n')

def pin(path, copy=False):
    data = (ROOT / path).read_bytes()
    if copy:
        target = OUT / 'snapshots' / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    return dict(path=path, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())

def run(job):
    name, argv = job
    start = time.monotonic()
    p = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=180)
    (OUT / 'runs').mkdir(exist_ok=True)
    (OUT / 'runs' / (name + '.stdout')).write_text(p.stdout)
    (OUT / 'runs' / (name + '.stderr')).write_text(p.stderr)
    result = dict(name=name, argv=argv, cwd=str(ROOT), returncode=p.returncode,
                  elapsed_seconds=round(time.monotonic()-start, 3),
                  stdout=pin(str((OUT/'runs'/(name+'.stdout')).relative_to(ROOT))),
                  stderr=pin(str((OUT/'runs'/(name+'.stderr')).relative_to(ROOT))))
    save(OUT / 'runs' / (name + '.invocation.json'), result)
    print(json.dumps(result), flush=True)
    return result

def main():
    config = json.loads((ROOT / CONFIG).read_text())
    clients = json.loads((ROOT / 'benchmark-clients/manifest.json').read_text())
    paths = [CONFIG, 'theory430-search-manual-v2.md', 'AGENTS.md',
             'benchmark-halo-protocol.md', 'benchmark-clients/manifest.json',
             'theory430-scoped-math-publication-v2.json',
             'atlas-deltas/theory430/reviewed-records-v1.json',
             'atlas-deltas/theory430/grammar.jsonl',
             'apoly/reviewed_frontier_qualified_428.py',
             'apoly/current_atlas_search_qualified_428.py',
             'apoly/checked_source_service_context_429.py']
    paths.extend(c['path'] for c in clients['clients'])
    paths.extend(config['data'].values())
    paths.extend(config[k]['path'] for k in ['current_written_atlas',
        'current_written_grammar', 'current_written_coordinates'])
    paths.extend([config['reviewed_frontier']['manifest']['path'],
        config['reviewed_frontier']['current_receiver_qualifications']['path'],
        config['checked_source_services']['manifest']['path'],
        config['checked_source_services']['admission']['path']])
    baseline = dict(schema='Theory431BlindHaloBaseline-v1',
        frozen_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
        repository_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        first_observed_commit='33bde6c9bb08937089093935f1ba42eae7477ad3',
        status=subprocess.check_output(['git','status','--short'],cwd=ROOT,text=True),
        timing='Installed Theory430v2 mathematical/publication snapshot; Theory430 closure metadata still in progress. No assertion of later clean commit.',
        blind_scope='No Theory431 frontier, expected conclusions, source suggestions, root/role research, or poly-assist corpus read.',
        pins=[pin(p, copy=(p in paths[:16] or p.startswith('benchmark-clients/'))) for p in dict.fromkeys(paths)],
        automatic_promotions=0)
    save(OUT/'baseline-v1.json',baseline)
    prefix=['python3','-B','apoly/reviewed_frontier_qualified_428.py','--config',CONFIG]
    jobs=[('info',prefix+['info'])]
    queries = [('hodge','algebraic cycle filtered period'),
               ('kahler','off diagonal nonlinear moment'),
               ('lie','equivariant building measurable boundary'),
               ('condensed','solid perfectoid tensor limit')]
    jobs.extend((name+'-query',prefix+['query',question,'--limit','3']) for name,question in queries)
    jobs.append(('hodge-exact',prefix+['query','t430-root-full-plane-pairing-inverse-and-Haar','--limit','1']))
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        results=list(pool.map(run,jobs))
    save(OUT/'initial-invocations-v1.json',results)

if __name__ == '__main__':
    main()
