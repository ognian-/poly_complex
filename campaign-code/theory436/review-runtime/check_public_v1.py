"""Independent installed436 public-route audit. No aliases or atlas mutations."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CFG = 'theory436-search-current-v1.json'
DISPATCH = 'apoly/checked_source_service_context_429.py'

def pin(name):
    raw = (ROOT/name).read_bytes()
    return dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())

def read(name): return json.loads((ROOT/name).read_bytes())

def main():
    outdir = HERE/'public-v1'
    outdir.mkdir(exist_ok=True)
    cfg = read(CFG)
    old = read('theory435-search-current-v2.json')
    new_registry = read(cfg['checked_source_services']['manifest']['path'])
    old_registry = read(old['checked_source_services']['manifest']['path'])
    assert new_registry['services'][:429] == old_registry['services']
    assert len(new_registry['services']) == 432
    for key in ('data','runtime_revision','entrypoint'):
        assert cfg[key] == old[key]
    for key in ('entrypoint','combined_entrypoint','operator_dependencies','current_receiver_qualifications'):
        assert cfg['reviewed_frontier'][key] == old['reviewed_frontier'][key]
    assert cfg['reviewed_frontier']['qualification_overlays'][:-1] == old['reviewed_frontier']['qualification_overlays']
    manifest = read(cfg['reviewed_frontier']['manifest']['path'])
    inherited = read(old['reviewed_frontier']['manifest']['path'])
    assert manifest['libraries'][:-1] == inherited['libraries']
    records = read(manifest['libraries'][-1]['records']['path'])['records']
    calls = []
    def call(label,argv,expected=0):
        proc=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=320)
        assert proc.returncode == expected,(label,proc.returncode,proc.stderr.decode()[-2000:])
        value=json.loads(proc.stdout)
        name=str((outdir/(label+'.json')).relative_to(ROOT))
        (ROOT/name).write_bytes(proc.stdout)
        assert type(value['automatic_promotions']) is int and value['automatic_promotions']==0
        calls.append(dict(label=label,argv=argv,returncode=proc.returncode,response=pin(name)))
        return value
    call('combined-info',['bash','campaign-code/theory361/run-python.sh',
        'apoly/current_atlas_search_qualified_435.py','--config',CFG,'info'])
    call('reviewed-info',[sys.executable,'-B','apoly/reviewed_frontier_qualified_435.py',
        '--config',CFG,'info'])
    call('manual-query',[sys.executable,'-B','apoly/current_atlas_search_qualified_435.py',
        '--config',CFG,'query','Theory436','--reviewed-only','--limit','6'])
    for record in records:
        got=call('get-'+record['id'],[sys.executable,'-B','apoly/reviewed_frontier_qualified_435.py',
            '--config',CFG,'get',record['id']])
        assert record['id'] in json.dumps(got)
    listed=call('services',[sys.executable,'-B',DISPATCH,'--config',CFG,'list','--query','Theory436'])
    ids={row['id'] for row in listed['matches']}
    assert {r['id'] for r in new_registry['services'][429:]} <= ids
    for service in new_registry['services'][429:]:
        for field in ('positive','changed'):
            result=call('manual-'+service['id']+'-'+field,[sys.executable,'-B',DISPATCH,
                '--config',CFG,'execute',service['id'],'--input',service[field]['path']])
            assert result['status']=='checked'
    for short,service,positive,hostile in [
        ('k3','t436-k3-quotient-model-checked-v1','k3-new','k3-negative-scale'),
        ('octic','t436-octic-phase-orbit-checked-v1','octic-new','octic-repeated-phase'),
        ('curved','t436-curved-central-projector-checked-v1','curved-new','curved-zero-norm')]:
        for label,filename,expected in [('changed',positive,0),('hostile',hostile,2)]:
            result=call(short+'-'+label,[sys.executable,'-B',DISPATCH,'--config',CFG,'execute',service,
                '--input',str((HERE/'requests-v1'/(filename+'.json')).relative_to(ROOT))],expected)
            assert result['status']==('checked' if expected==0 else 'guard-rejected')
            assert result['atlas_mutated'] is False and result['native_source_port'] is False
            assert result['admitted_service_context']['guards']
    repaired=next(r for r in old_registry['services'] if r['id']=='t421-octic-marked-recipe-checked-v1')
    result=call('repaired421-changed',[sys.executable,'-B',DISPATCH,'--config',CFG,'execute',repaired['id'],
        '--input',repaired['changed']['path']])
    assert result['status']=='checked'
    previous=read('campaign-code/theory435/review-runtime/public-service-repaired421-changed-v2.json')
    normalize=lambda v:{k:x for k,x in v['output'].items() if k!='runtime_snapshot'}
    assert normalize(result)==normalize(previous)
    report=dict(schema='Theory436IndependentPublicRuntimeReview-v1',status='PASS',configuration=pin(CFG),
        script=pin(str(Path(__file__).relative_to(ROOT))),calls=calls,written_records_added=len(records),
        all_selected_records_retrieved=True,inherited_written_libraries_unchanged=True,
        inherited_service_contracts_unchanged=429,total_services=432,
        unchanged435_frontends=True,repaired421_changed_output_unchanged=True,
        automatic_promotions=0,mathematical_admission_performed=False)
    (HERE/'public-review-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',calls=len(calls),records=len(records),services=432)))

if __name__=='__main__': main()
