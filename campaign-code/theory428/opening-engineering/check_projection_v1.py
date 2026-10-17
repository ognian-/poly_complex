#!/usr/bin/env python3
"""Read-only independent reconstruction checks of the prepared role references."""
from pathlib import Path
import argparse
import json
import sys

sys.dont_write_bytecode = True


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, required=True)
    p.add_argument('--projection-dir', type=Path, required=True)
    a = p.parse_args()
    sys.path.insert(0, str(a.root / 'campaign-code/theory427/publication-engineering'))
    from common_v1 import Store, need
    s = Store()
    scope = s.read('planning/after-theory427/scope-v1.json')
    inputs = scope['complete_current_inputs']
    portfolio = s.checked(scope['current_execution_test_portfolio'])
    got = {k: [] for k in ['tests', 'literal', 'source', 'discovery', 'discussion']}
    counts = {}
    for role in ['root', 'analytic', 'geometry', 'integral-history']:
        v = json.loads((a.projection_dir / (role + '-view-v1.json')).read_text())
        need(v['campaign'] == 428 and v['schema'] == 'Theory428ExactReferenceRolePreparation-v1' and
             v['campaign_opened'] is False and v['automatic_promotions'] == 0,
             'Preparation acquired authority')
        need(v['all75_completed_scoped_operands'] == scope['completed_scoped_operand_metadata'],
             'Completed input metadata lost')
        need(v['all879_current_qualifications'] == inputs['current_qualifications'],
             'Current qualifications lost')
        for t in v['tests']:
            occurrence = s.resolve(t['exact_current_occurrence'])
            need(occurrence == portfolio['test_occurrences'][t['ordinal'] - 1],
                 'Current occurrence misaddressed')
            for field in ['current_statement', 'current_guards', 'current_qualified_producers',
                          'remaining_operand', 'next_exact_test', 'actual_receiver']:
                need(t[field] == occurrence['overrides'][field], 'Current field lost: ' + field)
            need(t['exact_historical_test'] == occurrence['exact_inherited_test'],
                 'Original inherited test reference changed')
            got['tests'].append(t['ordinal'])
        for b in v['literal_obligations']:
            original = s.resolve(b['current_binding'])
            routing = s.resolve(b['current_routing'])
            for k in ['exact_original_question', 'exact_original_completion',
                      'all_context_indices', 'current_changed_producer_test_ordinals']:
                need(b[k] == original[k], 'Literal predicate/context changed: ' + k)
            need(s.resolve(b['current_qualified_producers']) == original['current_qualified_producers'],
                 'Qualified producers changed')
            need(s.resolve(b['current_test_handoffs']) == original['current_test_handoffs'],
                 'Current test handoffs changed')
            need(routing['commitment_id'] == b['commitment_id'] and routing['facet_id'] == b['facet_id'],
                 'Routing join changed')
            got['literal'].append((b['commitment_id'], b['facet_id'], b['current_array_index']))
        for r in v['current_source_consumers']:
            exact = s.resolve(r['current'])
            source = s.resolve(r['exact_source'])
            need(all(r[k] == exact[k] for k in ['source_kind', 'source_id', 'consumer_test_ordinal']),
                 'Source consumer join changed')
            need(source['source_action_ordinal'] == r['source_id'] if r['source_kind'] == 'literal'
                 else source['id'] == r['source_id'], 'Source identity changed')
            got['source'].append((r['source_kind'], r['source_id'], r['consumer_test_ordinal']))
        for r in v['current_discovery_consumers']:
            q = s.resolve(r['exact_question'])
            need(q['id'] == r['discovery_id'] and r['consumer_test_ordinal'] in q['tests'],
                 'Discovery question join changed')
            if r.get('mandatory_opening_addendum'):
                need(s.resolve(r['current']) == q and q['tests'] == [83, 87, 89] and
                     q['question_closed'] is False, 'Mandatory addendum join changed')
            else:
                need(s.resolve(r['current']) == q['declared_primary_next_questions_by_consumer'][str(r['consumer_test_ordinal'])],
                     'Discovery receiver join changed')
            got['discovery'].append((r['discovery_id'], r['consumer_test_ordinal']))
        for r in v['current_discussion_consumers']:
            d = s.resolve(r['current'])
            need(d['persistent_question_id'] == r['persistent_question_id'] and
                 d['consumer_test_ordinal'] == r['consumer_test_ordinal'], 'Discussion join changed')
            got['discussion'].append((r['persistent_question_id'], r['consumer_test_ordinal']))
        counts[role] = {k: len(v[k]) for k in ['tests', 'literal_obligations',
            'current_source_consumers', 'current_discovery_consumers', 'current_discussion_consumers']}
    need(sorted(got['tests']) == list(range(1, 90)), 'Test partition missing/duplicate')
    for kind, expected in [('source', 1696), ('discovery', 7867), ('discussion', 54)]:
        need(len(got[kind]) == len(set(got[kind])) == expected, 'Consumer missing/duplicate: ' + kind)
    need(len(set(got['literal'])) == 2272, 'Literal union incomplete')
    s.finish()
    print(json.dumps(dict(status='PASS-EXACT-REFERENCE-RECONSTRUCTION', role_counts=counts,
                         mathematical_execution_credit=0, paper_to_execution_credit=0)))


if __name__ == '__main__':
    main()
