"""Validate frozen advisory inputs using the actual publication and closure consumers."""
from runtime_review_v1 import *
import ast, importlib.util, gzip

def require(v,m):
    if not v:raise ValueError(m)

def read(path):return json.loads((R/path).read_text())

def check_refs(obj):
    if isinstance(obj,dict):
        if {'path','bytes','sha256'}<=obj.keys():core.read_pin(obj)
        else:
            for x in obj.values():check_refs(x)
    elif isinstance(obj,list):
        for x in obj:check_refs(x)

def main():
    cp,rows,cap,cfg,old=load()
    review=read(str((D/'review-v1.json').relative_to(R)))
    for p in [review['input_pins'],review['runtime_results'],review['trajectory_evaluation'],
              review['trajectory_qualification'],review['model_card'],review['conditioned_halo'],
              review['source_effort'],review['reviewed_contracts']]:core.read_pin(p)
    proposed=read(review['proposed_service_registry']['path'])
    assert proposed['services'][:198]==old['services'] and proposed['services'][198:]==rows
    assert len({r['id'] for r in proposed['services']})==200
    helper=R/'campaign-code/theory398/closure-prep/closure_receipt_views_v1.py'
    spec=importlib.util.spec_from_file_location('actual398closure',helper)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    e=read(review['trajectory_evaluation']['path'])
    closure=mod.current_trajectory_check(e)
    path=R/'campaign-code/theory398/publication-prep/assemble_records_v13.py'
    tree=ast.parse(path.read_text())
    functions=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in
        ('qualify_trajectory_display','qualify_trajectory_display_legacy')]
    assert len(functions)==2
    ns=dict(require=require,pin=pin,read=read,check_refs=check_refs)
    exec(compile(ast.Module(body=functions,type_ignores=[]),str(path),'exec'),ns)
    qualified,counts=ns['qualify_trajectory_display'](e,review['trajectory_evaluation'],
        read(review['trajectory_qualification']['path']),review['trajectory_qualification'])
    assert qualified['useful_partial_constructions']['counts_by_policy']=={'typed-forward':3,'typed-reverse':3}
    trace_count=0
    for policy,p in e['policy_results'].items():
        for o in p['outcomes']:
            core.read_pin(o['trace']);t=read(o['trace']['path'])
            assert t['terminal_class']==o['terminal_class'] and t['checker_calls']==o['checker_calls']
            assert t['state_before_sha256']==sha256(core.canonical(t['state_before'])).hexdigest()
            trace_count+=1
    assert trace_count==42
    canonical=json.loads(gzip.decompress(core.read_pin(e['canonical_trajectories'])))
    assert canonical['states']==21 and canonical['raw_records']==42 and len(canonical['records'])==42
    halo=read(review['conditioned_halo']['path'])
    assert {c['client_id'] for c in halo['clients']}=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}
    assert sum(len(c['hard_obligations']) for c in halo['clients'])==15
    assert all(o['status']=='open' for c in halo['clients'] for o in c['hard_obligations'])
    own=[p for p in D.rglob('*') if p.is_file() and '__pycache__' not in str(p)]
    assert max(p.stat().st_size for p in own)<100_000_000
    receipt=save('validation-v1.json',dict(schema='Theory398RuntimePacketValidation-v1',status='PASS',
        automatic_promotions=0,actual_closure_helper=pin(helper),actual_publication_consumer=pin(path),
        consumed_review=pin(D/'review-v1.json'),closure_view=closure,qualified_runtime_counts=counts,
        exact_inherited_rows=198,proposed_total=200,trace_state_hashes_checked=trace_count,
        conditioned_clients=4,hard_gates_open=15,largest_owned_file_bytes=max(p.stat().st_size for p in own),
        no_authoritative_writes=True))
    files=[pin(p) for p in sorted(D.rglob('*')) if p.is_file() and '__pycache__' not in str(p)]
    save('seal-v1.json',dict(schema='Theory398RuntimeAdvisorySeal-v1',status='PASS',automatic_promotions=0,
        files=files,file_count=len(files),advisory=pin(D/'advisory-packet-v1.json'),validation=receipt,
        sole_authoritative_integrator='root',sealed_files_will_not_be_edited=True))
    print('PASS actual publication and closure consumers; sealed',len(files),'files')

if __name__=='__main__':main()
