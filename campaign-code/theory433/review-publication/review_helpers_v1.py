"""Independent, nonauthoritative publication-helper and adapter rehearsal."""
from pathlib import Path
from hashlib import sha256
import ast, copy, importlib, json, subprocess, sys, time

ROOT = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
HELP = ROOT / 'campaign-code/theory433/publication-engineering'
sys.path.insert(0, str(HELP))
import prepare_service_inputs_v4 as adapter
import close_segmented_v3 as closure

def pin(p):
    p = Path(p); p = p if p.is_absolute() else ROOT / p
    b = p.read_bytes()
    return {'path':str(p.relative_to(ROOT)), 'bytes':len(b), 'sha256':sha256(b).hexdigest()}

def put(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    raw = value if isinstance(value, bytes) else (json.dumps(value, sort_keys=True, indent=2)+'\n').encode()
    if p.exists():
        assert p.read_bytes() == raw, str(p)
    else:
        p.write_bytes(raw)
    return pin(p)

def main():
    began = time.monotonic(); rows = []; captured = {}
    names = ['campaign_config_v3.py','prepare_root_inputs_v3.py','prepare_source_inputs_v4.py',
             'prepare_service_inputs_v4.py','prepare_final_manifest_v3.py','assemble_continuity_v3.py',
             'publish_admitted_v3.py','close_segmented_v3.py','historical_qualifications_v3.py',
             'common_v1.py','materialize_successor_v1.py','discovery_state_v1.py']
    inputs = [pin(HELP/n) for n in names]
    for n in names:
        ast.parse((HELP/n).read_text()); rows.append({'check':'parse:'+n,'status':'PASS'})
    boundary = closure.final_batch_boundary()
    assert boundary['remaining_authorized_campaigns'] == [] and boundary['successor_requires_new_authorization']
    assert boundary['successor_opened'] is False and boundary['goal_complete'] is False
    rows.append({'check':'final-authorized-batch-boundary','status':'PASS'})
    saved = closure.SUCCESSOR
    closure.SUCCESSOR = 433
    try:
        try: closure.final_batch_boundary(); raise AssertionError('unauthorized closure accepted')
        except ValueError: pass
    finally: closure.SUCCESSOR = saved
    rows.append({'check':'reject-authorization-extension','status':'PASS'})
    def owned(path, value, raw=False):
        dest = D/'service-rehearsal-v1'/Path(path).name
        b = value if raw else adapter.canonical(value)
        captured[Path(path).name] = value
        return put(dest, b)
    adapter.write_owned = owned
    report = adapter.prepare(1, 'campaign-code/theory433/analytic/candidate-contracts-v1.json')
    contracts = captured['candidate-service-contracts.json']['services']
    specs = captured['service-specifications.json']['services']
    assert len(contracts) == len(specs) == 10
    root = next(r for r in contracts if 'C49' in r['id'])
    rs = specs[root['id']]
    assert root['input_schema'] is None and root['input_schema_field'] == 'absent'
    assert root['input_contract_name'] == 'Theory433C49GraphProjectorInput-v1'
    assert rs['allowed_success_statuses'] == ['PASS','PARTIAL']
    assert rs['max_input_bytes'] == 100000 and rs['timeout_seconds'] == 60 and root['timeout_seconds'] == 80
    analytic = [r for r in contracts if r is not root]
    assert all(r['max_input_bytes']==32768 and r['timeout_seconds']==260 for r in analytic)
    expected_root = json.loads((ROOT/'campaign-code/theory433/root/projector-service-inputs-v1.json').read_text())['inputs']
    got_root = {r['path'] for r in rs['dependencies']}
    assert {r['path'] for r in expected_root.values()} <= got_root
    runtime = json.loads((ROOT/'campaign-code/theory433/analytic/runtime-inputs-v1.json').read_text())['dependencies']
    expected_analytic = set()
    external = []
    for p in runtime:
        path=Path(p['path'])
        if str(path).startswith('../') or path.is_absolute() and not path.is_relative_to(ROOT): external.append(p);continue
        expected_analytic.add(str(path.relative_to(ROOT)) if path.is_absolute() else str(path))
    for row in analytic:
        deps={p['path'] for p in specs[row['id']]['dependencies']}
        assert expected_analytic <= deps
        assert {'campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh'} <= deps
    rows.append({'check':'full-declared-repository-dependency-closure','status':'PASS','external_source_pins_retained_and_child_checked':len(external)})
    wrapper=D/'service-rehearsal-v1/checked_services_v1.py'
    def execute(label, ident, request, expected):
        path = ROOT/request if isinstance(request,str) else D/'requests'/f'{label}.json'
        if not isinstance(request,str): put(path, request if isinstance(request,bytes) else (json.dumps(request)+'\n').encode())
        proc=subprocess.run([sys.executable,'-B',str(wrapper),ident,str(path)],cwd=ROOT,capture_output=True,timeout=290)
        out=json.loads(proc.stdout); assert proc.returncode==expected,(label,proc.returncode,proc.stdout,proc.stderr)
        assert out['automatic_promotions']==0
        op=put(D/'outputs'/f'{label}.json',out)
        rows.append({'check':label,'status':'PASS','expected_returncode':expected,'observed_status':out['status'],'child_status':out.get('child_status'),'output':op})
    for row in contracts:
        label=row['id']
        execute(label+'-positive',row['id'],row['positive']['path'],0)
        execute(label+'-changed',row['id'],row['changed']['path'],0)
    execute('root-useful-partial',root['id'],'campaign-code/theory433/root/requests/projector-cm15-partial.json',0)
    base=json.loads((ROOT/root['positive']['path']).read_text())
    bad=copy.deepcopy(base);bad['schema']=None;execute('root-schema-null',root['id'],bad,2)
    bad=copy.deepcopy(base);bad['coefficient_ring']='Z';execute('root-integral-guard',root['id'],bad,2)
    execute('root-duplicate-json',root['id'],b'{"receiver":"x","receiver":"x"}',2)
    execute('root-nonfinite-json',root['id'],b'{"receiver":NaN}',2)
    execute('unknown-service','absent',base,2)
    execute('root-exact-byte-cap',root['id'],b' '*100001,2)
    for p in inputs: assert pin(p['path'])==p
    result={'schema':'Theory433IndependentPublicationHelperReview-v1','status':'PASS-HELPERS-AND-CANDIDATE-ADAPTERS',
        'inputs':inputs,'candidate_rehearsal':report,'checks':rows,'check_count':len(rows),
        'blockers':[],'canonical_mutation':False,'mathematical_admission':False,'automatic_promotions':0,
        'installed_public_validation_pending':True,'wall_seconds':round(time.monotonic()-began,2)}
    put(D/'helper-checks-v1.json',result)
    print(json.dumps({'status':result['status'],'checks':len(rows),'wall_seconds':result['wall_seconds']}))

if __name__=='__main__':main()
