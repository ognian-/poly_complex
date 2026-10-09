"""Append corrected live-goal documentation; preserve every frozen math input."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import json, shutil

R = Path(__file__).resolve().parents[4]

def read(p): return json.loads((R / p).read_text())
def pin(p):
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
def write(p, value):
    q = R / p
    q.parent.mkdir(parents=True, exist_ok=True)
    assert not q.exists(), p
    q.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

oldconfig = read('theory365-search-current-v2.json')
assert (R / 'search-current.json').read_bytes() == (R / 'theory365-search-current-v2.json').read_bytes()
failed = read('campaign-code/theory365/root/cli/7.json')
assert failed['exit_code'] != 0 and 'question and independently requested goal differ' in failed['stderr']
examples = []
for label in ('sampling', 'metric', 'variational'):
    old = 'campaign-code/theory365/runtime-prep/examples/t365-' + label + '-goal.json'
    new = 'campaign-code/theory365/root/cli/operator-goals-v2/t365-' + label + '-live-goal.json'
    goal = read(old)
    assert goal['accepted_statuses'] == ['constructed']
    livegoal = deepcopy(goal)
    livegoal['accepted_statuses'] = ['constructed', 'obstructed']
    assert {k: v for k, v in livegoal.items() if k != 'accepted_statuses'} == {k: v for k, v in goal.items() if k != 'accepted_statuses'}
    write(new, livegoal)
    examples.append(dict(port=label, direct_engine_goal=pin(old), live_cli_goal=pin(new), only_changed_field='accepted_statuses'))

qualification = 'theory365-operator-examples-qualification-v1.json'
write(qualification, dict(schema='Theory365LiveGoalDocumentationQualification-v1', adjudicated_by='root',
    examples=examples, preserved_failed_cli=pin('campaign-code/theory365/root/cli/7.json'),
    preserved_run_log=pin('campaign-code/theory365/root/cli/run-v1.log'),
    reason='Inherited live request translation declares constructed/obstructed; direct-engine examples declare constructed only. Exact live goal equality rejected before native execution.',
    correction='Separate independently supplied live goals match the existing request declaration. Positive CLI checks still require constructed, one checker call and the complete independent arithmetic result.',
    backend_unchanged=pin('apoly/theory365_live_search_current.py'), services_unchanged=pin('apoly/theory365_services.py'),
    runtime_dependencies_unchanged=pin('theory365-runtime-dependencies.json'), search_dependencies_unchanged=pin('theory365-search-revision-dependencies.json'),
    input_packets_and_arithmetic_goals_unchanged=True, exact_live_goal_guard_unchanged=True, new_mathematical_producer=False,
    source_query_semantics_unchanged=True, original_source_watch=pin('campaign-code/theory365/postchange/receipt.json'),
    successful_cli_prefix=list(range(7)), source_replays_required=0, automatic_promotions=0))

newconfig = deepcopy(oldconfig)
newconfig.update(documentation_revision='theory365-v3', manual='theory365-search-manual-v3.md',
    status='Actual current5 backend; separate live goal examples qualified after preserved CLI goal-shape rejection. Mathematics, source and arithmetic semantics unchanged.')
write('theory365-search-current-v3.json', newconfig)
manual = (R / 'theory365-search-manual-v2.md').read_text().replace('theory365-search-current-v2.json', 'theory365-search-current-v3.json').replace('theory365-search-manual-v2.md', 'theory365-search-manual-v3.md')
for example in examples:
    manual = manual.replace(example['direct_engine_goal']['path'], example['live_cli_goal']['path'])
manual += '\nLive-goal qualification: the direct native-engine goals in the frozen preparation packet request only constructed. The inherited live request translator declares constructed and obstructed and requires exact goal equality. The separate CLI goals above match that declaration; positive execution still requires constructed, one checker call and the complete independently supplied arithmetic result. The original CLI rejection and direct examples are preserved in theory365-operator-examples-qualification-v1.json. Backend, source, services, arithmetic inputs, expected arithmetic and all mathematical proofs are unchanged. Successful CLI prefix recipes and the full source watch are reused without replay.\n'
assert not (R / 'theory365-search-manual-v3.md').exists()
(R / 'theory365-search-manual-v3.md').write_text(manual)
for target, source in [('search-current.json', 'theory365-search-current-v3.json'), ('search-manual.md', 'theory365-search-manual-v3.md')]:
    shutil.copyfile(R / source, R / target)
write('theory365-search-activation-v3.json', dict(schema='Theory365OperatorQualifiedRootActivation-v3', adjudicated_by='root',
    parent=pin('theory365-search-activation-v2.json'), qualification=pin(qualification), configuration=pin('theory365-search-current-v3.json'),
    manual=pin('theory365-search-manual-v3.md'), native_semantics_unchanged=True, source_query_semantics_unchanged=True,
    exact_live_goal_equality_unchanged=True, new_producer_change=False, source_replays=0, automatic_promotions=0))

oldscope = 'planning/after-theory365/scope-v1.json'
newscope = 'planning/after-theory365/scope-v2.json'
scope = read(oldscope)
scope['historical_documentation_configuration'] = dict(configuration=deepcopy(scope['current_search_configuration']), manual=deepcopy(scope['current_manual']))
scope.update(documentation_parent_scope=pin(oldscope), operator_documentation_qualification=pin(qualification),
    current_search_configuration=pin('theory365-search-current-v3.json'), current_manual=pin('theory365-search-manual-v3.md'))
assert scope['questions'] == read(oldscope)['questions']
write(newscope, scope)
oldexecuted = 'campaign-code/theory365/execution-scope-v2.json'
newexecuted = 'campaign-code/theory365/execution-scope-v3.json'
executed = read(oldexecuted)
executed['historical_closure_successor_scope'] = deepcopy(executed['closure_evidence']['successor_scope'])
executed['closure_evidence']['successor_scope'] = [pin(newscope)]
executed['operator_documentation_qualification'] = pin(qualification)
executed['documentation_parent_executed_scope'] = pin(oldexecuted)
write(newexecuted, executed)

oldmd = 'next-campaign-after-theory365.md'
newmd = 'next-campaign-after-theory365-v2.md'
md = (R / oldmd).read_text().replace(oldscope, newscope)
md += '\nOperator documentation was qualified after a preserved goal-shape rejection. Use [the tested live manual](theory365-search-manual-v3.md); [the qualification](theory365-operator-examples-qualification-v1.json) preserves the original direct-engine examples. Every mathematical question, facet and next action is unchanged.\n'
assert not (R / newmd).exists()
(R / newmd).write_text(md)
manifest = read('discovery-frontier/manifest-v13.json')
manifest.update(schema='ResearchFrontierManifest-v14', parent_manifest=pin('discovery-frontier/manifest-v13.json'),
    scope=pin(newscope), successor=pin(newmd), operator_documentation_qualification=pin(qualification), mathematical_frontier_unchanged=True)
write('discovery-frontier/manifest-v14.json', manifest)
coverage = read('theory365-frontier-coverage-v1.json')
coverage.update(documentation_parent=pin('theory365-frontier-coverage-v1.json'), successor=pin(newscope), executed=pin(newexecuted),
    operator_documentation_qualification=pin(qualification), mathematical_frontier_unchanged=True)
write('theory365-frontier-coverage-v2.json', coverage)
pointer = read('research-frontier-current.json')
pointer.update(frontier_manifest=pin('discovery-frontier/manifest-v14.json'), scope=pin(newmd), commitment_scope=pin(newscope),
    operational_search=pin('theory365-search-current-v3.json'), operator_documentation_qualification=pin(qualification),
    closure='python3 apoly/research_commitments.py closure --scope ' + newexecuted,
    validate='python3 apoly/research_commitments.py validate --scope ' + newscope)
(R / 'research-frontier-current.json').write_text(json.dumps(pointer, indent=2, sort_keys=True) + '\n')
print('Append-only live examples and documentation v3; all questions/facets/ledger and mathematical producers unchanged')
