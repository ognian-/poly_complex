"""Independent, prospective theory399 public activation audit.

This writes only this directory, never changes public aliases, and refuses to
execute until both public aliases are the exact theory399 snapshots.
"""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import argparse, gzip, json, os, re, shlex, signal, subprocess, sys, time
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
CONFIG = 'theory399-search-current-v2.json'
MANUAL = 'theory399-search-manual-v2.md'
CONTRACTS = 'campaign-code/theory399/root/candidate-service-contracts-v1.json'
ENV = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
ANCHORS = [1, 5, 13, 15, 21, 22, 23, 24, 31, 47, 50, 56, 57, 69, 70, 72, 74, 75]

def need(value, reason):
    if not value:
        raise ValueError(reason)

def path(value):
    value = Path(value)
    return value if value.is_absolute() else ROOT / value

def pin(value):
    p = path(value); raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def read(value):
    return json.loads(path(value).read_text())

def pinned(ref):
    need(pin(ref['path']) == ref, 'Changed evidence pin: ' + ref['path'])
    return read(ref['path'])

def write(name, value, raw=False):
    p = OUT / name
    need(p.resolve().is_relative_to(OUT) and not p.is_symlink(), 'Owned public-check output required')
    p.parent.mkdir(parents=True, exist_ok=True)
    data = value if raw else (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + '\n').encode()
    need(len(data) < 100_000_000, 'Artifact exceeds decimal100MB')
    if p.exists():
        need(p.read_bytes() == data, 'Attempted immutable rewrite: ' + name)
    else:
        p.write_bytes(data)
    return pin(p)

def manual_commands(text):
    result = []
    for block in re.findall(r'```(?:bash|sh|shell)\n(.*?)```', text, re.S):
        for raw in block.splitlines():
            line = raw.strip()
            if not line or line.startswith('#'):
                continue
            argv = shlex.split(line)
            need(argv[0] in ['python3', './campaign-code/theory361/run-python.sh'] and
                 not any(s in argv for s in ['|', '||', '&&', ';', '>', '<']),
                 'Unreviewed manual shell syntax')
            result.append(dict(command=line, actual_argv=argv))
    need(result, 'No manual command found')
    return result

def prepare():
    contracts = read(CONTRACTS)
    need(len(contracts['services']) == 5, 'Five root-selected services required')
    selected_path = 'campaign-code/theory399/root/selected-records-input-v4.json'
    need(pin(selected_path)['sha256'] == 'e84e28a9284644445c662cfcd7cf5635eb6cf49cf7871b1134cd7d6a2fb5b0ef', 'Final selectedv4 planning pin differs')
    selected = read(selected_path)['records']
    native = []
    given = read('campaign-code/theory389/root/native-probes/positive-given-v1.json')
    request = read('campaign-code/theory389/root/native-probes/positive-request-v1.json')
    goal = read('campaign-code/theory389/root/native-probes/positive-goal-v1.json')
    for kind, budget, status in [('positive', 3, 'constructed'), ('changed', 3, 'constructed'),
                                 ('partial', 2, 'budget-stop'), ('hostile', 3, 'no-certificate')]:
        value = json.loads(json.dumps(given))
        value[0]['value']['a'], value[0]['value']['b'] = '2/5', '7/11'
        if kind == 'changed':
            value[0]['value']['a'], value[0]['value']['b'] = '7/11', '2/5'
        if kind == 'hostile':
            value[0]['value']['a'] = '0'
        native.append(dict(case_class=kind, checker_budget=budget, expected_status=status,
            given=write('native-' + kind + '-given-v1.json', value),
            request=write('native-' + kind + '-request-v1.json', request),
            goal=write('native-' + kind + '-goal-v1.json', goal)))
    # Public positive/changed/hostile dispatch is the changed boundary; the
    # already passed malformed-parser mathematics/transport suite is not replayed.
    malformed = []
    write('prepared-plan-v1.json', dict(schema='theory399IndependentPublicActivationPlan-v1',
        status='PREPARED-NOT-EXECUTED', automatic_promotions=0,
        contracts=pin(CONTRACTS), planning_selected=pin(selected_path),
        execution_selected_role='selected_records in root/input-versions-v1.json',
        planned_exact_query_ordinals=ANCHORS,
        planned_exact_query_ids=[next(r['id'] for r in selected if r['ordinal'] == n) for n in ANCHORS],
        service_ids=[r['id'] for r in contracts['services']], service_case_classes=['positive', 'changed', 'hostile'],
        malformed_cases=malformed, native_cases=native,
        expected_counts=dict(services=205, inherited_services=200, reviewed_records=1729,
            scoped_results=1484, pending_questions=245, new_coordinates=75, new_works=14,
            source_rules=427, source_interfaces=439, union_rules=430, union_interfaces=440,
            local_Euler_rules=25, local_Euler_interfaces=33),
        manual_plan='Freeze every literal published fenced recipe before first execution.',
        authority='Independent activation and runtime validation only; no mathematical admission.'))
    print('Prepared five services, four native routing cases and eighteen exact retrieval anchors; no public execution.', flush=True)

def invoke(name, argv, expected=0):
    target = OUT / (name + '-output-v1.json.gz')
    if target.exists():
        initial = read(OUT / 'start-v1.json')
        need(pin(CONFIG) == initial['configuration'] and pin(MANUAL) == initial['manual'],
             'Activated snapshots changed during resume')
        saved = json.loads(gzip.decompress(target.read_bytes()))
        need(saved['command'] == argv, 'Invocation arguments changed during resume')
    else:
        start = time.monotonic()
        proc = subprocess.Popen(argv, cwd=ROOT, env=ENV, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, start_new_session=True)
        try:
            stdout, stderr = proc.communicate(timeout=300)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGTERM)
            try:
                stdout, stderr = proc.communicate(timeout=3)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL); stdout, stderr = proc.communicate()
            write(name + '-timeout-v1.json', dict(command=argv, stdout=stdout, stderr=stderr,
                timeout_seconds=300, mathematical_no_path_claim=False, automatic_promotions=0))
            raise
        saved = dict(command=argv, returncode=proc.returncode, stdout=stdout, stderr=stderr,
                     seconds=time.monotonic() - start)
        write(target.name, gzip.compress((json.dumps(saved, sort_keys=True, indent=2) + '\n').encode(), mtime=0), True)
    result = dict(name=name, command=argv, returncode=saved['returncode'],
                  expected_returncode=expected, output=pin(target), passed=saved['returncode'] == expected)
    need(result['passed'], 'Unexpected CLI return: ' + name + ': ' + saved['stderr'][:500])
    value = json.loads(saved['stdout'] if saved['stdout'].strip() else saved['stderr'])
    print(name + ' PASS', flush=True)
    return result, value

def execute():
    plan = read(ROOT / 'campaign-code/theory399/publication-support-followup/public-check/prepared-plan-v1.json')
    contracts = pinned(plan['contracts'])['services']
    pinned(plan['planning_selected'])
    role_path = 'campaign-code/theory399/root/input-versions-v1.json'
    roles = read(role_path)
    need(roles['root_adjudicated'] is True and roles['automatic_promotions'] == 0,
         'Current root role map required')
    selected_role = roles['inputs']['selected_records']
    need(selected_role == plan['planning_selected'], 'Public roles do not select the exact planned final selection')
    selected = pinned(selected_role)['records']
    need(len(selected) == 75, 'Expected75 selected records')
    byid = {r['id']: r for r in selected}
    need([next(r['id'] for r in selected if r['ordinal'] == n) for n in ANCHORS] ==
         plan['planned_exact_query_ids'], 'Planned identities changed')
    need(path('search-current.json').read_bytes() == path(CONFIG).read_bytes() and
         path('search-manual.md').read_bytes() == path(MANUAL).read_bytes(), '399 aliases not activated')
    cfg = read(CONFIG)
    sys.path.insert(0, str(ROOT / 'campaign-code/theory399/publication-engineering'))
    from search_projection_validation_v2 import validate as validate_projection, validate_records
    projection = validate_projection(ROOT, cfg)
    need(projection['status'] == 'PASS', 'Current exact search projection must pass')
    need(cfg['immutable_configuration'] == CONFIG and cfg['immutable_manual'] == MANUAL,
         'Wrong current snapshot identities')
    pubpath = 'theory399-scoped-math-publication-v1.json'
    pub = read(pubpath)
    literal = manual_commands(path(MANUAL).read_text())
    manual_plan = write('manual-plan-v1.json', dict(manual=pin(MANUAL), commands=literal,
        status='FROZEN-BEFORE-LITERAL-EXECUTION', automatic_promotions=0))
    sys.path.insert(0, str(ROOT / 'apoly'))
    import checked_source_service as core
    import checked_source_service_qualified as dispatcher
    loaded = dispatcher.load(str(ROOT / 'search-current.json'))
    services, _, spec, qualifications = loaded
    old = read('atlas-deltas/theory398/checked-source-services-v1.json')['services']
    need(len(old) == 200 and len(services) == 205 and services[:200] == old,
         'Exact inherited service prefix changed')
    need([r['id'] for r in services[200:]] == plan['service_ids'], 'New service identities changed')
    for current, candidate in zip(services[200:], contracts):
        need(set(current) == set(candidate) | {'authority'} and
             all(current[k] == candidate[k] for k in candidate if k != 'authority'),
             'New implementation or guard contract changed')
        need(current['authority'] == 'Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.',
             'Root checked-instance authority mismatch')
    initial = dict(configuration=pin(CONFIG), manual=pin(MANUAL), entrypoint=pin(cfg['entrypoint']),
        registry=spec['manifest'], admission=spec['admission'], selected=selected_role,
        publication=pin(pubpath), search_encoding_admission=projection['certificate'],
        current_data={k:pin(v) for k,v in cfg['data'].items()},
        manual_plan=manual_plan, automatic_promotions=0)
    start = write('start-v1.json', initial)
    def run_manual(item):
        i, command = item
        row, value = invoke('manual-' + str(i), command['actual_argv'])
        need(value.get('automatic_promotions') == 0, 'Manual automatic-promotion boundary')
        if 'configuration' in value:
            need(value['configuration']['sha256'] == initial['configuration']['sha256'], 'Manual routed wrong configuration')
        if 'statement_proposal_v1.py' in command['command']:
            need(value['proposal_only'] is True and value['native_execution'] is False and
                 value['all_current_qualifications_retained'] is True, 'Statement helper authority boundary')
        row.update(command=command['command'], actual_argv=command['actual_argv'], literal_fenced_command=True)
        return row, value
    with ThreadPoolExecutor(max_workers=2) as pool:
        manual_results = list(pool.map(run_manual, enumerate(literal)))
    base = ['./campaign-code/theory361/run-python.sh', cfg['entrypoint']]
    info_row, info = next(((r,v) for r,v in manual_results if v.get('command') == 'info'), (None,None))
    if info is None:
        info_row, info = invoke('current-info', base + ['info'])
    need(info['data'] == cfg['data'], 'Current info data mismatch')
    library = json.loads(core.read_pin(cfg['reviewed_frontier']['manifest']))
    records = [r for lib in library['libraries'] for r in json.loads(core.read_pin(lib['records']))['records']]
    counts = dict(total=len(records), scoped_results=sum(r['record_kind'] == 'scoped-result' for r in records),
                  pending_questions=sum(r['record_kind'] == 'pending-question' for r in records))
    need(counts == dict(total=1729, scoped_results=1484, pending_questions=245), 'Expected399 written counts')
    need(counts == dict(total=pub['cumulative_reviewed_records'], scoped_results=pub['cumulative_scoped'],
                       pending_questions=pub['cumulative_pending']), 'Publication count mismatch')
    frontier = info['result']['reviewed_frontier']; nativeinfo = info['result']['native_composition_extension']
    need(frontier['records'] == 1729 and set(frontier['ids']) == {r['id'] for r in records}, 'Info inventory incomplete')
    actual = {r['id']: r for r in records}
    need(set(byid) <= set(actual), 'Missing selected current records')
    need(validate_records(selected, [actual[r['id']] for r in selected]) == projection['source_projected_hash_associations'],
         'Public records differ beyond exact zero-port encoding projection')
    fields = ['statement', 'actual_receiver', 'remaining_operand', 'guards', 'authority_class',
              'full_parent_closed', 'native_composable', 'next_exact_test']
    for ident, expected in byid.items():
        need(all(actual[ident][key] == expected[key] for key in fields), 'Published selected field differs: ' + ident)
    need([nativeinfo[k] for k in ['inherited_rules', 'inherited_interfaces',
         'current_entrypoint_rule_union', 'current_entrypoint_interface_union']] == [427,439,430,440],
         'Current native counts changed')
    coordinate = pinned(pub['coordinates'])
    need(coordinate['new_count'] == len(coordinate['records']) == 75, 'Current coordinate count mismatch')
    works_path = 'theory399-work-evidence-manifest-v1.json'; works = read(works_path)['works']
    need(len(works) == 14, 'Current work count mismatch')
    for ref in works:
        need(pin(ref['path']) == ref, 'Work evidence pin changed')
    queries = []
    for ordinal, ident in zip(ANCHORS, plan['planned_exact_query_ids']):
        row, value = invoke('exact-record-' + str(ordinal), base + ['query', ident, '--reviewed-only', '--limit', '1'])
        match = value['result']['reviewed_frontier']['matches'][0]
        need(match['id'] == ident and match['exact_address'] is True, 'Exact retrieval failed')
        need(all(match['record'][key] == byid[ident][key] for key in fields), 'Exact retrieved fields differ')
        need(type(match['record']['native_ports']) is int and match['record']['native_ports'] == 0,
             'Exact retrieval did not return canonical zero-port encoding')
        row.update(query=ident, ordinal=ordinal); queries.append(row)
    discovery_row, discovery = invoke('service-discovery', ['python3','apoly/checked_source_service_qualified.py','list'])
    need({r['id'] for r in discovery['matches']} == {r['id'] for r in services}, 'Service inventory incomplete')
    calls = []
    for service in services[200:]:
        cases = [dict(case_class=kind, input=service[kind + '_example']) for kind in plan['service_case_classes']] + plan['malformed_cases']
        for case in cases:
            kind = case['case_class']; malformed = kind.startswith('malformed-')
            expected = 2 if kind == 'hostile' or malformed else 0
            argv = ['python3','apoly/checked_source_service_qualified.py','execute',service['id'],'--input',case['input']['path']]
            row, value = invoke('service-' + service['id'] + '-' + kind, argv, expected)
            need(value['automatic_promotions'] == 0, 'Service automatic-promotion boundary')
            if malformed:
                need(value['status'] == 'rejected' and 'reason' in value, 'Malformed public input not preflight rejected')
                need('Traceback' not in json.loads(gzip.decompress(path(row['output']['path']).read_bytes()))['stderr'], 'Malformed input emitted traceback')
            else:
                need(value['service'] == service['id'] and value['schema'] == 'CheckedSourceServiceInvocation-v2' and
                     value['status'] == ('guard-rejected' if kind == 'hostile' else 'checked'), 'Public service outcome mismatch')
                need(value['configuration']['sha256'] == initial['configuration']['sha256'] and
                     value['native_source_port'] is False, 'Public service config or native boundary')
            if kind in ('positive', 'changed'):
                supplied = pinned(case['input'])
                witness = value['output']
                # Exact prior prospective checker output is the comparison target.
                # This is a fresh public routing check, not a new arithmetic claim.
                refpath = 'campaign-code/theory399/publication-support/runtime/outputs/' + service['id'] + '-' + kind + '.json'
                expected_witness = read(refpath)['result']['output']
                need(witness == expected_witness, 'Public receiver output differs from its exact reviewed implementation')
                need(witness['schema'] == service['output_schema'] and witness['automatic_promotions'] == 0,
                     'Current checked output authority boundary differs')
                row['prospective_reference'] = pin(refpath)
                row['receiver_output_semantics_checked'] = True
            row.update(service_id=service['id'], case_class=kind, input=case['input']); calls.append(row)
    native = []
    for case in plan['native_cases']:
        argv = base + ['native','--given',case['given']['path'],'--request',case['request']['path'],
            '--goal',case['goal']['path'],'--execute','--reviewer','Theory399-independent-public-review',
            '--evidence',start['path'],'--checker-budget',str(case['checker_budget']),'--max-steps','3']
        row, value = invoke('native-' + case['case_class'], argv)
        result = value['result']['result']
        need(result['status'] == case['expected_status'] and result['checker_calls'] <= case['checker_budget'],
             'Native status or budget mismatch')
        if case['case_class'] == 'partial':
            need(result['checker_calls'] == 2 and result['result'] is None and result['certificate'] is None and
                 len(result['partial_constructions']) == 2, 'Partial route overclaimed')
        if case['case_class'] == 'hostile':
            need(result['checker_calls'] == 1 and result['result'] is None, 'Hostile route shape mismatch')
        row.update(case_class=case['case_class'], input=case['given'], request=case['request'], goal=case['goal'],
                   checker_budget=case['checker_budget'], checker_calls=result['checker_calls'], result_status=result['status'])
        native.append(row)
    for key in ['configuration','manual','entrypoint','registry','admission','selected','publication','search_encoding_admission']:
        need(pin(initial[key]['path']) == initial[key], 'Pin changed during actual public audit: ' + key)
    need(dispatcher.load(str(ROOT / 'search-current.json')) == loaded, 'Registry changed during public audit')
    need(path('search-current.json').read_bytes() == path(CONFIG).read_bytes() and
         path('search-manual.md').read_bytes() == path(MANUAL).read_bytes(), 'Aliases changed during public audit')
    report = dict(schema='Theory399ActualCurrentPublicReview-v1', status='PASS', automatic_promotions=0,
        authority='Fresh independent postactivation public CLI and exact publication-integrity review; root retains mathematical admission.',
        current_configuration=initial['configuration'], current_manual=initial['manual'], current_data=cfg['data'],
        native_entrypoint=cfg['entrypoint'], current_entrypoint_rule_union=430, current_entrypoint_interface_union=440,
        inherited_Source_rules=427, inherited_Source_interfaces=439,
        local_Euler_supporting_engine_rules=25, local_Euler_supporting_engine_interfaces=33,
        aliases_equal_published_snapshots=True, published_manual_and_config_unchanged=True,
        checked_services_discovered=205, inherited_200_rows_exactly_preserved=True, reviewed_library=counts,
        new_coordinate_count=75, new_work_count=14, new_native_rules=0, new_native_interfaces=0, coordinates=pub['coordinates'], works=pin(works_path),
        all_selected_ids_discovered=True, all_selected_records_equal_admitted_fields=True,
        exact_source_to_search_encoding_projection=projection,
        failed_original_activation_receipt=pin('campaign-code/theory399/publication-support-followup/public-check/failure-receipt-v1.json'),
        all_selected_ids_exactly_retrieved=False, exact_cli_query_ordinals=ANCHORS,
        checked_invocations=calls, native_invocations=native, manual_commands=[r for r,v in manual_results],
        literal_fenced_commands=len(literal), retrieval_invocations=queries, current_info=info_row,
        service_discovery=discovery_row, start_pins=start, current_selected_role=selected_role,
        role_map=pin(role_path), planning_selected_historical=plan['planning_selected'],
        publication=pin(pubpath), implementation=pin(__file__), adapted_from=pin('campaign-code/theory398/public-validation/check_public_v1.py'), aliases_mutated=False,
        implementations_mutated=False, goal_scope_achieved=False,
        limitations=['All75 selected records were discovered and compared in full current authority fields; eighteen exact CLI anchors were sampled.',
            'Native Euler controls validate actual current dispatcher with changed rational inputs; no new native rules are admitted.',
            'Prior malformed parser and altered-dependency controls remain pinned inputs; this changed-public-state pass executes only the root-requested service and native routing cases.',
            'Written scoped results and separately callable services do not close broad research parents or benchmark gates.'])
    write('review-v1.json', report)
    files = [pin(p) for p in sorted(OUT.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name != 'seal-v1.json']
    write('seal-v1.json', dict(schema='Theory399IndependentPublicReviewSeal-v1', status='PASS', files=files, automatic_promotions=0))
    print('PASS: actual399 public aliases, ' + str(len(literal)) + ' manual recipes, 15 service calls, 4 native routing cases, 18 exact queries.', flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--execute', action='store_true')
    args = parser.parse_args()
    need(args.prepare != args.execute, 'Choose exactly one phase')
    need(not args.prepare, 'The exact frozen v1 plan is retained; v3 executes only the reviewed repaired current state')
    execute()
