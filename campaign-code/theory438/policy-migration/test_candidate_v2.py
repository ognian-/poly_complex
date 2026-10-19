"""Bounded private migration checks, with no manufactured root admission."""
from pathlib import Path
import copy
import gzip
import importlib.util
import json
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('policy438', HERE / 'policy_bound_search_438_v2.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
m = p.migration_validator()
ROOT = p.ROOT
VIEW = ROOT.parent / 'poly_complex-theory438-policy-candidate-v2'
CONFIG = str((HERE / 'candidate-config-v2.json').relative_to(ROOT))
ROWS = []


def save(name, value):
    path = HERE / name
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return str(path.relative_to(ROOT))


def reject(name, action):
    try:
        action()
    except (ValueError, TypeError, KeyError, OSError) as error:
        ROWS.append(dict(name=name, status='EXPECTED-REJECTION', reason=str(error)))
        return
    raise AssertionError(name + ' was accepted')


def route(name, arguments, check):
    out, code = p.run(VIEW, arguments, candidate=True)
    if code != 0:
        save(name + '-failure-v2.json', out)
    assert code == 0, (name, out['stderr'])
    check(out)
    receipt = HERE / (name + '-output-v2.json.gz')
    receipt.write_bytes(gzip.compress(json.dumps(out, sort_keys=True).encode(), mtime=0))
    ROWS.append(dict(name=name, status='PASS-PRIVATE-CANDIDATE', evidence=m.pin(receipt), route=out['execution_route'], root_admission_pending=True))
    print(name, 'PASS', flush=True)


def main():
    assert p.system_python_identity()
    router, admissions = p.live_native_binding(CONFIG, candidate=True)
    for number, front, key, version in [(415, router.previous.previous, 'recorder415', 1), (416, router.previous, 'continuation416', 1), (417, router, 'current', 2)]:
        prefix = f'campaign-code/theory{number}/runtime/native/public-ready'
        given = json.loads((ROOT / (prefix + f'-given-v{version}.json')).read_text())
        if number == 415:
            given[0]['value'].update(left=19, right=7)
        given_path = save(f'positive-{number}-given-v1.json', given)
        goal_path = save(f'positive-{number}-goal-v1.json', json.loads((ROOT / (prefix + f'-goal-v{version}.json')).read_text()))
        request_path = save(f'positive-{number}-request-v1.json', json.loads((ROOT / (prefix + f'-request-v{version}.json')).read_text()))
        eng = front.component(admissions[key]).engine(given)
        front.verify_engine(eng, admissions[key])
        assert eng._rules_digest == admissions[key]['engine_contract_digest']
        ROWS.append(dict(name=f'fixed-{number}-engine-contract', status='PASS', engine_contract_digest=eng._rules_digest, inherited_rules=front.RULES, inherited_interfaces=[front.INTERFACE], native_additions=0))
        def exact_interface(out):
            assert [x['name'] for x in out['result']['interfaces']] == [front.INTERFACE]
            assert out['result']['checker_calls'] == 0
        route(f'interfaces-{number}', ['interfaces', '--output-sort', front.OUTPUT, '--given', given_path], exact_interface)
        if number == 415:
            arguments = ['native', '--request', request_path, '--given', given_path, '--goal', goal_path, '--execute', '--checker-budget', '2', '--max-steps', '2', '--reviewer', 'Theory438-private-migration-review', '--evidence', str((HERE / 'policy-delta-review-v2.json').relative_to(ROOT))]
            save('positive-native-command-v1.json', arguments)
            def constructed(out):
                assert out['result']['result']['status'] == 'constructed'
            route('native415-changed-19-times-7', arguments, constructed)
            bad = copy.deepcopy(given)
            bad[0]['value']['left'] = True
            bad_path = save('hostile-boolean-operand-given-v1.json', bad)
            hostile = arguments.copy()
            hostile[hostile.index('--given') + 1] = bad_path
            def hostile_result(out):
                assert out['result']['result']['status'] == 'no-certificate'
            route('native415-hostile-boolean-operand', hostile, hostile_result)
    reject('public-wrapper-rejects-candidates', lambda: p.live_native_binding(CONFIG))
    for name, modify in [
        ('old-active-policy', lambda d: d['dependencies'].__setitem__(next(i for i, x in enumerate(d['dependencies']) if x['path'] == 'AGENTS.md'), m.historical(415)[1]['dependencies'][23])),
        ('dropped-wrapper-pin', lambda d: d['dependencies'].pop()),
        ('changed-engine-contract', lambda d: d.__setitem__('engine_contract_digest', '0' * 64)),
        ('changed-rules', lambda d: d['rules'].append('unreviewed-rule')),
        ('false-root-authority', lambda d: d.__setitem__('root_adjudicated', True)),
        ('boolean-promotions', lambda d: d.__setitem__('automatic_promotions', False)),
    ]:
        doc = copy.deepcopy(admissions['recorder415'])
        modify(doc)
        path = save('hostile-' + name + '-admission-v1.json', doc)
        reject(name, lambda: m.validate(doc, 415, candidate=True))
    forged = copy.deepcopy(admissions['recorder415'])
    forged.update(status='ADMITTED-NATIVE-COMPOSITION', root_adjudicated=True, adjudicated_by='root')
    reject('status-toggle-without-reviews', lambda: m.validate(forged, 415))
    config = json.loads((ROOT / CONFIG).read_text())
    config['policy_bound_native_search']['current_policy'] = m.pin(HERE / 'historical-active-policy-415-417.md')
    changed = save('hostile-old-policy-config-v1.json', config)
    reject('old-policy-config-binding', lambda: p.configuration_binding(ROOT / changed))
    config = json.loads((ROOT / CONFIG).read_text())
    config['policy_bound_native_search']['implementation']['sha256'] = '0' * 64
    changed_wrapper = save('hostile-changed-wrapper-config-v1.json', config)
    reject('changed-wrapper-config-binding', lambda: p.configuration_binding(ROOT / changed_wrapper))
    old_root = p.ROOT
    with tempfile.TemporaryDirectory(prefix='policy438-hostile-') as directory:
        temp = Path(directory)
        (temp / p.SNAPSHOT).parent.mkdir(parents=True)
        (temp / p.SNAPSHOT).write_bytes((ROOT / p.SNAPSHOT).read_bytes())
        for name, data in [('archived-policy-as-live', (ROOT / p.SNAPSHOT).read_bytes()), ('changed-live-policy', (ROOT / 'AGENTS.md').read_bytes() + b'\nChanged\n')]:
            (temp / 'AGENTS.md').write_bytes(data)
            try:
                p.ROOT = temp
                reject(name, p.policy)
            finally:
                p.ROOT = old_root
    def combined_info(out):
        assert out['execution_route'] == 'Source435-combined-current-records-historical-policy-view'
        final = out['result']['result']['native_principal_product_extension']
        assert (final['current_entrypoint_rule_union'], final['current_entrypoint_interface_union']) == (436, 443)
        assert out['new_component_uses_historical_policy_view'] is False
        assert out['current_native_admission_checked_before_and_after'] is True
    route('historical-source-info', ['info'], combined_info)
    def euler_interface(out):
        assert [x['name'] for x in out['result']['result']['interfaces']] == ['Euler-normalization388']
    route('historical-euler-interface', ['interfaces', '--output-sort', 'DirichletInterval388', '--given', 'campaign-code/theory389/root/native-probes/changed-given-v1.json'], euler_interface)
    rejected = subprocess.run([p.SYSTEM_PYTHON, '-I', '-B', p.QUALIFIED_ENTRYPOINT, '--config', CONFIG, 'info'], cwd=ROOT, text=True, capture_output=True)
    assert rejected.returncode == 2 and 'Unadmitted' in rejected.stderr
    ROWS.append(dict(name='public417-cli-rejects-candidates', status='EXPECTED-REJECTION', returncode=rejected.returncode, stderr=rejected.stderr))
    for ref in json.loads((HERE / 'preservation-manifest-v2.json').read_text())['source_pins']:
        m.checked(ref)
    save('candidate-test-results-v2.json', dict(schema='Theory438PolicyCandidateTests-v1', status='PASS-PRIVATE-REVIEW', root_adjudicated=False, public_activation=False,
        current_policy=m.POLICY, wrapper=m.pin(m.WRAPPER), validator=m.pin(m.VALIDATOR), configuration=m.pin(ROOT / CONFIG), tests=ROWS, automatic_promotions=0,
        limitation='Private candidate execution only. Fresh independent review, explicit root admission and public post-admission route checks remain required.'))
    print('PASS', len(ROWS), 'checks; root admission pending', flush=True)


if __name__ == '__main__':
    main()
