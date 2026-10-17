#!/usr/bin/env python3
"""Independent reconstruction algorithm, implementer-run; no review authority."""
from opening_v3 import *


def reconstruct(projection_path):
    s = Store()
    p = s.read(projection_path)
    scope = s.checked(p['scope'])
    ins = scope['complete_current_inputs']
    portfolio = s.checked(ins['portfolio'])
    full = materialize_tests(portfolio, s)
    got = {k: [] for k in ['tests', 'bindings', 'sources', 'discoveries', 'discussion']}
    for role, path in p['outputs'].items():
        view = s.checked(path)
        require(view['role'] == role and view['campaign'] == CFG['campaign'] and
                view['campaign_opened'] is False and view['automatic_promotions'] == 0, 'Projection authority')
        require(view['current_complete_inputs'] == ins and
                view['mandatory_addenda'] == scope.get('mandatory_successor_addenda', []), 'Full input/addendum loss')
        require(view['ordinals'] == [t['ordinal'] for t in view['tests']], 'Role ordinal/test divergence')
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
            current, source = s.resolve(row['current']), s.resolve(row['exact_source'])
            key = ('source_kind', 'source_id', 'consumer_test_ordinal')
            require(all(row[k] == current[k] for k in key), 'Source join')
            require(source['source_action_ordinal' if row['source_kind'] == 'literal' else 'id'] == row['source_id'], 'Source identity')
            got['sources'].append(tuple(row[k] for k in key))
        for row in view['current_discovery_consumers']:
            question = s.resolve(row['exact_question'])
            require(question['id'] == row['discovery_id'] and row['consumer_test_ordinal'] in question['tests'] and
                    s.resolve(row['current']) == question['declared_primary_next_questions_by_consumer'][str(row['consumer_test_ordinal'])],
                    'Discovery question/consumer join')
            got['discoveries'].append((row['discovery_id'], row['consumer_test_ordinal']))
        for row in view['current_discussion_consumers']:
            current = s.resolve(row['current'])
            key = ('persistent_question_id', 'consumer_test_ordinal')
            require(all(row[k] == current[k] for k in key), 'Discussion join')
            got['discussion'].append(tuple(row[k] for k in key))
    require(sorted(got['tests']) == list(range(1, 90)), 'Test partition')
    require(len(set(got['bindings'])) == 2272, 'Literal union')
    for kind, expected in [('sources', 1801), ('discoveries', 8202), ('discussion', 54)]:
        require(len(got[kind]) == len(set(got[kind])) == expected, 'Consumer missing/duplicate: ' + kind)
    s.finish()
    return dict(status='PASS-EXACT-REFERENCE-RECONSTRUCTION', unique_counts={k: len(set(v)) for k, v in got.items()},
                input_files=len(s.pins), independent_review=False, mathematical_execution_credit=0, paper_to_execution_credit=0)


def preflight():
    # The real428 portfolio is already root-admitted. Do not fabricate a429 scope.
    s = Store()
    p = s.read('campaign-code/theory428/publication-engineering/assembled-v4/successor-test-portfolio.json')
    tests = materialize_tests(p, s)
    from materialize_successor_v1 import inherited_test
    total_preserved = 0
    for t, occurrence in zip(tests, p['test_occurrences']):
        original = inherited_test(occurrence['exact_inherited_test'], s)
        for k, v in original.items():
            if k not in occurrence['overrides'] and k != 'source':
                require(k in t and t[k] == v, 'Lost original field: ' + k)
                total_preserved += 1
        require(t['source'] == occurrence['exact_inherited_test'], 'Lost original reference')
    require([t['ordinal'] for t in tests] == list(range(1, 90)), 'Test ordinal loss')
    # Exercise admission bounds using only an in-memory synthetic contract.
    contract = dict(schema='CampaignRootProspectiveContract-v1', root_adjudicated=True,
        adjudicated_by='root', automatic_promotions=0, campaign=429, authorized_campaigns=[428,429,430,431,432,433],
        completed_campaigns=[428], campaign_index=2, successor_after_batch=434, successor_after_batch_opened=False,
        successor_campaign=430, successor_opened=False, complete_successor_freeze_pending=True,
        successor_authorized_in_current_batch=True, successor_requires_new_authorization=False,
        campaign_goal_status='active', active_goal={}, paper_to_execution_allocation=dict(minimum_fraction=.25))
    for key in CONTRACT_FIELDS:
        contract.setdefault(key, 'SYNTHETIC-ONLY')
    out = {}
    headers(out, {}, contract, {})
    require(out['successor_campaign'] == 430 and out['current_goal_authorization']['campaign_index'] == 2 and
            out['completed_campaigns'] == [428], 'Configured current headers')
    controls = []
    for label, bad in [('wrong campaign', dict(campaign=428)), ('wrong successor', dict(successor_campaign=429)),
        ('unauthorized batch expansion', dict(authorized_campaigns=list(range(428,435)))),
        ('unadmitted contract', dict(root_adjudicated=False)), ('skipped predecessor', dict(completed_campaigns=[])),
        ('wrong campaign index', dict(campaign_index=1)), ('underfunded papers', dict(paper_to_execution_allocation=dict(minimum_fraction=.249))),
        ('preopened successor', dict(successor_opened=True))]:
        try:
            headers({}, {}, dict(contract, **bad), {})
        except ValueError as exc:
            controls.append(dict(case=label, rejected=True, reason=str(exc)))
        else:
            raise AssertionError('Hostile accepted: ' + label)
    s.finish()
    return dict(schema='CampaignOpeningImplementerPreflight-v1', status='PASS-PREPARATION-ONLY',
        implementation=pin(SELF), configuration=pin(CONFIG), checker=pin(OWN+'check_v3.py'),
        materialized_tests=len(tests), original_unoverridden_fields_preserved=total_preserved,
        exact_original_references_preserved=True, hostile_controls=controls,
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
