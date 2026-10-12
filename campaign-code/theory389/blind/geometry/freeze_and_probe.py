"""Bounded blind geometry sentinel: reviewed retrieval and exact declarations."""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import time

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
BASE = 'c430cd308d4c16f3dad60f241aeed6dc80d646c6'
CONFIG = 'theory388-search-current-v1.json'

def save(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def freeze():
    assert subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip() == BASE
    paths = set(['AGENTS.md','benchmark-halo-protocol.md',CONFIG,
        'theory388-search-manual-v1.md','halo-deltas/theory388/manifest.json',
        'benchmark-clients/manifest.json','benchmark-clients/manifest-v31.json',
        'benchmark-clients/classical-hodge-v31.json','benchmark-clients/categorical-kahler-v31.json',
        'apoly/current_atlas_search_qualified.py','apoly/theory368_search.py',
        'apoly/reviewed_frontier_qualified.py','apoly/checked_source_service_qualified.py',
        'apoly/checked_source_service.py','apoly/theory253_global_index.py',
        'apoly/federated_atlas.py','apoly/mechanism_discovery.py','apoly/persistent_federated_atlas.py',
        'theory344-inherited-declaration-correction.json'])
    c = json.loads((ROOT / CONFIG).read_text())
    refs = [c[k] for k in ['current_written_atlas','current_written_grammar']]
    refs += [c['reviewed_frontier'][k] for k in ['manifest','current_receiver_qualifications']]
    refs += c['reviewed_frontier']['operator_dependencies']
    refs += [c['checked_source_services'][k] for k in ['manifest','admission','dispatcher']]
    cached_pins={}
    def add_refs(node):
        if isinstance(node, dict):
            if all(k in node for k in ['path','sha256','bytes']):
                if node['path'] not in cached_pins:
                    cached_pins[node['path']]=pin(node['path'])
                actual = cached_pins[node['path']]
                assert actual == {k:node[k] for k in actual}, node['path']
                paths.add(node['path'])
            for v in node.values(): add_refs(v)
        elif isinstance(node,list):
            for v in node: add_refs(v)
    add_refs(refs)
    rm=json.loads((ROOT/c['reviewed_frontier']['manifest']['path']).read_text())
    add_refs(rm)
    for lib in rm['libraries']:
        add_refs(json.loads((ROOT/lib['records']['path']).read_text()))
    add_refs(json.loads((ROOT/c['reviewed_frontier']['current_receiver_qualifications']['path']).read_text()))
    sm=json.loads((ROOT/c['checked_source_services']['manifest']['path']).read_text())
    add_refs(sm)
    add_refs(json.loads((ROOT/sm['receiver_qualifications']['path']).read_text()))
    for start in [c['data']['grammar'], c['current_written_grammar']['path']]:
        name=start
        while True:
            paths.add(name)
            d=json.loads((ROOT/name).read_text())
            paths.add(d['delta_path'])
            if 'parent_manifest' not in d:
                paths.add(d['parent']); break
            name=d['parent_manifest']
    files=[pin(p) for p in sorted(paths)]
    save('input-freeze-v1.json',dict(schema='Theory389BlindGeometryInputFreeze-v1',
        timestamp_utc=datetime.now(timezone.utc).isoformat(),repository_commit=BASE,
        configuration=pin(CONFIG),files=files,
        observed_campaign_frontier=False,corpus_read=False,
        clients=['classical-hodge','categorical-kahler'],
        bounds=dict(per_process_wall_seconds=45,per_process_address_space_bytes=1610612736,
            exact_declaration_limit=4,reviewed_retrieval_limit=2,native_Source_initializations=0),
        automatic_promotions=0))
    print(json.dumps({'status':'frozen-before-search','files':len(files),
        'manifest':pin(str((OUT/'input-freeze-v1.json').relative_to(ROOT)))}))

def limits():
    resource.setrlimit(resource.RLIMIT_AS,(1610612736,1610612736))
    resource.setrlimit(resource.RLIMIT_CPU,(40,40))

def run(label, argv):
    start=time.monotonic()
    env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
    try:
        p=subprocess.run(argv,cwd=ROOT,env=env,text=True,capture_output=True,
            timeout=45,preexec_fn=limits)
        row=dict(label=label,argv=argv,returncode=p.returncode,
            stdout=p.stdout,stderr=p.stderr,budget_stop=False)
    except subprocess.TimeoutExpired as e:
        row=dict(label=label,argv=argv,returncode=None,stdout=str(e.stdout or ''),
            stderr=str(e.stderr or ''),budget_stop=True)
    row.update(elapsed_seconds=round(time.monotonic()-start,6),
        timestamp_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0)
    save(label+'-trace-v1.json',row)
    print(json.dumps({k:row[k] for k in ['label','returncode','elapsed_seconds','budget_stop']}),flush=True)
    return row

def probes():
    f=json.loads((OUT/'input-freeze-v1.json').read_text())
    for p in f['files']: assert pin(p['path']) == p, p['path']
    tasks=[]
    for client in f['clients']:
        spec=json.loads((ROOT/f'benchmark-clients/{client}-v31.json').read_text())
        for ob in spec['hard_obligations']:
            tasks.append(('grammar-'+ob['id'].lower(),['python3','apoly/current_atlas_search_qualified.py',
                '--config',CONFIG,'grammar','--output-sort',ob['expected_type'],'--limit','4']))
        query=' '.join(o['expected_type'] for o in spec['hard_obligations'])
        tasks.append(('reviewed-'+client,['python3','apoly/reviewed_frontier_qualified.py',
            '--config',CONFIG,'query',query,'--limit','2']))
    tasks.append(('hostile-implicit-receiver',['python3','apoly/current_atlas_search_qualified.py',
        '--config',CONFIG,'query','GeometricMorphism','--reviewed-only',
        '--receiver-scope','categorical-kahler','--limit','2']))
    # Sequential bounded invocations avoid resource amplification.
    for label,argv in tasks: run(label,argv)
    run('services-hodge',['python3','apoly/checked_source_service_qualified.py',
        '--config',CONFIG,'list','--query','CM11'])
    run('services-kahler',['python3','apoly/checked_source_service_qualified.py',
        '--config',CONFIG,'list','--query','quilt'])
    for p in f['files']: assert pin(p['path']) == p, p['path']

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['freeze','probes'])
    {'freeze':freeze,'probes':probes}[p.parse_args().mode]()
