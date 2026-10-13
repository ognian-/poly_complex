"""Final current393v2 public validation after root-admitted append-only route repair.

Preparation freezes plans only. Execution uses current aliases, not a candidate
configuration, and cannot write outside this validation directory.
"""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
import argparse, gzip, json, os, re, shlex, subprocess, sys, uuid

R = Path(__file__).resolve().parents[3]
D = R / 'campaign-code/theory393/root/public-validation'
sys.dont_write_bytecode = True
sys.path.insert(0, str(R / 'apoly'))
import checked_source_service as core
import checked_source_service_qualified as public

ENV = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
           MKL_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
CONFIG = 'theory393-search-current-v2.json'
MANUAL = 'theory393-search-manual-v2.md'
SELECTED = 'campaign-code/theory393/root/selected-records-input-v1.json'
PROPOSED = 'campaign-code/theory393/root/proposed-service-registry-v2.json'
ADMISSION = 'campaign-code/theory393/root/current-search-snapshots-v1.json'
WRAPPER = 'apoly/policy_bound_search_393.py'
OLD_CONFIG = 'theory393-search-current-v1.json'
OLD_MANUAL = 'theory393-search-manual-v1.md'


def need(ok, why):
    if not ok:
        raise ValueError(why)


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else R / path
    need(path.resolve().is_relative_to(R), 'Repository-contained pin required')
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads((R / path).read_bytes())


def save(name, value, raw=False):
    path = D / name
    need(path.resolve().is_relative_to(D), 'Validation directory only')
    data = value if raw else (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n').encode()
    need(len(data) < 100_000_000, 'Artifact exceeds decimal 100 MB')
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        need(path.read_bytes() == data, 'Immutable output differs: ' + name)
    else:
        with path.open('xb') as handle:
            handle.write(data)
    return pin(path)


def manual_commands(text):
    commands = []
    for block in re.findall(r'```(?:bash|sh|shell)\n(.*?)```', text, flags=re.S):
        pending = ''
        for raw in block.splitlines():
            line = raw.strip()
            if not line or line.startswith('#'):
                continue
            if line.endswith('\\'):
                pending += line[:-1] + ' '
                continue
            literal = pending + line
            pending = ''
            argv = shlex.split(literal)
            need(not any(t in {'|', '||', '&&', ';', '>', '>>', '<'} for t in argv), 'Unreviewed shell syntax')
            need(argv and argv[0] in {'python', 'python3', './campaign-code/theory361/run-python.sh'}, 'Unsupported manual command')
            need(not any('PATH.json' in t or 'SIBLING_DIRECTORY' in t for t in argv), 'Manual placeholder')
            commands.append(dict(command=literal, actual_argv=argv))
        need(not pending, 'Unterminated command continuation')
    return commands


def prepare():
    manual = MANUAL
    commands = manual_commands((R / manual).read_text())
    need(len(commands) >= 10, 'Literal manual recipes required')
    old = read('atlas-deltas/theory392/checked-source-services-v1.json')['services']
    rows = read(PROPOSED)['services']
    need(rows[:len(old)] == old and len(old) == 186 and len(rows) == 188, 'Exact 186-service prefix required')
    records = read(SELECTED)['records']
    need([r['ordinal'] for r in records] == list(range(1, 73)), 'Complete ordered 72-clause selection required')
    request = read('campaign-code/theory389/root/native-probes/positive-request-v1.json')
    goal = read('campaign-code/theory389/root/native-probes/positive-goal-v1.json')
    native_given = read('campaign-code/theory389/root/native-probes/positive-given-v1.json')
    source = [dict(id='new-euler-positive',family='Euler-enclosure',literal_input=native_given,checker_budget=3),
              dict(id='new-euler-budget2',family='Euler-enclosure',literal_input=native_given,checker_budget=2)]
    hostile_given = json.loads(json.dumps(native_given))
    hostile_given[0]['value']['a'] = '0'
    source.append(dict(id='new-euler-zero',family='Euler-enclosure',literal_input=hostile_given,checker_budget=3))
    cases = []
    for row in source:
        if row['family'] != 'Euler-enclosure':
            continue
        kind = {'new-euler-positive': 'positive', 'new-euler-budget2': 'partial', 'new-euler-zero': 'hostile'}[row['id']]
        given = save('native-' + kind + '-given-v1.json', row['literal_input'])
        cases.append(dict(case_class=kind, given=given,
                          request=save('native-' + kind + '-request-v1.json', request),
                          goal=save('native-' + kind + '-goal-v1.json', goal),
                          checker_budget=row['checker_budget'],
                          expected_status={'positive': 'constructed', 'partial': 'budget-stop', 'hostile': 'no-certificate'}[kind]))
    need(len(cases) == 3, 'Three inherited Euler controls required')
    changed = json.loads(json.dumps(next(row['literal_input'] for row in source if row['id'] == 'new-euler-positive')))
    changed[0]['value']['a'], changed[0]['value']['b'] = changed[0]['value']['b'], changed[0]['value']['a']
    cases.append(dict(case_class='changed', given=save('native-changed-given-v1.json', changed),
                      request=save('native-changed-request-v1.json', request),
                      goal=save('native-changed-goal-v1.json', goal), checker_budget=3,
                      expected_status='constructed'))
    plan = dict(schema='Theory393PostactivationPreparedPlan-v1', status='PREPARED-NOT-EXECUTED',
                draft_manual=pin(manual), proposed_registry=pin(PROPOSED), selected=pin(SELECTED),
                adjudication=pin('campaign-code/theory393/root/mathematical-adjudication-v1.md'),
                commands=commands, native_cases=cases, current_record_queries=[r['id'] for r in records],
                planned_service_cases=[dict(service=r['id'], case_class=k, input=r[k + '_example'])
                                       for r in rows[186:] for k in ['positive', 'changed', 'hostile']],
                activation_notification_required=True, no_current_alias_checks_performed=True,
                authorized_policy_view_directory=str(R.parent / ('poly-complex-theory393-public-review-' + uuid.uuid4().hex[:12])),
                automatic_promotions=0)
    plan['supersedes_incomplete_plan'] = pin(D / 'prepared-plan-v1.json')
    plan['current_snapshot_admission'] = pin(ADMISSION)
    plan['changed_dependency'] = pin(WRAPPER)
    plan['published_configuration'] = pin(OLD_CONFIG)
    plan['published_manual'] = pin(OLD_MANUAL)
    result = save('prepared-plan-v3.json', plan)
    print(json.dumps(dict(status=plan['status'], plan=result, commands=len(commands), services=6, native=4, queries=72)))


def run(name, argv, expected=0):
    name = 'current-v2-' + name
    try:
        proc = subprocess.run(argv, cwd=R, capture_output=True, text=True, timeout=300, env=ENV)
    except subprocess.TimeoutExpired as error:
        save(name + '-timeout-v1.json', dict(command=argv, timeout_seconds=300,
             stdout=str(error.stdout), stderr=str(error.stderr), status='RESOURCE-STOP',
             mathematical_obstruction_claimed=False, automatic_promotions=0))
        raise
    result = dict(command=argv, returncode=proc.returncode, stdout=proc.stdout, stderr=proc.stderr)
    output = save(name + '-output-v1.json.gz', gzip.compress((json.dumps(result, indent=2, sort_keys=True) + '\n').encode(), mtime=0), True)
    row = dict(name=name, command=argv, returncode=proc.returncode, expected_returncode=expected,
               output=output, passed=proc.returncode == expected)
    need(row['passed'], 'CLI exit differs: ' + name + ': ' + proc.stderr[:500] + proc.stdout[:500])
    try:
        value = json.loads(proc.stdout if proc.stdout.strip() else proc.stderr)
    except json.JSONDecodeError:
        value = None
    return row, value


def service_case(task):
    row, kind = task
    argv = ['python3', 'apoly/checked_source_service_qualified.py', 'execute', row['id'], '--input', row[kind + '_example']['path']]
    report, value = run('service-' + row['id'] + '-' + kind, argv, 2 if kind == 'hostile' else 0)
    need(value['schema'] == 'CheckedSourceServiceInvocation-v2' and value['service'] == row['id'], 'Service identity')
    need(value['status'] == ('guard-rejected' if kind == 'hostile' else 'checked'), 'Service outcome')
    need(value['automatic_promotions'] == 0 and value['atlas_mutated'] is False and value['native_source_port'] is False, 'Service authority boundary')
    need(value['configuration']['sha256'] == pin(CONFIG)['sha256'], 'Service alias routed another configuration')
    if kind != 'hostile':
        need(value['output']['schema'] == row['output_schema'], 'Service output schema')
    report.update(service_id=row['id'], case_class=kind, input=row[kind + '_example'])
    return report


def execute():
    planned = read(str((D / 'prepared-plan-v3.json').relative_to(R)))
    for key in ['draft_manual', 'proposed_registry', 'selected', 'adjudication']:
        need(pin(planned[key]['path']) == planned[key], 'Prepared input changed: ' + key)
    roles = read('campaign-code/theory393/root/input-versions-v1.json')
    contract = read('campaign-code/theory393/root/publication-contract-v1.json')
    need(roles['inputs']['selected_records'] == planned['selected'], 'Root selected role changed after preparation')
    need(contract['mathematical_adjudication'] == planned['adjudication'], 'Root adjudication role changed after preparation')
    cfg = read(CONFIG)
    need(contract['record_count'] == 72 and contract['new_checked_services'] == 2 and contract['work_count'] == 13, 'Contract counts')
    need(cfg['schema'] in {'Theory393CurrentSearch-v1', 'Theory393CurrentSearch-v2'} and cfg['immutable_configuration'] == CONFIG and cfg['immutable_manual'] == MANUAL, 'Theory393 immutable configuration required')
    need((R / 'search-current.json').read_bytes() == (R / CONFIG).read_bytes() and (R / 'search-manual.md').read_bytes() == (R / MANUAL).read_bytes(), 'Activation must precede execution')
    publication = read('theory393-scoped-math-publication-v1.json')
    need(planned['current_snapshot_admission'] == pin(ADMISSION), 'Root snapshot admission changed')
    admission = read(ADMISSION)
    need(admission['root_adjudicated'] is True and admission['automatic_promotions'] == 0, 'Root snapshot admission required')
    need(planned['changed_dependency'] == pin(WRAPPER), 'Repaired wrapper changed')
    rendered = (R / planned['draft_manual']['path']).read_text()
    for key, value in dict(total=publication['cumulative_reviewed_records'], scoped=publication['cumulative_scoped'],
                           pending=publication['cumulative_pending'], new_records=publication['scoped_mathematical_records'],
                           new_services=publication['new_checked_services'], services=publication['total_checked_services']).items():
        rendered = rendered.replace('{' + key + '}', str(value))
    need((R / MANUAL).read_text() == rendered, 'Current manual differs from frozen prepared snapshot')
    oldcfg = read(OLD_CONFIG)
    allowed = {'documentation_revision','immutable_configuration','immutable_manual','manual','policy_bound_native_search'}
    changed = {k for k in set(oldcfg) | set(cfg) if oldcfg.get(k) != cfg.get(k)}
    need(set(admission['allowed_changed_configuration_keys']) == allowed and changed == allowed, 'Unadmitted configuration change')
    need(admission['current_snapshots'] == dict(configuration=pin(CONFIG), manual=pin(MANUAL)) and admission['published_snapshots'] == dict(configuration=pin(OLD_CONFIG), manual=pin(OLD_MANUAL)), 'Snapshot admission pins differ')
    need(admission['mathematical_publication'] == pin('theory393-scoped-math-publication-v1.json') and admission['native_and_mathematical_data_unchanged'] is True and admission['historical_snapshots_preserved'] is True, 'Snapshot mathematical/history boundary differs')
    semantic_fields = ['backend','entrypoint','data','data_dependency','reviewed_frontier','checked_source_services','native_composition_extension','runtime_revision','current_written_atlas','current_written_grammar','current_written_coordinates','root_input_versions','automatic_promotions']
    need(all(cfg[k] == oldcfg[k] for k in semantic_fields), 'Mathematical/native/retrieval semantics changed; full new retrieval required')
    need(pin(OLD_CONFIG) == planned['published_configuration'] and pin(OLD_MANUAL) == planned['published_manual'], 'Published v1 snapshots changed')
    need(publication['new_native_rules'] == publication['new_native_interfaces'] == 0, 'No new native admission')
    coordinates = read(publication['coordinates']['path'])
    specifications = read(contract['coordinate_specification']['path'])['coordinates']
    need(len(coordinates['records']) == coordinates['new_count'] == contract['coordinate_count'] == len(specifications), 'Coordinate cardinality differs')
    need([(r['name'], r['carrier'], r['values']) for r in coordinates['records']] == [tuple(s) for s in specifications], 'Current coordinate specification changed')
    assembly = read(roles['inputs']['record_assembly']['path'])
    groups = assembly['work_groups']
    workmanifest = read('theory393-work-evidence-manifest-v1.json')
    work_numbers = [g['number'] for g in groups]
    need(work_numbers == list(range(contract['first_work_number'], contract['first_work_number'] + contract['work_count'])), 'Actual work number range differs')
    need([r['path'] for r in workmanifest['works']] == ['work-' + str(n) + '.md' for n in work_numbers], 'Published work manifest differs')
    need(workmanifest['parent'] == pin('theory392-work-evidence-manifest-v1.json') and workmanifest['publication'] == pin('theory393-scoped-math-publication-v1.json'), 'Append-only work ancestry differs')
    for ref in workmanifest['works']:
        need(pin(ref['path']) == ref, 'Changed work record')
    grouped_ids = [rid for group in groups for rid in group['record_ids']]
    need(len(grouped_ids) == len(set(grouped_ids)) == len(planned['current_record_queries']) and set(grouped_ids) == set(planned['current_record_queries']), 'Work groups omit or duplicate current clauses')
    loaded = public.load(str(R / 'search-current.json'))
    rows, _, spec, quals = loaded
    old = read('atlas-deltas/theory392/checked-source-services-v1.json')['services']
    need(rows[:186] == old and len(rows) == 188, 'Published service prefix')
    proposed = read(PROPOSED)['services']
    need(rows == proposed, 'Published contracts differ from fresh reviewed candidate contracts')
    initial = dict(configuration=pin(CONFIG), manual=pin(MANUAL), registry=spec['manifest'], admission=spec['admission'],
                   current_data={key: pin(path) for key, path in cfg['data'].items()},
                   implementation=pin(__file__), source_runtime=pin('apoly/current_atlas_search_389.py'), automatic_promotions=0)
    start = save('start-v2.json', initial)
    base = ['./campaign-code/theory361/run-python.sh', cfg['entrypoint']]
    info_row, info = run('current-info', base + ['info'])
    need(info['configuration']['sha256'] == initial['configuration']['sha256'], 'Info used another configuration')
    need(info['data'] == cfg['data'], 'Current data routing differs')
    need(cfg['data'] == read('theory392-search-current-v1.json')['data'], 'Inherited Source data routing changed')
    for key, ref in initial['current_data'].items():
        need(info['result']['data_pins'][key] == {'path': ref['path'], 'sha256': ref['sha256']}, 'Current info data pin differs: ' + key)
    frontier = info['result']['reviewed_frontier']
    nativeinfo = info['result']['native_composition_extension']
    library = json.loads(core.read_pin(cfg['reviewed_frontier']['manifest']))
    records = [r for lib in library['libraries'] for r in json.loads(core.read_pin(lib['records']))['records']]
    counts = dict(total=len(records), scoped_results=sum(r['record_kind'] == 'scoped-result' for r in records),
                  pending_questions=sum(r['record_kind'] == 'pending-question' for r in records))
    need(counts == dict(total=1284, scoped_results=1039, pending_questions=245), 'Expected actual library counts')
    need(counts == dict(total=publication['cumulative_reviewed_records'], scoped_results=publication['cumulative_scoped'], pending_questions=publication['cumulative_pending']), 'Publication counts')
    need(frontier['records'] == counts['total'] and set(frontier['ids']) == {r['id'] for r in records}, 'Public info IDs incomplete')
    selected = read(SELECTED)['records']
    selected_by_id = {r['id']: r for r in selected}
    need(set(selected_by_id) <= {r['id'] for r in records}, 'Selected IDs missing')
    qualsids = cfg['reviewed_frontier']['required_qualification_record_ids']
    need(set(qualsids) == set(frontier['current_qualified_record_ids']), 'Current qualification IDs differ')
    ids = list(dict.fromkeys(qualsids + planned['current_record_queries']))

    original_start = read(str((D / 'start-v1.json').relative_to(R)))
    need(original_start['configuration'] == pin(OLD_CONFIG) and original_start['source_runtime'] == pin('apoly/current_atlas_search_389.py'), 'Original actual frontend/config pin changed')
    queries = []
    for index, ident in enumerate(ids):
        path = D / ('query-' + str(index) + '-output-v1.json.gz')
        raw = json.loads(gzip.decompress(path.read_bytes()))
        command = base + ['query', ident, '--reviewed-only', '--limit', '1']
        need(raw['command'] == command and raw['returncode'] == 0, 'Original exact public query differs')
        data = json.loads(raw['stdout'])
        need(data['configuration']['sha256'] == pin(OLD_CONFIG)['sha256'], 'Original query did not use actual publishedv1')
        matches = data['result']['reviewed_frontier']['matches']
        need(matches and matches[0]['id'] == ident and matches[0]['exact_address'] is True, 'Exact original query identity differs')
        rec = matches[0]['record']
        if ident in qualsids:
            need(rec.get('current_receiver_qualification') is not None, 'Original mandatory qualification absent')
        if ident in selected_by_id:
            for key in ['actual_receiver','statement','remaining_operand','guards','authority_class','full_parent_closed','native_composable','inherited_receiver_description']:
                need(rec[key] == selected_by_id[ident][key], 'Current selected text differs from exact original retrieval')
        queries.append(dict(name='query-' + str(index), command=command, returncode=0, expected_returncode=0, output=pin(path), passed=True, query=ident, qualified_record=ident in qualsids, corrected_current_record=ident in selected_by_id, actual_invocation_configuration=pin(OLD_CONFIG), current_applicability='Exact same reviewed-frontier, native, service and Source data; root-admitted wrapper/documentation repair only. This invocation ran on actualv1; no v2 invocation is claimed.'))
    listrow, discovered = run('service-discovery', ['python3', 'apoly/checked_source_service_qualified.py', 'list'])
    need({r['id'] for r in discovered['matches']} == {r['id'] for r in rows}, 'Service discovery incomplete')
    with ThreadPoolExecutor(max_workers=3) as pool:
        checked = list(pool.map(service_case, [(r, k) for r in rows[186:] for k in ['positive', 'changed', 'hostile']]))
    native = []
    for case in planned['native_cases']:
        kind = case['case_class']
        argv = base + ['native', '--given', case['given']['path'], '--request', case['request']['path'], '--goal', case['goal']['path'],
                       '--execute', '--reviewer', 'Theory393-independent-publication-review', '--evidence', start['path'],
                       '--checker-budget', str(case['checker_budget']), '--max-steps', '3']
        row, data = run('native-' + kind, argv)
        result = data['result']['result']
        need(result['status'] == case['expected_status'] and result['checker_calls'] <= case['checker_budget'], 'Native outcome: ' + kind)
        if kind == 'partial':
            need(result['checker_calls'] == 2 and result['result'] is None and result['certificate'] is None and len(result['partial_constructions']) == 2, 'Useful partial boundary')
        if kind == 'hostile':
            need(result['checker_calls'] == 1 and result['result'] is None, 'Positive shape guard')
        row.update(case_class=kind, result_status=result['status'], checker_calls=result['checker_calls'], input=case['given'])
        native.append(row)
    # This rejects a live-root path as a historical policy view before any mutation.
    badpolicy, badvalue = run('invalid-policy-view', ['python3', WRAPPER, 'run', '--directory', str(R), '--', 'info'], 2)
    need(badvalue['status'] == 'rejected' and 'distinct nonsymlink sibling' in badvalue['reason'], 'Invalid policy view not rejected at location guard')
    # Current public query without reviewed-only attempts the Source owner and must
    # reject the historical AGENTS digest at the live root.
    sourceguard, sourcevalue = run('live-root-historical-policy-rejection', base + ['query', 't393-conditional-dpp-chain-checker', '--limit', '1'], 2)
    need(sourcevalue['status'] == 'rejected' and 'AGENTS.md' in sourcevalue['reason'], 'Historical Source owner failed at an unexpected guard')
    view = planned['authorized_policy_view_directory']
    need(not Path(view).exists(), 'Policy view must be a fresh unique directory')
    viewprepare, preparedview = run('authorized-policy-view-prepare', ['python3', WRAPPER, 'prepare', '--directory', view, '--config', CONFIG])
    need(preparedview['configuration_sha256'] == initial['configuration']['sha256'] and preparedview['only_substitution'] == 'AGENTS.md' and preparedview['automatic_promotions'] == 0, 'Authorized view identity differs')
    viewrun, viewresult = run('authorized-policy-view-info', ['python3', WRAPPER, 'run', '--directory', view, '--', 'info'])
    need(viewresult['schema'] == 'PolicyBoundSearchResult-v1' and viewresult['returncode'] == 0 and viewresult['historical_verifiers_unmodified'] is True and viewresult['view'] == preparedview, 'Authorized view execution failed')
    need(preparedview['schema'] == 'HistoricalPolicySearchView-v2' and preparedview['qualified_entrypoint'] == pin(cfg['entrypoint']) and preparedview['policy_wrapper'] == pin(WRAPPER), 'Repaired view endpoint/wrapper not pinned')
    need(viewresult['argv'][1] == cfg['entrypoint'] and viewresult['result']['configuration']['sha256'] == initial['configuration']['sha256'], 'Wrong current frontend/configuration inside repaired wrapper')
    priorplan = read(str((D / 'prepared-plan-v1.json').relative_to(R)))
    oldview = priorplan['authorized_policy_view_directory']
    legacyrow, legacyvalue = run('legacy-view-retains-refusal', ['python3','apoly/policy_bound_search.py','run','--directory',oldview,'--','info'], 2)
    need(legacyvalue['returncode'] == 2 and 'Invalid reviewed-frontier authority boundary' in legacyvalue['stderr'], 'Old wrapper/view history changed')
    commands = manual_commands((R / MANUAL).read_text())
    need(commands == planned['commands'], 'Literal recipes changed')

    def manual(task):
        index, command = task
        row, value = run('manual-' + str(index), command['actual_argv'])
        row.update(command=command['command'], actual_argv=command['actual_argv'], literal_fenced_command=True)
        if 'campaign-code/theory393/review-runtime/statement_proposal_v1.py' in command['actual_argv']:
            argv = command['actual_argv']
            need(argv[argv.index('--config') + 1] == 'search-current.json', 'Helper recipe must explicitly use current alias')
            need(value['schema'] == 'Theory393StatementProposal-v1' and value['proposal_only'] is True and value['automatic_promotions'] == 0 and value['atlas_mutated'] is False and value['native_execution'] is False and value['executable_binding_inferred'] is False and value['all_current_qualifications_retained'] is True, 'Helper authority boundary differs')
            current = {r['id']: r for r in records}
            for match in value['matches']:
                if match['id'] in selected_by_id:
                    for key in ['actual_receiver', 'statement', 'remaining_operand', 'guards']:
                        need(match['record'][key] == selected_by_id[match['id']][key], 'Helper changed current qualified receiver')
                need(match['id'] in current, 'Helper returned nonpublished record')
            row.update(current_helper_recipe=True, full_qualified_records_retained=True, proposal_only=True)
        return row

    with ThreadPoolExecutor(max_workers=3) as pool:
        manuals = list(pool.map(manual, enumerate(commands)))
    need(sum(r.get('current_helper_recipe', False) for r in manuals) == 1, 'Exactly one current helper recipe required')
    need(public.load(str(R / 'search-current.json')) == loaded, 'Service policy changed during review')
    need(pin(CONFIG) == initial['configuration'] and pin(MANUAL) == initial['manual'], 'Published configuration/manual changed')
    need(admission['published_snapshots'] == dict(configuration=pin(OLD_CONFIG), manual=pin(OLD_MANUAL)), 'Historical published snapshots changed during review')
    need((R / 'search-current.json').read_bytes() == (R / CONFIG).read_bytes() and (R / 'search-manual.md').read_bytes() == (R / MANUAL).read_bytes(), 'Public aliases changed')
    need([nativeinfo[k] for k in ['inherited_rules', 'inherited_interfaces', 'current_entrypoint_rule_union', 'current_entrypoint_interface_union']] == [427, 439, 430, 440], 'Native count qualification changed')
    report = dict(schema='Theory393ActualCurrentPublicReview-v1', status='PASS',
                  authority='Independent actual postactivation public CLI checks; root alone admits mathematics.',
                  current_configuration=initial['configuration'], current_manual=initial['manual'], current_data=cfg['data'],
                  native_entrypoint=cfg['entrypoint'], current_entrypoint_rule_union=430, current_entrypoint_interface_union=440,
                  inherited_Source_rules=427, inherited_Source_interfaces=439,
                  local_Euler_supporting_engine_rules=25, local_Euler_supporting_engine_interfaces=33,
                  aliases_equal_published_snapshots=True, published_manual_and_config_unchanged=True,
                  checked_services_discovered=len(rows), reviewed_library=counts, all_selected_ids_discovered=True,
                  all_72_selected_ids_exactly_retrieved=True, qualification_ids=qualsids,
                  checked_invocations=checked, native_invocations=native,
                  policy_rejections=[badpolicy, sourceguard, legacyrow], manual_commands=manuals,
                  authorized_policy_view=dict(directory=view, setup=viewprepare, info=viewrun, only_substitution='AGENTS.md', scope='Current configuration routing and historical verification only; no old Source proof replay.'),
                  published_coordinate_count=contract['coordinate_count'], published_work_count=contract['work_count'], first_work_number=contract['first_work_number'],
                  work_evidence_manifest=pin('theory393-work-evidence-manifest-v1.json'),
                  literal_fenced_commands=len(manuals), retrieval_invocations=queries,
                  current_info=info_row, service_discovery=listrow, start_pins=start,
                  current_snapshot_admission=pin(ADMISSION), published_configuration=pin(OLD_CONFIG), published_manual=pin(OLD_MANUAL),
                  retrieval_configuration_qualification=dict(actual_invocation_snapshot=pin(OLD_CONFIG), current_snapshot=pin(CONFIG), semantic_fields_exactly_equal=semantic_fields, exact_original_raw_traces_revalidated=True, original_start=pin(D / 'start-v1.json'), repair_only=True),
                  original_refusal=pin(D / 'authorized-policy-view-info-output-v1.json.gz'), prepared_plan=pin(D / 'prepared-plan-v3.json'),
                  selected=pin(SELECTED), publication=pin('theory393-scoped-math-publication-v1.json'), publication_contract=pin('campaign-code/theory393/root/publication-contract-v1.json'), implementation=pin(__file__), automatic_promotions=0,
                  aliases_mutated=False, implementations_mutated=False, goal_scope_achieved=False,
                  limitations=['Public checked instances remain separately callable and do not become native Source composition.',
                               'Inherited Euler controls test current routing; unchanged Source mathematics is not replayed.',
                               'All selected written qualifications are checked for exact retrieval, not reproved by retrieval.',
                               'No whole binding, broader parent, benchmark gate or enclosing five-campaign goal is closed.'])
    result = save('review-v1.json', report)
    print(json.dumps(dict(status='PASS', review=result, checked=len(checked), native=len(native), manual=len(manuals), queries=len(queries))))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--execute-after-root-activation', action='store_true')
    args = parser.parse_args()
    need(args.prepare != args.execute_after_root_activation, 'Choose one explicit phase')
    prepare() if args.prepare else execute()
