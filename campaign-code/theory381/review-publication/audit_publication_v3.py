#!/usr/bin/env python3
"""Theory381 independent exact qualification, provenance and effort extension."""
from fractions import Fraction
import audit_publication_v2 as prior

audit = prior.audit
base_publication_checks = audit.publication_checks
base_continuity_checks = audit.continuity_checks


def publication_checks(a):
    base_publication_checks(a)
    d = audit.D
    selected = audit.read(d + 'root/selected-records-input-v1.json')
    records = selected['records']
    byid = {r['id']: r for r in records}
    reviews = [d + 'review-geometry/review-v1.json', d + 'review-integral/review-v1.json', d + 'review-analytic/review-v1.json']
    rg, ri, ra = [audit.read(p) for p in reviews]
    bindings = audit.read(audit.read(d + 'execution-scope-v1.json')['operative_binding_view']['path'])['operative_pairs']
    operative = {tuple(p) for p in bindings}
    global_facets = {f for _,f in operative}
    residual_targets = audit.read(d+'root/root-residual-decisions-v1.json')['residual_targets']
    a.check('global_watched_facets_current_without_Cartesian_binding_inference', all(
        r['parents'] and r['watched_facets'] and set(r['watched_facets']) <= global_facets for r in records))
    a.check('every_selected_clause_has_explicit_operative_residual_binding', all(
        residual_targets[r['id']]['existing_bindings'] and all(
            (b['commitment_id'],b['facet_id']) in operative and b['commitment_id'] in r['parents']
            for b in residual_targets[r['id']]['existing_bindings']) for r in records))
    expected = {}
    for row in rg['records']:
        expected[row['record_id']] = (reviews[0], row['mandatory_qualifications'])
    for row in ri['primary_candidate_records'] + ri['root_packet_qualification']:
        expected[row['id']] = (reviews[1], [row['qualification']])
    for row in ra['candidates']:
        expected[row['record_id']] = (reviews[2], row['guards'])
    a.check('fresh_independent_reviews_cover_every_selected_clause', set(expected) == set(byid))
    a.check('every_mandatory_review_qualification_retained_verbatim', all(
        set(qualifications) <= set(byid[rid]['guards']) for rid, (_,qualifications) in expected.items()))
    a.check('each_selected_clause_pins_independent_review_and_root_adjudication', all(
        audit.pin(path) in byid[rid]['evidence'] and byid[rid]['root_mathematical_adjudication'] == audit.pin(d+'root/mathematical-adjudication-v1.md')
        for rid,(path,_) in expected.items()))
    g8 = byid['t381-SL3-index7-correspondence-integral-centering']
    a.check('SL3_cocycle_primary_parent_rebound_to_discrete_Lie', g8['parents'][0] == 'discrete-lie-boundary-building' and 'compiler-cm-primitive-field-extension' not in g8['parents'])
    source = audit.read('theory381-source-context-manifest-v1.json')
    assembly = audit.read(d+'root/record-assembly-input-v2.json')
    a.check('source_manifest_retains_exact_root_source_decisions', all(source[k] == v for k,v in assembly['source_context'].items()))
    a.check('source_authority_and_prospective_feedback_explicit', source['mirrors_read_only'] is True and source['after_feedback_retained'] is True and source['automatic_promotions'] == 0 and bool(source['phase_evidence']) and bool(source['source_before_constructor_qualification']))
    blind = audit.read(d+'blind/advisory-v1.json')
    b_root = audit.read(d+'blind/root-adjudication-v1.json')
    a.check('fresh_blind_all_four_clients_no_promotions', {r['client_id'] for r in blind['sentinels']} == {'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'} and blind['automatic_promotions'] == 0 and blind['hard_discharges'] == 0 and b_root['source_lanes_may_begin'] is True)
    a.check('blind_seal_exact_root_permission', b_root['seal'] == audit.pin(d+'blind/seal-v1.json'))
    effort_path = source['paper_execution_effort_receipt']
    effort = audit.read(effort_path)
    rows = effort['rows']
    total = sum(Fraction(str(r['substantive_units'])) for r in rows)
    protected = sum(Fraction(str(r['protected_paper_implementation_units'])) for r in rows)
    a.check('effort_receipt_exact_source_pin', source['paper_execution_effort_evidence'] == audit.pin(effort_path))
    a.check('actual_estimated_paper_implementation_at_least_one_quarter', effort['status'] == 'PASS' and effort['automatic_promotions'] == 0 and total == Fraction(str(effort['total_substantive_units'])) and protected == Fraction(str(effort['protected_implementation_units'])) and total > 0 and protected / total == Fraction(effort['protected_fraction']) >= Fraction(1,4) and Fraction(effort['minimum_fraction']) == Fraction(1,4) and all(0 <= Fraction(str(r['protected_paper_implementation_units'])) <= Fraction(str(r['substantive_units'])) for r in rows))
    excluded = ' '.join(effort['excluded_credit']).lower()
    a.check('no_reading_administration_or_unchanged_replay_effort_credit', all(t in excluded for t in ('retrieval', 'publication', 'administrative', 'unchanged replay')) and bool(effort['accounting']))
    a.pins(effort, 'paper_execution_effort')
    evaluation = audit.read(d+'review-runtime/trajectory/evaluation-v1.json')
    policies = evaluation['policy_results']
    a.check('trajectory_equal_checker_budgets_and_actual_policy_comparison', len(policies) >= 2 and len({r['checker_budget_per_question'] for r in policies.values()}) == 1 and all(r['checker_calls'] > 0 and r['hostile_abstentions'] > 0 and r['useful_partials'] > 0 for r in policies.values()))
    a.check('trajectory_holdouts_honestly_unscored_without_training', evaluation['temporal_holdout']['status'] == evaluation['whole_lineage_holdout']['status'] == 'UNSCORED' and evaluation['ranking_gain_claimed'] is False and evaluation['reinforcement_readiness'] is False and evaluation['training_effective_sample_size'] == 0 and bool(evaluation['bounded_no_path']['reopen_on']))
    a.pins(evaluation, 'actual_trajectory_evaluation')


def continuity_checks(a):
    base_continuity_checks(a)
    successor = audit.read('planning/after-theory381/scope-v1.json')
    a.check('intermediate_campaign_preserves_active_five_campaign_goal', successor['goal_complete'] is False and successor['goal_scope_achieved'] is False and successor['multi_campaign_goal_status'] == 'active-through-Theory385' and audit.read('theory381-goal-v1.json')['complete_enclosing_goal_on_this_campaign'] is False)
    portfolio = audit.read(audit.D+'root/successor-test-portfolio-v1.json')
    previous_path = 'campaign-code/theory380/root/successor-test-portfolio-v1.json'
    previous_tests = audit.read(previous_path)['tests']
    a.check('all_22_predecessor_next_tests_explicitly_carried', {x for t in portfolio['tests'] for x in t['predecessor_test_ids']} == {t['id'] for t in previous_tests} and len(previous_tests) == 22)
    a.check('predecessor_test_references_exact_and_id_matched', all(
        len(t['predecessor_test_ids']) == len(t['predecessor_tests']) and all(
            ref['manifest'] == audit.pin(previous_path) and ref['json_pointer'].startswith('/tests/') and previous_tests[int(ref['json_pointer'].split('/')[-1])]['id'] == ident
            for ident,ref in zip(t['predecessor_test_ids'],t['predecessor_tests'])) for t in portfolio['tests']))
    assignment = audit.read(portfolio['whole_view_assignments']['path'])
    inventory = audit.read(assignment['inventory']['path'])['incidences']
    assigned = [(p['commitment_id'],i) for p in assignment['parent_assignments'] for i in p['complete_operative_incidence_indices']]
    wanted = {(r['commitment_id'],i) for i,r in enumerate(inventory) if r['operative_assignment_required']}
    a.check('successor_assignments_conserve_every_operative_binding_once', len(assigned) == len(set(assigned)) == len(wanted) == 2298 and set(assigned) == wanted and len(assignment['parent_assignments']) == 63 and all(p['every_operative_binding_requires_substantive_receiver_pass'] and p['no_contextual_test_drops_the_literal_question'] and p['context_is_not_a_binding_application'] for p in assignment['parent_assignments']))
    a.check('successor_assignments_conserve_all_literal_source_actions', len(assignment['source_action_assignments']) == 46 and {p['inventory_ordinal'] for p in assignment['source_action_assignments']} == set(range(46)) and all(p['exact_literal_action_and_source_hypotheses_remain_mandatory'] for p in assignment['source_action_assignments']))
    a.pins(assignment, 'successor_whole_view_assignments')
    review = audit.read(audit.D+'review-publication/input-review-v2.json')
    a.check('manual_publication_qualification_review_passed', review['status'] == 'PASS-SCOPED-PUBLICATION-INPUTS' and review['automatic_promotions'] == 0 and review['mathematical_admission'] is False)
    a.pins(review, 'independent_manual_publication_qualification_review')


audit.publication_checks = publication_checks
audit.continuity_checks = continuity_checks

if __name__ == '__main__':
    raise SystemExit(audit.main())
