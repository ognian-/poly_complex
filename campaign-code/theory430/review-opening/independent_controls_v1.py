"""Reviewer-authored bounded controls; no projection, admission, or ledger write."""
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
from unittest.mock import patch

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
ENGINEERING = OWN.parent / 'opening-engineering'
spec = importlib.util.spec_from_file_location('independently_reviewed_opening430', ENGINEERING / 'opening_v1.py')
opening = importlib.util.module_from_spec(spec)
spec.loader.exec_module(opening)
sys.modules['opening_v1'] = opening
checker_spec = importlib.util.spec_from_file_location('independently_reviewed_checker430', ENGINEERING / 'check_v2.py')
checker = importlib.util.module_from_spec(checker_spec)
checker_spec.loader.exec_module(checker)


def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=path.relative_to(ROOT).as_posix(), bytes=len(raw), sha256=sha256(raw).hexdigest())


def run():
    controls = []

    def rejects(name, action):
        try:
            action()
        except (ValueError, KeyError) as exc:
            controls.append(dict(case=name, rejected=True, exception=type(exc).__name__, reason=str(exc)))
        else:
            raise AssertionError('Accepted hostile case: ' + name)

    config = opening.CFG
    for dependency in config['dependencies'] + list(config['role_schedules'].values()) + config['source_implementation']:
        assert pin(ROOT / dependency['path']) == dependency
    assert config['completed_campaigns'] == [428, 429]
    assert config['authorized_campaigns'] == list(range(428, 434))
    assert config['campaign'] == 430 and config['successor'] == 431
    role_ordinals = {role: json.loads((ROOT / dep['path']).read_text())['ordinals']
                     for role, dep in config['role_schedules'].items()}
    assert sorted(n for ns in role_ordinals.values() for n in ns) == list(range(1, 90))
    controls.append(dict(case='exact_dependencies_and_role_partition', accepted=True,
                         role_test_counts={role: len(ns) for role, ns in role_ordinals.items()}))

    observation = deepcopy(config['preclosure_observation']['counts'])
    scope = dict(counts=observation, actual_final_successor_counts=deepcopy(observation))
    assert opening.scope_counts(scope) == observation
    grown = deepcopy(scope)
    for key in ['historical_question_total', 'current_discoveries', 'discovery_groups', 'active_pending_questions']:
        grown['counts'][key] += 1
    for key in ['current_discovery_consumer_pairs', 'discovery_consumer_pairs', 'active_pending_question_consumers']:
        grown['counts'][key] += 2
    grown['actual_final_successor_counts'] = deepcopy(grown['counts'])
    assert opening.scope_counts(grown) == grown['counts']
    controls.append(dict(case='growth_counts_come_from_final_scope', accepted=True,
                         synthetic_counts_only=True, no_scope_file_created=True))
    for name, update in [
        ('boolean_count', {'current_records': True}),
        ('negative_count', {'current_records': -1}),
        ('changed_invariant', {'tests': 90}),
        ('inconsistent_completion_partition', {'completed_question_consumers': 6}),
    ]:
        altered = deepcopy(scope)
        altered['counts'].update(update)
        altered['actual_final_successor_counts'] = deepcopy(altered['counts'])
        rejects(name, lambda altered=altered: opening.scope_counts(altered))
    stale = deepcopy(scope)
    stale['actual_final_successor_counts']['current_records'] -= 1
    rejects('stale_final_count_snapshot', lambda: opening.scope_counts(stale))

    addendum_path = ROOT / config['lifecycle_addendum']['path']
    assert pin(addendum_path) == config['lifecycle_addendum']
    addendum = json.loads(addendum_path.read_text())
    source = ROOT / addendum['source']['path']
    assert pin(source) == addendum['source']
    questions = json.loads(source.read_text())['questions']
    expected_fields = ['question_closed', 'successor_research_mode', 'scoped_completion',
                       'reopening_conditions', 'latest_reopening']
    assert config['required_discovery_fields'] == expected_fields
    assert len(questions) == 1436
    assert sum(len(q['tests']) for q in questions) == 8575
    completed = [q for q in questions if q['question_closed']]
    assert {q['id'] for q in completed} == set(addendum['exact_completed_questions'])
    assert len(completed) == 2 and sum(len(q['tests']) for q in completed) == 5
    originals = deepcopy(questions)
    for question in questions:
        state = opening.discovery_state(question)
        assert set(state) == set(expected_fields)
        for field in expected_fields:
            if field in question:
                assert state[field] == question[field]
            elif field != 'successor_research_mode':
                assert state[field] is None
        assert state['question_closed'] is question['question_closed']
        if question['question_closed']:
            assert state['successor_research_mode'] == 'completed-local-operand-and-watched-reopening'
        else:
            assert state['successor_research_mode'] == 'pending-substantive-pass'
    assert questions == originals
    assert opening.discovery_counts(questions) == dict(
        historical_question_total=1436, active_pending_questions=1434,
        completed_scoped_questions=2, active_pending_question_consumers=8570,
        completed_question_consumers=5)
    controls.append(dict(case='real_handoff_lifecycle_preserved', accepted=True,
                         historical_questions=1436, historical_consumers=8575,
                         active_questions=1434, active_consumers=8570,
                         completed_questions=2, completed_consumers=5,
                         direct_fields=expected_fields, input_questions_not_mutated=True))
    original = completed[0]
    for name, update in [
        ('completed_as_pending_mode', {'successor_research_mode': 'pending-substantive-pass'}),
        ('missing_completed_evidence', {'scoped_completion': None}),
        ('empty_reopening_conditions', {'reopening_conditions': ''}),
        ('automatic_reopening', {'automatic_reopening': True}),
        ('broader_parent_closed', {'broader_parent_closed': True}),
        ('nonboolean_closed', {'question_closed': 1}),
    ]:
        altered = deepcopy(original)
        altered.update(update)
        rejects(name, lambda altered=altered: opening.discovery_state(altered))
    reopened = deepcopy(original)
    reopened['question_closed'] = False
    rejects('closed_flag_reset_without_mode_reconciliation', lambda: opening.discovery_state(reopened))
    row = {field: deepcopy(original.get(field)) for field in expected_fields}
    row.update(pending_substantive_pass_required=False, completed_history_replay_required=False)
    checker.check_discovery_consumer(row, original)
    for name, update in [
        ('completed_consumer_changed_to_pending', {'pending_substantive_pass_required': True}),
        ('completed_consumer_changed_to_replay', {'completed_history_replay_required': True}),
        ('direct_completed_state_erased', {'question_closed': False}),
    ]:
        changed_row = dict(row, **update)
        rejects(name, lambda changed_row=changed_row: checker.check_discovery_consumer(changed_row, original))

    # Isolate the new reconstruction predicates with small in-memory documents.
    # These are never written or accepted as an actual successor scope.
    def ref(name):
        return {'path': 'synthetic-review/' + name}

    ins = {key: ref(key) for key in ['current_completed_scoped_operands', 'new_discovery_handoff', 'portfolio']}
    projected = dict(scope=ref('scope'), counts=observation,
                     implementation=pin(ENGINEERING / 'opening_v1.py'),
                     configuration=pin(ENGINEERING / 'configuration-v1.json'),
                     current_completed_scoped_operands=145,
                     discovery_lifecycle_counts=opening.discovery_counts(questions), outputs={'root': ref('role')})
    local_scope = dict(scope, complete_current_inputs=ins, mandatory_successor_addenda=[])
    ordinals = role_ordinals['root']
    local_view = dict(role='root', campaign=430, campaign_opened=False, automatic_promotions=0,
                      current_complete_inputs=ins, mandatory_addenda=[],
                      completed_scoped_operands=ins['current_completed_scoped_operands'],
                      ordinals=ordinals, tests=[{'ordinal': n} for n in ordinals],
                      discovery_lifecycle_counts={'deliberately': 'wrong'})
    documents = {
        'synthetic-review/scope': local_scope,
        'synthetic-review/current_completed_scoped_operands': {'rows': [{} for _ in range(145)]},
        'synthetic-review/new_discovery_handoff': {'questions': questions},
        'synthetic-review/portfolio': {},
        'synthetic-review/role': local_view,
        config['role_schedules']['root']['path']: {'ordinals': ordinals},
    }

    class FixtureStore:
        def read(self, unused):
            return projected

        def checked(self, pointer):
            return documents[pointer['path']]

    with patch.object(checker, 'Store', FixtureStore), patch.object(checker, 'materialize_tests', return_value=[]):
        rejects('reconstruction_role_lifecycle_mismatch', lambda: checker.reconstruct('synthetic-only'))
        local_view['completed_scoped_operands'] = ref('wrong-completed-operands')
        rejects('reconstruction_direct_completed_pin_mismatch', lambda: checker.reconstruct('synthetic-only'))
        local_view['completed_scoped_operands'] = ins['current_completed_scoped_operands']
        projected['current_completed_scoped_operands'] = 144
        rejects('reconstruction_completed_operand_count_mismatch', lambda: checker.reconstruct('synthetic-only'))

    class NeverRead:
        def checked(self, unused):
            raise AssertionError('Scope boundary allowed a read')

    rejects('alternate_scope_path_before_read', lambda: opening.scope_inputs(
        NeverRead(), {'path': 'campaign-code/theory430/review-opening/synthetic-scope.json'}))
    rejects('install_without_root_flag_before_read', lambda: opening.install('unused', 'unused', False))
    return dict(schema='Theory430IndependentOpeningControls-v1', status='PASS',
                implementation=pin(ENGINEERING / 'opening_v1.py'),
                configuration=pin(ENGINEERING / 'configuration-v1.json'),
                checker=pin(ENGINEERING / 'check_v2.py'),
                reviewer_program=pin(Path(__file__)), controls=controls,
                observed_handoff=addendum['source'],
                no_actual_projection_or_opening=True, automatic_promotions=0,
                mathematical_execution_credit=0, paper_to_execution_credit=0)


if __name__ == '__main__':
    result = run()
    raw = (json.dumps(result, indent=2, sort_keys=True) + '\n').encode()
    target = OWN / 'independent-controls-v1.json'
    if target.exists():
        assert target.read_bytes() == raw, 'Immutable reviewer output conflict'
    else:
        target.write_bytes(raw)
    print(json.dumps(pin(target)))
