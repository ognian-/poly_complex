"""Independent read-only reconstruction of the actual frozen role projection."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import gzip
import json

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
ENGINEERING = OWN.parent / 'opening-engineering'
CACHE = {}
PINS = {}


def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=path.relative_to(ROOT).as_posix(), bytes=len(raw), sha256=sha256(raw).hexdigest())


def checked(expected):
    name = expected['path']
    if name not in CACHE:
        path = ROOT / name
        assert pin(path) == expected, 'Exact input changed: ' + name
        raw = path.read_bytes()
        CACHE[name] = json.loads(gzip.decompress(raw) if name.endswith('.gz') else raw)
        PINS[name] = expected
    assert PINS[name] == expected, 'Conflicting input pin: ' + name
    return CACHE[name]


def read(path):
    return checked(pin(path))


def resolve(reference):
    result = checked(reference['manifest'])
    for token in reference['json_pointer'].split('/')[1:]:
        key = token.replace('~1', '/').replace('~0', '~')
        result = result[int(key)] if isinstance(result, list) else result[key]
    return result


def inherited(reference, depth=0):
    assert depth < 64
    value = resolve(reference)
    if 'exact_inherited_test' in value and 'overrides' in value:
        return dict(inherited(value['exact_inherited_test'], depth + 1), **value['overrides'])
    return dict(value)


def identity(row):
    return tuple(row[k] for k in ['commitment_id', 'facet_id', 'current_array_index'])


def run():
    helper_review = read(OWN / 'helper-review-v1.json')
    for field in ['implementation', 'configuration', 'checker']:
        assert pin(ROOT / helper_review[field]['path']) == helper_review[field]
    config = checked(helper_review['configuration'])
    closure_pin = pin(ROOT / 'campaign-code/theory429/root/campaign-close-v1.json')
    closure = checked(closure_pin)
    assert closure['status'] == 'CAMPAIGN-CLOSED-SIX-CAMPAIGN-GOAL-STILL-ACTIVE'
    coverage_pin = pin(ENGINEERING / 'projection-v1/coverage-v1.json')
    coverage = checked(coverage_pin)
    assert coverage['status'] == 'PASS-PREPARATION-ONLY'
    assert coverage['implementation'] == helper_review['implementation']
    assert coverage['configuration'] == helper_review['configuration']
    scope_pin = coverage['scope']
    assert scope_pin == dict(path='planning/after-theory429/scope-v1.json', bytes=494597,
                             sha256='e6b6568fb38cec2be47997b9dcff3c71d4c5849f6f19b959e8da764c22167891')
    scope = checked(scope_pin)
    assert scope['campaign_opened'] is False and scope['successor_opened'] is False
    assert scope['root_finalization_pending'] is False and scope['complete_successor_freeze_pending'] is False
    assert scope['completed_campaigns'] == [428, 429]
    assert coverage['counts'] == scope['counts'] == scope['actual_final_successor_counts']
    ins = scope['complete_current_inputs']
    completed = checked(ins['current_completed_scoped_operands'])
    assert len(completed['rows']) == coverage['current_completed_scoped_operands'] == config['completed_scoped_operands'] == 145
    assert ins['current_completed_scoped_operands'] == scope['completed_scoped_operand_metadata']
    qualifications = checked(ins['current_qualifications'])
    assert qualifications['current_completed_scoped_operands'] == ins['current_completed_scoped_operands']
    assert len(qualifications['qualifications']) == scope['counts']['qualifications'] == 949
    assert len(checked(qualifications['current_selection'])['records']) == scope['counts']['current_records'] == 35
    portfolio = checked(ins['portfolio'])
    questions = checked(ins['new_discovery_handoff'])['questions']
    by_question = {q['id']: q for q in questions}
    assert len(by_question) == len(questions) == 1436
    bindings = checked(ins['complete_binding_handoff'])['rows']
    sources = checked(ins['source_consumer_probes'])['rows']
    discussions = checked(ins['mandatory_discussion_consumer_results'])['rows']
    assert len(bindings) == 2272 and len({b['facet_id'] for b in bindings}) == 557
    assert len(checked(ins['complete_literal_variants'])['rows']) == 601
    expected_pairs = {(q['id'], n) for q in questions for n in q['tests']}
    seen = {key: [] for key in ['tests', 'bindings', 'sources', 'discoveries', 'discussion']}
    role_counts = {}
    lifecycle_fields = ['question_closed', 'successor_research_mode', 'scoped_completion', 'reopening_conditions', 'latest_reopening']
    assert set(coverage['outputs']) == set(config['role_schedules'])
    completed_consumers = []
    for role, view_pin in coverage['outputs'].items():
        view = checked(view_pin)
        ordinals = checked(config['role_schedules'][role])['ordinals']
        assert view['role'] == role and view['campaign'] == 430
        assert view['scope'] == scope_pin and view['configuration'] == helper_review['configuration']
        assert view['campaign_opened'] is False and view['automatic_promotions'] == 0
        assert view['ordinals'] == ordinals == [t['ordinal'] for t in view['tests']]
        assert view['current_complete_inputs'] == ins
        assert view['completed_scoped_operands'] == ins['current_completed_scoped_operands']
        assert view['mandatory_addenda'] == scope['mandatory_successor_addenda']
        for test in view['tests']:
            n = test['ordinal']
            occurrence = portfolio['test_occurrences'][n - 1]
            assert resolve(test['exact_current_occurrence']) == occurrence
            assert test['exact_historical_test'] == occurrence['exact_inherited_test']
            full = dict(inherited(occurrence['exact_inherited_test']), **occurrence['overrides'])
            assert all(test[k] == full[k] for k in test if k not in ['exact_current_occurrence', 'exact_historical_test'])
            assert full['completed_scoped_operands'] == ins['current_completed_scoped_operands']
            assert full['current_guards'] == full['guards'] == full['inherited_guards']
            seen['tests'].append(n)
        for row in view['literal_obligations']:
            binding, route = resolve(row['current_binding']), resolve(row['current_routing'])
            assert identity(row) == identity(binding) == identity(route)
            for field in ['exact_original_question', 'exact_original_completion']:
                assert row[field] == binding[field] and row[field] is not None
            seen['bindings'].append(identity(row))
        for row in view['current_source_consumers']:
            assert row['consumer_test_ordinal'] in ordinals
            current, source = resolve(row['current']), resolve(row['exact_source'])
            keys = ['source_kind', 'source_id', 'consumer_test_ordinal']
            assert all(row[k] == current[k] for k in keys)
            assert source['source_action_ordinal' if row['source_kind'] == 'literal' else 'id'] == row['source_id']
            seen['sources'].append(tuple(row[k] for k in keys))
        closed_ids, open_ids = set(), set()
        closed_rows = 0
        for row in view['current_discovery_consumers']:
            question = resolve(row['exact_question'])
            assert question == by_question[row['discovery_id']]
            n = row['consumer_test_ordinal']
            assert n in ordinals and n in question['tests']
            assert resolve(row['current']) == question['declared_primary_next_questions_by_consumer'][str(n)]
            for field in lifecycle_fields:
                expected = question.get(field)
                if field == 'successor_research_mode' and field not in question:
                    assert question['question_closed'] is False
                    expected = 'pending-substantive-pass'
                assert field in row and row[field] == expected
            assert row['pending_substantive_pass_required'] is (not question['question_closed'])
            assert row['completed_history_replay_required'] is False
            if question['question_closed']:
                closed_ids.add(question['id']); closed_rows += 1
                completed_consumers.append((question['id'], n))
            else:
                open_ids.add(question['id'])
            seen['discoveries'].append((question['id'], n))
        assert view['discovery_lifecycle_counts'] == dict(
            historical_question_total=len(closed_ids | open_ids), active_pending_questions=len(open_ids),
            completed_scoped_questions=len(closed_ids), completed_question_consumers=closed_rows,
            active_pending_question_consumers=len(view['current_discovery_consumers']) - closed_rows)
        for row in view['current_discussion_consumers']:
            current = resolve(row['current'])
            assert row['consumer_test_ordinal'] in ordinals
            keys = ['persistent_question_id', 'consumer_test_ordinal']
            assert all(row[k] == current[k] for k in keys)
            seen['discussion'].append(tuple(row[k] for k in keys))
        role_counts[role] = {key: len(view[key]) for key in coverage['role_counts'][role]}
        assert role_counts[role] == coverage['role_counts'][role]
    assert sorted(seen['tests']) == list(range(1, 90))
    assert set(seen['bindings']) == {identity(row) for row in bindings}
    expected_sources = {(r['source_kind'], r['source_id'], r['consumer_test_ordinal']) for r in sources}
    assert len(expected_sources) == 1910 and len({p[:2] for p in expected_sources}) == 238
    expected_discussion = {(r['persistent_question_id'], r['consumer_test_ordinal']) for r in discussions}
    for kind, expected in [('sources', expected_sources), ('discoveries', expected_pairs), ('discussion', expected_discussion)]:
        assert len(seen[kind]) == len(set(seen[kind])) == len(expected)
        assert set(seen[kind]) == expected
    expected_completed = {
        ('t428-octic-six-constant-plane-equations', 79), ('t428-octic-six-constant-plane-equations', 88),
        ('t428-c49-quotient-towers-and-smaller-envelope', 83),
        ('t428-c49-quotient-towers-and-smaller-envelope', 88),
        ('t428-c49-quotient-towers-and-smaller-envelope', 89)}
    assert set(completed_consumers) == expected_completed and len(completed_consumers) == 5
    assert coverage['discovery_lifecycle_counts'] == dict(historical_question_total=1436,
        active_pending_questions=1434, completed_scoped_questions=2,
        active_pending_question_consumers=8570, completed_question_consumers=5)
    assert coverage['union_counts'] == dict(binding=2272, source=1910, discovery=8575, discussion=54)
    receipt_pin = pin(ENGINEERING / 'projection-check-v1.json')
    assert checked(receipt_pin)['status'] == 'PASS-EXACT-REFERENCE-RECONSTRUCTION'
    for name, expected in PINS.items():
        assert pin(ROOT / name) == expected, 'Input changed during review: ' + name
    return dict(schema='Theory430IndependentActualOpeningProjectionReview-v1', status='PASS',
        implementation=helper_review['implementation'], configuration=helper_review['configuration'],
        checker=helper_review['checker'], prior_helper_review=pin(OWN / 'helper-review-v1.json'),
        reviewer_program=pin(Path(__file__)), closed_predecessor=closure_pin, scope=scope_pin,
        coverage=coverage_pin, implementer_reconstruction=receipt_pin,
        role_counts=role_counts, unique_counts={key: len(set(value)) for key, value in seen.items()},
        lifecycle=coverage['discovery_lifecycle_counts'], required_direct_fields=lifecycle_fields,
        completed_scoped_operands=dict(count=145, exact_pin=ins['current_completed_scoped_operands']),
        completed_consumers=sorted(completed_consumers), inputs=sorted(PINS.values(), key=lambda p: p['path']),
        root_adjudicated=False, root_opening_admission_still_pending=True,
        actual_opening_or_installation_performed=False, mathematical_replay_performed=False,
        automatic_promotions=0, mathematical_execution_credit=0, paper_to_execution_credit=0,
        effort=dict(classification='Additional independent actual projection engineering review',
                    estimated_active_agent_minutes=6, estimate=True, protected_paper_to_execution_minutes=0,
                    count_in_theory429=False),
        bounded_conclusion='The actual immutable role projection matches the exact closed predecessor scope and retains all historical consumers, original predicates, completed operands, and direct lifecycle state. Root admission and installation remain separate.')


if __name__ == '__main__':
    result = run()
    raw = (json.dumps(result, sort_keys=True, indent=2) + '\n').encode()
    output = OWN / 'actual-projection-review-v1.json'
    assert not output.exists() or output.read_bytes() == raw
    if not output.exists():
        output.write_bytes(raw)
    print(json.dumps(pin(output)))
