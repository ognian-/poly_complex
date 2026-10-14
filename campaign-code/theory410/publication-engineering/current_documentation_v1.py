"""Exact root-admitted Theory410 deployment repair; no authority or file writes."""
from copy import deepcopy

D = 'campaign-code/theory410/'
ADMISSION = D + 'root/current-documentation-admission-v1.json'
IMPLEMENTATION = D + 'publication-engineering/current_documentation_v1.py'
FINALIZER = D + 'publication-engineering/finish_campaign_v6.py'
OPERATOR = 'apoly/reviewed_frontier_qualified.py'
ORIGINAL_PATHS = dict(configuration='theory410-search-current-v1.json',
                      manual='theory410-search-manual-v1.md',
                      successor='planning/after-theory410/scope-v1.json')
INTERMEDIATE_PATHS = dict(configuration='theory410-search-current-v2.json',
                     manual='theory410-search-manual-v2.md',
                     successor='planning/after-theory410/scope-v2.json')
CURRENT_PATHS = dict(configuration='theory410-search-current-v3.json',
                     manual='theory410-search-manual-v3.md',
                     successor='planning/after-theory410/scope-v3.json')
ORIGINAL_NATIVE = 'campaign-code/theory389/root/native-composition-admission-v1.json'
CURRENT_NATIVE = D + 'root/inherited-native-reader-compatibility-v1.json'
NATIVE_REASON = 'Theory410 updates only the read-only reviewed-field projection dependency. All inherited Euler389 rules, interfaces, signatures, guards, mathematical reviews, runtime reviews and other dependencies remain exact. This is reader compatibility and admits zero new native rules or interfaces.'
REPAIR_NOTE = '''
This deployment revision repairs current operator dependency pins after the
reviewed-field projection changed. It preserves the original dependency list
as historical metadata and leaves mathematical records, qualification rows,
service receivers and native guards unchanged. The thirteen literal recipes
below are checked against this current configuration. Historical manuals keep
their historical configurations as evidence; they are not guaranteed to run
against a changed live backend. To reuse an unchanged historical input schema
or example with the current installation, explicitly supply
`--config theory410-search-current-v2.json` to a command supporting that option.
'''


def need(ok, message):
    if not ok:
        raise ValueError(message)


def repaired_configuration(original, original_ref, operator_ref):
    result = deepcopy(original)
    history = 'historical_theory410_deployment_dependencies_v1'
    need(history not in result, 'Deployment repair already applied')
    dependencies = original['reviewed_frontier']['operator_dependencies']
    result[history] = dict(configuration=deepcopy(original_ref),
                          operator_dependencies=deepcopy(dependencies),
                          ranking_operator_dependency=deepcopy(original['reviewed_frontier_ranking_helper']['operator_dependency']))
    unique = {}
    for item in dependencies:
        current = operator_ref if item['path'] == OPERATOR else item
        need(current['path'] not in unique or unique[current['path']] == current,
             'Conflicting untouched operator dependency')
        unique[current['path']] = deepcopy(current)
    need(OPERATOR in unique, 'Original reviewed operator dependency missing')
    result['reviewed_frontier']['operator_dependencies'] = list(unique.values())
    result['reviewed_frontier_ranking_helper']['operator_dependency'] = deepcopy(operator_ref)
    result.update(documentation_revision='theory410-v2',
                  immutable_configuration=INTERMEDIATE_PATHS['configuration'],
                  immutable_manual=INTERMEDIATE_PATHS['manual'], manual=INTERMEDIATE_PATHS['manual'])
    return result


def repaired_manual(original):
    text = original.replace(ORIGINAL_PATHS['configuration'], INTERMEDIATE_PATHS['configuration'])
    first, rest = text.split('\n', 1)
    return first + '\n' + REPAIR_NOTE + rest


def repaired_successor(original, original_ref, configuration_ref, manual_ref):
    result = deepcopy(original)
    need('previous_documentation_scope' not in result, 'Successor repair already applied')
    result.update(current_search_configuration=deepcopy(configuration_ref),
                  current_manual=deepcopy(manual_ref),
                  previous_documentation_scope=deepcopy(original_ref),
                  scope_id='after-theory410-complete-scope-v2')
    return result


def final_configuration(intermediate, intermediate_ref, native_ref):
    result = deepcopy(intermediate)
    need('previous_deployment_configuration' not in result, 'Native reader repair already applied')
    result['native_composition_extension']['admission'] = deepcopy(native_ref)
    result.update(documentation_revision='theory410-v3',
                  immutable_configuration=CURRENT_PATHS['configuration'],
                  immutable_manual=CURRENT_PATHS['manual'], manual=CURRENT_PATHS['manual'],
                  previous_deployment_configuration=deepcopy(intermediate_ref))
    return result


def final_manual(intermediate):
    return intermediate.replace(INTERMEDIATE_PATHS['configuration'], CURRENT_PATHS['configuration'])


def final_successor(intermediate, intermediate_ref, configuration_ref, manual_ref):
    result = deepcopy(intermediate)
    result.update(current_search_configuration=deepcopy(configuration_ref),
                  current_manual=deepcopy(manual_ref),
                  previous_documentation_scope=deepcopy(intermediate_ref),
                  scope_id='after-theory410-complete-scope-v3')
    return result


def compatible_native_admission(original, original_ref, operator_ref):
    result = deepcopy(original)
    need(sum(ref['path'] == OPERATOR for ref in original['dependencies']) == 1,
         'Exactly one inherited reader dependency required')
    result['dependencies'] = [deepcopy(operator_ref) if ref['path'] == OPERATOR else deepcopy(ref)
                              for ref in original['dependencies']]
    result.update(prior_admission=deepcopy(original_ref), compatibility_reason=NATIVE_REASON)
    return result


def unchanged_native_extension(current, captured, pin):
    expected = deepcopy(captured)
    need(captured['admission'] == pin(ORIGINAL_NATIVE), 'Captured native admission differs')
    expected['admission'] = pin(CURRENT_NATIVE)
    return current == expected


def resolve_current_documents(read, pin, read_text):
    """Validate every exact role and the entire allowed no-math-change transform."""
    admission = read(ADMISSION)
    need(admission.get('schema') == 'Theory410CurrentDocumentationAdmission-v1'
         and admission.get('root_adjudicated') is True
         and admission.get('adjudicated_by') == 'root', 'Explicit root documentation admission required')
    need(type(admission.get('automatic_promotions')) is int
         and admission['automatic_promotions'] == 0, 'Documentation promotion boundary')
    for field in ['mathematical_records_unchanged', 'qualifications_unchanged',
                  'service_domains_unchanged', 'native_guards_unchanged',
                  'literal_questions_predicates_and_ledger_unchanged']:
        need(admission.get(field) is True, 'Repair invariant absent: ' + field)
    for field in ['mathematical_authority_changed', 'new_research_credit', 'goal_complete']:
        need(admission.get(field) is False, 'Repair authority expansion: ' + field)

    def checked(ref, expected_path):
        need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'}
             and ref['path'] == expected_path, 'Wrong exact documentary role: ' + expected_path)
        need(type(ref['bytes']) is int and ref['bytes'] > 0
             and type(ref['sha256']) is str and pin(expected_path) == ref,
             'Changed documentary pin: ' + expected_path)
        return ref

    for key, path in [('implementation', IMPLEMENTATION), ('closure_implementation', FINALIZER),
                      ('operator', OPERATOR), ('publication', 'theory410-scoped-math-publication-v1.json'),
                      ('services', 'atlas-deltas/theory410/checked-source-services-v1.json'),
                      ('qualifications', D + 'root/reviewed-record-receiver-qualifications-v1.json'),
                      ('official_successor_review', D + 'root/official-successor-check-v3.json'),
                      ('original_native_admission', ORIGINAL_NATIVE),
                      ('current_native_admission', CURRENT_NATIVE),
                      ('candidate_public_route_preflight', D + 'review-publication/search-repair/candidate-v3-probes/review-v1.json'),
                      ('original_closure_review_adoption', D + 'root/closure-review-adoption-v1.json')]:
        checked(admission[key], path)
    need(read(admission['official_successor_review']['path']).get('status') == 'PASS',
         'Repaired successor must pass its actual official check')
    for key, paths in [('original', ORIGINAL_PATHS), ('intermediate', INTERMEDIATE_PATHS), ('current', CURRENT_PATHS)]:
        need(type(admission.get(key)) is dict and set(admission[key]) == set(paths),
             'Exact documentary role set required: ' + key)
        for role, path in paths.items():
            checked(admission[key][role], path)
    preflight = read(admission['candidate_public_route_preflight']['path'])
    need(preflight.get('status') == 'PASS' and preflight.get('automatic_promotions') == 0
         and preflight.get('service_execution_calls') == 0
         and len(preflight.get('calls', [])) == 9
         and all(call.get('passed') is True for call in preflight['calls'])
         and {call['name'] for call in preflight['calls']} == {
             'info', 'exact-query', 'ranker-bm25', 'ranker-current-weighted',
             'native-positive', 'native-changed', 'native-partial', 'native-hostile', 'service-discovery'}
         and all(preflight['configuration'][key] == admission['current']['configuration'][key]
                 for key in ['bytes', 'sha256']), 'Exact candidate public route preflight required')
    checked(preflight['configuration'], D + 'review-publication/search-repair/theory410-search-current-v3.json')
    for call in preflight['calls']:
        for key in ['stdout', 'stderr']:
            checked(call[key], call[key]['path'])
    original = read(ORIGINAL_PATHS['configuration'])
    intermediate = read(INTERMEDIATE_PATHS['configuration'])
    current = read(CURRENT_PATHS['configuration'])
    need(intermediate == repaired_configuration(original, admission['original']['configuration'], admission['operator']),
         'Configuration repair changes an unadmitted field')
    need(current == final_configuration(intermediate, admission['intermediate']['configuration'], admission['current_native_admission']),
         'Native reader configuration repair changes an unadmitted field')
    native = read(CURRENT_NATIVE)
    need(native == compatible_native_admission(read(ORIGINAL_NATIVE), admission['original_native_admission'], admission['operator']),
         'Inherited native compatibility changes an unadmitted field')
    for ref in native['dependencies'] + native['evidence']:
        checked(ref, ref['path'])
    for ref in current['reviewed_frontier']['operator_dependencies']:
        checked(ref, ref['path'])
    need(current['checked_source_services']['manifest'] == admission['services']
         and current['reviewed_frontier']['current_receiver_qualifications'] == admission['qualifications'],
         'Unchanged service or qualification manifest differs')
    need(read_text(INTERMEDIATE_PATHS['manual']) == repaired_manual(read_text(ORIGINAL_PATHS['manual'])),
         'Manual repair changes unadmitted prose or commands')
    need(read_text(CURRENT_PATHS['manual']) == final_manual(read_text(INTERMEDIATE_PATHS['manual'])),
         'Final manual repair changes unadmitted prose or commands')
    need(read(INTERMEDIATE_PATHS['successor']) == repaired_successor(
        read(ORIGINAL_PATHS['successor']), admission['original']['successor'],
        admission['intermediate']['configuration'], admission['intermediate']['manual']),
         'Intermediate successor repair changes questions, predicates, ledger or other fields')
    need(read(CURRENT_PATHS['successor']) == final_successor(
        read(INTERMEDIATE_PATHS['successor']), admission['intermediate']['successor'],
        admission['current']['configuration'], admission['current']['manual']),
         'Successor repair changes questions, predicates, ledger or other fields')
    return deepcopy(CURRENT_PATHS)
