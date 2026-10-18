#!/usr/bin/env python3
"""Independent reconstruction algorithm, implementer-run; no review authority."""
from opening_v2 import *


def check_discovery_consumer(row, question):
    require(all(key in row and row[key] == value for key, value in discovery_state(question).items()),
            'Direct discovery completion/reopening field lost or changed')
    require(row['pending_substantive_pass_required'] == (not question['question_closed']) and
            row['completed_history_replay_required'] is False,
            'Completed discovery became pending or replay-required')


def reconstruct(projection_path):
    s = Store()
    p = s.read(projection_path)
    scope = s.checked(p['scope'])
    counts = scope_counts(scope)
    require(p['counts'] == counts and p['implementation'] == pin(SELF) and
            p['configuration'] == pin(CONFIG), 'Projection final counts/helper differ')
    ins = scope['complete_current_inputs']
    completed_count = len(s.checked(ins['current_completed_scoped_operands'])['rows'])
    require(completed_count == CFG['completed_scoped_operands'] == p['current_completed_scoped_operands'],
            'Completed scoped operand count differs')
    questions = s.checked(ins['new_discovery_handoff'])['questions']
    require(p['discovery_lifecycle_counts'] == discovery_counts(questions) and
            all(counts[k] == value for k, value in p['discovery_lifecycle_counts'].items()),
            'Coverage discovery lifecycle count differs')
    portfolio = s.checked(ins['portfolio'])
    full = materialize_tests(portfolio, s)
    got = {k: [] for k in ['tests', 'bindings', 'sources', 'discoveries', 'discussion']}
    for role, path in p['outputs'].items():
        view = s.checked(path)
        require(view['role'] == role and view['campaign'] == CFG['campaign'] and
                view['campaign_opened'] is False and view['automatic_promotions'] == 0, 'Projection authority')
        require(view['current_complete_inputs'] == ins and
                view['mandatory_addenda'] == scope.get('mandatory_successor_addenda', []), 'Full input/addendum loss')
        require(view['completed_scoped_operands'] == ins['current_completed_scoped_operands'],
                'Direct completed scoped operand pin differs')
        require(view['ordinals'] == s.checked(CFG['role_schedules'][role])['ordinals'], 'Configured role schedule differs')
        require(view['ordinals'] == [t['ordinal'] for t in view['tests']], 'Role ordinal/test divergence')
        wanted = set(view['ordinals'])
        require(view['discovery_lifecycle_counts'] == discovery_counts([
            dict(q, tests=[n for n in q['tests'] if n in wanted])
            for q in questions if wanted.intersection(q['tests'])]), 'Role lifecycle count differs')
        for t in view['tests']:
            source = full[t['ordinal'] - 1]
            occurrence = s.resolve(t['exact_current_occurrence'])
            require(occurrence == portfolio['test_occurrences'][t['ordinal'] - 1], 'Current occurrence misaddressed')
            require(t['exact_historical_test'] == source['source'] == occurrence['exact_inherited_test'], 'Original source changed')
            for key in set(t) - {'exact_current_occurrence', 'exact_historical_test'}:
                require(t[key] == source[key], 'Materialized full test field differs: ' + key)
            got['tests'].append(t['ordinal'])
        for row in view['literal_obligations']:
            original, route = s.resolve(row['current_binding']), s.resolve(row['current_routing'])
            require(ident(row) == ident(original) == ident(route), 'Literal/routing identity')
            for key in ['exact_original_question', 'exact_original_completion']:
                require(row[key] == original[key] and row[key] is not None, 'Original literal predicate lost')
            got['bindings'].append(ident(row))
        for row in view['current_source_consumers']:
            require(row['consumer_test_ordinal'] in wanted, 'Source consumer assigned to wrong role')
            current, source = s.resolve(row['current']), s.resolve(row['exact_source'])
            key = ('source_kind', 'source_id', 'consumer_test_ordinal')
            require(all(row[k] == current[k] for k in key), 'Source join')
            require(source['source_action_ordinal' if row['source_kind'] == 'literal' else 'id'] == row['source_id'], 'Source identity')
            got['sources'].append(tuple(row[k] for k in key))
        for row in view['current_discovery_consumers']:
            require(row['consumer_test_ordinal'] in wanted, 'Discovery consumer assigned to wrong role')
            question = s.resolve(row['exact_question'])
            require(question['id'] == row['discovery_id'] and row['consumer_test_ordinal'] in question['tests'] and
                    s.resolve(row['current']) == question['declared_primary_next_questions_by_consumer'][str(row['consumer_test_ordinal'])],
                    'Discovery question/consumer join')
            check_discovery_consumer(row, question)
            got['discoveries'].append((row['discovery_id'], row['consumer_test_ordinal']))
        for row in view['current_discussion_consumers']:
            require(row['consumer_test_ordinal'] in wanted, 'Discussion consumer assigned to wrong role')
            current = s.resolve(row['current'])
            key = ('persistent_question_id', 'consumer_test_ordinal')
            require(all(row[k] == current[k] for k in key), 'Discussion join')
            got['discussion'].append(tuple(row[k] for k in key))
    require(sorted(got['tests']) == list(range(1, counts['tests'] + 1)), 'Test partition')
    require(len(set(got['bindings'])) == counts['pending_bindings'], 'Literal union')
    for kind, expected in [('sources', counts['current_source_consumer_pairs']),
                           ('discoveries', counts['current_discovery_consumer_pairs']),
                           ('discussion', counts['discussion_consumers'])]:
        require(len(got[kind]) == len(set(got[kind])) == expected, 'Consumer missing/duplicate: ' + kind)
    s.finish()
    return dict(status='PASS-EXACT-REFERENCE-RECONSTRUCTION', unique_counts={k: len(set(v)) for k, v in got.items()},
                input_files=len(s.pins), independent_review=False, mathematical_execution_credit=0, paper_to_execution_credit=0)


def preflight():
    # Operative counts and pointers come only from the final closed predecessor.
    s = Store()
    require((ROOT / CFG['source_scope']).is_file(), 'Actual closed predecessor scope required before preflight')
    final_scope_pin = pin(CFG['source_scope'])
    scope, loaded, tests = scope_inputs(s, final_scope_pin)
    counts = scope_counts(scope)
    p = s.checked(scope['complete_current_inputs']['portfolio'])
    from materialize_successor_v1 import inherited_test
    total_preserved = 0
    for t, occurrence in zip(tests, p['test_occurrences']):
        original = inherited_test(occurrence['exact_inherited_test'], s)
        for k, v in original.items():
            if k not in occurrence['overrides'] and k != 'source':
                require(k in t and t[k] == v, 'Lost original field: ' + k)
                total_preserved += 1
        require(t['source'] == occurrence['exact_inherited_test'], 'Lost original reference')
    require([t['ordinal'] for t in tests] == list(range(1, CFG['invariant_counts']['tests'] + 1)), 'Test ordinal loss')
    questions = loaded['new_discovery_handoff']['questions']
    lifecycle_counts = discovery_counts(questions)
    require(all(counts[key] == value for key, value in lifecycle_counts.items()),
            'Actual predecessor discovery partition differs')
    for question in questions:
        state = discovery_state(question)
        require(set(state) == set(CFG['required_discovery_fields']), 'Required direct lifecycle fields missing')
        if question['question_closed']:
            s.resolve(state['scoped_completion'])
    # Exercise admission bounds using only an in-memory synthetic contract.
    contract = dict(schema='CampaignRootProspectiveContract-v1', root_adjudicated=True,
        adjudicated_by='root', automatic_promotions=0, campaign=CFG['campaign'], authorized_campaigns=CFG['authorized_campaigns'],
        completed_campaigns=CFG['completed_campaigns'], campaign_index=CFG['campaign_index'],
        successor_after_batch=CFG['successor_after_batch'], successor_after_batch_opened=False,
        successor_campaign=CFG['successor'], successor_opened=False, complete_successor_freeze_pending=True,
        successor_authorized_in_current_batch=(CFG['successor'] in CFG['authorized_campaigns']),
        successor_requires_new_authorization=(CFG['successor'] not in CFG['authorized_campaigns']),
        campaign_goal_status='active', active_goal={}, paper_to_execution_allocation=dict(minimum_fraction=.25))
    for key in CONTRACT_FIELDS:
        contract.setdefault(key, 'SYNTHETIC-ONLY')
    out = {}
    headers(out, {}, contract, {})
    require(out['successor_campaign'] == CFG['successor'] and
            out['current_goal_authorization']['campaign_index'] == CFG['campaign_index'] and
            out['completed_campaigns'] == CFG['completed_campaigns'], 'Configured current headers')
    controls = []
    for label, bad in [('wrong campaign', dict(campaign=CFG['predecessor'])),
        ('wrong successor', dict(successor_campaign=CFG['campaign'])),
        ('unauthorized batch expansion', dict(authorized_campaigns=CFG['authorized_campaigns']+[CFG['successor_after_batch']])),
        ('unadmitted contract', dict(root_adjudicated=False)), ('skipped predecessor', dict(completed_campaigns=[])),
        ('wrong campaign index', dict(campaign_index=CFG['campaign_index']-1)), ('underfunded papers', dict(paper_to_execution_allocation=dict(minimum_fraction=.249))),
        ('preopened successor', dict(successor_opened=True))]:
        try:
            headers({}, {}, dict(contract, **bad), {})
        except ValueError as exc:
            controls.append(dict(case=label, rejected=True, reason=str(exc)))
        else:
            raise AssertionError('Hostile accepted: ' + label)
    s.finish()
    return dict(schema='CampaignOpeningImplementerPreflight-v1', status='PASS-PREPARATION-ONLY',
        implementation=pin(SELF), configuration=pin(CONFIG), checker=pin(OWN+'check_v4.py'),
        materialized_tests=len(tests), original_unoverridden_fields_preserved=total_preserved,
        exact_original_references_preserved=True, hostile_controls=controls,
        actual_predecessor_discovery_lifecycle=lifecycle_counts,
        actual_final_predecessor_scope=final_scope_pin, actual_final_predecessor_counts=counts,
        actual_successor_projection_pending=not (ROOT/CFG['source_scope']).exists(),
        synthetic_contract_only=True, independent_review=False, inputs=list(s.pins.values()),
        automatic_promotions=0, mathematical_execution_credit=0, paper_to_execution_credit=0)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--projection'); p.add_argument('--output')
    a = p.parse_args()
    result = reconstruct(a.projection) if a.projection else preflight()
    if a.output:
        print(json.dumps(write(a.output, result), indent=2))
    else:
        print(json.dumps(result, indent=2))
