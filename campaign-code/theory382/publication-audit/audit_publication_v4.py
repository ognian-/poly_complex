#!/usr/bin/env python3
"""Fresh Theory382 qualification, source, successor and effort checks.

This extends the migrated serializer-integrity checks using actual Theory382
review schemas. It grants no mathematical authority and invokes no services.
"""
from fractions import Fraction
import audit_publication_v3 as audit

base_publication_checks = audit.publication_checks
base_continuity_checks = audit.continuity_checks


def review_expectations():
    d = audit.D
    paths = [d+'review-geometry/review-v1.json',
             d+'review-integral/review-v1.json',
             d+'review-analytic/review-v1.json']
    geometry, integral, analytic = [audit.read(p) for p in paths]
    expected = {}
    for row in geometry['records']:
        expected[row['id']] = (paths[0], [row['qualification']])
    for row in integral['primary_candidate_records'] + integral['root_packet_qualification']:
        expected[row['id']] = (paths[1], [row['qualification']])
    for row in analytic['candidates']:
        expected[row['record_id']] = (paths[2], row['guards'])
    return expected, integral


def qualification_checks(a):
    d = audit.D
    records = audit.read(d+'root/selected-records-input-v2.json')['records']
    byid = {r['id']: r for r in records}
    expected, integral = review_expectations()
    a.check('fresh_independent_reviews_cover_every_selected_clause', set(expected) == set(byid))
    a.check('all_mandatory_record_qualifications_retained_verbatim', all(
        set(guards) <= set(byid[rid]['guards']) for rid, (_, guards) in expected.items()))
    a.check('selected_clauses_pin_independent_review_and_root_adjudication', all(
        audit.pin(path) in byid[rid]['evidence'] and
        byid[rid]['root_mathematical_adjudication'] == audit.pin(d+'root/mathematical-adjudication-v1.md')
        for rid, (path, _) in expected.items()))
    for path in sorted({p for p, _ in expected.values()}):
        a.pins(audit.read(path), 'fresh_review/'+path)
    a.check('contact_changed_quotient_qualification_retained', any(
        integral['contact_period_supplement']['qualification'] in r['guards']
        for r in records if 'contact' in r['id']))
    registry = audit.read('atlas-deltas/theory382/checked-source-services-v1.json')
    unequal = next(r for r in registry['services'] if r['id'] == 'unequal-rate-Gamma')
    a.check('unequal_Gamma_admits_reviewed_v2_guard_adapter', unequal['implementation']['path'].endswith('unequal_gamma_v2.py'))
    operative = {tuple(p) for p in audit.read(audit.read(d+'execution-scope-v1.json')['operative_binding_view']['path'])['operative_pairs']}
    facets = {f for _, f in operative}
    residuals = audit.read(d+'root/root-residual-decisions-v2.json')['residual_targets']
    a.check('global_watched_facets_without_Cartesian_binding_inference', all(
        r['parents'] and r['watched_facets'] and set(r['watched_facets']) <= facets for r in records))
    a.check('each_admitted_record_has_explicit_operative_residual', all(
        residuals[r['id']]['existing_bindings'] and all(
            (b['commitment_id'], b['facet_id']) in operative and b['commitment_id'] in r['parents']
            for b in residuals[r['id']]['existing_bindings']) for r in records))


def publication_checks(a):
    base_publication_checks(a)
    qualification_checks(a)
    d = audit.D
    versions = audit.pin(d+'root/input-versions-v1.json')
    a.check('published_configuration_and_report_pin_adopted_versions',
            audit.read('theory382-search-current-v1.json')['root_input_versions'] == versions and
            audit.read('theory382-scoped-math-publication-v1.json')['root_input_versions'] == versions)
    a.pins(audit.read(versions['path']), 'adopted_root_input_versions')
    source = audit.read('theory382-source-context-manifest-v1.json')
    assembly = audit.read(d+'root/record-assembly-input-v3.json')
    a.check('source_manifest_exact_root_source_decisions', all(source[k] == v for k,v in assembly['source_context'].items()))
    a.check('source_authority_and_prospective_feedback_explicit', source['mirrors_read_only'] is True and source['after_feedback_retained'] is True and source['automatic_promotions'] == 0 and bool(source['phase_evidence']) and bool(source['source_before_constructor_qualification']))
    blind = audit.read(d+'blind/advisory-v1.json')
    b_root = audit.read(d+'blind/root-adjudication-v1.json')
    a.check('fresh_blind_all_four_clients_no_promotions', {r['client_id'] for r in blind['clients']} == {'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'} and blind['authority']['automatic_promotions'] == 0 and blind['authority']['hard_gates_closed'] == 0 and b_root['literature_exposure_authorized_after_frozen_packet'] is True and b_root['four_client_sentinels_ran'] is True and b_root['packet'] == audit.pin(d+'blind/advisory-v1.json') and all(r['hard_gates_closed'] == 0 for r in blind['clients']))
    a.check('blind_seal_exact_root_permission', b_root['seal'] == audit.pin(d+'blind/seal-v1.json'))
    effort_path = source['paper_execution_effort_receipt']
    effort = audit.read(effort_path)
    total = sum(Fraction(str(r['substantive_units'])) for r in effort['rows'])
    protected = sum(Fraction(str(r['protected_paper_implementation_units'])) for r in effort['rows'])
    a.check('effort_receipt_exact_source_pin', source['paper_execution_effort_evidence'] == audit.pin(effort_path))
    a.check('substantive_paper_implementation_at_least_one_quarter', effort['status'] == 'PASS' and effort['automatic_promotions'] == 0 and total == Fraction(str(effort['total_substantive_units'])) and protected == Fraction(str(effort['protected_implementation_units'])) and total > 0 and protected / total == Fraction(effort['protected_fraction']) >= Fraction(1,4) and Fraction(effort['minimum_fraction']) == Fraction(1,4) and all(0 <= Fraction(str(r['protected_paper_implementation_units'])) <= Fraction(str(r['substantive_units'])) for r in effort['rows']))
    excluded = ' '.join(effort['excluded_credit']).lower()
    a.check('administration_reading_and_unchanged_replay_receive_no_credit', all(t in excluded for t in ('retrieval','publication','administrative','unchanged replay')) and bool(effort['accounting']))
    a.pins(effort, 'paper_execution_effort')
    evaluation = audit.read(d+'review-runtime/trajectory/evaluation-v1.json')
    policies = evaluation['policy_results']
    a.check('trajectory_equal_checker_budgets_actual_policy_comparison', len(policies) >= 2 and len({r['checker_budget_per_question'] for r in policies.values()}) == 1 and all(r['checker_calls'] > 0 and r['hostile_abstentions'] > 0 and r['useful_partials'] > 0 for r in policies.values()))
    a.check('trajectory_holdouts_honestly_unscored_without_training', evaluation['temporal_holdout']['status'] == evaluation['whole_lineage_holdout']['status'] == 'UNSCORED' and evaluation['ranking_gain_claimed'] is False and evaluation['reinforcement_readiness'] is False and evaluation['training_effective_sample_size'] == 0 and bool(evaluation['bounded_no_path']['reopen_on']))
    a.pins(evaluation, 'actual_trajectory_evaluation')


def continuity_checks(a):
    base_continuity_checks(a)
    d = audit.D
    path = d+'root/successor-test-portfolio-v2.json'
    portfolio = audit.read(path)
    successor = audit.read('planning/after-theory382/scope-v1.json')
    a.check('successor_pins_adopted_root_input_versions', successor['theory382_root_input_versions'] == audit.pin(d+'root/input-versions-v1.json'))
    a.check('successor_test_portfolio_exact_pin', successor['root_theory382_successor_test_portfolio'] == audit.pin(path))
    a.check('successor_test_portfolio_root_authority', portfolio['root_adjudicated'] is True and portfolio['adjudicated_by'] == 'root' and portfolio['automatic_promotions'] == 0)
    a.check('successor_test_portfolio_conserves_all_other_obligations', portfolio['all_other_literal_obligations_remain_mandatory'] is True and portfolio['sequencing_is_not_scope_reduction'] is True and portfolio['whole_binding_closures'] == 0 and portfolio['new_facet_ids'] == portfolio['new_parent_ids'] == [])
    ids = {r['id'] for r in audit.read('atlas-deltas/theory382/reviewed-records-v1.json')['records']}
    tests = portfolio['tests']
    operative = {tuple(pair) for pair in audit.read(successor['operative_binding_view']['path'])['operative_pairs']}
    targets = {(b['commitment_id'], b['facet_id']) for t in tests for b in t['existing_bindings']}
    a.check('successor_consumes_every_admitted_clause', {rid for t in tests for rid in t['consumes_record_ids']} == ids and portfolio['current_admitted_records'] == audit.pin(d+'root/selected-records-input-v2.json'))
    a.check('successor_test_targets_still_operative', targets <= operative and all(t['existing_bindings'] for t in tests))
    a.check('successor_tests_are_guarded_unexecuted_attempts', all(t['status'] == 'advisory-next-attempt-not-executed' and t['automatic_promotions'] == 0 and t['broader_parents_remain_open'] is True and t['completed_clauses_are_inputs'] is True and t['review_qualifications_override_unqualified_primary_or_draft_wording'] is True and t['experiment'] and t['hostile_controls'] and t['missing_producer_and_reopening_trigger'] for t in tests))
    advisory_tests = audit.read(portfolio['advisory_input']['path'])['tests']
    a.check('successor_portfolio_only_resolves_advisory_clause_references', len(tests) == len(advisory_tests) and all(
        {k:v for k,v in current.items() if k != 'original_selected_clause_refs'} ==
        {k:v for k,v in advisory.items() if k != 'original_selected_clause_refs'}
        for current,advisory in zip(tests,advisory_tests)))
    selected = audit.read(d+'root/selected-records-input-v2.json')['records']
    selected_pin = audit.pin(d+'root/selected-records-input-v2.json')
    a.check('successor_resolved_clause_pointers_match_exact_consumed_ids', all(
        len(t['original_selected_clause_refs']) == len(t['consumes_record_ids']) and
        {selected[int(r['json_pointer'].split('/')[-1])]['id'] for r in t['original_selected_clause_refs']} == set(t['consumes_record_ids']) and
        all(r['manifest'] == selected_pin and r['json_pointer'].startswith('/records/') for r in t['original_selected_clause_refs'])
        for t in tests))
    previous_path = 'campaign-code/theory381/root/successor-test-portfolio-v1.json'
    previous = audit.read(previous_path)['tests']
    a.check('all_predecessor_tests_explicitly_carried', {x for t in tests for x in t['predecessor_test_ids']} == {t['id'] for t in previous} and len(previous) == 25)
    a.check('predecessor_test_pins_and_pointers_exact', all(len(t['predecessor_test_ids']) == len(t['predecessor_tests']) and all(ref['manifest'] == audit.pin(previous_path) and ref['json_pointer'].startswith('/tests/') and previous[int(ref['json_pointer'].split('/')[-1])]['id'] == ident for ident,ref in zip(t['predecessor_test_ids'], t['predecessor_tests'])) for t in tests))
    assignment = audit.read(portfolio['whole_view_assignments']['path'])
    inventory = audit.read(assignment['inventory']['path'])['incidences']
    assigned = [(p['commitment_id'], i) for p in assignment['parent_assignments'] for i in p['complete_operative_incidence_indices']]
    wanted = {(r['commitment_id'], i) for i, r in enumerate(inventory) if r['operative_assignment_required']}
    a.check('successor_assigns_every_binding_exactly_once', len(assigned) == len(set(assigned)) == len(wanted) == 2298 and set(assigned) == wanted and len(assignment['parent_assignments']) == 63 and all(p['every_operative_binding_requires_substantive_receiver_pass'] and p['no_contextual_test_drops_the_literal_question'] and p['context_is_not_a_binding_application'] for p in assignment['parent_assignments']))
    a.check('successor_assigns_all_literal_source_actions', len(assignment['source_action_assignments']) == 46 and {p['inventory_ordinal'] for p in assignment['source_action_assignments']} == set(range(46)) and all(p['exact_literal_action_and_source_hypotheses_remain_mandatory'] for p in assignment['source_action_assignments']))
    a.check('intermediate_campaign_preserves_active_five_campaign_goal', successor['goal_complete'] is False and successor['goal_scope_achieved'] is False and successor['multi_campaign_goal_status'] == 'active-through-Theory385' and audit.read('theory382-goal-v1.json')['complete_enclosing_goal_on_this_campaign'] is False)
    a.pins(portfolio, 'successor_portfolio')
    a.pins(assignment, 'successor_assignments')


audit.publication_checks = publication_checks
audit.continuity_checks = continuity_checks

if __name__ == '__main__':
    raise SystemExit(audit.main())
