"""Independent bounded publication review; writes only this advisory directory."""
from pathlib import Path
from hashlib import sha256
import argparse, copy, importlib.util, json, os, subprocess, sys, tempfile

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
ENGINE = ROOT / 'campaign-code/theory429/publication-engineering'
sys.dont_write_bytecode = True
sys.path.insert(0, str(ENGINE))
from common_v1 import Store, pin, ref
from discovery_state_v1 import state_decisions, carry_state

def save(name, value):
    path = OWN / name
    raw = (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + '\n').encode()
    if path.exists() and path.read_bytes() != raw:
        raise ValueError('Review output already exists: ' + str(path))
    path.write_bytes(raw)
    return pin(str(path.relative_to(ROOT)))

def run(command, cwd=ROOT):
    p = subprocess.run(command, cwd=cwd, capture_output=True, timeout=280,
                       env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'})
    try:
        out = json.loads(p.stdout)
    except (ValueError, UnicodeError):
        out = None
    return dict(command=list(map(str, command)), returncode=p.returncode,
                stdout=out, raw_stdout=p.stdout.decode(errors='replace'),
                stderr=p.stderr.decode(errors='replace'))

def services(version):
    base = ENGINE / ('service-inputs-v' + str(version))
    contracts = json.loads((base / 'candidate-service-contracts.json').read_bytes())['services']
    specs = json.loads((base / 'service-specifications.json').read_bytes())['services']
    wrapper = base / 'checked_services_v1.py'
    receipts = []
    integral = [r for r in contracts if r['id'].startswith('t429-integral-')]
    for target in integral:
        for source in integral:
            if source['id'] == target['id']:
                continue
            result = run([sys.executable, '-B', str(wrapper), target['id'], source['positive']['path']])
            result.update(case='cross-service-operation', target=target['id'], source=source['id'])
            assert result['returncode'] == 2 and result['stdout']['status'] == 'guard-rejected'
            assert result['stdout']['reason'] == 'Exact service operation required'
            receipts.append(result)
    for ident in ['t429-period-checked-v1', 't429-integral-original-pi5-action-checked-v1',
                  't429-octic-primitive-plane-inverse-checked-v1',
                  't429-octic-equation-transport-pipeline-checked-v1']:
        row = next(r for r in contracts if r['id'] == ident)
        result = run([sys.executable, '-B', str(wrapper), ident, row['changed']['path']])
        result.update(case='actual-changed-request', target=ident)
        assert result['returncode'] == 0 and result['stdout']['status'] == 'checked'
        assert result['stdout']['child_output']['schema'] == specs[ident]['child_output_schema']
        receipts.append(result)
    input_dir = OWN / ('requests-v' + str(version))
    input_dir.mkdir(exist_ok=True)
    target = contracts[0]
    for name, body in [('duplicate', b'{"schema":0,"schema":1}'),
                       ('nonfinite', b'{"schema":NaN}'), ('wrong-schema', b'{"schema":"wrong"}')]:
        path = input_dir / (name + '.json')
        path.write_bytes(body)
        result = run([sys.executable, '-B', str(wrapper), target['id'], str(path)])
        result.update(case=name, target=target['id'])
        assert result['returncode'] == 2 and result['stdout']['status'] == 'guard-rejected'
        receipts.append(result)
    dependencies = []
    for ident, row in specs.items():
        paths = {p['path'] for p in row['dependencies']}
        if row['environment'] == 'sage':
            assert {'campaign-code/theory361/run-python.sh',
                    'campaign-code/theory358/run-python.sh'} <= paths
        if ident == 't429-octic-equation-transport-pipeline-checked-v1':
            assert 'campaign-code/theory429/geometry/plane-inverse-matrices-v1.json' in paths
        for p in [row['child'], *row['dependencies']]:
            assert pin(p['path']) == p
        dependencies.append(dict(service=ident, dependency_count=len(paths), status='PASS'))
    return dict(status='PASS', implementation=pin(str(wrapper.relative_to(ROOT))),
                contracts=pin(str((base/'candidate-service-contracts.json').relative_to(ROOT))),
                actual_cli_checks=len(receipts), receipts=receipts,
                exact_dependency_checks=dependencies, automatic_promotions=0)

def synthetic(version):
    """Execute exact wrapper logic in isolated receiver, with synthetic child bytes."""
    original = ENGINE / ('service-inputs-v' + str(version)) / 'checked_services_v1.py'
    original_code = original.read_text()
    receipts = []
    for name, value, code, extra in [
        ('valid', dict(schema='SyntheticResponse-v1', status='PASS', automatic_promotions=0), 0, ''),
        ('unknown-success-status', dict(schema='SyntheticResponse-v1', status='SUCCESS', automatic_promotions=0), 0, ''),
        ('wrong-output-schema', dict(schema='Wrong', status='PASS', automatic_promotions=0), 0, ''),
        ('bool-promotion-flag', dict(schema='SyntheticResponse-v1', status='PASS', automatic_promotions=False), 0, ''),
        ('explicit-refusal', dict(status='REFUSED', automatic_promotions=0), 2, ''),
        ('unexpected-child-exit', dict(schema='SyntheticResponse-v1', status='PASS', automatic_promotions=0), 1, ''),
        ('dependency-changes-during-call', dict(schema='SyntheticResponse-v1', status='PASS', automatic_promotions=0), 0,
         'Path("fixture-dependency.txt").write_text("changed")\n'),
        ('caller-frozen-input-mutated', dict(schema='SyntheticResponse-v1', status='PASS', automatic_promotions=0), 0,
         'Path(sys.argv[1]).write_text("{}")\n')]:
        with tempfile.TemporaryDirectory(prefix='isolated-', dir=OWN) as td:
            root = Path(td)
            tree = root / 'campaign-code/theory429/publication-engineering/service-inputs-v1'
            tree.mkdir(parents=True)
            child = root / 'fixture-child.py'
            child.write_text('from pathlib import Path\nimport json,sys\n' + extra +
                             'print(' + repr(json.dumps(value)) + ')\nraise SystemExit(' + str(code) + ')\n')
            dependency = root/'fixture-dependency.txt'
            dependency.write_text('original')
            def localpin(p):
                raw=p.read_bytes()
                return dict(path=str(p.relative_to(root)), bytes=len(raw), sha256=sha256(raw).hexdigest())
            spec = dict(services={'synthetic':dict(child=localpin(child), dependencies=[localpin(dependency)],
                environment='python', max_input_bytes=10000, request_schema='SyntheticRequest-v1',
                request_guards={}, child_output_schema='SyntheticResponse-v1', timeout_seconds=10)})
            body=json.dumps(spec).encode(); (tree/'service-specifications.json').write_bytes(body)
            old_digest=original_code.split("SPEC_DIGEST='")[1].split("'")[0]
            wrapper=tree/'checked_services_v1.py'
            wrapper.write_text(original_code.replace(old_digest,sha256(body).hexdigest()))
            request=root/'request.json';request.write_text('{"schema":"SyntheticRequest-v1"}')
            result=run([sys.executable,'-B',str(wrapper),'synthetic',str(request)],cwd=root)
            result.update(case=name, fixture_isolated=True, transformation='Only SPEC_DIGEST changed; exact wrapper logic retained.')
            expected=0 if name=='valid' else 2
            assert result['returncode']==expected
            assert result['stdout']['status']==('checked' if name=='valid' else 'guard-rejected')
            # Remove ephemeral pathname instability while preserving output and command shape.
            result['command']=[x.replace(td,'<isolated-root>') for x in result['command']]
            result['raw_stdout']=result['raw_stdout'].replace(td,'<isolated-root>')
            result['stderr']=result['stderr'].replace(td,'<isolated-root>')
            receipts.append(result)
    return dict(status='PASS', original_implementation=pin(str(original.relative_to(ROOT))),
                cases=receipts, exact_wrapper_logic=True, production_dependencies_not_mutated=True,
                no_atomic_or_ABA_history_claim=True, automatic_promotions=0)

def lifecycle():
    s=Store(); admission=pin('campaign-code/theory429/root/discovery-completion-admission-v1.json')
    a=s.checked(admission)
    predecessor=a['questions'][0]['exact_predecessor_question']['manifest']
    old=s.checked(predecessor)['questions']
    oldrefs=[(q,ref(predecessor,'/questions/'+str(i)))for i,q in enumerate(old)]
    decisions=state_decisions(s,admission,oldrefs)
    assert set(decisions)=={'t428-octic-six-constant-plane-equations','t428-c49-quotient-towers-and-smaller-envelope'}
    checks=[]
    for ident,(decision,decision_ref) in decisions.items():
        q,qr=next((q,qr) for q,qr in oldrefs if q['id']==ident)
        state=carry_state(q,qr,(decision,decision_ref))
        assert state['question_closed'] is True
        assert state['full_parent_closed'] is False and state['broader_parent_closed'] is False
        assert state['successor_research_mode']=='completed-local-operand-and-watched-reopening'
        carried=carry_state({**q,**state},qr)
        for key in ['question_closed','scoped_completion','reopening_conditions','discovery_state_history']:
            assert carried[key]==state[key]
        checks.append(dict(id=ident,consumers=q['tests'],completion_state=state,unchanged_carry_without_reopening=True))
    class Override:
        def __init__(self, changed):self.changed=changed
        def checked(self,p):return self.changed if p==admission else s.checked(p)
        def observe(self,p):return s.observe(p)
        def resolve(self,r):return s.resolve(r)
    hostile=[]
    for name, change in [
        ('missing-consumer',lambda x:x['questions'][0]['all_consumers'].pop()),
        ('broader-parent-closure',lambda x:x['questions'][0].update(full_parent_closed=True)),
        ('false-completion-state',lambda x:x['questions'][0].update(question_closed=False)),
        ('wrong-original-question',lambda x:x['questions'][0].update(exact_original_question=x['questions'][1]['exact_original_question'])),
        ('missing-independent-review',lambda x:x.update(independent_reviews=[])),
        ('automatic-adjudication',lambda x:x['questions'][0].update(automatic_promotions=1))]:
        changed=copy.deepcopy(a);change(changed)
        try:state_decisions(Override(changed),admission,oldrefs)
        except ValueError as e:hostile.append(dict(case=name,status='REFUSED',reason=str(e)))
        else:raise AssertionError('Unrejected hostile lifecycle: '+name)
    s.finish()
    return dict(status='PASS',root_admission=admission,implementation=pin('campaign-code/theory429/publication-engineering/discovery_state_v1.py'),
                exact_completed_question_count=2,retained_completed_consumers=5,checks=checks,hostiles=hostile,
                full_parent_closures=0,original_files_mutated=False,automatic_promotions=0)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--service-version',type=int,default=2);a=p.parse_args()
    OWN.mkdir(parents=True,exist_ok=True)
    results={}
    for name,call in [('services',lambda:services(a.service_version)),('wrapper-hostiles',lambda:synthetic(a.service_version)),('discovery-lifecycle',lifecycle)]:
        results[name]=save(name+'-review-v1.json',call())
        print(name+' PASS',flush=True)
    print(json.dumps(results,indent=2))
