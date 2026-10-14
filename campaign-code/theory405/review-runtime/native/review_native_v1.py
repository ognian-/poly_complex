"""Fresh, bounded Theory405 native API observations; no admission or mutation.

All emitted evidence is immutable. Raw dispatcher stdout is stored losslessly
as gzip while each small receipt records the actual process exit code.
"""
from pathlib import Path
from hashlib import sha256
import copy
import gzip
import json
import os
import signal
import subprocess
import sys
import time

R = Path(__file__).resolve().parents[4]
D = Path(__file__).resolve().parent
CFG = 'theory404-search-current-v1.json'
MANUAL = 'theory404-search-manual-v1.md'
CAPTURE = 'campaign-code/theory405/publication-engineering/opening-capture-advisory-v1.json'
ENTRY = 'apoly/current_atlas_search_389.py'
WRAPPER = 'apoly/policy_bound_search_393.py'
LAUNCH = './campaign-code/theory361/run-python.sh'
ADMISSION = 'campaign-code/theory389/root/native-composition-admission-v1.json'
VIEW = str(R.parent / 'poly_complex-theory405-native-review-v1')


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else R / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    path = Path(path)
    path = path if path.is_absolute() else R / path
    raw = path.read_bytes()
    return json.loads(gzip.decompress(raw) if path.suffix == '.gz' else raw)


def save(name, value, raw=False):
    path = D / name
    data = value if raw else (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + '\n').encode()
    if path.suffix == '.gz':
        data = gzip.compress(data, mtime=0)
    path.parent.mkdir(parents=True, exist_ok=True)
    need(not path.exists(), 'Immutable evidence already exists: ' + str(path))
    path.write_bytes(data)
    return pin(path)


def freeze():
    capture = read(CAPTURE)
    need(pin(CFG) == capture['current_search'], 'Opening configuration differs')
    need(pin(MANUAL) == capture['current_manual'], 'Opening manual differs')
    p = 'campaign-code/theory389/root/native-probes/'
    given = read(p + 'positive-given-v1.json')
    request = save('inputs/euler-request-v1.json', read(p + 'positive-request-v1.json'))
    goal = save('inputs/euler-goal-v1.json', read(p + 'positive-goal-v1.json'))
    cases = []
    specs = [
        ('positive', {}, 3, 'constructed', 3, 3, 0),
        ('changed', dict(a='13/17', b='2/7'), 3, 'constructed', 3, 3, 0),
        ('beta-one-sixth-one-half', dict(a='1/6', b='1/2'), 3, 'constructed', 3, 3, 0),
        ('partial', {}, 2, 'budget-stop', 2, 2, 0),
        ('hostile-zero-shape', dict(a='0'), 3, 'no-certificate', 1, 0, 0),
        ('hostile-source-sort', {}, 3, 'rejected', 0, 0, 2),
        ('zero-budget', {}, 0, 'budget-stop', 0, 0, 0),
    ]
    for name, changes, budget, status, calls, partials, code in specs:
        value = copy.deepcopy(given)
        value[0]['value'].update(changes)
        if name == 'hostile-source-sort':
            value[0]['type'] = 'Source'
        g = save('inputs/' + name + '-given-v1.json', value)
        cases.append(dict(id=name, family='shared-Euler388', given=g, request=request, goal=goal,
            checker_budget=budget, expected_status=status, expected_checker_calls=calls,
            expected_partial_constructions=partials, expected_exit_code=code,
            command=[LAUNCH, ENTRY, '--config', CFG, 'native', '--given', g['path'],
                '--request', request['path'], '--goal', goal['path'], '--execute',
                '--reviewer', 'Theory405-native-runtime-review', '--evidence', ADMISSION,
                '--checker-budget', str(budget), '--max-steps', '3']))
    source_prefix = 'campaign-code/theory367/runtime-prep/examples/t367-nygaard'
    source_files = {name: pin(source_prefix + suffix) for name, suffix in
        [('given', '-inputs.json'), ('request', '-request.json'), ('goal', '-live-goal.json')]}
    deps = [CFG, MANUAL, CAPTURE, ENTRY, WRAPPER, 'apoly/theory389_interval_native.py',
        'apoly/theory261_search.py', 'apoly/theory368_live_search_current.py',
        'apoly/theory367_live_search_current.py', 'campaign-code/theory361/run-python.sh',
        ADMISSION, 'AGENTS.md', 'discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md',
        str(Path(__file__).relative_to(R))]
    save('frozen-suite-v1.json', dict(schema='Theory405NativeProbeSuite-v1',
        automatic_promotions=0, root_adjudicated=False, frozen_configuration=pin(CFG),
        frozen_manual=pin(MANUAL), opening_capture=pin(CAPTURE), pins=[pin(x) for x in deps],
        native_cases=cases, retained_source_inputs=source_files,
        retained_source_view=VIEW, retained_source_timeout_seconds=180,
        reason='Explicit fresh Theory405 runtime audit of actual current native dispatch and no-cast boundary.',
        counts_to_verify=dict(inherited_Source_rules=427, inherited_Source_interfaces=439,
            current_entrypoint_rule_union=430, current_entrypoint_interface_union=440,
            local_supporting_engine_rules=25, local_supporting_engine_interfaces=33)))
    print('Frozen seven Euler cases and one bounded retained Source case.', flush=True)


def verify_suite():
    s = read(D / 'frozen-suite-v1.json')
    for p in s['pins']:
        need(pin(p['path']) == p, 'Changed frozen dependency: ' + p['path'])
    for c in s['native_cases']:
        for k in ('given', 'request', 'goal'):
            need(pin(c[k]['path']) == c[k], 'Changed native input')
    return s


def invoke(name, command, timeout=120):
    start = time.monotonic()
    proc = subprocess.Popen(command, cwd=R, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        start_new_session=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1',
        OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1'))
    timed_out = False
    try:
        stdout, stderr = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(proc.pid, signal.SIGTERM)
        try:
            stdout, stderr = proc.communicate(timeout=2)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            stdout, stderr = proc.communicate()
    elapsed = time.monotonic() - start
    output = save('outputs/' + name + '-stdout.json.gz', stdout, raw=True)
    error = save('outputs/' + name + '-stderr.txt', stderr, raw=True)
    receipt = dict(schema='Theory405NativeProcessReceipt-v1', command=command,
        exit_code=proc.returncode, elapsed_seconds=elapsed, timeout_seconds=timeout,
        timed_out=timed_out, stdout=output, stderr=error, automatic_promotions=0)
    ref = save('outputs/' + name + '-receipt-v1.json', receipt)
    value = json.loads(stdout) if stdout.strip() else None
    print(name, 'exit', proc.returncode, 'seconds', round(elapsed, 2), flush=True)
    return ref, value, stderr.decode(), receipt


def run_euler():
    s = verify_suite()
    base = [LAUNCH, ENTRY, '--config', CFG]
    info_ref, info, _, _ = invoke('current-info', base + ['info'])
    support_ref, support, _, _ = invoke('supporting-engine-counts', [LAUNCH, '-c',
        "import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;"
        "e=engine([]);e._verify();print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"])
    interface_ref, interfaces, _, _ = invoke('euler-interface', base + ['interfaces', '--given',
        s['native_cases'][0]['given']['path'], '--output-sort', 'DirichletInterval388'])
    ext = info['result']['native_composition_extension']
    observed = dict(inherited_Source_rules=ext['inherited_rules'],
        inherited_Source_interfaces=ext['inherited_interfaces'],
        current_entrypoint_rule_union=ext['current_entrypoint_rule_union'],
        current_entrypoint_interface_union=ext['current_entrypoint_interface_union'],
        local_supporting_engine_rules=support['rules'],
        local_supporting_engine_interfaces=support['interfaces'])
    need(observed == s['counts_to_verify'], 'Native count drift')
    need(interfaces['result']['matched_before_cap'] == 1, 'Euler interface missing')
    probes = []
    for c in s['native_cases']:
        ref, value, error, receipt = invoke('native-' + c['id'], c['command'])
        need(receipt['exit_code'] == c['expected_exit_code'], c['id'] + ': process exit mismatch ' + error)
        if c['expected_exit_code']:
            rejected = json.loads(error)
            need(rejected['status'] == 'rejected' and 'raw EulerRequest388 objects only' in rejected['reason'], 'Raw sort guard missing')
            status, calls, partials, summaries, events, residuals = 'rejected', 0, 0, [], [], [rejected['reason']]
        else:
            need(value['automatic_promotions'] == 0 and value['atlas_mutated'] is False, 'Public mutation boundary')
            native = value['result']['result']
            status, calls = native['status'], native['checker_calls']
            partials = len(native['partial_constructions'])
            summaries = []
            for key, result in native['partial_constructions'].items():
                v = result['value']
                summaries.append(dict(step=key, sort=v['sort'],
                    primitive_arithmetic_nodes=len(v.get('trace', [])),
                    interval=v.get('interval'), request=v.get('request')))
            events = [dict(rule=e['step']['rule'], status=e['result']['status'],
                result_hash=e['result_hash'], reason=e['result']['value'].get('reason')) for e in native['events']]
            residuals = native['planning_residuals']
            need(status == c['expected_status'] and calls == c['expected_checker_calls']
                and partials == c['expected_partial_constructions'], c['id'] + ': native outcome mismatch')
            if c['id'] == 'hostile-zero-shape':
                need(events[0]['status'] == 'rejected' and 'positive shape' in events[0]['reason'], 'Shape guard missing')
            if c['id'] == 'beta-one-sixth-one-half':
                need(native['result']['request']['a'] == '1/6' and native['result']['request']['b'] == '1/2', 'Changed shapes not executed')
        probes.append(dict(id=c['id'], family=c['family'], receipt=ref,
            raw_output=receipt['stdout'], expected_exit_code=c['expected_exit_code'], passed=True,
            result_status=status, budget=c['checker_budget'], actual_checker_calls=calls,
            partial_construction_count=partials, constructions=summaries, events=events,
            planning_residuals=residuals, inputs={k:c[k] for k in ('given', 'request', 'goal')}))
    save('euler-review-v1.json', dict(schema='Theory405EulerAPIObservation-v1', status='PASS',
        automatic_promotions=0, counts=observed, native_execution_probes=probes,
        actual_dispatch_info=info_ref, actual_interfaces=interface_ref,
        supporting_engine_count=support_ref, actual_native_checker_calls=sum(p['actual_checker_calls'] for p in probes)))


def run_policy():
    s = verify_suite()
    prep_ref, prep, error, prep_receipt = invoke('policy-view-prepare',
        ['python3', '-B', WRAPPER, 'prepare', '--directory', VIEW, '--config', CFG], timeout=120)
    need(prep_receipt['exit_code'] == 0, 'Policy preparation failed: ' + error)
    meta = save('policy-view-metadata-v1.json', prep)
    files = s['retained_source_inputs']
    command = ['python3', '-B', WRAPPER, 'run', '--directory', VIEW, '--', 'native',
        '--given', files['given']['path'], '--request', files['request']['path'],
        '--goal', files['goal']['path'], '--execute', '--reviewer', 'Theory405-native-runtime-review',
        '--evidence', 'campaign-code/theory405/review-runtime/native/frozen-suite-v1.json',
        '--checker-budget', '1', '--max-steps', '1']
    ref, value, error, receipt = invoke('retained-source-native', command,
        timeout=s['retained_source_timeout_seconds'])
    status = 'RESOURCE-STOP' if receipt['timed_out'] else 'PASS' if receipt['exit_code'] == 0 else 'ROUTE-ERROR'
    checks = dict(no_producer_absence_inferred=True, no_mathematical_obstruction_inferred=True)
    if status == 'PASS':
        need(value['schema'] == 'PolicyBoundSearchResult-v1' and value['returncode'] == 0
            and value['historical_verifiers_unmodified'] is True, 'Policy route wrapper differs')
        native = value['result']['result']['result']
        checks.update(native_status=native['status'], checker_calls=native['checker_calls'])
    save('retained-source-review-v1.json', dict(schema='Theory405RetainedSourceObservation-v1',
        status=status, automatic_promotions=0, preparation=prep_ref, metadata=meta,
        native_receipt=ref, frozen_configuration=pin(CFG), frozen_manual=pin(MANUAL),
        view_directory=VIEW, **checks,
        scope='One bounded actual retained Source native invocation through policy_bound_search_393 prepare/run. A resource stop is operational only.'))


def assemble():
    s = verify_suite()
    e = read(D / 'euler-review-v1.json')
    source = read(D / 'retained-source-review-v1.json')
    need(e['status'] == 'PASS', 'Euler observations failed')
    review = dict(schema='Theory405NativeAPIReview-v1', status='PASS', automatic_promotions=0,
        root_adjudicated=False, advisory_only=True, frozen_configuration=pin(CFG), frozen_manual=pin(MANUAL),
        opening_capture=pin(CAPTURE), frozen_suite=pin(D / 'frozen-suite-v1.json'),
        **e['counts'], new_native_rules=0, new_native_interfaces=0,
        actual_dispatch_info=e['actual_dispatch_info'], actual_interfaces=e['actual_interfaces'],
        supporting_engine_count=e['supporting_engine_count'],
        actual_native_checker_calls=e['actual_native_checker_calls'],
        native_execution_probes=e['native_execution_probes'],
        retained_source_observation=pin(D / 'retained-source-review-v1.json'),
        retained_source_status=source['status'],
        declared_native_admission=read(CFG)['native_composition_extension']['admission'],
        code_dependencies=[p for p in s['pins'] if p['path'].startswith(('apoly/', 'campaign-code/theory361/'))],
        count_authority='Fresh current389 info returns the admitted Source427/439 and union430/440 declarations; fresh local engine construction and _verify return25/33. Retained Source receiver verifies its own sealed427/439 guard only if the recorded policy-bound invocation finishes.',
        current_receiver_scope='The inherited typed EulerRequest388 component executes exact rational a,b on its admitted grid and bounded shared-product receiver, including a=1/6,b=1/2. This constructs a Beta enclosure and reciprocal, without casting source metadata, a Pham cycle, a period map, an original physical state, a clock, or any new Source port.',
        primitive_budget_limitation='Native checker budgets count constructor callbacks. Arithmetic trace nodes count interval primitives inside those callbacks; costs are reported separately. All Euler cases form one mathematical family.',
        non_claims=['No new native rule or interface admission.', 'No source-card-to-EulerRequest388 cast.',
            'No native Pham period or cycle construction follows from the Beta(1/6,1/2) enclosure.',
            'No theorem promotion or atlas/grammar mutation.',
            'A resource-bounded Source invocation cannot certify absence of a construction.'])
    save('../native-api-review-v1.json', review)
    print('Native API review PASS; Source status', source['status'], flush=True)


if __name__ == '__main__':
    {'freeze': freeze, 'euler': run_euler, 'policy': run_policy, 'assemble': assemble}[sys.argv[1]]()
