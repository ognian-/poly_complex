"""Root-only validated closure for Theory387, one independently requested campaign.

Version2 selects the repaired deployment and current successor while retaining exact-set accounting and supports an empty new whole-binding
completion set. All counts derive from current root maps and exact historical sets.
Preparation of this script executes no campaign mutation. The explicit stages
write closure receipts only after all authoritative prerequisites exist.
"""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction
import argparse
import hashlib
import json
import subprocess
import sys

if not __debug__:
    raise RuntimeError('Run this closure gate without Python optimization')

R = Path(__file__).resolve().parents[3]
CAMPAIGN = 387
SUCCESSOR_CAMPAIGN = 388
GOAL = 'theory387-goal-v1.json'
BASELINE = 'theory387-baseline.json'
ROOT = 'campaign-code/theory387/root/'
SUCCESSOR = 'planning/after-theory387/scope-v2.json'
MANUAL_REVIEW = 'campaign-code/theory387/review-runtime/manual-validation/review-v1.json'
sys.path.insert(0,str(R/'campaign-code/theory387/publication-prep'))
from campaign_context_v1 import load_capture, validate_baseline, read_pinned
from input_versions_v1 import validate_input_versions, input_path

def manifest_paths():
    capture=load_capture()
    opening=capture['next_manifest_version']
    return (f'discovery-frontier/manifest-v{opening}.json',
            f'discovery-frontier/manifest-v{opening+1}.json',opening+1)
VALIDATION = 'theory387-validation-v1.json'


def read(path):
    return json.loads((R / path).read_bytes())


def pin(path):
    data = (R / path).read_bytes()
    return dict(path=path, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())


def put(path, data, mutable=False):
    content = (json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
    assert len(content) < 100_000_000, ('artifact too large', path)
    file = R / path
    if file.exists() and not mutable:
        assert file.read_bytes() == content, ('immutable destination', path)
    else:
        file.write_bytes(content)
    return pin(path)


def git(*args):
    return subprocess.check_output(['git', *args], cwd=R, text=True).strip()


def goal_fields(campaign=CAMPAIGN):
    """A clean synthesis still needs its documentary commit and actual push."""
    assert campaign == CAMPAIGN, 'This helper serves exactly one campaign'
    return dict(campaign_scope_achieved=True, goal_scope_achieved=False,
                goal_complete=False, enclosing_goal_still_active=True,
                tool_goal_completion_boundary=(
                    'Only after this Theory387 actual clean closure, the complete '
                    'Theory388 successor, documentary commit, ordinary git push '
                    'and verify-final clean/upstream/remote check may root complete '
                    'the tool goal. This helper never completes the tool goal.'))


def final_state_assertions(state):
    """Pure one-campaign readiness checks, shared by live and hostile tests."""
    assert state['campaign'] == CAMPAIGN and state['successor_campaign'] == SUCCESSOR_CAMPAIGN
    assert state['clean_tree'] is True and state['actual_clean_receipt_verified'] is True
    assert state['complete_successor_verified'] is True
    assert state['documentary_receipt_committed'] is True
    assert state['baseline_is_ancestor'] is True and state['synthesis_is_ancestor'] is True
    head = state['head']
    assert isinstance(head, str) and len(head) == 40 and all(c in '0123456789abcdef' for c in head)
    assert head == state['upstream_head'] == state['remote_head']
    assert state['automatic_promotions'] == 0
    return dict(campaign_scope_achieved=True, goal_scope_achieved=True,
                eligible_for_tool_goal_completion=True, goal_complete=False,
                automatic_promotions=0)


def binding_set(rows, label, *, records=False):
    """Validate identities before set conversion so duplicates cannot disappear."""
    assert isinstance(rows, list), (label, 'not a list')
    pairs = []
    for row in rows:
        pair = (row['commitment_id'], row['facet_id']) if records else row
        assert isinstance(pair, (list, tuple)) and len(pair) == 2, (label, 'invalid pair')
        assert all(isinstance(v, str) and v for v in pair), (label, 'invalid identity')
        pairs.append(tuple(pair))
    result = set(pairs)
    assert len(result) == len(pairs), (label, 'duplicate binding')
    return result


def derive_local_counts(baseline, conservation, lifecycle, previous_lifecycle,
                        opening_view, successor_view, residual_decisions,
                        local_completion, completion_review):
    """Pure exact-set accounting; a scoped clause alone never discharges a binding.

    Old completed records remain an exact prefix. All historical pairs remain
    present, while the operative partition changes only by the root-admitted,
    independently reviewed completion set. No present-day residual may point
    back into that completed partition.
    """
    for item in (lifecycle, previous_lifecycle, opening_view, successor_view,
                 residual_decisions, local_completion, completion_review):
        assert type(item.get('automatic_promotions')) is int and item['automatic_promotions'] == 0
    assert lifecycle['adjudicated_by'] == previous_lifecycle['adjudicated_by'] == 'root'
    assert local_completion['root_adjudicated'] is True and local_completion['adjudicated_by'] == 'root'
    assert residual_decisions['root_adjudicated'] is True
    assert local_completion['full_parent_closed'] is False
    assert local_completion['remaining_broader_questions_retained'] is True
    assert completion_review['recommendation'] in ('ADMIT-EXACT-LOCAL-DISCHARGE','PRESERVE-EXACT-COMPLETED-PREFIX')
    assert completion_review['broad_parent_closures'] == 0
    assert completion_review['do_not_rewrite_historical_record_or_contexts'] is True
    assert completion_review['preserve_completed_binding_as_input_and_reopen_after_dependency_change'] is True
    assert completion_review['new_producers'] == local_completion['record_ids']
    assert len(local_completion['record_ids']) == len(set(local_completion['record_ids']))
    assert lifecycle['all_broad_original_parents_pending'] is True
    assert lifecycle['preserve_all_historical_contexts'] is True
    assert lifecycle['operative_exclusions_are_exact_completed_bindings'] is True
    old_rows, rows = previous_lifecycle['completed_bindings'], lifecycle['completed_bindings']
    previous = binding_set(old_rows, 'previous completed', records=True)
    completed = binding_set(rows, 'current completed', records=True)
    assert rows[:len(old_rows)] == old_rows, 'Historical completed evidence changed'
    assert previous <= completed
    new = completed - previous
    reviewed = binding_set(completion_review['bindings'], 'independently reviewed completion', records=True)
    admitted = binding_set(local_completion['completed_bindings'], 'root-admitted completion', records=True)
    assert new == admitted == reviewed, 'New completed set differs from root or independent review'
    if new:
        assert completion_review['recommendation'] == 'ADMIT-EXACT-LOCAL-DISCHARGE'
        assert local_completion['record_ids'], 'A nonempty closure set requires actual admitted producers'
    else:
        assert completion_review['recommendation'] == 'PRESERVE-EXACT-COMPLETED-PREFIX'
        assert not local_completion['record_ids'], 'No closure producer may be fabricated for an empty completion set'
    assert all(r['full_broader_parent_closed'] is False for r in completion_review['bindings'])
    historical = binding_set(opening_view['all_historical_pairs'], 'opening historical')
    successor_historical = binding_set(successor_view['all_historical_pairs'], 'successor historical')
    assert successor_view['all_historical_pairs'] == opening_view['all_historical_pairs'], 'Historical pair history changed'
    assert historical == successor_historical
    opening = binding_set(opening_view['operative_pairs'], 'opening operative')
    successor = binding_set(successor_view['operative_pairs'], 'successor operative')
    assert binding_set(opening_view['completed_local_pairs'], 'opening completed view') == previous
    assert binding_set(successor_view['completed_local_pairs'], 'successor completed view') == completed
    assert completed <= historical and new <= opening
    assert opening == historical - previous
    assert successor == historical - completed == opening - new
    for view in (opening_view, successor_view):
        assert view['historical_contexts_preserved'] is True and view['scoped_results_are_inputs'] is True
    assert not successor_view['pending_record_ids'], 'New pending facets require a new reviewed closure policy'
    opening_facets = {f for _, f in opening}
    successor_facets = {f for _, f in successor}
    counts = baseline['counts']
    assert len(previous) == counts['completed_inputs']
    assert len(opening) == counts['bindings'] and len(opening_facets) == counts['facets']
    assert len({c for c, _ in historical}) == counts['parents']
    assert conservation['inherited_parents'] == counts['parents']
    assert conservation['inherited_bindings'] == len(opening)
    assert conservation['inherited_facets'] == len(opening_facets)
    assert conservation['inherited_contexts'] == conservation['successor_contexts'] == counts['contexts']
    assert conservation['successor_bindings'] == len(successor)
    assert conservation['successor_facets'] == len(successor_facets)
    assert conservation['completed_local_bindings'] == len(completed)
    assert conservation['literal_actions_preserved'] == counts['source_actions']
    assert conservation['new_pending_records'] == 0
    assert lifecycle['new_exact_local_discharges'] == len(new)
    assert local_completion['new_whole_binding_closures'] == len(new)
    assert local_completion['old_completed_inputs'] == len(previous)
    assert local_completion['new_completed_inputs'] == len(completed)
    assert local_completion['executed_binding_passes'] == len(opening)
    assert local_completion['successor_operative_bindings'] == len(successor)
    assert local_completion['successor_operative_facets'] == len(successor_facets)
    assert local_completion['broad_parents_pending'] == counts['parents']
    assert local_completion['historical_contexts_preserved'] == counts['contexts']
    assert completion_review['exact_local_bindings_completed'] == len(new)
    expected = completion_review['expected_lifecycle']
    assert expected == dict(broad_parents=counts['parents'], completed_local_bindings=len(completed),
        full_historical_contexts=counts['contexts'], operative_bindings=len(successor),
        operative_facets=len(successor_facets)), 'Independent expected lifecycle differs'
    targets = residual_decisions['residual_targets']
    assert targets
    residual = set()
    for record_id, target in targets.items():
        assert not target.get('full_parent_closed') and not target.get('new_pending_records')
        for key in ('existing_bindings', 'cross_line_guard_bindings'):
            residual |= binding_set(target.get(key, []), (record_id, key), records=True)
    assert residual <= opening, 'Residual refers to a binding outside the opening view'
    assert not (residual & completed), 'Residual intersects an exact completed binding'
    assert residual_decisions['new_whole_binding_closures'] == len(new)
    return dict(historical_completed_local_bindings=len(completed),
        inherited_completed_local_bindings=len(previous),
        new_whole_binding_closures=len(new), broad_parent_closures=0,
        successor_facets=len(successor_facets), successor_bindings=len(successor),
        successor_contexts=counts['contexts'], source_actions=counts['source_actions'])


def derive_counts(baseline, publication, contract, conservation, lifecycle,
                  closure, successor_check, registry, old_registry, runtime,
                  manual, halo, trajectory, effort, selected, *, previous_lifecycle,
                  opening_view, successor_view, residual_decisions, local_completion,
                  completion_review):
    """Derive numbers from frozen receipts; fail on inconsistent authority/counts."""
    for item in (publication, contract, conservation, lifecycle, closure,
                 successor_check, registry, runtime, manual, halo, trajectory,
                 effort, selected):
        assert item.get('automatic_promotions') == 0
    assert contract['root_adjudicated'] and selected['root_adjudicated']
    count = len(selected['records'])
    assert count == contract['record_count'] == publication['scoped_mathematical_records']
    assert count == lifecycle['new_completed_scoped_clauses']
    assert publication['new_native_rules'] == contract['new_native_rules'] == 0
    assert publication['new_native_interfaces'] == contract['new_native_interfaces'] == 0
    old_services = len(old_registry['services'])
    new_services = contract['new_checked_services']
    total_services = len(registry['services'])
    assert registry['services'][:old_services] == old_registry['services']
    assert total_services == old_services + new_services
    assert total_services == publication['total_checked_services'] == manual['checked_services_discovered']
    assert new_services == publication['new_checked_services'] == runtime['new_services_tested']
    assert runtime['all_services_discovered'] == total_services
    assert runtime['inherited_service_records_unchanged'] == old_services
    pending = len(closure['pending'])
    assert len(set(closure['pending'])) == pending, 'Duplicate broad pending parent'
    assert set(closure['pending']) == {c for c, _ in opening_view['all_historical_pairs']}
    assert pending == successor_check['pending']
    assert closure['attempted'] == conservation['partial_attempts'] == conservation['inherited_parents']
    local = derive_local_counts(baseline, conservation, lifecycle, previous_lifecycle,
        opening_view, successor_view, residual_decisions, local_completion, completion_review)
    assert set(local_completion['record_ids']) <= {r['id'] for r in selected['records']}
    assert pending == baseline['counts']['parents']
    assert conservation['opening_events'] == baseline['ledger_events']
    assert conservation['closing_events'] == conservation['opening_events'] + conservation['partial_attempts'] + conservation['change_events']
    assert conservation['ledger_prefix_preserved'] and conservation['all_context_prefixes_preserved']
    assert manual['published_manual_and_config_unchanged']
    assert manual['aliases_equal_published_snapshots']
    assert manual['literal_fenced_commands'] > 0
    library = publication['cumulative_reviewed_records']
    scoped, questions = publication['cumulative_scoped'], publication['cumulative_pending']
    assert library == scoped + questions
    for k, v in [('total', library), ('scoped_results', scoped), ('pending_questions', questions)]:
        assert manual['reviewed_library'][k] == v
    assert halo['hard_gates_closed'] == 0
    assert set(halo['clients']) == {'classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid'}
    fraction = Fraction(effort['protected_fraction'])
    minimum = Fraction(effort['minimum_fraction'])
    assert minimum >= Fraction(1,4) and fraction >= minimum
    protected = Fraction(str(effort['protected_implementation_units']))
    total = Fraction(str(effort['total_substantive_units']))
    assert total > 0 and 0 <= protected <= total
    assert fraction == protected / total
    assert not trajectory['training_performed'] and not trajectory['learned_model_used']
    assert trajectory['training_effective_sample_size'] == 0 and not trajectory['reinforcement_readiness']
    policies = trajectory['policy_results']
    assert len(policies) >= 2
    assert len({json.dumps(p['checker_budget_per_question'],sort_keys=True) for p in policies.values()}) == 1
    assert trajectory['temporal_holdout']['status'] == 'UNSCORED'
    assert trajectory['whole_lineage_holdout']['status'] == 'UNSCORED'
    native = runtime['unchanged_native_runtime']
    assert native['new_rules'] == native['new_interfaces'] == native['old_native_port_promotions'] == 0
    return dict(current_library=library, current_scoped=scoped, current_pending=questions,
        scoped_records=count, new_checked_services=new_services, checked_services_total=total_services,
        inherited_checked_services=old_services, native_rules=native['rules'], native_interfaces=native['interfaces'],
        native_runtime_unchanged=True, hard_gates_open=halo['hard_gates']-halo['hard_gates_closed'],
        ledger_events=conservation['closing_events'], broad_parents_pending=pending,
        **local, new_scoped_completed_clauses=lifecycle['new_completed_scoped_clauses'],
        paper_execution_fraction=str(fraction), public_runtime_invocations=runtime['actual_public_invocations'],
        literal_manual_commands=manual['literal_fenced_commands'],
        total_new_service_public_calls=runtime['actual_public_invocations']+len(manual['checked_invocations']),
        canonical_trajectory_cases=trajectory['canonical_execution_count'],
        symbolic_trajectory_traces=trajectory['raw_trace_count'], symbolic_policies=len(policies),
        training_ESS=trajectory['training_effective_sample_size'], readiness_gate=trajectory['reinforcement_readiness'])


def verified_validation():
    """Recheck frozen input pins without replaying mathematical computations."""
    data = read(VALIDATION)
    assert data['status'] == 'PASS-WITH-EXPLICIT-GUARDS'
    assert data['goal_complete'] is False and data['enclosing_goal_still_active'] is True
    def visit(value):
        if isinstance(value, dict):
            if {'path', 'bytes', 'sha256'} <= value.keys():
                assert pin(value['path']) == {key:value[key] for key in ('path','bytes','sha256')}, ('validation input changed',value['path'])
            for child in value.values(): visit(child)
        elif isinstance(value, list):
            for child in value: visit(child)
    visit(data)
    return data


def validate():
    validate_input_versions(R)
    baseline = read(BASELINE)
    base = baseline['repository_commit']
    capture=load_capture()
    validate_baseline(baseline,capture)
    receipts = [ROOT+'official-closure-check-v1.json', ROOT+'official-successor-check-v2.json',
        ROOT+'continuity-conservation-v1.json', 'campaign-code/theory387/review-publication/published-audit-v2.json',
        'campaign-code/theory387/review-runtime/review-v1.json', MANUAL_REVIEW,
        'campaign-code/theory387/review-publication/published-audit-v1.json']
    for path in receipts: assert read(path)['status'] == 'PASS', path
    publication = read('theory387-scoped-math-publication-v1.json')
    contract = read(ROOT+'publication-contract-v1.json')
    conservation, lifecycle = read(receipts[2]), read(input_path('local_debt_lifecycle'))
    runtime, manual = read(receipts[4]), read(MANUAL_REVIEW)
    registry = read('atlas-deltas/theory387/checked-source-services-v1.json')
    old_registry = read(baseline['checked_services']['path'])
    halo = read('halo-deltas/theory387/manifest.json')
    trajectory = read('campaign-code/theory387/review-runtime/trajectory/evaluation-v1.json')
    effort = read(ROOT+'paper-execution-effort-reconciliation-v1.json')
    selected = read(input_path('selected_records'))
    assert read(input_path('reviewed_mathematics'))['root_adjudicated']
    local_completion = read(ROOT+'local-binding-completion-v1.json')
    completion_review_path = 'campaign-code/theory387/review-publication/local-binding-closure-review-v1.json'
    completion_review_refs = [ref for ref in local_completion['evidence'] if ref['path'] == completion_review_path]
    assert len(completion_review_refs) == 1, 'Root local completion must pin its unique independent review'
    completion_review = read_pinned(R, completion_review_refs[0])
    facts = derive_counts(baseline, publication, contract, conservation, lifecycle,
        read(receipts[0]), read(receipts[1]), registry, old_registry, runtime, manual, halo, trajectory, effort, selected,
        previous_lifecycle=read_pinned(R, baseline['local_debt_lifecycle']),
        opening_view=read_pinned(R, baseline['operative_binding_view']),
        successor_view=read_pinned(R, conservation['operative_view']),
        residual_decisions=read(input_path('residual_decisions')),
        local_completion=local_completion, completion_review=completion_review)
    assert (R/'search-current.json').read_bytes() == (R/'theory387-search-current-v2.json').read_bytes()
    assert (R/'search-manual.md').read_bytes() == (R/'theory387-search-manual-v2.md').read_bytes()
    with (R/'discovery-frontier/commitments-v1.jsonl').open('rb') as f:
        assert sum(1 for line in f if line.strip()) == facts['ledger_events']
    open_manifest, _, _ = manifest_paths()
    opening = read(open_manifest)
    assert opening['event_prefix'] == baseline['ledger_prefix']
    raw = subprocess.check_output(['git','diff','--no-renames','--name-only','-z',base],cwd=R) + subprocess.check_output(['git','ls-files','-o','--exclude-standard','-z'],cwd=R)
    sizes = sorted([(R/name.decode()).stat().st_size,name.decode()] for name in set(raw.split(b'\0')) if name and (R/name.decode()).is_file())
    assert all(size < 100_000_000 for size,_ in sizes)
    size_receipt = put(ROOT+'final-artifact-size-check-v1.json',dict(status='PASS',decimal_byte_cap=100_000_000,
        changed_files_checked=len(sizes),largest=[dict(path=n,bytes=s)for s,n in reversed(sizes[-12:])],
        scope='All files changed since the pinned Theory387 baseline, including already committed changes and current untracked files; later closure receipts are individually capped small JSON.'))
    pins = {
        'baseline':BASELINE, 'root_input_versions':ROOT+'input-versions-v1.json', 'root_mathematics':input_path('reviewed_mathematics'),
        'root_adjudication':ROOT+'mathematical-adjudication-v1.md', 'publication_contract':ROOT+'publication-contract-v1.json',
        'full_coverage':ROOT+'complete-receiver-coverage-v1.json', 'local_debt':input_path('local_debt_lifecycle'),
        'residual_handoff':input_path('residual_handoff'), 'protected_effort':ROOT+'paper-execution-effort-reconciliation-v1.json',
        'publication':'theory387-scoped-math-publication-v1.json', 'search':'theory387-search-current-v2.json',
        'manual':'theory387-search-manual-v2.md', 'checked_services':'atlas-deltas/theory387/checked-source-services-v1.json',
        'source_context':'theory387-source-context-manifest-v1.json', 'works':'theory387-work-evidence-manifest-v1.json',
        'halo':'halo-deltas/theory387/manifest.json', 'trajectory':'campaign-code/theory387/trajectory/manifest-v1.json',
        'trajectory_evaluation':'campaign-code/theory387/review-runtime/trajectory/evaluation-v1.json',
        'successor':SUCCESSOR, 'successor_test_portfolio':input_path('successor_portfolio'),
        'campaign_goal':GOAL,
        'local_completion':ROOT+'local-binding-completion-v1.json',
        'local_completion_review':'campaign-code/theory387/review-publication/local-binding-closure-review-v1.json',
        'predecessor_lifecycle':baseline['local_debt_lifecycle']['path'],
        'opening_operative_view':baseline['operative_binding_view']['path'],
        'successor_operative_view':conservation['operative_view']['path'],
        'current_residual_decisions':input_path('residual_decisions'),
        'search_deployment_repair':'theory387-search-deployment-repair-v1.json',
        'current_scope_qualification':ROOT+'current-scope-deployment-qualification-v1.json',
        'closure_implementation':str(Path(__file__).resolve().relative_to(R))}
    result = dict(schema='Theory387CampaignValidation-v2',status='PASS-WITH-EXPLICIT-GUARDS',baseline_commit=base,
        automatic_promotions=0,actual_checks=[pin(p)for p in receipts],all_individual_artifacts_under100MB=True,
        final_size_check=size_receipt,**facts,
        native_manual_retry='Literal current native interface recipe is validated through the explicit policy view; discovery is not payload execution.',
        mathematical_authority='Root-scoped claims retain their selected authority classes and independent review evidence; no automatic promotion.',
        selected_authority_classes=sorted({r['authority_class'] for r in selected['records']}),
        recurring_lanes=dict(blind_halo='Fresh four-client sentinels before corpus exposure.',
            conditioned_halo=f'Actual receiver passes; {facts["hard_gates_open"]} hard gates remain open.',
            corpus='Fresh exact-source, atlas-adapter and orthogonal/historical-reopening roles; read-only mirror.',
            skeptical_review=f'{len(read(input_path("reviewed_mathematics"))["reviews"])} frozen mathematical review packets plus runtime/publication review; append-only qualifications retained.',
            trajectory=f'{facts["canonical_trajectory_cases"]} canonical cases, {facts["symbolic_trajectory_traces"]} symbolic traces, {facts["symbolic_policies"]} equal-checker-budget orders; no trained ranking gain.',
            intentional_noops=f'No unchanged empty-given native-selector replay; {facts["inherited_checked_services"]} inherited services preserved without unrelated replay.',
            deferred=contract.get('closure_deferred_work','Learned/RL training remains disabled by the evaluated readiness gate; mathematical and implementation debt remains in the complete successor and root residual handoff.')),
        actual_clean_tree_required=True,goal_complete=False,enclosing_goal_still_active=True,
        requested_campaign_count=1,successor_campaign=SUCCESSOR_CAMPAIGN,
        **{key:pin(path)for key,path in pins.items()})
    ref=put(VALIDATION,result)
    print(json.dumps(dict(status=result['status'],validation=ref)))


def prepare_closure():
    validation=verified_validation()
    base=read(BASELINE)['repository_commit']
    commits=git('rev-list','--reverse',base+'..HEAD').splitlines()
    assert len(commits)>=3,'Opening, mathematical evidence and publication commits required'
    closure=put('theory387-closure-v1.json',dict(schema='Theory387CampaignClosureGate-v1',
        status='Validated campaign scope complete by enclosing synthesis commit; actual clean observation and documentary push still required; the standalone campaign goal remains active.',
        adjudicated_by='root',validation=pin(VALIDATION),full_successor=pin(SUCCESSOR),
        successor_instructions=pin('next-campaign-after-theory387-v2.md'),synthesis=pin('theory387-synthesis-v1.md'),
        semantic_phase_commits=commits,all_broad_original_parents_pending=True,complete_by_enclosing_synthesis_commit=True,
        actual_commit_and_clean_check_pending=True,automatic_promotions=0,goal_complete=False,enclosing_goal_still_active=True))
    open_manifest, close_manifest, close_version=manifest_paths()
    manifest=read(open_manifest)
    manifest.update(schema=f'ResearchFrontierManifest-v{close_version}',parent_manifest=pin(open_manifest),
        status='Validated Theory387 closure; actual synthesis commit and clean observation pending; standalone Theory387 goal active.',
        event_count=validation['ledger_events'],event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),
        executed_scope=pin('campaign-code/theory387/executed-scope-v1.json'),successor=pin(SUCCESSOR),
        new_completed_scoped_clauses=validation['new_scoped_completed_clauses'],closure=closure,
        complete_campaign_claimed=False,closure_validation=pin(VALIDATION),goal_complete=False)
    manifest_pin=put(close_manifest,manifest)
    pointer=read('research-frontier-current.json')
    current={
        'root_input_versions':ROOT+'input-versions-v1.json',
        'active_execution_scope':'campaign-code/theory387/executed-scope-v1.json',
        'active_publication':'theory387-scoped-math-publication-v1.json',
        'checked_source_services':'atlas-deltas/theory387/checked-source-services-v1.json',
        'commitment_scope':SUCCESSOR,'complete_new_discovery_frontier':'theory387-discovery-backlog-v1.json',
        'current_blind_adjudication':'campaign-code/theory387/blind/root-adjudication-v1.json',
        'current_local_debt_lifecycle':input_path('local_debt_lifecycle'),'current_manual':'theory387-search-manual-v2.md',
        'current_receiver_coverage':ROOT+'complete-receiver-coverage-v1.json','current_residual_handoff':input_path('residual_handoff'),
        'current_trajectory':'campaign-code/theory387/trajectory/manifest-v1.json',
        'final_root_adjudication':'theory387-commitment-adjudication-v1.json','operational_search':'theory387-search-current-v2.json',
        'protected_effort':ROOT+'paper-execution-effort-reconciliation-v1.json','scope':'next-campaign-after-theory387-v2.md',
        'current_synthesis':'theory387-synthesis-v1.md','current_validation':VALIDATION,'current_manual_validation':MANUAL_REVIEW,
        'current_scope_qualification':ROOT+'current-scope-deployment-qualification-v1.json',
        'current_search_deployment_repair':'theory387-search-deployment-repair-v1.json'}
    pointer.update({key:pin(path)for key,path in current.items()})
    pointer.update(frontier_manifest=manifest_pin,campaign_closure=closure,campaign_goal=pin(GOAL),requested_campaign_count=1,
        active_campaign_status='validated-awaiting-clean-closure',
        status='Theory387 validated and complete Theory388 scope conserved; synthesis commit and actual clean observation remain. The standalone Theory387 goal stays active until actual clean closure and documentary push verification.',
        next_campaign_opened=False,campaign_scope_achieved=False,goal_scope_achieved=False,goal_complete=False,
        enclosing_goal_still_active=True,validate='python3 apoly/research_commitments.py validate --scope '+SUCCESSOR)
    put('research-frontier-current.json',pointer,mutable=True)
    print(json.dumps(dict(status='CLOSURE-READY',closure=closure,goal_complete=False)))


def observe_clean():
    status=git('status','--porcelain')
    assert not status,status
    verified_validation()
    head=git('rev-parse','HEAD')
    path='campaign-code/theory387/actual-clean-closure-v1.json'
    assert not (R/path).exists(),'Actual clean observation is append-only; inspect the existing receipt instead of replacing it.'
    receipt=put(path,dict(schema='ActualCleanCampaignClosure-v1',campaign=CAMPAIGN,clean_tree=True,
        status_porcelain=status,synthesis_commit=head,observed_utc=datetime.now(timezone.utc).isoformat(),
        validation=pin(VALIDATION),closure=pin('theory387-closure-v1.json'),complete_successor=pin(SUCCESSOR),
        next_campaign_unopened=True,automatic_promotions=0,goal_complete=False,enclosing_goal_still_active=True,
        documentary_commit_and_regular_push_still_required=True))
    pointer=read('research-frontier-current.json')
    pointer.update(active_campaign_status='actual-clean-closed',
        status='Theory387 actual clean synthesis observed. Commit and push the documentary receipt and verify clean/upstream state. The complete Theory388 successor and final clean/upstream/remote verification remain required before root may complete the standalone goal. No Theory388 campaign is opened.',
        actual_clean_closure=receipt,actual_Theory387_clean_closure=receipt,next_campaign_opened=False,
        **goal_fields())
    put('research-frontier-current.json',pointer,mutable=True)
    print(json.dumps(dict(status='ACTUAL-CLEAN-CLOSURE-OBSERVED',synthesis_commit=head,receipt=receipt,goal_complete=False)))


def verify_final():
    """Read-only actual post-push check; stdout must not dirty this repository."""
    assert not git('status', '--porcelain'), 'Working tree is not clean'
    validation = verified_validation()
    actual_path = 'campaign-code/theory387/actual-clean-closure-v1.json'
    actual = read(actual_path)
    assert actual['campaign'] == CAMPAIGN and actual['clean_tree'] is True
    assert actual['validation'] == pin(VALIDATION)
    assert actual['closure'] == pin('theory387-closure-v1.json')
    assert actual['complete_successor'] == pin(SUCCESSOR)
    assert read(ROOT+'official-successor-check-v2.json')['status'] == 'PASS'
    assert read(ROOT+'official-closure-check-v1.json')['status'] == 'PASS'
    assert validation['successor'] == pin(SUCCESSOR)
    head = git('rev-parse', 'HEAD')
    upstream = git('rev-parse', '@{upstream}')
    branch = git('symbolic-ref', '--quiet', '--short', 'HEAD')
    remote = git('config', '--get', f'branch.{branch}.remote')
    merge = git('config', '--get', f'branch.{branch}.merge')
    assert remote and remote != '.' and merge.startswith('refs/heads/'), 'A real tracked remote branch is required'
    remote_output = git('ls-remote', '--exit-code', remote, merge).splitlines()
    assert len(remote_output) == 1, 'Remote branch identity is ambiguous'
    remote_hash, remote_ref = remote_output[0].split()
    assert remote_ref == merge
    committed_receipt = subprocess.check_output(['git', 'show', 'HEAD:'+actual_path], cwd=R)
    receipt_committed = committed_receipt == (R/actual_path).read_bytes()
    def ancestor(commit):
        return subprocess.run(['git', 'merge-base', '--is-ancestor', commit, head], cwd=R).returncode == 0
    state = dict(campaign=CAMPAIGN, successor_campaign=SUCCESSOR_CAMPAIGN,
        clean_tree=not git('status', '--porcelain'), actual_clean_receipt_verified=True,
        complete_successor_verified=True, documentary_receipt_committed=receipt_committed,
        baseline_is_ancestor=ancestor(read(BASELINE)['repository_commit']),
        synthesis_is_ancestor=ancestor(actual['synthesis_commit']), head=head,
        upstream_head=upstream, remote_head=remote_hash, automatic_promotions=0)
    result = final_state_assertions(state)
    print(json.dumps(dict(schema='Theory387ActualFinalReadiness-v1', status='PASS',
        **result, **{k:v for k,v in state.items() if k not in result},
        actual_clean_receipt=pin(actual_path), validation=pin(VALIDATION),
        complete_successor=pin(SUCCESSOR), campaign_goal=pin(GOAL),
        remote=remote, remote_branch=merge,
        observed_utc=datetime.now(timezone.utc).isoformat(),
        tool_goal_mutations=0, repository_writes=0), sort_keys=True, indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('stage',choices=['validate','prepare-closure','observe-clean','verify-final'])
    stage=parser.parse_args().stage
    {'validate':validate,'prepare-closure':prepare_closure,'observe-clean':observe_clean,'verify-final':verify_final}[stage]()
