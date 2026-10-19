#!/usr/bin/env python3
"""Cheap construction/authority controls, without historical evidence replay."""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('t435_closure_stager', HERE / 'stage_closure_v1.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def main():
    template = json.loads((HERE / 'root-plan-template-v1.json').read_text())
    try:
        module.validate_plan(template)
    except ValueError as exc:
        assert 'Actual root-approved plan required' in str(exc)
    else:
        raise AssertionError('Unapproved template accepted')
    # Pure event-shape test: template placeholders are never validated as real
    # evidence, installed or passed to the mathematical closure gate.
    opening = [json.loads(line) for line in
        (HERE.parent / 'continuity/registration-events-v1.jsonl').read_text().splitlines()]
    items = {event['commitment_id']: event for event in opening}
    for cid in template['new_question']['related_parent_ids']:
        items.setdefault(cid, {'commitment_id': cid})
    events, receipts = module.make_events(template, items, 6042)
    assert [e['sequence'] for e in events] == list(range(6042, 6048))
    assert [e['event'] for e in events] == ['register', 'change'] + ['attempt'] * 4
    assert [e['commitment_id'] for e in events[2:]] == list(module.ATTEMPT_IDS)
    assert [e['outcome'] for e in events[2:]] == ['partial', 'closed', 'partial', 'partial']
    assert events[3]['completion_test_addressed'] == items[module.OCTIC]['completion_test']
    assert events[3]['residual_commitment_ids'] == [module.ORBIT]
    assert all(e['changes'] == {'lines': [], 'inputs': [], 'commitment_ids': []}
               for e in events[2:])
    assert [r['attempt_sequence'] for r in receipts] == list(range(6044, 6048))
    malformed = deepcopy(template)
    bad_items = deepcopy(items)
    bad_items[module.ORBIT] = {'commitment_id': module.ORBIT}
    try:
        module.make_events(malformed, bad_items, 6042)
    except ValueError as exc:
        assert 'already registered' in str(exc)
    else:
        raise AssertionError('Duplicate orbit registration accepted')
    print(json.dumps(dict(status='PASS', actual_closure_gate_run=False,
        historical_replay_run=False, installed_events=0, mathematical_execution_credit=0,
        automatic_promotions=0, controls=['unapproved plan rejected',
        'exact six-event sequence', 'exact authorized outcomes',
        'completion predicate and residual retained', 'change precedes all attempts',
        'receipts match actual sequences', 'duplicate orbit registration rejected']), indent=2))


if __name__ == '__main__':
    main()
