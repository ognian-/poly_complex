"""Whole delivery inventory and committed-byte audit, not a mathematical replay."""
import argparse,gzip,json,subprocess
from hashlib import sha256
from collections import Counter
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory344_archive import SOURCE,ARCHIVE,MANIFEST,decoded

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return dict(path=p,sha256=file_sha(ROOT/p))
def check(p):assert file_sha(ROOT/p['path'])==p['sha256'],p['path']

def inventory():
    paths=set()
    for base,pattern in ((ROOT,'theory344*'),(ROOT/'apoly','theory344*.py'),
        (ROOT/'tests','test_theory344*.py'),(ROOT/'search-examples','t344-*.json'),
        (ROOT/'evidence','Theory344-work-*-v1.json')):
        paths.update(str(p.relative_to(ROOT))for p in base.glob(pattern)if p.is_file())
    for folder in ('atlas-deltas/theory344','halo-deltas/theory344','validation-captures/theory344'):
        paths.update(str(p.relative_to(ROOT))for p in (ROOT/folder).rglob('*')if p.is_file())
    paths.update('work-'+str(k)+'.md'for k in range(41063,41087))
    paths.update(('.gitignore','search-current.json','search-manual.md','global-relation-complex-roadmap.md',
        'env-lean/EnvLean/Theory344Core.lean'))
    paths.difference_update((SOURCE,'theory344-content-audit.json','theory344-committed-input-audit.json',
        'theory344-closure.json','theory344-final-closure.md'))
    return [pin(p)for p in sorted(paths)]

def build():
    v=read('theory344-validation.json');f=v['full_capture'];check(f)
    raw=gzip.decompress((ROOT/f['path']).read_bytes())
    assert sha256(raw).hexdigest()==f['uncompressed_sha256'] and len(raw)==f['uncompressed_bytes']
    complete=json.loads(raw);assert complete['status']=='passed' and complete['automatic_promotions']==0
    assert (v['Python_tests'],len(v['formal_kernels']),v['actual_CLI_recipes'])==(53,5,26)
    for row in v['source_pins']:check(row)
    assert decoded()==(ROOT/SOURCE).read_bytes()
    p=read('theory344-publication.json');s=read('theory344-publication-spec.json');check(p['specification'])
    assert (p['work_addresses'],s['first_work'],len(s['works']))==(24,41063,24)
    assert (p['grammar_added'],p['coordinates_added'],p['grammar_total'],p['coordinate_total'])==(13,11,45535,1286)
    assert p['new_counts']==dict(nodes=17,edges=13,higher_cells=1,proof_routes=5,residual_signatures=5)
    assert read('search-current.json')==read('theory344-current-config.json')
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory344-search-manual-snapshot.md').read_bytes()
    from theory344_interfaces import engine,SPECS
    r=engine([]);assert (len(SPECS),len(r._rules),len(r._interfaces))==(4,346,358)
    assert r._rules['forcing-covariance'].contract_id=='T344-inherited4D-chart-boundary-v1'
    assert 'apoly/theory344_inherited_guard.py'in r._pins
    n=json.loads(decoded());assert len(n['events'])==13
    assert Counter(e['probe']['status']for e in n['hostiles'])=={'no-certificate':4,'budget-stop':4}
    assert len(read('theory344-mechanism-contracts.json')['contracts'])==13
    a=read('theory344-exploration-adjudication.json');assert len(a['cards'])==16 and a['all_selected_cards_root_read']
    assert len(read('theory344-source-adjudication.json')['contacts'])==12
    source=read('theory344-source-reconstruction.json')
    assert (len(source['selected_exact_records']),len(source['central_returned_records']))==(32,24)
    for row in source['root_source_files']:check(row)
    halo=read('theory344-conditioned-halo.json');check(halo['blind'])
    assert len(halo['clients'])==len(read('theory344-blind-halo.json')['clients'])==4
    assert sum(len(c['obligations'])for c in halo['clients'])==15
    assert all(c['hard_gate_status']=='unchanged-open'for c in halo['clients'])
    corpus=read('theory344-source-audit.json');assert (len(corpus['files']),len(corpus['passages']))==(14,15)
    for row in corpus['files']:check(row)
    review=read('theory344-independent-review.json')
    for row in review['input_pins']:
        if row['path']=='theory344-pole.md':
            assert file_sha(ROOT/'theory344-pole-reviewed-snapshot.md')==row['sha256']
        else:check(row)
    amendment=read('theory344-review-snapshot-amendment.json')
    check(amendment['current_proof']);check(amendment['exact_reviewed_snapshot'])
    op=read('theory344-exploration-operational-receipt.json');assert op['tests']['exit_code']==op['actual_cli_info']['exit_code']==0
    assert op['services_executed']['root_cards']==16 and op['services_executed']['feedback_rounds']==2
    assert read('theory344-exploration-portfolio.json')['future344_native_sources_consulted']==[]
    policy=read('theory344-policy-clarification.json')
    assert (policy['raw_episodes'],policy['origin_group_count'],policy['guard_rejected_executions'],policy['zero_checker_budget_stops'])==(21,4,4,4)
    assert not policy['training_enabled'] and not policy['RL_enabled']
    rows=inventory()
    for row in rows:
        if row['path'].endswith('.json'):
            value=read(row['path'])
            if type(value)==dict and 'automatic_promotions'in value:
                assert type(value['automatic_promotions'])is int and value['automatic_promotions']==0
    known={p['path']for p in v['source_pins']}
    install('theory344-content-audit.json',json_data(dict(schema='Theory344ContentAudit-v1',status='passed',
        artifacts=rows,validation_source_pins=len(known),
        delivered_after_validation_inventory=[r for r in rows if r['path']not in known],
        counts=dict(works=24,grammar_added=13,coordinates_added=11,literal_services=4,runtime_rules=346,
            runtime_interfaces=358,Python_tests=53,Lean_kernels=5,actual_CLI=26,exploratory_cards=16,
            exploratory_selected_declarations=32,central_selected_declarations=24),
        mathematical_replays=0,held_out_discovery_claims=False,automatic_promotions=0,
        authority='Delivery/pin audit;later storage/preflight receipts are separately checked,not retroactively counted as validation inputs.')))
    print('PASS full delivery inventory',len(rows),'artifacts',flush=True)

def committed():
    a=read('theory344-content-audit.json')
    for p in a['artifacts']+[pin('theory344-content-audit.json')]:
        raw=subprocess.check_output(['git','show','HEAD:'+p['path']],cwd=ROOT)
        assert sha256(raw).hexdigest()==p['sha256'],p['path']
    from theory344_archive import committed as old
    old()
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    install('theory344-committed-input-audit.json',json_data(dict(schema='Theory344CommittedInputAudit-v1',
        status='passed',commit=head,content_audit=pin('theory344-content-audit.json'),exact_git_blobs=len(a['artifacts'])+1,
        all_validated_inputs_committed=True,large_probe_source_losslessly_committed=True,
        automatic_promotions=0,authority='Committed bytes/storage check,not new mathematics.')))
    print('PASS complete committed delivery',head,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('action',choices=('build','committed'))
    globals()[p.parse_args().action]()
