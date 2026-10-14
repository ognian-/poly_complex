"""Version3: prepare now; run only after explicit repaired-v3 activation/delegation.

No activation, admission, atlas mutation, corpus mutation or mathematical replay.
The three literal positive service commands consume the runtime reviewer's exact
postactivation receipts; the other ten manual commands execute here.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import ast
import copy
import gzip
import json
import re
import shlex
import subprocess
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PREP = str(HERE.relative_to(ROOT))
CONFIG = 'theory410-search-current-v3.json'
MANUAL = 'theory410-search-manual-v3.md'
TEMPLATE = 'campaign-code/theory410/root/manual-input-v1.md'
SELECTION = 'campaign-code/theory410/root/selected-records-input-v1.json'
QUALIFICATIONS = 'campaign-code/theory410/root/reviewed-record-receiver-qualifications-v1.json'
INVOCATIONS = 'campaign-code/theory410/runtime/public-invocations-v1.json'
OLD_PUBLIC = 'campaign-code/theory409/root/public-validation/review-v1.json'
PROJECTION = 'campaign-code/theory410/review-publication/after-publication-review-v3.json'
SERVICES = 'campaign-code/theory410/review-publication/public-runtime-v3/review-v1.json'
PUBLICATION = 'theory410-scoped-math-publication-v1.json'
FINISH = 'campaign-code/theory410/publication-engineering/finish_campaign_v6.py'
SUCCESSOR = 'planning/after-theory410/scope-v3.json'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def path(value):
    p = Path(value)
    p = p if p.is_absolute() else ROOT / p
    p = p.resolve()
    need(p.is_relative_to(ROOT), 'Only contained repository paths are accepted')
    return p


def pin(value):
    p = path(value)
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def raw(value):
    p = path(value)
    data = p.read_bytes()
    return gzip.decompress(data) if p.suffix == '.gz' else data


def read(value):
    return json.loads(raw(value))


def checked(ref):
    need(pin(ref['path']) == {k: ref[k] for k in ['path', 'bytes', 'sha256']},
         'Changed pinned evidence: ' + ref['path'])
    return read(ref['path'])


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def save(destination, name, value):
    target = destination / name
    data = (json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
    if target.exists():
        need(target.read_bytes() == data, 'Append-only output already differs: ' + str(target))
    else:
        target.write_bytes(data)
    return pin(target)


def recipes(text):
    result = []
    for block in re.findall(r'```(?:bash|sh)?\n(.*?)```', text, re.S):
        for line in block.splitlines():
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            argv = shlex.split(line)
            need(not any(token in argv for token in [';', '&&', '|', '>', '<']),
                 'A fenced recipe must be a literal argv command')
            need(not any(token in line for token in ['PATH.json', 'SIBLING_DIRECTORY', 'COMMAND']),
                 'A fenced recipe must have concrete arguments')
            result.append(dict(literal_command=line, command=argv))
    return result


def prepare():
    manual = recipes(path(TEMPLATE).read_text().replace('theory410-search-current-v1.json', CONFIG))
    need(len(manual) == 13, 'Expected exactly 13 frozen literal recipes')
    plan = read(INVOCATIONS)
    positives = {tuple(shlex.split(row['positive'])) for row in plan['services']}
    need(len(positives) == 3 and positives <= {tuple(r['command']) for r in manual},
         'Three exact positive service recipes must occur in manual')
    native = []
    for old in read(OLD_PUBLIC)['native_invocations']:
        kind = old['case_class']
        command = list(old['command'])
        command[command.index('--config') + 1] = CONFIG
        command[command.index('--reviewer') + 1] = 'Theory410-postactivation-routing-validation'
        inputs = [pin(command[command.index(option) + 1])
                  for option in ['--given', '--request', '--goal', '--evidence']]
        native.append(dict(case_class=kind, command=command,
                           expected_returncode=old['returncode'], inputs=inputs,
                           justification='Changed current configuration routing and guard regression only; no new mathematical credit.'))
    need({r['case_class'] for r in native} == {'positive', 'changed', 'partial', 'hostile'},
         'Four configuration-sensitive native cases required')
    selected = read(SELECTION)['records']
    quals = read(QUALIFICATIONS)['qualifications']
    need(len(selected) == 89 and len(quals) == 38, 'Installed root selection/qualification counts differ')
    result = dict(
        schema='Theory410PublicValidationExecutionPlan-v3', status='PREPARED-NOT-EXECUTED',
        automatic_promotions=0, root_adjudicated=False, actual_public_execution=False,
        implementation=pin(__file__), manual_template=pin(TEMPLATE),
        previous_preparation=pin(HERE / 'plan-v2.json'),
        manual_command_revision='Only literal explicit theory410 config v1 arguments become v3; exact final argv must match the repaired manual.',
        expected_successor_scope=SUCCESSOR,
        selection=pin(SELECTION), qualifications=pin(QUALIFICATIONS),
        service_invocation_plan=pin(INVOCATIONS), manual_commands=manual,
        literal_fenced_commands=13, reused_exact_service_commands=3,
        manual_commands_to_execute_here=10, native_cases=native,
        service_review_expected=SERVICES, projection_review_expected=PROJECTION,
        expected=dict(reviewed_records=2664, selected_records=89, qualifications=38,
                      checked_services=244, inherited_services=241, new_services=3,
                      new_native_rules=0, new_native_interfaces=0,
                      inherited_Source_rules=427, inherited_Source_interfaces=439,
                      current_entrypoint_rule_union=430, current_entrypoint_interface_union=440,
                      local_Euler_supporting_engine_rules=25, local_Euler_supporting_engine_interfaces=33),
        extra_public_commands=['full current checked-service discovery', 'current supporting-engine rule/interface count'],
        activation_gate='Execute only after root explicitly signals activation and delegates the output directory; snapshot and alias equality are independently required.',
        intended_output='campaign-code/theory410/root/public-validation/review-advisory-v1.json',
        authority='Actual public command receipts and exact published comparisons only; root adoption remains separate.')
    save(HERE, 'plan-v3.json', result)
    print('Prepared only: 13 literal recipes, 9 imported service receipts, 4 native routing classes; no public commands executed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare-only', action='store_true')
    parser.add_argument('--activation-confirmed', action='store_true')
    parser.add_argument('--output-directory')
    parser.add_argument('--service-review', default=SERVICES)
    parser.add_argument('--projection-review', default=PROJECTION)
    args = parser.parse_args()
    if args.prepare_only:
        prepare()
        return
    need(args.activation_confirmed and args.output_directory,
         'Explicit postactivation execution and delegated output directory required')
    plan = read(HERE / 'plan-v3.json')
    need(pin(__file__) == plan['implementation'], 'Prepared runner changed')
    for key in ['manual_template', 'selection', 'qualifications', 'service_invocation_plan']:
        checked(plan[key]) if key != 'manual_template' else need(pin(TEMPLATE) == plan[key], 'Manual template changed')
    configuration = read(CONFIG)
    need(configuration['schema'] in ('Theory410CurrentSearch-v1', 'Theory410CurrentSearch-v2', 'Theory410CurrentSearch-v3'), 'Actual Theory410 activation required')
    need(path('search-current.json').read_bytes() == path(CONFIG).read_bytes(), 'Configuration alias differs')
    need(path('search-manual.md').read_bytes() == path(MANUAL).read_bytes(), 'Manual alias differs')
    cfgpin, manpin = pin(CONFIG), pin(MANUAL)
    manual = recipes(path(MANUAL).read_text())
    need(manual == plan['manual_commands'], 'Published literal recipes differ from prepared plan')
    dest = path(args.output_directory)
    need(dest == ROOT / 'campaign-code/theory410/root/public-validation' or dest.is_relative_to(HERE),
         'Output must be delegated root/public-validation or this prep directory')
    dest.mkdir(parents=True, exist_ok=True)
    successor = read(SUCCESSOR)
    need(successor['current_manual'] == manpin and successor['current_search_configuration'] == cfgpin,
         'Successor v3 does not bind repaired current documents')
    publication = read(PUBLICATION)
    need(publication['cumulative_reviewed_records'] == 2664 and publication['total_checked_services'] == 244,
         'Current publication count changed')
    projection = read(args.projection_review)
    need(projection['schema'] == 'Theory410IndependentAfterPublicationReview-v1' and
         projection['status'] == 'PASS' and projection['automatic_promotions'] == 0,
         'Independent activated projection audit required')
    need(projection['configuration'] == cfgpin and projection['manual'] == manpin and
         projection['selection'] == plan['selection'] and projection['qualification_manifest'] == plan['qualifications'],
         'Independent activated projection pins differ')
    need(projection['qualification_count'] == 38 and len(projection['qualified_projection_rows']) == 38 and
         len(projection['new_qualified_ids']) == 12 and len(projection['amended_qualified_ids']) == 6 and
         len(projection['unchanged_qualified_ids']) == 20 and all(c['passed'] for c in projection['checks']),
         'Independent current qualification partition incomplete')
    service_review = read(args.service_review)
    need(service_review['status'] == 'PASS' and service_review['automatic_promotions'] == 0 and
         service_review['configuration'] == cfgpin, 'Actual service receipt configuration differs')
    expected_services = {s['id'] for s in read(INVOCATIONS)['services']}
    calls = []
    for invocation in service_review['public_invocations']:
        if 'family' not in invocation:
            continue
        command = invocation['command']
        sid = command[command.index('execute') + 1]
        input_path = command[command.index('--input') + 1]
        value = checked(invocation['output'])
        expected = 2 if invocation['kind'] == 'hostile' else 0
        need(sid in expected_services and invocation['exit_code'] == expected and
             value['status'] == ('guard-rejected' if expected else 'checked') and
             value['service'] == sid and value['automatic_promotions'] == 0 and
             value['native_source_port'] is False and value['atlas_mutated'] is False,
             'Public detached service authority or result differs')
        calls.append(dict(name=invocation['family'] + '-' + invocation['kind'], command=command,
                          returncode=invocation['exit_code'], expected_returncode=expected,
                          passed=True, output=invocation['output'], input=pin(input_path),
                          service_id=sid, case_class=invocation['kind'], automatic_promotions=0,
                          source_receipt=pin(args.service_review), executed_by='independent runtime reviewer',
                          elapsed_seconds=invocation['wall_seconds']))
    need(len(calls) == 9 and {(c['service_id'], c['case_class']) for c in calls} ==
         {(sid, kind) for sid in expected_services for kind in ['positive', 'changed', 'hostile']},
         'Exact nine service cases required')
    available = {tuple(c['command']): c for c in calls}

    def invoke(name, command, expected=0, timeout=300):
        receipt_path = dest / (name + '-receipt-v1.json')
        if receipt_path.exists():
            receipt = read(receipt_path)
            need(receipt['command'] == command and receipt['configuration'] == cfgpin and
                 receipt['expected_returncode'] == expected and receipt['passed'],
                 'Existing receipt is not this exact current command')
            need(pin(receipt['output']['path']) == receipt['output'] and
                 pin(receipt['stderr']['path']) == receipt['stderr'], 'Existing public output changed')
            output_raw = raw(receipt['output']['path'])
            return receipt, json.loads(output_raw) if output_raw.strip() else None
        start = time.monotonic()
        process = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=timeout)
        for suffix, value in [('stdout.json.gz', process.stdout), ('stderr.txt.gz', process.stderr)]:
            target = dest / (name + '-' + suffix)
            need(not target.exists(), 'Unreceipted output already exists: ' + str(target))
            target.write_bytes(gzip.compress(value, mtime=0))
        receipt = dict(name=name, command=command, returncode=process.returncode,
                       expected_returncode=expected, passed=process.returncode == expected,
                       configuration=cfgpin, output=pin(dest / (name + '-stdout.json.gz')),
                       stderr=pin(dest / (name + '-stderr.txt.gz')),
                       elapsed_seconds=time.monotonic() - start, automatic_promotions=0)
        save(dest, name + '-receipt-v1.json', receipt)
        print(name + ': exit ' + str(process.returncode), flush=True)
        need(receipt['passed'], 'Public command failed: ' + name + ': ' + process.stderr.decode(errors='replace')[:400])
        return receipt, json.loads(process.stdout) if process.stdout.strip() else None

    manual_receipts, manual_values = [], []
    reused = 0
    for index, recipe in enumerate(manual):
        command = recipe['command']
        if tuple(command) in available:
            receipt = copy.deepcopy(available[tuple(command)])
            value = checked(receipt['output'])
            reused += 1
        else:
            receipt, value = invoke('manual-' + str(index), command)
        receipt = dict(receipt, literal_fenced_command=True, literal_command=recipe['literal_command'])
        need(receipt['returncode'] == 0, 'Literal success recipe rejected')
        manual_receipts.append(receipt)
        manual_values.append(value)
        line = recipe['literal_command']
        if 'corpus_card_search.py' in line:
            need(value.get('native_checker_calls', 0) == 0, 'Corpus retrieval executed a checker')
        if 'current_field_ranker_v1.py' in line:
            need(value['native_checker_calls'] == 0 and value['atlas_mutations'] == 0 and
                 value['returned_guards_unchanged'] is True, 'Ranker authority boundary differs')
        if 'query t410-' in line:
            requested = command[command.index('query') + 1]
            need(requested in json.dumps(value), 'Literal exact-address query missed its requested row')
    need(reused == 3, 'Exactly three literal commands must reuse independent service executions')
    native = []
    for case in plan['native_cases']:
        for ref in case['inputs']:
            checked(ref)
        kind = case['case_class']
        receipt, value = invoke('native-' + kind, case['command'], case['expected_returncode'], 180)
        if kind == 'hostile':
            rejection = json.loads(raw(receipt['stderr']['path']))
            need(rejection['status'] == 'rejected' and rejection['automatic_promotions'] == 0 and
                 'raw EulerRequest388 objects only' in rejection['reason'], 'Native hostile rejected for an unexpected reason')
            checker_calls = 0
        else:
            result = value['result']['result']
            need(value['automatic_promotions'] == 0 and value['atlas_mutated'] is False and
                 result['automatic_promotions'] == 0 and
                 result['status'] == ('budget-stop' if kind == 'partial' else 'constructed'),
                 'Native current routing status or authority differs')
            checker_calls = result['checker_calls']
            need(checker_calls == (2 if kind == 'partial' else 3), 'Native checker budget differs')
        native.append(dict(receipt, case_class=kind, actual_checker_calls=checker_calls,
                           inputs=case['inputs'], scope=case['justification']))
    discovery_receipt, discovery = invoke('complete-service-discovery', [
        'python3', '-B', 'apoly/checked_source_service_qualified.py', '--config', CONFIG, 'list'])
    need(len(discovery['matches']) == 244, 'Actual public service discovery count differs')
    supporting_receipt, supporting = invoke('actual-support-counts', [
        './campaign-code/theory361/run-python.sh', '-c',
        "import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);e._verify();print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"], timeout=60)
    need(supporting == dict(rules=25, interfaces=33), 'Supporting engine rule/interface counts differ')
    info = manual_values[0]
    need(info['data'] == configuration['data'], 'Public info native data differs')
    ext = info['result']['native_composition_extension']
    counts_native = dict(new_native_rules=0, new_native_interfaces=0,
                        inherited_Source_rules=ext['inherited_rules'], inherited_Source_interfaces=ext['inherited_interfaces'],
                        current_entrypoint_rule_union=ext['current_entrypoint_rule_union'],
                        current_entrypoint_interface_union=ext['current_entrypoint_interface_union'],
                        local_Euler_supporting_engine_rules=supporting['rules'],
                        local_Euler_supporting_engine_interfaces=supporting['interfaces'])
    need(all(counts_native[k] == plan['expected'][k] for k in counts_native), 'Actual current native counts differ')
    library = checked(configuration['reviewed_frontier']['manifest'])
    records = []
    for item in library['libraries']:
        records.extend(checked(item['records'])['records'])
    by_id = {r['id']: r for r in records}
    need(len(by_id) == len(records) == 2664, 'Published library count/uniqueness differs')
    selected = checked(plan['selection'])['records']
    need(all(by_id[r['id']] == r for r in selected), 'Published records differ from exact root89 selection')
    counts = dict(total=len(records), scoped_results=sum(r['record_kind'] == 'scoped-result' for r in records),
                  pending_questions=sum(r['record_kind'] == 'pending-question' for r in records))
    need(counts == dict(total=publication['cumulative_reviewed_records'],
                       scoped_results=publication['cumulative_scoped'], pending_questions=publication['cumulative_pending']),
         'Public library status counts differ')
    public_frontier = info['result']['reviewed_frontier']
    need(public_frontier['records'] == 2664 and set(public_frontier['ids']) == set(by_id),
         'Actual public info omitted a published record')
    qualification_ids = {q['record_id'] for q in checked(plan['qualifications'])['qualifications']}
    need(set(public_frontier['current_qualified_record_ids']) == qualification_ids and len(qualification_ids) == 38,
         'Actual public info qualification addresses differ')
    registry = checked(configuration['checked_source_services']['manifest'])
    predecessor = read('atlas-deltas/theory409/checked-source-services-v1.json')
    need(len(registry['services']) == 244 and registry['services'][:241] == predecessor['services'],
         'The inherited241 service contracts changed')
    selected_receipt = save(dest, 'selected89-and-current38-comparison-v1.json', dict(
        schema='Theory410PublicSelectedAndQualifiedComparison-v1', status='PASS', automatic_promotions=0,
        selection=plan['selection'], qualifications=plan['qualifications'],
        independent_qualified_owner_audit=pin(args.projection_review),
        public_info=manual_receipts[0]['output'], selected_ids=[r['id'] for r in selected],
        qualification_ids=sorted(qualification_ids), all_selected_rows_exact=True,
        current_projection_semantics='Independent activated owner audit verifies current residual/next precedence and all historical guards.'))
    need((cfgpin, manpin) == (pin(CONFIG), pin(MANUAL)) and
         path('search-current.json').read_bytes() == path(CONFIG).read_bytes() and
         path('search-manual.md').read_bytes() == path(MANUAL).read_bytes(), 'Published aliases/snapshots changed during validation')
    review = dict(
        schema='Theory410ActualCurrentPublicReview-v1', status='PASS', automatic_promotions=0,
        root_adjudicated=False, root_adoption_required=True,
        authority='Actual postactivation public receipts and pinned independent owner audit; root adoption required.',
        current_configuration=cfgpin, current_manual=manpin, current_selected_role=plan['selection'],
        publication=pin(PUBLICATION), successor_scope=pin(SUCCESSOR), implementation=pin(__file__), execution_plan=pin(HERE / 'plan-v3.json'),
        aliases_equal_published_snapshots=True, published_manual_and_config_unchanged=True,
        aliases_mutated=False, implementations_mutated=False,
        checked_services_discovered=244, inherited_241_rows_exactly_preserved=True,
        checked_invocations=calls, independent_service_review=pin(args.service_review),
        manual_commands=manual_receipts, literal_fenced_commands=13,
        manual_commands_executed_here=10, exact_literal_service_receipts_reused=3,
        native_invocations=native, native_entrypoint=configuration['entrypoint'],
        reviewed_library=counts, current_info=manual_receipts[0], service_discovery=discovery_receipt,
        supporting_engine_observation=supporting_receipt,
        all_selected_ids_discovered=True, all_selected_records_equal_exact_root_selection=True,
        all_selected_records_equal_admitted_fields=True, all_selected_current_guards_compared=True,
        current89_fields=selected_receipt, current_required_qualification_count=38,
        current38_qualifications=pin(args.projection_review),
        all_selected_ids_exactly_retrieved=False, ranking_gain_claimed=False, goal_scope_achieved=False,
        retained_source_no_change=dict(status='FRESH-BLIND-SENTINELS-CONSUMED',
                                      source=pin('campaign-code/theory410/blind/advisory-packet-v1.json'),
                                      scope='Four standing clients remain guarded; no full inherited mathematics replay.'),
        limitations=['All89 published rows and38 current qualified addresses are checked; only the four literal manual exact-address recipes and independent audit address use queries.',
                     'Nine new-service executions are imported from pinned independent postactivation receipts; three identical argv are also the literal manual service commands.',
                     'Native executions test changed configuration routing and guard rejection, with no new mathematical or native-constructor credit.'],
        **counts_native)
    # Execute the exact closure's public-shape checker without any publication/closure action.
    tree = ast.parse(path(FINISH).read_text(), filename=FINISH)
    names = {'need', 'zero', 'public_review_counts'}
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names]
    need({node.name for node in nodes} == names, 'Closure public-shape functions missing')
    namespace = {}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), FINISH, 'exec'), namespace)
    shape = namespace['public_review_counts'](review, expected_services, publication)
    review['closure_public_shape_check'] = dict(implementation=pin(FINISH), result=shape)
    save(dest, 'review-advisory-v1.json', review)
    print('PASS: 13 literal commands, 9 service receipts, 4 native classes, 2664 rows, 38 qualifications, 244 services; root adoption pending.', flush=True)


if __name__ == '__main__':
    main()
