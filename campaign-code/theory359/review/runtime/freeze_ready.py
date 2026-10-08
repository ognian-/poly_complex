"""Freeze finalized review inputs after an explicit parent-ready message.

This script reads bytes only. It never imports or executes a native backend.
"""
from hashlib import sha256
from pathlib import Path
import argparse,json,subprocess

ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def main():
    p=argparse.ArgumentParser();p.add_argument('--profiles',required=True)
    p.add_argument('--manual',required=True);p.add_argument('--config',default='search-current.json')
    p.add_argument('--parent-ready-message',required=True);p.add_argument('--name',default='ready-freeze.json')
    args=p.parse_args()
    paths=set();pending=[]
    def add(path):
        if path in paths:return
        q=ROOT/path
        if not q.is_file():raise ValueError('missing finalized input: '+path)
        paths.add(path)
        if q.suffix=='.json':pending.append(path)
    for path in [args.profiles,args.manual,args.config,'theory359-runtime-dependencies.json',
                 'adjudication/theory359/manifest.json','adjudication/theory358/manifest.json',
                 'theory359-question-context.json','theory359-commitment-adjudication.json',
                 'theory359-commitment-adjudication-v2.json',
                 'theory359-publication.json','theory359-publication-spec.json',
                 'theory359-addendum-publication.json','theory359-addendum-publication-spec.json',
                 'theory359-search-current.json','theory359-search-manual.md',
                 'campaign-code/theory359/search/query-freeze.json',
                 'campaign-code/theory359/blind/client-slice.json',
                 'campaign-code/theory359/blind/sentinel-results-v2.json',
                 'campaign-code/theory359/blind/blind-packet-v2.json',
                 'campaign-code/theory359/blind/native-inventory.json',
                 'benchmark-clients/manifest-v31.json','campaign-code/theory358/run-python.sh',
                 'apoly/theory324_search.py','apoly/theory261_search.py','apoly/theory269_search.py',
                 'apoly/theory357_mechanisms.py','apoly/theory358_mechanisms.py',
                 'apoly/theory357_policy.py','apoly/autonomous_runtime.py',
                 'AGENTS.md','benchmark-halo-protocol.md','atlas-trajectory-synthesis-protocol.md']:
        add(path)
    for q in sorted((ROOT/'apoly').glob('theory359_*.py')):add(str(q.relative_to(ROOT)))
    for q in sorted(OUT.glob('*.py')):add(str(q.relative_to(ROOT)))
    for c in json.loads((ROOT/'campaign-code/theory359/blind/client-slice.json').read_text()):add(c['spec_path'])
    profiles=json.loads((ROOT/args.profiles).read_text())['profiles']
    if len(profiles)!=13:raise ValueError('finalized thirteen profiles required')
    for row in profiles:
        for key in ('input_path','request_path','goal_path'):add(row[key])
    config=json.loads((ROOT/args.config).read_text())
    if config['backend']!='theory359_live_search_current':raise ValueError('finalized359configuration required')
    for path in config['data'].values():add(path)
    # Follow exact JSON source references without materializing native objects.
    seen=set()
    def references(v):
        if type(v)is dict:
            if set(('path','sha256'))<=v.keys() and type(v['path'])is str and (ROOT/v['path']).is_file():
                add(v['path'])
            for value in v.values():references(value)
        elif type(v)is list:
            for value in v:references(value)
    while pending:
        path=pending.pop()
        if path in seen:continue
        seen.add(path);d=json.loads((ROOT/path).read_text());references(d)
        if type(d)is dict:
            for key in ('parent_manifest','jsonl'):
                value=d.get(key)
                if type(value)is str and (ROOT/value).is_file():add(value)
    pins=[]
    for path in sorted(paths):
        q=ROOT/path;pins.append(dict(path=path,bytes=q.stat().st_size,sha256=sha256(q.read_bytes()).hexdigest()))
    record=dict(schema='Theory359RuntimeReadyInputFreeze-v1',automatic_promotions=0,
        parent_ready_received=True,parent_ready_message=args.parent_ready_message,
        baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        config=args.config,manual=args.manual,profiles=args.profiles,expected_profiles=13,
        expected_new_ports=10,expected_registry_records=59,original_full_questions=63,
        source_reading_scope='current issued advisory federation only; no new corpus ingestion',
        old_positive_constructor_replay=False,write_scope='campaign-code/theory359/review/runtime',pins=pins)
    target=OUT/args.name
    if target.exists():raise ValueError('append-only freeze name required')
    target.write_text(json.dumps(record,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(path=str(target.relative_to(ROOT)),sha256=sha256(target.read_bytes()).hexdigest(),pins=len(pins)),sort_keys=True))

if __name__=='__main__':main()
