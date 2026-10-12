"""Observe exact root-admitted load and isolate changed-pin rejection in memory."""
from runtime_common_v1 import *
import argparse, importlib.util, copy

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);args=ap.parse_args()
    spec=importlib.util.spec_from_file_location('runtime_checked_source',ROOT/'apoly/checked_source_service.py')
    dispatcher=importlib.util.module_from_spec(spec);spec.loader.exec_module(dispatcher)
    contracts=read('campaign-code/theory385/review-analytic/reviewed-service-contracts-v1.json')['services']
    dependencies=contracts[0]['dependencies']; assert len(dependencies)==532
    assert all(s['dependencies']==dependencies for s in contracts)
    normal=dispatcher.read_pin; observed=[]
    def audited(ref):
        observed.append(ref['path']);return normal(ref)
    dispatcher.read_pin=audited
    rows,config,specification=dispatcher.load(ROOT/args.config)
    assert len(rows)==88 and set(d['path'] for d in dependencies)<=set(observed)
    entry_checks=[]
    for dep in dependencies:
        assert normal(dep)==(ROOT/dep['path']).read_bytes()
        altered=dict(dep,sha256='0'*64)
        try:normal(altered)
        except ValueError as error:
            assert 'Changed checked-service evidence' in str(error)
            entry_checks.append(dict(path=dep['path'],changed_digest_rejected=True))
        else:raise AssertionError(('Changed pin accepted',dep))
    target=next(d for d in dependencies if d['path']=='apoly/theory261_search.py')
    def changed(ref):
        return normal(dict(ref,sha256='0'*64) if ref['path']==target['path'] else ref)
    dispatcher.read_pin=changed
    try:dispatcher.load(ROOT/args.config)
    except ValueError as error:
        assert target['path'] in str(error); rejection=str(error)
    else:raise AssertionError('load accepted changed nested engine dependency')
    dispatcher.read_pin=normal
    assert dispatcher.load(ROOT/args.config)[0]==rows
    write(HERE/'dependency-preflight-v1.json',dict(schema='Theory385RuntimeDependencyPreflight-v1',status='PASS',configuration=pin(args.config),
        registry=specification['manifest'],root_admission=specification['admission'],dispatcher=pin('apoly/checked_source_service.py'),
        total_services=88,analytic_services=len(contracts),analytic_dependency_entries=532,all_entries_present_in_actual_outer_load=True,
        all_entries_hash_and_size_verified=True,individual_changed_digest_checks=entry_checks,
        isolated_load_control={'changed_dependency':target,'rejection':rejection,'child_started':False,'method':'In-memory read_pin interceptor passes a stale digest to the real verifier; no shared file or root admission changed'},
        unchanged_evidence_verified_after=True,public_cli_calls=0,forged_admission=False,automatic_promotions=0))
    print(json.dumps(dict(status='PASS',dependency_entries=532,load_observed_pin_reads=len(observed))))

if __name__=='__main__':main()
