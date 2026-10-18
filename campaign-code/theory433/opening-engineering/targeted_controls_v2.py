#!/usr/bin/env python3
"""Bounded implementer controls: no projection, admission, or ledger mutation."""
import copy
import json
import opening_v2 as h
from check_v3 import check_discovery_consumer


def run():
    rows = []

    def rejects(label, fn):
        try:
            fn()
        except ValueError as error:
            rows.append(dict(case=label, rejected=True, reason=str(error)))
        else:
            raise AssertionError('Hostile accepted: ' + label)

    s = h.Store()
    assembly = s.checked(h.CFG['preclosure_observation']['assembly'])
    counts = copy.deepcopy(assembly['counts'])
    fixture = dict(counts=counts, actual_final_successor_counts=copy.deepcopy(counts))
    h.scope_counts(fixture)
    growth = copy.deepcopy(fixture)
    for key in ['current_discoveries', 'discovery_groups', 'historical_question_total', 'active_pending_questions']:
        growth['counts'][key] += 1
    for key in ['current_discovery_consumer_pairs', 'discovery_consumer_pairs', 'active_pending_question_consumers']:
        growth['counts'][key] += 1
    growth['actual_final_successor_counts'] = copy.deepcopy(growth['counts'])
    h.scope_counts(growth)
    rows.append(dict(case='Consistent synthetic growth uses scope counts, not observation literals', accepted=True))
    for label, field, value in [
            ('Changed inherited test invariant', 'tests', counts['tests'] + 1),
            ('Wrong lifecycle partition', 'active_pending_questions', counts['active_pending_questions'] + 1),
            ('Nonintegral count', 'current_source_identities', True)]:
        bad = copy.deepcopy(fixture)
        bad['counts'][field] = value
        bad['actual_final_successor_counts'] = copy.deepcopy(bad['counts'])
        rejects(label, lambda bad=bad: h.scope_counts(bad))
    bad = copy.deepcopy(fixture)
    bad['actual_final_successor_counts']['qualifications'] += 1
    rejects('Stale final count snapshot', lambda: h.scope_counts(bad))
    questions = s.checked(assembly['outputs']['complete-discovery-handoff'])['questions']
    completed = [q for q in questions if q['question_closed']]
    for question in questions:
        row = dict(h.discovery_state(question),
                   pending_substantive_pass_required=not question['question_closed'],
                   completed_history_replay_required=False)
        check_discovery_consumer(row, question)
    question = completed[0]
    row = dict(h.discovery_state(question), pending_substantive_pass_required=False,
               completed_history_replay_required=False)
    for field in h.CFG['required_discovery_fields']:
        bad = copy.deepcopy(row)
        bad.pop(field)
        rejects('Missing direct discovery field: ' + field,
                lambda bad=bad: check_discovery_consumer(bad, question))
    rejects('Completed operand made pending',
            lambda: check_discovery_consumer(dict(row, pending_substantive_pass_required=True), question))
    rejects('Completed operand replay required',
            lambda: check_discovery_consumer(dict(row, completed_history_replay_required=True), question))
    rejects('Completed question silently reopened',
            lambda: h.discovery_state(dict(question, question_closed=False)))

    # The final completed operand pin/count is the opening boundary. The old
    # completed-operand prefix was checked during predecessor closure.
    inputs = s.checked(assembly['input_manifest'])
    prior_scope = s.checked(assembly['opening_scope'])
    current = s.checked(inputs['current_completed_scoped_operands'])['rows']
    h.require(len(current) == h.CFG['completed_scoped_operands'], 'Completed scoped operand count changed')

    # Read the pinned manifest, never the changing live alias, and do not write it.
    prefix = prior_scope['opening_prefix']
    snapshot = h.L.LedgerSnapshot(h.ROOT, prefix['manifest'])
    snapshot.verify_prefix(prefix, prior_scope['opening_event_count'])
    rejects('Ledger prefix event count changed',
            lambda: snapshot.verify_prefix(prefix, prior_scope['opening_event_count'] + 1))
    bad_prefix = dict(prefix, sha256='0' * 64)
    rejects('Ledger prefix digest changed',
            lambda: snapshot.verify_prefix(bad_prefix, prior_scope['opening_event_count']))
    snapshot.finish()

    rejects('Install without explicit root-only flag', lambda: h.install('unused', 'unused', False))
    rejects('Unadmitted opening template',
            lambda: h.admission(s, h.OWN + 'opening-admission-template-v1.json'))
    rejects('Projection of predecessor opened scope',
            lambda: h.scope_inputs(s, assembly['opening_scope']))
    rejects('Owned write prefix escape',
            lambda: h.write('campaign-code/theory432/root/forbidden-opening-control.json', {}))
    rejects('Live frontier alias used as frozen pointer', lambda: h.validate_frozen_pointer(dict(
        predecessor_pointer=dict(path='research-frontier-current.json'),
        dependency_epoch='frozen-preopening-predecessor-pointer')))
    # These fixtures exercise pure header validation, not an actual admission.
    contract = {key: None for key in h.CONTRACT_FIELDS}
    contract.update(schema='CampaignRootProspectiveContract-v1', root_adjudicated=True,
        adjudicated_by='root', automatic_promotions=0, campaign=h.CFG['campaign'],
        authorized_campaigns=h.CFG['authorized_campaigns'],
        completed_campaigns=h.CFG['completed_campaigns'], campaign_index=h.CFG['campaign_index'],
        successor_after_batch=h.CFG['successor_after_batch'], successor_after_batch_opened=False,
        successor_campaign=h.CFG['successor'], successor_opened=False,
        complete_successor_freeze_pending=True, successor_authorized_in_current_batch=False,
        successor_requires_new_authorization=True, campaign_goal_status='active',
        paper_to_execution_allocation=dict(minimum_fraction=.25), active_goal=None)
    header_fixture = {}
    h.headers(header_fixture, {}, contract, None)
    h.require(header_fixture['successor_campaign'] == 434 and
              header_fixture['successor_authorized_in_current_batch'] is False and
              header_fixture['successor_requires_new_authorization'] is True and
              header_fixture['current_goal_authorization']['eligible_for_tool_goal_completion'] is False,
              'Final authorized campaign header boundary differs')
    rows.append(dict(case='Synthetic433 header keeps434 unauthorized/unopened and goal ineligible', accepted=True))
    for field, value in [('successor_authorized_in_current_batch', True),
                         ('successor_requires_new_authorization', False),
                         ('successor_opened', True)]:
        bad_contract = dict(contract, **{field: value})
        rejects('Final campaign wrongful434 header: ' + field,
                lambda bad_contract=bad_contract: h.headers({}, {}, bad_contract, None))

    s.finish()
    return dict(schema='CampaignOpeningTargetedImplementerControls-v1', status='PASS',
        implementation=h.pin(h.SELF), checker=h.pin(h.OWN + 'targeted_controls_v2.py'),
        configuration=h.pin(h.CONFIG), controls=rows,
        actual_discovery_lifecycle=h.discovery_counts(questions),
        completed_operands=dict(count=len(current), exact_pin=inputs['current_completed_scoped_operands']),
        ledger_prefix=prefix, inputs=list(s.pins.values()),
        synthetic_counts_are_not_scope=True, actual_projection=False,
        campaign_opened=False, independent_review=False, automatic_promotions=0,
        mathematical_execution_credit=0, paper_to_execution_credit=0)


if __name__ == '__main__':
    print(json.dumps(h.write(h.OWN + 'targeted-controls-v2.json', run()), indent=2))
