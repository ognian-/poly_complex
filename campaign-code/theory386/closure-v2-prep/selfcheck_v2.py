"""Pure closure-accounting checks, never campaign closure or mathematical replay."""
from copy import deepcopy
from pathlib import Path
import ast
import hashlib
import json
import runpy
import subprocess

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
module = runpy.run_path(str(D / 'finish_campaign_v2.py'))
derive = module['derive_counts']
derive_local = module['derive_local_counts']
checks = []


def read(path):
    return json.loads((R / path).read_bytes())


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def ok(name, condition):
    assert condition, name
    checks.append(dict(name=name, status='PASS'))


def row(pair):
    return dict(commitment_id=pair[0], facet_id=pair[1])


def set_up_local(baseline, previous, opening, completion, review):
    """Make a hypothetical current lifecycle, never save it as campaign evidence."""
    new = {tuple((r['commitment_id'], r['facet_id'])) for r in completion['completed_bindings']}
    old = {tuple(p) for p in opening['completed_local_pairs']}
    operative = {tuple(p) for p in opening['operative_pairs']} - new
    lifecycle = dict(adjudicated_by='root', automatic_promotions=0,
        all_broad_original_parents_pending=True, preserve_all_historical_contexts=True,
        operative_exclusions_are_exact_completed_bindings=True,
        completed_bindings=deepcopy(previous['completed_bindings']) + [row(p) for p in sorted(new)],
        new_exact_local_discharges=len(new), new_completed_scoped_clauses=2)
    successor = deepcopy(opening)
    successor.update(completed_local_pairs=[list(p) for p in sorted(old | new)],
        operative_pairs=[list(p) for p in sorted(operative)])
    conservation = dict(automatic_promotions=0, inherited_bindings=len(opening['operative_pairs']),
        inherited_facets=len({f for c, f in opening['operative_pairs']}),
        inherited_contexts=baseline['counts']['contexts'], successor_contexts=baseline['counts']['contexts'],
        successor_bindings=len(operative), successor_facets=len({f for c, f in operative}),
        completed_local_bindings=len(old | new), literal_actions_preserved=baseline['counts']['source_actions'],
        new_pending_records=0, inherited_parents=baseline['counts']['parents'],
        partial_attempts=baseline['counts']['parents'], opening_events=baseline['ledger_events'],
        closing_events=baseline['ledger_events']+baseline['counts']['parents']+1,
        change_events=1, ledger_prefix_preserved=True, all_context_prefixes_preserved=True)
    residual = dict(root_adjudicated=True, automatic_promotions=0,
        new_whole_binding_closures=len(new), residual_targets={'producer': dict(
            existing_bindings=[row(sorted(operative)[0])], cross_line_guard_bindings=[],
            full_parent_closed=False, new_pending_records=[])})
    return [baseline, conservation, lifecycle, previous, opening, successor, residual, completion, review]


baseline = read('theory386-baseline.json')
completion = read('campaign-code/theory386/root/local-normalization-completion-v1.json')
review = read('campaign-code/theory386/review-publication/normalization-closure-review-v2.json')
actual_inputs = set_up_local(baseline, read(baseline['local_debt_lifecycle']['path']),
    read(baseline['operative_binding_view']['path']), completion, review)
actual = derive_local(*actual_inputs)
ok('actual pinned opening and reviewed completion identities derive 8 new local closures',
   actual['new_whole_binding_closures'] == 8 and actual['inherited_completed_local_bindings'] == 86
   and actual['historical_completed_local_bindings'] == 94)
ok('actual exact set difference derives 2290 bindings and 556 facets with history retained',
   actual['successor_bindings'] == 2290 and actual['successor_facets'] == 556
   and actual['successor_contexts'] == 5307 and actual['source_actions'] == 46)


def small_fixture(closed):
    prior = [('p', 'old')]
    opening_pairs = [('p', 'A'), ('q', 'A'), ('p', 'B'), ('q', 'C')]
    base = dict(counts=dict(completed_inputs=1, bindings=4, facets=3, parents=2,
                           contexts=8, source_actions=2), ledger_events=17)
    previous = dict(adjudicated_by='root', automatic_promotions=0,
                    completed_bindings=[dict(**row(prior[0]), preserved_evidence='old exact witness')])
    opening = dict(automatic_promotions=0, all_historical_pairs=[list(p) for p in sorted(prior+opening_pairs)],
        completed_local_pairs=[list(p) for p in prior], operative_pairs=[list(p) for p in sorted(opening_pairs)],
        historical_contexts_preserved=True, scoped_results_are_inputs=True, pending_record_ids=[])
    remaining = set(opening_pairs) - set(closed)
    comp = dict(adjudicated_by='root', root_adjudicated=True, automatic_promotions=0,
        full_parent_closed=False, remaining_broader_questions_retained=True, record_id='producer',
        completed_bindings=[row(p) for p in closed], new_whole_binding_closures=len(closed),
        old_completed_inputs=1, new_completed_inputs=1+len(closed), executed_binding_passes=4,
        successor_operative_bindings=len(remaining), successor_operative_facets=len({f for c, f in remaining}),
        broad_parents_pending=2, historical_contexts_preserved=8)
    rev = dict(automatic_promotions=0, recommendation='ADMIT-EXACT-LOCAL-DISCHARGE',
        broad_parent_closures=0, do_not_rewrite_historical_record_or_contexts=True,
        preserve_completed_binding_as_input_and_reopen_after_dependency_change=True, new_producer='producer',
        bindings=[dict(**row(p), full_broader_parent_closed=False) for p in closed],
        exact_local_bindings_completed=len(closed), expected_lifecycle=dict(broad_parents=2,
            completed_local_bindings=1+len(closed), full_historical_contexts=8,
            operative_bindings=len(remaining), operative_facets=len({f for c, f in remaining})))
    return set_up_local(base, previous, opening, comp, rev)


small = small_fixture([('p', 'A')])
small_result = derive_local(*small)
ok('one binding closure leaves a still-used facet operative',
   small_result['new_whole_binding_closures'] == 1 and small_result['successor_bindings'] == 3
   and small_result['successor_facets'] == 3)
changed = derive_local(*small_fixture([('p', 'A'), ('q', 'C')]))
ok('changed completion set derives a different facet loss',
   changed['new_whole_binding_closures'] == 2 and changed['successor_bindings'] == 2
   and changed['successor_facets'] == 2)


def reject_local(name, mutator, fixture=small):
    trial = deepcopy(fixture)
    mutator(trial)
    try:
        derive_local(*trial)
    except (AssertionError, KeyError, ValueError, TypeError):
        checks.append(dict(name=name, status='PASS'))
    else:
        raise AssertionError(name+' accepted')


reject_local('same-size wrong admitted binding set rejected',
             lambda x: x[7]['completed_bindings'][0].update(facet_id='B'))
reject_local('same-size wrong reviewed binding set rejected',
             lambda x: x[8]['bindings'][0].update(facet_id='B'))
reject_local('wrong declared local closure count rejected', lambda x: x[2].update(new_exact_local_discharges=2))
reject_local('wrong declared successor count rejected', lambda x: x[1].update(successor_bindings=2))
reject_local('wrong declared successor facet count rejected', lambda x: x[1].update(successor_facets=2))
reject_local('wrong predecessor completion count rejected', lambda x: x[0]['counts'].update(completed_inputs=2))
reject_local('rewritten old completed evidence rejected',
             lambda x: x[2]['completed_bindings'][0].update(preserved_evidence='rewritten'))
reject_local('duplicate current completed binding rejected',
             lambda x: x[2]['completed_bindings'].append(deepcopy(x[2]['completed_bindings'][-1])))
reject_local('duplicate historical completed binding rejected',
             lambda x: x[3]['completed_bindings'].append(deepcopy(x[3]['completed_bindings'][0])))
reject_local('duplicate root-admitted binding rejected',
             lambda x: x[7]['completed_bindings'].append(deepcopy(x[7]['completed_bindings'][0])))
reject_local('duplicate reviewed binding rejected',
             lambda x: x[8]['bindings'].append(deepcopy(x[8]['bindings'][0])))
reject_local('duplicate operative binding rejected',
             lambda x: x[5]['operative_pairs'].append(deepcopy(x[5]['operative_pairs'][0])))
reject_local('same-count altered historical pair rejected',
             lambda x: x[5]['all_historical_pairs'][0].__setitem__(1, 'different-history'))
reject_local('missing new completed pair in successor view rejected',
             lambda x: x[5]['completed_local_pairs'].pop())
reject_local('residual still points to completed binding rejected',
             lambda x: x[6]['residual_targets']['producer']['existing_bindings'].append(row(('p', 'A'))))
reject_local('cross-line residual still points to completed binding rejected',
             lambda x: x[6]['residual_targets']['producer']['cross_line_guard_bindings'].append(row(('p', 'A'))))
reject_local('residual outside original receiver rejected',
             lambda x: x[6]['residual_targets']['producer']['existing_bindings'].append(row(('p', 'invented'))))
reject_local('missing historical context rejected', lambda x: x[1].update(successor_contexts=7))
reject_local('missing literal source action rejected', lambda x: x[1].update(literal_actions_preserved=1))
reject_local('broad parent closure rejected', lambda x: x[7].update(full_parent_closed=True))
reject_local('independent broad-parent closure rejected', lambda x: x[8].update(broad_parent_closures=1))
reject_local('unadjudicated local closure rejected', lambda x: x[7].update(root_adjudicated=False))
reject_local('automatic promotion rejected', lambda x: x[7].update(automatic_promotions=1))
reject_local('boolean promotion marker rejected', lambda x: x[7].update(automatic_promotions=False))


def full_fixture(local):
    b, con, life, previous, opening, successor, residual, comp, rev = deepcopy(local)
    publication = dict(automatic_promotions=0, scoped_mathematical_records=2, new_native_rules=0,
        new_native_interfaces=0, total_checked_services=3, new_checked_services=1,
        cumulative_reviewed_records=7, cumulative_scoped=5, cumulative_pending=2)
    contract = dict(automatic_promotions=0, root_adjudicated=True, record_count=2,
        new_native_rules=0, new_native_interfaces=0, new_checked_services=1)
    closure = dict(automatic_promotions=0, pending=['p', 'q'], attempted=2)
    succ_check = dict(automatic_promotions=0, pending=2)
    old_registry = dict(services=[dict(id='old-a'), dict(id='old-b')])
    registry = dict(automatic_promotions=0, services=deepcopy(old_registry['services'])+[dict(id='new')])
    runtime = dict(automatic_promotions=0, new_services_tested=1, all_services_discovered=3,
        inherited_service_records_unchanged=2, actual_public_invocations=4,
        unchanged_native_runtime=dict(new_rules=0, new_interfaces=0, old_native_port_promotions=0,
                                      rules=11, interfaces=13))
    manual = dict(automatic_promotions=0, checked_services_discovered=3, published_manual_and_config_unchanged=True,
        aliases_equal_published_snapshots=True, literal_fenced_commands=2,
        reviewed_library=dict(total=7, scoped_results=5, pending_questions=2), checked_invocations=['new'])
    halo = dict(automatic_promotions=0, hard_gates=15, hard_gates_closed=0,
        clients=['classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid'])
    trajectory = dict(automatic_promotions=0, training_performed=False, learned_model_used=False,
        training_effective_sample_size=0, reinforcement_readiness=False,
        policy_results={'a': dict(checker_budget_per_question=2), 'b': dict(checker_budget_per_question=2)},
        temporal_holdout=dict(status='UNSCORED'), whole_lineage_holdout=dict(status='UNSCORED'),
        canonical_execution_count=3, raw_trace_count=6)
    effort = dict(automatic_promotions=0, protected_fraction='2/5', minimum_fraction='1/4',
        protected_implementation_units=2, total_substantive_units=5)
    selected = dict(automatic_promotions=0, root_adjudicated=True, records=[dict(id='producer'), dict(id='other')])
    positional = [b, publication, contract, con, life, closure, succ_check, registry, old_registry,
                  runtime, manual, halo, trajectory, effort, selected]
    keywords = dict(previous_lifecycle=previous, opening_view=opening, successor_view=successor,
                    residual_decisions=residual, local_completion=comp, completion_review=rev)
    return positional, keywords


args, kwargs = full_fixture(small)
derived = derive(*args, **kwargs)
ok('whole closure accounting derives generic service/library/local counts',
   derived['new_whole_binding_closures'] == 1 and derived['checked_services_total'] == 3
   and derived['current_library'] == 7 and derived['scoped_records'] == 2
   and derived['total_new_service_public_calls'] == 5 and derived['ledger_events'] == 20)


def reject_full(name, mutator):
    positional, keywords = deepcopy((args, kwargs))
    mutator(positional, keywords)
    try:
        derive(*positional, **keywords)
    except (AssertionError, KeyError, ValueError, ZeroDivisionError):
        checks.append(dict(name=name, status='PASS'))
    else:
        raise AssertionError(name+' accepted')


reject_full('unselected local completion producer rejected', lambda a,k: a[14]['records'][0].update(id='wrong'))
reject_full('changed historical service object rejected', lambda a,k: a[7]['services'][0].update(id='wrong'))
reject_full('inconsistent publication record count rejected', lambda a,k: a[1].update(scoped_mathematical_records=3))
reject_full('below-quarter actual implementation fraction rejected',
            lambda a,k: a[13].update(protected_fraction='1/5', protected_implementation_units=1))
reject_full('unequal checker budgets rejected', lambda a,k: a[12]['policy_results']['a'].update(checker_budget_per_question=3))
reject_full('unreviewed native rule rejected', lambda a,k: a[1].update(new_native_rules=1))
reject_full('automatic training rejected', lambda a,k: a[12].update(training_performed=True))
reject_full('manual snapshot mismatch rejected', lambda a,k: a[10].update(aliases_equal_published_snapshots=False))
reject_full('same-count substituted broad parent rejected', lambda a,k: a[5].update(pending=['p', 'different']))
reject_full('duplicate broad pending parent rejected', lambda a,k: a[5].update(pending=['p', 'p']))
reject_full('wrong inherited parent count rejected', lambda a,k: a[3].update(inherited_parents=1))

old_tree = ast.parse((R / 'campaign-code/theory386/closure-prep/finish_campaign_v1.py').read_text())
new_tree = ast.parse((D / 'finish_campaign_v2.py').read_text())
for name in ('goal_fields', 'final_state_assertions', 'verified_validation', 'prepare_closure', 'observe_clean', 'verify_final'):
    old_fn = next(n for n in old_tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    new_fn = next(n for n in new_tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    ok('live closure stage preserved exactly: '+name, ast.dump(old_fn) == ast.dump(new_fn))

state = dict(campaign=386, successor_campaign=387, clean_tree=True, actual_clean_receipt_verified=True,
    complete_successor_verified=True, documentary_receipt_committed=True, baseline_is_ancestor=True,
    synthesis_is_ancestor=True, head='a'*40, upstream_head='a'*40, remote_head='a'*40, automatic_promotions=0)
ready = module['final_state_assertions'](state)
ok('full final gate only grants eligibility and never completes the tool goal',
   ready['eligible_for_tool_goal_completion'] is True and ready['goal_complete'] is False)
for key in ('clean_tree', 'actual_clean_receipt_verified', 'complete_successor_verified',
            'documentary_receipt_committed', 'baseline_is_ancestor', 'synthesis_is_ancestor'):
    bad = deepcopy(state)
    bad[key] = False
    try:
        module['final_state_assertions'](bad)
    except AssertionError:
        checks.append(dict(name='final readiness requires '+key, status='PASS'))
    else:
        raise AssertionError('Missing completion premise accepted: '+key)
for key, value in [('upstream_head', 'b'*40), ('remote_head', 'b'*40), ('successor_campaign', 388)]:
    bad = deepcopy(state)
    bad[key] = value
    try:
        module['final_state_assertions'](bad)
    except AssertionError:
        checks.append(dict(name='final readiness rejects changed '+key, status='PASS'))
    else:
        raise AssertionError('Invalid final state accepted: '+key)

optimized = subprocess.run(['python3', '-O', str(D/'finish_campaign_v2.py'), '--help'], capture_output=True, text=True)
ok('optimized execution rejected before any mutation',
   optimized.returncode != 0 and 'without Python optimization' in optimized.stderr)
receipt = dict(schema='Theory386ClosureV2EngineeringChecks-v1', status='PASS', checks=checks,
    implementation=pin(D/'finish_campaign_v2.py'), selfcheck=pin(D/'selfcheck_v2.py'),
    actual_inputs=[pin(R/p) for p in ['theory386-baseline.json', baseline['local_debt_lifecycle']['path'],
        baseline['operative_binding_view']['path'], 'campaign-code/theory386/root/local-normalization-completion-v1.json',
        'campaign-code/theory386/review-publication/normalization-closure-review-v2.json']],
    fixture_scope='Actual pinned opening/review identity sets with a hypothetical current lifecycle; generic changed-size and hostile pure fixtures. No mathematical replay or authoritative closure stage.',
    root_adjudicated=False, actual_Theory386_closure_claimed=False, automatic_promotions=0,
    closure_stage_executions=0)
(D/'engineering-checks-v1.json').write_text(json.dumps(receipt, sort_keys=True, indent=2)+'\n')
print(json.dumps(dict(status='PASS', checks=len(checks), closure_stage_executions=0)))
