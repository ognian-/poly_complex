"""Root-only validated closure for Theory385, one step of the five-campaign goal.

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
CAMPAIGN = 385
CHAIN_END = 385
BASELINE = 'theory385-baseline.json'
ROOT = 'campaign-code/theory385/root/'
SUCCESSOR = 'planning/after-theory385/scope-v1.json'
MANUAL_REVIEW = 'campaign-code/theory385/review-runtime/manual-validation/review-v1.json'
sys.path.insert(0,str(R/'campaign-code/theory385/publication-prep'))
from campaign_context_v1 import load_capture, validate_baseline
from input_versions_v1 import validate_input_versions, input_path

def manifest_paths():
    capture=load_capture()
    opening=capture['next_manifest_version']
    return (f'discovery-frontier/manifest-v{opening}.json',
            f'discovery-frontier/manifest-v{opening+1}.json',opening+1)
VALIDATION = 'theory385-validation-v1.json'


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
    """Campaign completion cannot complete the enclosing five-campaign goal."""
    assert 381 <= campaign <= CHAIN_END
    return dict(campaign_scope_achieved=True, goal_scope_achieved=False,
                goal_complete=False, enclosing_goal_still_active=True,
                tool_goal_completion_boundary=(
                    'Only after all Theory381-385 actual clean closures, the complete '
                    'Theory386 successor, final chain audit, documentary commit, '
                    'ordinary git push and final clean/upstream check. This helper '
                    'never completes the tool goal, including at Theory385.'))


def derive_counts(baseline, publication, contract, conservation, lifecycle,
                  closure, successor_check, registry, old_registry, runtime,
                  manual, halo, trajectory, effort, selected):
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
    assert pending == successor_check['pending']
    assert closure['attempted'] == conservation['partial_attempts'] == conservation['inherited_parents']
    # This campaign has no broad or whole-binding discharge; stop if the reviewed
    # lifecycle changes rather than silently inventing an altered closure policy.
    assert lifecycle['all_broad_original_parents_pending'] is True
    assert lifecycle['new_exact_local_discharges'] == 0
    assert pending == baseline['counts']['parents']
    assert conservation['opening_events'] == baseline['ledger_events']
    assert conservation['closing_events'] == conservation['opening_events'] + conservation['partial_attempts'] + conservation['change_events']
    assert conservation['ledger_prefix_preserved'] and conservation['all_context_prefixes_preserved']
    for key, ck in [('facets', 'successor_facets'), ('bindings', 'successor_bindings'), ('contexts', 'successor_contexts')]:
        assert conservation[ck] == baseline['counts'][key]
    assert conservation['literal_actions_preserved'] == baseline['counts']['source_actions']
    assert conservation['completed_local_bindings'] == len(lifecycle['completed_bindings'])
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
    assert len({p['checker_budget_per_question'] for p in policies.values()}) == 1
    assert trajectory['temporal_holdout']['status'] == 'UNSCORED'
    assert trajectory['whole_lineage_holdout']['status'] == 'UNSCORED'
    native = runtime['unchanged_native_runtime']
    assert native['new_rules'] == native['new_interfaces'] == native['old_native_port_promotions'] == 0
    return dict(current_library=library, current_scoped=scoped, current_pending=questions,
        scoped_records=count, new_checked_services=new_services, checked_services_total=total_services,
        inherited_checked_services=old_services, native_rules=native['rules'], native_interfaces=native['interfaces'],
        native_runtime_unchanged=True, hard_gates_open=halo['hard_gates']-halo['hard_gates_closed'],
        ledger_events=conservation['closing_events'], broad_parents_pending=pending,
        successor_facets=conservation['successor_facets'], successor_bindings=conservation['successor_bindings'],
        successor_contexts=conservation['successor_contexts'], source_actions=conservation['literal_actions_preserved'],
        historical_completed_local_bindings=len(lifecycle['completed_bindings']), broad_parent_closures=0,
        new_whole_binding_closures=0, new_scoped_completed_clauses=lifecycle['new_completed_scoped_clauses'],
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
    receipts = [ROOT+'official-closure-check-v1.json', ROOT+'official-successor-check-v1.json',
        ROOT+'continuity-conservation-v1.json', 'campaign-code/theory385/review-publication/published-audit-v1.json',
        'campaign-code/theory385/review-runtime/review-v1.json', MANUAL_REVIEW]
    for path in receipts: assert read(path)['status'] == 'PASS', path
    publication = read('theory385-scoped-math-publication-v1.json')
    contract = read(ROOT+'publication-contract-v1.json')
    conservation, lifecycle = read(receipts[2]), read(input_path('local_debt_lifecycle'))
    runtime, manual = read(receipts[4]), read(MANUAL_REVIEW)
    registry = read('atlas-deltas/theory385/checked-source-services-v1.json')
    old_registry = read(baseline['checked_services']['path'])
    halo = read('halo-deltas/theory385/manifest.json')
    trajectory = read('campaign-code/theory385/review-runtime/trajectory/evaluation-v1.json')
    effort = read(ROOT+'paper-execution-effort-reconciliation-v1.json')
    selected = read(input_path('selected_records'))
    assert read(input_path('reviewed_mathematics'))['root_adjudicated']
    facts = derive_counts(baseline, publication, contract, conservation, lifecycle,
        read(receipts[0]), read(receipts[1]), registry, old_registry, runtime, manual, halo, trajectory, effort, selected)
    assert (R/'search-current.json').read_bytes() == (R/'theory385-search-current-v1.json').read_bytes()
    assert (R/'search-manual.md').read_bytes() == (R/'theory385-search-manual-v1.md').read_bytes()
    with (R/'discovery-frontier/commitments-v1.jsonl').open('rb') as f:
        assert sum(1 for line in f if line.strip()) == facts['ledger_events']
    open_manifest, _, _ = manifest_paths()
    opening = read(open_manifest)
    assert opening['event_prefix'] == baseline['ledger_prefix']
    raw = subprocess.check_output(['git','diff','--name-only','-z',base],cwd=R) + subprocess.check_output(['git','ls-files','-o','--exclude-standard','-z'],cwd=R)
    sizes = sorted([(R/name.decode()).stat().st_size,name.decode()] for name in set(raw.split(b'\0')) if name and (R/name.decode()).is_file())
    assert all(size < 100_000_000 for size,_ in sizes)
    size_receipt = put(ROOT+'final-artifact-size-check-v1.json',dict(status='PASS',decimal_byte_cap=100_000_000,
        changed_files_checked=len(sizes),largest=[dict(path=n,bytes=s)for s,n in reversed(sizes[-12:])],
        scope='All files changed since the pinned Theory385 baseline, including already committed changes and current untracked files; later closure receipts are individually capped small JSON.'))
    pins = {
        'baseline':BASELINE, 'root_input_versions':ROOT+'input-versions-v1.json', 'root_mathematics':input_path('reviewed_mathematics'),
        'root_adjudication':ROOT+'mathematical-adjudication-v1.md', 'publication_contract':ROOT+'publication-contract-v1.json',
        'full_coverage':ROOT+'complete-receiver-coverage-v1.json', 'local_debt':input_path('local_debt_lifecycle'),
        'residual_handoff':input_path('residual_handoff'), 'protected_effort':ROOT+'paper-execution-effort-reconciliation-v1.json',
        'publication':'theory385-scoped-math-publication-v1.json', 'search':'theory385-search-current-v1.json',
        'manual':'theory385-search-manual-v1.md', 'checked_services':'atlas-deltas/theory385/checked-source-services-v1.json',
        'source_context':'theory385-source-context-manifest-v1.json', 'works':'theory385-work-evidence-manifest-v1.json',
        'halo':'halo-deltas/theory385/manifest.json', 'trajectory':'campaign-code/theory385/trajectory/manifest-v1.json',
        'trajectory_evaluation':'campaign-code/theory385/review-runtime/trajectory/evaluation-v1.json',
        'successor':SUCCESSOR, 'successor_test_portfolio':input_path('successor_portfolio'),
        'enclosing_goal':'theory381-385-goal-v1.json'}
    result = dict(schema='Theory385CampaignValidation-v1',status='PASS-WITH-EXPLICIT-GUARDS',baseline_commit=base,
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
        campaign_ordinal_in_requested_chain=CAMPAIGN-380,requested_campaign_count=5,
        **{key:pin(path)for key,path in pins.items()})
    ref=put(VALIDATION,result)
    print(json.dumps(dict(status=result['status'],validation=ref)))


def prepare_closure():
    validation=verified_validation()
    base=read(BASELINE)['repository_commit']
    commits=git('rev-list','--reverse',base+'..HEAD').splitlines()
    assert len(commits)>=3,'Opening, mathematical evidence and publication commits required'
    closure=put('theory385-closure-v1.json',dict(schema='Theory385CampaignClosureGate-v1',
        status='Validated campaign scope complete by enclosing synthesis commit; actual clean observation still required; five-campaign goal remains active.',
        adjudicated_by='root',validation=pin(VALIDATION),full_successor=pin(SUCCESSOR),
        successor_instructions=pin('next-campaign-after-theory385.md'),synthesis=pin('theory385-synthesis-v1.md'),
        semantic_phase_commits=commits,all_broad_original_parents_pending=True,complete_by_enclosing_synthesis_commit=True,
        actual_commit_and_clean_check_pending=True,automatic_promotions=0,goal_complete=False,enclosing_goal_still_active=True))
    open_manifest, close_manifest, close_version=manifest_paths()
    manifest=read(open_manifest)
    manifest.update(schema=f'ResearchFrontierManifest-v{close_version}',parent_manifest=pin(open_manifest),
        status='Validated Theory385 closure; actual synthesis commit and clean observation pending; Theory381-385 goal active.',
        event_count=validation['ledger_events'],event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),
        executed_scope=pin('campaign-code/theory385/executed-scope-v1.json'),successor=pin(SUCCESSOR),
        new_completed_scoped_clauses=validation['new_scoped_completed_clauses'],closure=closure,
        complete_campaign_claimed=False,closure_validation=pin(VALIDATION),goal_complete=False)
    manifest_pin=put(close_manifest,manifest)
    pointer=read('research-frontier-current.json')
    current={
        'root_input_versions':ROOT+'input-versions-v1.json',
        'active_execution_scope':'campaign-code/theory385/executed-scope-v1.json',
        'active_publication':'theory385-scoped-math-publication-v1.json',
        'checked_source_services':'atlas-deltas/theory385/checked-source-services-v1.json',
        'commitment_scope':SUCCESSOR,'complete_new_discovery_frontier':'theory385-discovery-backlog-v1.json',
        'current_blind_adjudication':'campaign-code/theory385/blind/root-adjudication-v1.json',
        'current_local_debt_lifecycle':input_path('local_debt_lifecycle'),'current_manual':'theory385-search-manual-v1.md',
        'current_receiver_coverage':ROOT+'complete-receiver-coverage-v1.json','current_residual_handoff':input_path('residual_handoff'),
        'current_trajectory':'campaign-code/theory385/trajectory/manifest-v1.json',
        'final_root_adjudication':'theory385-commitment-adjudication-v1.json','operational_search':'theory385-search-current-v1.json',
        'protected_effort':ROOT+'paper-execution-effort-reconciliation-v1.json','scope':'next-campaign-after-theory385.md',
        'current_synthesis':'theory385-synthesis-v1.md','current_validation':VALIDATION,'current_manual_validation':MANUAL_REVIEW}
    pointer.update({key:pin(path)for key,path in current.items()})
    pointer.update(frontier_manifest=manifest_pin,campaign_closure=closure,
        active_campaign_status='validated-awaiting-clean-closure',
        status='Theory385 validated and complete Theory386 scope conserved; synthesis commit and actual clean observation remain. The requested five-campaign goal stays active.',
        next_campaign_opened=False,campaign_scope_achieved=False,goal_scope_achieved=False,goal_complete=False,
        enclosing_goal_still_active=True,validate='python3 apoly/research_commitments.py validate --scope '+SUCCESSOR)
    put('research-frontier-current.json',pointer,mutable=True)
    print(json.dumps(dict(status='CLOSURE-READY',closure=closure,goal_complete=False)))


def observe_clean():
    status=git('status','--porcelain')
    assert not status,status
    verified_validation()
    head=git('rev-parse','HEAD')
    path='campaign-code/theory385/actual-clean-closure-v1.json'
    assert not (R/path).exists(),'Actual clean observation is append-only; inspect the existing receipt instead of replacing it.'
    receipt=put(path,dict(schema='ActualCleanCampaignClosure-v1',campaign=CAMPAIGN,clean_tree=True,
        status_porcelain=status,synthesis_commit=head,observed_utc=datetime.now(timezone.utc).isoformat(),
        validation=pin(VALIDATION),closure=pin('theory385-closure-v1.json'),complete_successor=pin(SUCCESSOR),
        next_campaign_unopened=True,automatic_promotions=0,goal_complete=False,enclosing_goal_still_active=True,
        documentary_commit_and_regular_push_still_required=True))
    pointer=read('research-frontier-current.json')
    pointer.update(active_campaign_status='actual-clean-closed',
        status='Theory385 actual clean synthesis observed. Commit and push the documentary receipt and verify clean/upstream state. The complete Theory386 successor and final five-campaign audit remain required before root may complete the enclosing goal. No Theory386 campaign is opened.',
        actual_clean_closure=receipt,actual_Theory385_clean_closure=receipt,next_campaign_opened=False,
        **goal_fields())
    put('research-frontier-current.json',pointer,mutable=True)
    print(json.dumps(dict(status='ACTUAL-CLEAN-CLOSURE-OBSERVED',synthesis_commit=head,receipt=receipt,goal_complete=False)))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('stage',choices=['validate','prepare-closure','observe-clean'])
    stage=parser.parse_args().stage
    {'validate':validate,'prepare-closure':prepare_closure,'observe-clean':observe_clean}[stage]()
