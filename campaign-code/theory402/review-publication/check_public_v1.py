"""Independent, prospective theory402 public activation audit.

This writes only this directory, never changes public aliases, and refuses to
execute until both public aliases are the exact theory402 snapshots.
"""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import argparse, gzip, json, os, re, shlex, signal, subprocess, sys, time
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent / 'actual-v1'
CONFIG = 'theory402-search-current-v1.json'
MANUAL = 'theory402-search-manual-v1.md'
CONTRACTS = 'campaign-code/theory402/root/candidate-service-contracts-v2.json'
ENV = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
ANCHORS = [1, 7, 17, 25, 31, 34, 36, 42, 51, 52, 56, 64, 66, 67, 71, 72, 74, 75]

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

def prepare(selected_path,manual_input):
    contracts = read(CONTRACTS)
    need(len(contracts['services']) == 1, 'One root-selected service required')
    need(type(selected_path)is str and re.fullmatch(r'campaign-code/theory402/root/selected-records-input-v[1-9][0-9]*\.json',selected_path),'Explicit root selection version required')
    need(type(manual_input)is str and re.fullmatch(r'campaign-code/theory402/root/manual-input-v[1-9][0-9]*\.md',manual_input),'Explicit root manual input required')
    root_contract=read('campaign-code/theory402/root/publication-contract-v1.json')
    need(root_contract['root_adjudicated']is True and root_contract['record_count']==75,'Root publication contract required')
    selected = read(selected_path)['records']
    literal = manual_commands(path(manual_input).read_text())
    optional_admission = read('theory401-search-current-v1.json')['reviewed_frontier_ranking_helper']['admission']['path']
    admission = read(optional_admission)
    need(admission['root_adjudicated'] is True and admission['default_backend_changed'] is False, 'Root optional-only admission required')
    helper = admission['approved_fragment']['entrypoint']
    need(pin(helper['path']) == helper, 'Prospective optional helper pin changed')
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
    write('prepared-plan-v1.json', dict(schema='theory402IndependentPublicActivationPlan-v1',
        status='PREPARED-NOT-EXECUTED', automatic_promotions=0,
        contracts=pin(CONTRACTS), planning_selected=pin(selected_path),
        root_manual_input=pin(manual_input), literal_manual_commands=literal,
        literal_fenced_commands=len(literal), optional_search_admission=pin(optional_admission),
        closure_implementation=pin('campaign-code/theory402/publication-engineering/finish_campaign_v9.py'),
        execution_selected_role='selected_records in root/input-versions-v1.json',
        planned_exact_query_ordinals=ANCHORS,
        planned_exact_query_ids=[next(r['id'] for r in selected if r['ordinal'] == n) for n in ANCHORS],
        service_ids=[r['id'] for r in contracts['services']], service_case_classes=['positive', 'changed', 'hostile'],
        malformed_cases=malformed, native_cases=native,
        expected_counts=dict(services=213, inherited_services=212, reviewed_records=1954,
            scoped_results=1709, pending_questions=245, new_coordinates=root_contract['coordinate_count'], new_works=root_contract['work_count'],
            source_rules=427, source_interfaces=439, union_rules=430, union_interfaces=440,
            local_Euler_rules=25, local_Euler_interfaces=33),
        manual_plan='Freeze every literal published fenced recipe before first execution.',
        authority='Independent activation and runtime validation only; no mathematical admission.'))
    print('Prepared one service, four native routing cases and eighteen exact retrieval anchors; no public execution.', flush=True)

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

def execute(activation_ack=False):
    need(activation_ack, 'Root activation signal must precede --root-activation-confirmed')
    plan = read(OUT / 'prepared-plan-v1.json')
    contracts = pinned(plan['contracts'])['services']
    pinned(plan['planning_selected'])
    role_path = 'campaign-code/theory402/root/input-versions-v1.json'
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
         path('search-manual.md').read_bytes() == path(MANUAL).read_bytes(), '402 aliases not activated')
    cfg = read(CONFIG)
    need(cfg['immutable_configuration'] == CONFIG and cfg['immutable_manual'] == MANUAL,
         'Wrong current snapshot identities')
    pubpath = 'theory402-scoped-math-publication-v1.json'
    pub = read(pubpath)
    need(path(MANUAL).read_bytes() == path(plan['root_manual_input']['path']).read_bytes(), 'Published manual differs from root frozen manual')
    need(pin(plan['root_manual_input']['path']) == plan['root_manual_input'], 'Root manual changed after preparation')
    literal = manual_commands(path(MANUAL).read_text())
    need(literal == plan['literal_manual_commands'] and len(literal) == plan['literal_fenced_commands'], 'Literal manual plan changed')
    optional_admission = pinned(plan['optional_search_admission'])
    expected_optional = read('theory401-search-current-v1.json')['reviewed_frontier_ranking_helper']
    need(expected_optional['admission']==plan['optional_search_admission'],'Retained optional admission differs')
    need(cfg.get('reviewed_frontier_ranking_helper') == expected_optional, 'Inherited optional helper metadata changed')
    need(cfg['entrypoint'] == read('theory401-search-current-v1.json')['entrypoint'], 'Public default backend changed')
    for key in ['evaluation', 'independent_review', 'proposal', 'operator_dependency', 'question_freeze']:
        need(pin(optional_admission[key]['path']) == optional_admission[key], 'Optional helper metadata pin changed: ' + key)
    need(pin(optional_admission['approved_fragment']['entrypoint']['path']) == optional_admission['approved_fragment']['entrypoint'], 'Optional helper implementation changed')
    manual_plan = write('manual-plan-v1.json', dict(manual=pin(MANUAL), commands=literal,
        status='FROZEN-BEFORE-LITERAL-EXECUTION', automatic_promotions=0))
    sys.path.insert(0, str(ROOT / 'apoly'))
    import checked_source_service as core
    import checked_source_service_qualified as dispatcher
    loaded = dispatcher.load(str(ROOT / 'search-current.json'))
    services, _, spec, qualifications = loaded
    old = read('atlas-deltas/theory401/checked-source-services-v1.json')['services']
    need(len(old) == 212 and len(services) == 213 and services[:212] == old,
         'Exact inherited service prefix changed')
    need([r['id'] for r in services[212:]] == plan['service_ids'], 'New service identities changed')
    for current, candidate in zip(services[212:], contracts):
        need(set(current) == set(candidate) | {'authority'} and
             all(current[k] == candidate[k] for k in candidate if k != 'authority'),
             'New implementation or guard contract changed')
        need(current['authority'] == 'Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.',
             'Root checked-instance authority mismatch')
    initial = dict(configuration=pin(CONFIG), manual=pin(MANUAL), entrypoint=pin(cfg['entrypoint']),
        registry=spec['manifest'], admission=spec['admission'], selected=selected_role,
        publication=pin(pubpath),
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
    need(counts == dict(total=1954, scoped_results=1709, pending_questions=245), 'Expected402 written counts')
    need(counts == dict(total=pub['cumulative_reviewed_records'], scoped_results=pub['cumulative_scoped'],
                       pending_questions=pub['cumulative_pending']), 'Publication count mismatch')
    frontier = info['result']['reviewed_frontier']; nativeinfo = info['result']['native_composition_extension']
    need(frontier['records'] == 1954 and set(frontier['ids']) == {r['id'] for r in records}, 'Info inventory incomplete')
    actual = {r['id']: r for r in records}
    need(set(byid) <= set(actual), 'Missing selected current records')
    need(selected == [actual[r['id']] for r in selected], 'Full public records differ from exact current root selection')
    fields = ['statement', 'actual_receiver', 'remaining_operand', 'guards', 'authority_class',
              'full_parent_closed', 'native_composable', 'next_exact_test']
    for ident, expected in byid.items():
        need(all(actual[ident][key] == expected[key] for key in fields), 'Published selected field differs: ' + ident)
    need([nativeinfo[k] for k in ['inherited_rules', 'inherited_interfaces',
         'current_entrypoint_rule_union', 'current_entrypoint_interface_union']] == [427,439,430,440],
         'Current native counts changed')
    supporting_path = 'campaign-code/theory402/review-runtime/native/outputs/supporting-engine-counts.json'
    supporting = read(supporting_path)
    need(supporting['exit_code'] == 0 and supporting['stdout'] == {'rules':25,'interfaces':33}, 'Frozen supporting-engine observation differs')
    coordinate = pinned(pub['coordinates'])
    need(coordinate['new_count'] == len(coordinate['records']) == plan['expected_counts']['new_coordinates'], 'Current coordinate count mismatch')
    works_path = 'theory402-work-evidence-manifest-v1.json'; works = read(works_path)['works']
    need(len(works) == plan['expected_counts']['new_works'], 'Current work count mismatch')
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
    for service in services[212:]:
        cases = [dict(case_class=kind, input=service[kind + '_example']) for kind in plan['service_case_classes']] + plan['malformed_cases']
        for case in cases:
            kind = case['case_class']; malformed = kind.startswith('malformed-')
            expected = 2 if kind == 'hostile' or malformed else 0
            argv = ['python3','-B','apoly/checked_source_service_qualified.py','execute',service['id'],'--input',case['input']['path']]
            reused = next(((dict(r), v) for r, v in manual_results if r['actual_argv'] == argv), None)
            if reused is not None:
                row, value = reused
                need(row['returncode'] == expected, 'Reused manual service exit differs')
                row['reused_literal_manual_invocation'] = True
            else:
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
            if not malformed:
                need(value['output']['schema'] == service['output_schema'] and
                     value['output']['status'] == ('guard-rejected' if kind == 'hostile' else 'checked') and
                     value['output']['automatic_promotions'] == 0 and value['output']['native_ports'] == 0,
                     'Nested checked-instance status or authority differs')
            if kind in ('positive', 'changed'):
                supplied = pinned(case['input'])
                witness = value['output']
                # Exact prior prospective checker output is the comparison target.
                # This is a fresh public routing check, not a new arithmetic claim.
                refpath = 'campaign-code/theory402/review-runtime/outputs/' + kind + '.json'
                expected_witness = read(refpath)['qualified_dispatch']['stdout']['output']
                need(witness == expected_witness, 'Public receiver output differs from its exact reviewed implementation')
                need(witness['schema'] == service['output_schema'] and witness['automatic_promotions'] == 0,
                     'Current checked output authority boundary differs')
                row['prospective_reference'] = pin(refpath)
                row['receiver_output_semantics_checked'] = True
            row.update(service_id=service['id'], case_class=kind, input=case['input']); calls.append(row)
    native = []
    for case in plan['native_cases']:
        argv = base + ['native','--given',case['given']['path'],'--request',case['request']['path'],
            '--goal',case['goal']['path'],'--execute','--reviewer','Theory402-independent-public-review',
            '--evidence',start['path'],'--checker-budget',str(case['checker_budget']),'--max-steps','3']
        row, value = invoke('native-' + case['case_class'], argv)
        need(value['automatic_promotions'] == 0 and value['configuration']['sha256'] == initial['configuration']['sha256'], 'Native config or promotion boundary differs')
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
    optional_rows = [(r, v) for r, v in manual_results if 'current_field_ranker_v1.py' in r['command']]
    need(len(optional_rows) == 2 and {v.get('mode') for _,v in optional_rows} == {'bm25','current-weighted'},
         'Both literal optional BM25 and current-weighted recipes required')
    from reviewed_frontier_qualified import QualifiedReviewedFrontier
    owner = QualifiedReviewedFrontier(cfg)
    try:
        qualified = {r['id']: owner.current_view(r) for r in owner._records}
        for optional_row, optional_value in optional_rows:
            need(optional_value['schema'] == 'Theory401AdditiveQualifiedRanking-v1' and
                 optional_value['library_records'] == 1954 and
                 optional_value['native_checker_calls'] == 0 and optional_value['atlas_mutations'] == 0 and
                 optional_value['returned_guards_unchanged'] is True and
                 optional_value['exact_record_or_parent_precedes_text'] is True,
                 'Optional current retrieval shape or authority differs')
            need(optional_value['matches'], 'Literal optional recipe returned no matches')
            for match in optional_value['matches']:
                need(match['record'] == qualified[match['id']], 'Optional helper changed a qualified row or guard')
        owner.verify()
    finally:
        owner.close()
    optional_review = dict(status='PASS', admission=plan['optional_search_admission'],
        invocations=[r for r,v in optional_rows], actual_library_records=1954, public_default_backend_unchanged=True,
        modes=['bm25','current-weighted'],complete_returned_qualified_rows_unchanged=True, native_checker_calls=0,
        automatic_promotions=0, metadata_qualification=optional_admission['metadata_qualification'],
        current_ranking_improvement_claim=False,
        historical_evaluation_scope='Retained Theory401 optional helper/admission. Current recipes are operational guard-preservation checks; the separately frozen Theory402 relevance study retains its own scope.')
    for key in ['configuration','manual','entrypoint','registry','admission','selected','publication']:
        need(pin(initial[key]['path']) == initial[key], 'Pin changed during actual public audit: ' + key)
    need(dispatcher.load(str(ROOT / 'search-current.json')) == loaded, 'Registry changed during public audit')
    need(path('search-current.json').read_bytes() == path(CONFIG).read_bytes() and
         path('search-manual.md').read_bytes() == path(MANUAL).read_bytes(), 'Aliases changed during public audit')
    report = dict(schema='Theory402ActualCurrentPublicReview-v1', status='PASS', automatic_promotions=0,
        authority='Fresh independent postactivation public CLI and exact publication-integrity review; root retains mathematical admission.',
        current_configuration=initial['configuration'], current_manual=initial['manual'], current_data=cfg['data'],
        native_entrypoint=cfg['entrypoint'], current_entrypoint_rule_union=430, current_entrypoint_interface_union=440,
        inherited_Source_rules=427, inherited_Source_interfaces=439,
        local_Euler_supporting_engine_rules=25, local_Euler_supporting_engine_interfaces=33,
        supporting_engine_observation=pin(supporting_path),
        aliases_equal_published_snapshots=True, published_manual_and_config_unchanged=True,
        checked_services_discovered=213, inherited_212_rows_exactly_preserved=True, reviewed_library=counts,
        new_coordinate_count=plan['expected_counts']['new_coordinates'], new_work_count=plan['expected_counts']['new_works'], new_native_rules=0, new_native_interfaces=0, coordinates=pub['coordinates'], works=pin(works_path),
        all_selected_ids_discovered=True, all_selected_records_equal_admitted_fields=True,
        all_selected_records_equal_exact_root_selection=True,
        all_selected_ids_exactly_retrieved=False, exact_cli_query_ordinals=ANCHORS,
        checked_invocations=calls, native_invocations=native, manual_commands=[r for r,v in manual_results],
        literal_fenced_commands=len(literal), retrieval_invocations=queries, current_info=info_row,
        optional_search_review=optional_review,
        service_discovery=discovery_row, start_pins=start, current_selected_role=selected_role,
        role_map=pin(role_path), planning_selected_historical=plan['planning_selected'],
        publication=pin(pubpath), implementation=pin(__file__), adapted_from=pin('campaign-code/theory401/public-validation/check_public_v1.py'), aliases_mutated=False,
        implementations_mutated=False, goal_scope_achieved=False,
        limitations=['All75 selected records were discovered and compared in full current authority fields; eighteen exact CLI anchors were sampled.',
            'Native Euler controls validate actual current dispatcher with changed rational inputs; no new native rules are admitted.',
            'Prior malformed parser and altered-dependency controls remain pinned inputs; this changed-public-state pass executes only the root-requested service and native routing cases.',
            'Written scoped results and separately callable services do not close broad research parents or benchmark gates.'])
    write('review-v1.json', report)
    files = [pin(p) for p in sorted(OUT.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name != 'seal-v1.json']
    write('seal-v1.json', dict(schema='Theory402IndependentPublicReviewSeal-v1', status='PASS', files=files, automatic_promotions=0))
    print('PASS: actual402 public aliases, ' + str(len(literal)) + ' manual recipes, 3 service cases, 4 native routing cases, 18 exact queries.', flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--root-activation-confirmed', action='store_true')
    parser.add_argument('--selection',help='Exact root-selected input version for prepare')
    parser.add_argument('--manual-input',help='Exact root-authored manual input for prepare')
    args = parser.parse_args()
    need(args.prepare != args.execute, 'Choose exactly one phase')
    prepare(args.selection,args.manual_input) if args.prepare else execute(args.root_activation_confirmed)
