"""Read-only descriptor and saved-result qualification; never run math or Source."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent
checked = set()


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def verify(ref):
    assert pin(ref['path'])['sha256'] == ref['sha256'], ref['path']
    if 'bytes' in ref:
        assert pin(ref['path'])['bytes'] == ref['bytes'], ref['path']
    checked.add((ref['path'], ref['sha256']))


def walk(value):
    if type(value) is dict:
        yield value
        for child in value.values():
            yield from walk(child)
    elif type(value) is list:
        for child in value:
            yield from walk(child)


def changed(a, b):
    return {key for key in a.keys() | b.keys() if a.get(key) != b.get(key)}


old_scope_path = 'planning/after-theory365/scope-v1.json'
scope_path = 'planning/after-theory365/scope-v2.json'
old_executed_path = 'campaign-code/theory365/execution-scope-v2.json'
executed_path = 'campaign-code/theory365/execution-scope-v3.json'
qualification_path = 'theory365-operator-examples-qualification-v1.json'
old, new = read(old_scope_path), read(scope_path)
scope_fields = {'current_manual', 'current_search_configuration', 'documentation_parent_scope',
                'historical_documentation_configuration', 'operator_documentation_qualification'}
assert changed(old, new) == scope_fields
assert {k: v for k, v in old.items() if k not in scope_fields} == {
    k: v for k, v in new.items() if k not in scope_fields}
assert old['questions'] == new['questions'] and len(new['questions']) == 63
assert old['opening_event_count'] == new['opening_event_count'] == 707
assert old['opening_prefix'] == new['opening_prefix']
verify(new['opening_prefix'])
assert new['documentation_parent_scope'] == pin(old_scope_path)
assert new['historical_documentation_configuration'] == {
    'configuration': old['current_search_configuration'], 'manual': old['current_manual']}
assert new['operator_documentation_qualification'] == pin(qualification_path)

old_executed, executed = read(old_executed_path), read(executed_path)
executed_fields = {'closure_evidence', 'documentation_parent_executed_scope',
                   'historical_closure_successor_scope', 'operator_documentation_qualification'}
assert changed(old_executed, executed) == executed_fields
assert {k: v for k, v in old_executed.items() if k not in executed_fields} == {
    k: v for k, v in executed.items() if k not in executed_fields}
assert changed(old_executed['closure_evidence'], executed['closure_evidence']) == {'successor_scope'}
assert executed['closure_evidence']['successor_scope'] == [pin(scope_path)]
assert executed['documentation_parent_executed_scope'] == pin(old_executed_path)
assert executed['historical_closure_successor_scope'] == old_executed['closure_evidence']['successor_scope']

old_config, config = read('theory365-search-current-v2.json'), read('theory365-search-current-v3.json')
assert changed(old_config, config) == {'manual', 'status', 'documentation_revision'}
assert old_config['backend'] == config['backend'] and old_config['data'] == config['data']
assert (ROOT / 'search-current.json').read_bytes() == (ROOT / 'theory365-search-current-v3.json').read_bytes()
assert (ROOT / 'search-manual.md').read_bytes() == (ROOT / 'theory365-search-manual-v3.md').read_bytes()
qualification = read(qualification_path)
assert qualification['automatic_promotions'] == 0 and qualification['new_mathematical_producer'] is False
assert qualification['source_replays_required'] == 0 and qualification['exact_live_goal_guard_unchanged'] is True
assert qualification['input_packets_and_arithmetic_goals_unchanged'] is True
assert qualification['source_query_semantics_unchanged'] is True
for example in qualification['examples']:
    direct, live = read(example['direct_engine_goal']['path']), read(example['live_cli_goal']['path'])
    assert changed(direct, live) == {'accepted_statuses'}
    assert direct['accepted_statuses'] == ['constructed']
    assert live['accepted_statuses'] == ['constructed', 'obstructed']
failed = read(qualification['preserved_failed_cli']['path'])
assert failed['exit_code'] == 2 and failed['stdout'] == ''
assert json.loads(failed['stderr']) == {
    'status': 'rejected', 'reason': 'question and independently requested goal differ', 'automatic_promotions': 0}

# Compare saved results with independently supplied literal expectation records.
# This performs JSON identity checks only; no arithmetic or constructor is run.
saved_positive = []
for index, port in ((7, 'sampling'), (8, 'metric'), (9, 'variational')):
    record = read(f'campaign-code/theory365/root/cli/continuation-v2/{index}.receipt.json')
    assert record['status'] == 'PASS' and record['actual_cli_main'] and not record['substituted_dispatch']
    assert record['exact_arithmetic_verified'] is True
    raw = read(record['raw']['path'])
    assert raw['exit_code'] == 0 and raw['actual_cli_main'] and not raw['substituted_dispatch']
    response = json.loads(raw['stdout'])
    result = response['result']['result']
    assert result['status'] == 'constructed' and result['checker_calls'] == result['checker_budget'] == 1
    assert response['atlas_mutated'] is False and response['automatic_promotions'] == 0
    supplied = read(f'campaign-code/theory365/runtime-prep/examples/t365-{port}-inputs.json')
    arithmetic = result['result']['analysis']['result']
    assert arithmetic['arithmetic'] == supplied[0]['value']['expected_goal']
    assert arithmetic['analytic_proofs_executed'] is False
    assert result['goal'] == read(qualification['examples'][index - 7]['live_cli_goal']['path'])
    verify(record['raw'])
    saved_positive.append(dict(index=index, port=port, status=result['status'], checker_calls=1,
                               arithmetic_expectation_record_equal=True))
mechanisms = read('campaign-code/theory365/root/cli/continuation-v2/10.receipt.json')
assert mechanisms['status'] == 'PASS' and mechanisms['actual_cli_main'] and not mechanisms['substituted_dispatch']
verify(mechanisms['raw'])
assert read(mechanisms['raw']['path'])['exit_code'] == 0

manifest, prior_manifest = read('discovery-frontier/manifest-v14.json'), read('discovery-frontier/manifest-v13.json')
for key in ('event_count', 'event_prefix', 'questions', 'closed', 'pending', 'publication', 'root_adjudication'):
    assert manifest[key] == prior_manifest[key], key
assert manifest['scope'] == pin(scope_path)
assert manifest['parent_manifest'] == pin('discovery-frontier/manifest-v13.json')
assert manifest['successor'] == pin('next-campaign-after-theory365-v2.md')
coverage, prior_coverage = read('theory365-frontier-coverage-v2.json'), read('theory365-frontier-coverage-v1.json')
for key in prior_coverage:
    if key not in {'executed', 'successor'}:
        assert coverage[key] == prior_coverage[key], key
assert coverage['executed'] == pin(executed_path) and coverage['successor'] == pin(scope_path)
assert coverage['documentation_parent'] == pin('theory365-frontier-coverage-v1.json')
old_readable = (ROOT / 'next-campaign-after-theory365.md').read_text()
readable = (ROOT / 'next-campaign-after-theory365-v2.md').read_text()
assert readable.startswith(old_readable.replace(old_scope_path, scope_path))
for question in new['questions']:
    assert question['question'] in readable and question['root_theory365_next_action'] in readable
frontier = read('research-frontier-current.json')
assert frontier['commitment_scope'] == pin(scope_path)
assert frontier['frontier_manifest'] == pin('discovery-frontier/manifest-v14.json')
assert frontier['scope'] == pin('next-campaign-after-theory365-v2.md')
assert executed_path in frontier['closure'] and scope_path in frontier['validate']
activation = read('theory365-search-activation-v3.json')
old_activation = read('theory365-search-activation-v2.json')
original_activation = read('theory365-search-activation-v1.json')
assert qualification['backend_unchanged'] == old_activation['unchanged_backend']
assert qualification['services_unchanged'] == old_activation['unchanged_service']
assert qualification['search_dependencies_unchanged'] == old_activation['unchanged_dependency']
assert qualification['runtime_dependencies_unchanged'] == original_activation['runtime_dependencies']
assert config['data'] == old_activation['unchanged_data']
assert activation['parent'] == pin('theory365-search-activation-v2.json')
assert activation['source_replays'] == 0 and activation['native_semantics_unchanged'] is True
assert activation['new_producer_change'] is False and activation['exact_live_goal_equality_unchanged'] is True
assert activation['qualification'] == pin(qualification_path)
prior_final = read('campaign-code/theory365/review/continuity/final-continuity-receipt-v2.json')
assert prior_final['status'] == 'PASS'
for ref in prior_final['pins']:
    verify(ref)
changed_records = [new[key] for key in scope_fields]
changed_records += [executed[key] for key in executed_fields if key != 'closure_evidence']
changed_records += [executed['closure_evidence']['successor_scope']]
changed_records += [qualification, manifest, coverage, activation,
                    read('campaign-code/theory365/root/cli/receipt-v2.json')]
for record in changed_records:
    for ref in walk(record):
        if 'path' in ref and 'sha256' in ref:
            verify(ref)

official_validate = read('campaign-code/theory365/review/continuity/documentation-official-validate-v1.json')
official_closure = read('campaign-code/theory365/review/continuity/documentation-official-closure-v1.json')
assert official_validate['status'] == official_closure['status'] == 'PASS'
assert official_validate['pending'] == 63 and official_closure['attempted'] == 63

output = OWN / 'documentation-qualification-receipt-v2.json'
assert not output.exists()
receipt = dict(
    schema='Theory365IndependentDocumentationQualification-v2', status='PASS',
    created_utc=datetime.now(timezone.utc).isoformat(), automatic_promotions=0,
    inherited_full_review=pin('campaign-code/theory365/review/continuity/final-continuity-receipt-v2.json'),
    scope_changed_fields=sorted(scope_fields), executed_changed_fields=sorted(executed_fields),
    current_configuration_changed_fields=['documentation_revision', 'manual', 'status'],
    full_questions_facets_routes_watches_prefix_unchanged=True, ledger_events=707,
    pending_parent_questions=63, source_backend_instances=0, source_queries_replayed=0,
    mathematical_receipts_replayed=0, native_executions_replayed=0,
    saved_native_positive_results=saved_positive, saved_mechanism_recipe_status='PASS',
    direct_engine_goals_preserved=True, exact_live_goal_equality_guard_unchanged=True,
    preserved_cli_rejection_verified=True, backend_data_services_dependencies_unchanged=True,
    verified_pins=len(checked), official_validate='PASS', official_closure='PASS',
    authority='Append-only documentation/descriptor/pointer and saved-receipt identity only; no new mathematics admitted',
    pins=[pin(path) for path in (scope_path, executed_path, qualification_path,
        'discovery-frontier/manifest-v14.json', 'theory365-frontier-coverage-v2.json',
        'next-campaign-after-theory365-v2.md', 'theory365-search-activation-v3.json',
        'campaign-code/theory365/review/continuity/documentation-official-validate-v1.json',
        'campaign-code/theory365/review/continuity/documentation-official-closure-v1.json',
        str(Path(__file__).relative_to(ROOT)))]
)
output.write_text(json.dumps(receipt, sort_keys=True, indent=2) + '\n')
print('PASS bounded documentation qualification; Source/math/native replays=0; pins=' + str(len(checked)))
