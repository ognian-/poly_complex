"""Explicit current-runtime freeze: no recursive historical JSON traversal."""
from hashlib import sha256
from pathlib import Path
import argparse,json,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def main():
    parser=argparse.ArgumentParser();parser.add_argument('--profiles',required=True)
    parser.add_argument('--manual',required=True);parser.add_argument('--config',default='search-current.json')
    parser.add_argument('--parent-ready-message',required=True);parser.add_argument('--name',default='ready-freeze-v2.json')
    parser.add_argument('--adjudication-module',required=True);parser.add_argument('--dependency',action='append',required=True)
    parser.add_argument('--pin',action='append',default=[])
    args=parser.parse_args();paths=set()
    def add(name):
        if not (ROOT/name).is_file():raise ValueError('missing current runtime pin: '+name)
        paths.add(name)
    config=json.loads((ROOT/args.config).read_text());profiles=json.loads((ROOT/args.profiles).read_text())['profiles']
    if len(profiles)!=13:raise ValueError('thirteen finalized literal profiles required')
    fixed=[args.config,args.manual,args.profiles,'apoly/'+config['backend']+'.py','apoly/'+args.adjudication_module+'.py',
        'apoly/theory359_interfaces.py','apoly/theory359_services.py','apoly/theory359_receivers.py',
        'apoly/theory359_binding_search.py',config['entrypoint'],'apoly/theory324_search.py','apoly/theory261_search.py','apoly/theory261_live_search.py',
        'apoly/theory269_search.py','apoly/theory357_policy.py','apoly/autonomous_runtime.py',
        'apoly/theory357_mechanisms.py','apoly/theory358_mechanisms.py','campaign-code/theory358/run-python.sh',
        'adjudication/theory358/manifest.json','campaign-code/theory359/search/query-freeze.json',
        'campaign-code/theory359/blind/client-slice.json','campaign-code/theory359/blind/native-inventory.json',
        'campaign-code/theory359/blind/sentinel-results-v2.json','campaign-code/theory359/blind/blind-packet-v2.json',
        'benchmark-clients/manifest-v31.json','AGENTS.md','benchmark-halo-protocol.md','atlas-trajectory-synthesis-protocol.md',
        'campaign-code/theory359/review/runtime/runtime_review_v2.py','campaign-code/theory359/review/runtime/freeze_ready_v2.py',
        'campaign-code/theory359/review/runtime/prospective-runtime-v2-questions.json',
        'theory359-receiver-scope-clarification.json','theory359-commitment-adjudication-v2.json']
    for name in fixed+args.pin+args.dependency+list(config['data'].values()):add(name)
    for row in profiles:
        for key in ('input_path','request_path','goal_path'):add(row[key])
        for ref in row.get('adjudicated_evidence',[]):add(ref['path'])
    for row in json.loads((ROOT/'campaign-code/theory359/blind/client-slice.json').read_text()):add(row['spec_path'])
    registry=config['manual_receiver_bindings']['manifest'];add(registry)
    # Direct declared dependency and registry boundaries are authoritative
    # closures. Their historical origin references are retained by version;
    # they do not authorize traversing/snapshotting a mutable full ledger.
    boundaries=args.dependency+[registry,'adjudication/theory358/manifest.json']
    for name in boundaries:
        data=json.loads((ROOT/name).read_text())
        refs=list(data.get('pins',[]))
        if type(data.get('records'))is dict:refs.append(data['records'])
        if type(data.get('parent_manifest'))is dict:refs.append(data['parent_manifest'])
        for ref in refs:
            add(ref['path'])
            if sha256((ROOT/ref['path']).read_bytes()).hexdigest()!=ref['sha256']:raise ValueError('changed declared boundary pin: '+ref['path'])
    forbidden=['research-frontier-current.json','research-commitments.jsonl','research-commitment-ledger.jsonl']
    if any(name in paths for name in forbidden):raise ValueError('mutable full ledger/pointer is not a current runtime input')
    pins=[dict(path=name,bytes=(ROOT/name).stat().st_size,sha256=sha256((ROOT/name).read_bytes()).hexdigest())for name in sorted(paths)]
    result=dict(schema='Theory359RuntimeReadyInputFreeze-v2',automatic_promotions=0,parent_ready_received=True,
        parent_ready_message=args.parent_ready_message,baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        config=args.config,manual=args.manual,profiles=args.profiles,adjudication_module=args.adjudication_module,
        dependency_boundaries=args.dependency,expected_profiles=13,expected_new_ports=10,expected_registry_records=59,
        original_full_questions=63,recursive_historical_json_walk=False,old_positive_constructor_replay=False,
        previous_failed_freeze_sha256=sha256((OUT/'ready-freeze.json').read_bytes()).hexdigest(),pins=pins)
    target=OUT/args.name
    if target.exists():raise ValueError('append-only current runtime freeze required')
    target.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(path=str(target.relative_to(ROOT)),sha256=sha256(target.read_bytes()).hexdigest(),pins=len(pins)),sort_keys=True))
if __name__=='__main__':main()
