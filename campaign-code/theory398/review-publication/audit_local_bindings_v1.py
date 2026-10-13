"""Independent post-serializer exact partition audit, without authority writes."""
from pathlib import Path
import hashlib
import importlib.util
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = ROOT / 'campaign-code/theory398'
spec = importlib.util.spec_from_file_location('current_integrity', BASE/'final-integrity/audit_v1.py')
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
read, pin, visit = audit.read, audit.pin, audit.visit

def save(name, obj):
    p = HERE/name
    b = (json.dumps(obj, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
    assert not p.exists() or p.read_bytes() == b, ('append-only', name)
    p.write_bytes(b)

def main():
    inputs = [BASE/'execution-scope-v1.json', BASE/'root/input-versions-v1.json',
              BASE/'root/local-binding-completion-v1.json',
              BASE/'root/complete-receiver-coverage-v1.json',
              BASE/'root/publication-decisions-v1.json',
              BASE/'final-integrity/validation-v1.json',
              BASE/'continuity-review/current-role-map-v1.json',
              ROOT/'atlas-deltas/theory398/checked-source-services-v1.json']
    scope, versions, local, cov, decisions, prior, roles, services = [read(p) for p in inputs]
    visit(versions)
    visit(local)
    lifecycle = read(versions['inputs']['local_debt_lifecycle'])
    old_life = read(scope['local_debt_lifecycle'])
    opening = read(scope['operative_binding_view'])
    residual = read(versions['inputs']['residual_decisions'])
    handoff = read(versions['inputs']['residual_handoff'])
    portfolio = read(versions['inputs']['successor_portfolio'])
    assembly = read(versions['inputs']['record_assembly'])
    selected = read(versions['inputs']['selected_records'])['records']
    advisor = read(roles['current_roles']['complete_binding_supplement'])
    completed = {(r['commitment_id'], r['facet_id']) for r in lifecycle['completed_bindings']}
    historical = set(map(tuple, opening['all_historical_pairs']))
    pending = set(map(tuple, opening['operative_pairs']))
    current = {(r['commitment_id'], r['facet_id']) for r in cov['rows']}
    assert lifecycle['completed_bindings'] == old_life['completed_bindings']
    assert len(completed) == len(lifecycle['completed_bindings']) == 96
    assert historical == completed | pending and not completed & pending
    assert current == pending == historical - completed and len(current) == len(cov['rows']) == 2288
    assert set(map(tuple, opening['completed_local_pairs'])) == completed
    assert len({f for c,f in current}) == 555 and len({c for c,f in current}) == 63
    for a, b in zip(advisor['rows'], cov['rows']):
        for key, value in a.items():
            if key not in {'prospective_attempt_accepted', 'root_substantive_attempt_adjudication_required'}:
                assert b[key] == value, (a['binding_index'], key)
        assert b['prospective_attempt_accepted'] and not b['root_substantive_attempt_adjudication_required']
        assert b['adjudicated_by'] == 'root'
        assert not b['facet_closed'] and not b['broader_parent_closed'] and not b['original_literal_guard_executed']
    assert [r['binding_index'] for r in cov['rows']] == [r['binding_index'] for r in advisor['rows']]
    assert set(range(2290))-{r['binding_index'] for r in cov['rows']} == {195,1209}
    assert cov['historical_contexts'] == 5307 and cov['active_contexts'] == 5211 and cov['completed_input_contexts'] == 96
    assert len(audit.raw(BASE/'root/complete-receiver-coverage-v1.json')) == 96005476 < 100000000
    assert local['completed_bindings'] == local['record_ids'] == []
    assert local['old_completed_inputs'] == local['new_completed_inputs'] == 96
    assert local['new_whole_binding_closures'] == lifecycle['new_whole_binding_closures'] == 0
    assert not lifecycle['new_exact_local_discharges'] and not lifecycle['current_precise_facet_discharges']
    assert local['root_adjudicated'] and not local['full_parent_closed'] and local['remaining_broader_questions_retained']
    assert lifecycle['all_broad_original_parents_pending'] and lifecycle['preserve_all_historical_contexts']
    assert lifecycle['operative_exclusions_are_exact_completed_bindings'] and lifecycle['adjudicated_by'] == 'root'
    for key in ['partial_completed_clauses','partial_transitions']:
        assert lifecycle[key] == old_life[key]
    assert lifecycle['new_completed_scoped_clauses'] == 75
    assert len(portfolio['tests']) == 75 and portfolio['successor_campaign'] == 399 and not portfolio['successor_opened']
    assert portfolio['tests'] == read(roles['current_roles']['successor_test_portfolio'])['tests']
    assert residual['residual_targets'] == read(roles['current_roles']['residual_decisions'])['residual_targets']
    assert handoff['rows'] == read(roles['current_roles']['residual_handoff'])['rows']
    ids = {r['id'] for r in selected}
    assert set(residual['residual_targets']) == ids and residual['root_adjudicated']
    assert not handoff['standalone_pending']
    union = set()
    for value in residual['residual_targets'].values():
        assert not value['new_pending_records'] and not value['full_parent_closed']
        for key in ['existing_bindings','cross_line_guard_bindings']:
            union.update((r['commitment_id'],r['facet_id']) for r in value[key])
    assert union == pending
    for key in ['families','work_groups','halo','source_context']:
        if key == 'source_context':
            assert set(assembly[key]) == set(decisions[key]) | {'paper_execution_effort_receipt'}
            assert all(assembly[key][k] == v for k,v in decisions[key].items())
            visit(assembly[key]['paper_execution_effort_receipt'])
        else:
            assert assembly[key] == decisions[key]
    previous_services = read(ROOT/'atlas-deltas/theory397/checked-source-services-v1.json')['services']
    assert len(services['services']) == 200 and services['services'][:198] == previous_services
    assert {s['id'] for s in services['services'][198:]} == set(decisions['checked_service_authorities'])
    assert all(s['authority'] == decisions['checked_service_authorities'][s['id']] for s in services['services'][198:])
    for x in versions['inputs'].values():
        inputs.append(Path(x['path']))
    inputs.extend([Path(scope['local_debt_lifecycle']['path']),Path(scope['operative_binding_view']['path'])])
    for p, (b, sha) in audit.raw_cache.items():
        with p.open('rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest() == sha, ('changed during review',p)
    save('local-binding-review-v1.json',dict(
        schema='Theory398IndependentLocalBindingReview-v1',status='PASS',
        automatic_promotions=0,recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',
        independent_of_primary=True,primary_continuity_author_independent=True,
        authority='Independent post-serializer exact partition and current-input review; scoped results remain inputs, not whole-binding completions.',
        bindings=[],record_ids=[],new_producers=[],new_whole_binding_closures=0,broad_parent_closures=0,
        old_completed_inputs=96,total_completed_inputs=96,parents=63,facets=555,operative_bindings=2288,
        completed_input_contexts=96,historical_contexts=5307,new_scoped_results=75,
        independent_binding_experiment_claims=0,completed_prefix_exactly_preserved=True,
        current_partition_matches_opening_exactly=True,all_proposed_residual_targets_remain_operative=True,
        do_not_rewrite_historical_record_or_contexts=True,
        preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,
        root_selected_current_scope_and_authority_verified=True,
        actual_published_successor_view_reviewed=False,
        actual_applied_root_inputs_reviewed=True,
        actual_current_coverage_bytes=96005476,
        declared_paper_effort=dict(protected=151,total=434,fraction='151/434',retrospective_estimate=True),
        implementation=pin(Path(__file__)),inputs=[pin(p)for p in inputs],
        remaining_gate='The actual publication-generated operative successor view must still be compared by the closure exact_partition gate. No future output has been synthesized or attested.',
        role_coupling='Same independent final-integrity reviewer performed the preceding sealed packet/conservation audit. This is a subsequent actual root-input review, independent of primary and continuity authors, not another mathematical experiment.'
    ))
    print('PASS post-serializer exact partition;96 completed,2288 pending,75 scoped results,0 whole-binding discharges')

if __name__=='__main__':main()
