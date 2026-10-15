"""Advisory input-partition checks and explicitly virtual closure-gate tests."""
from pathlib import Path
import copy
import importlib.util
import json
import sys

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('theory421_advisory_adapter', HERE / 'prepare_successor_opening_v1.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
tests = {}

def reject(name, fn):
    try:
        fn()
    except (AssertionError, KeyError, ValueError):
        tests[name] = True
        return
    raise AssertionError('Hostile input accepted: ' + name)

contract = a.read(str((HERE / 'routing-template-v1.json').relative_to(a.R)))
portfolio_ref = a.pin('campaign-code/theory420/review-continuity/successor-test-portfolio-v2.json')
portfolio = a.checked(portfolio_ref)
views = a.role_views(portfolio, portfolio_ref, contract)
assert views['counts'] == dict(tests=89, literal_bindings=2272, source_identities=175,
                            source_consumer_pairs=1164, discovery_identities=1047,
                            discovery_consumer_pairs=5750, discussion_identities=5,
                            discussion_consumer_pairs=54)
tests['actual420_advisory_full_identity_partition'] = views['counts']
assert sum(len(row['ordinal_list']) for row in views['roles'].values()) == 89
peer = {role:len(row['literal_binding_obligations']['peer_only_owned_bindings']) for role,row in views['roles'].items()}
assert sum(peer.values()) == 94
tests['actual420_peer_only_owned_bindings_are_retained'] = peer

for label, mutate in (
    ('omitted_test', lambda c:c['role_test_ordinals']['analytic'].pop()),
    ('duplicate_test', lambda c:c['role_test_ordinals']['analytic'].append(1)),
    ('planning_at_hard_floor_without_review_headroom', lambda c:c['planned_effort'].update(protected_implementation_units=25)),
):
    changed = copy.deepcopy(contract)
    mutate(changed)
    reject(label, lambda changed=changed:a.role_views(portfolio, portfolio_ref, changed))
changed = copy.deepcopy(portfolio)
target = next(t for t in changed['tests'] if t['source_specific_consumer_followups'])
target['source_specific_consumer_followups'] = []
reject('lost_source_consumer', lambda:a.role_views(changed, portfolio_ref, contract))
changed = copy.deepcopy(portfolio)
target = next(t for t in changed['tests'] if t['mandatory_discussion_consumer_followups'])
target['mandatory_discussion_consumer_followups'] = []
reject('lost_discussion_consumer', lambda:a.role_views(changed, portfolio_ref, contract))
changed = copy.deepcopy(portfolio)
target = next(t for t in changed['tests'] if t['additional_discovery_questions'])
target['additional_discovery_questions'] = []
reject('lost_discovery_consumer', lambda:a.role_views(changed, portfolio_ref, contract))

scope = a.read('campaign-code/theory420/root/execution-scope-v1.json')
carry = a.carry_discussions(scope)
assert carry['historical_consumed_discussion_supplements'] == scope['historical_consumed_discussion_supplements']
assert len(carry['historical_consumed_discussion_supplements']) == 1
tests['empty_current_discussion_preserves_historical_commitments'] = True
changed = copy.deepcopy(scope)
changed['consumed_discussion_supplements'] = copy.deepcopy(scope['historical_consumed_discussion_supplements'])
assert a.carry_discussions(changed)['historical_consumed_discussion_supplements'] == carry['historical_consumed_discussion_supplements']
tests['same_discussion_pin_deduplicates_exactly'] = True
changed['consumed_discussion_supplements'][0]['sha256'] = '0' * 64
reject('conflicting_discussion_history', lambda:a.carry_discussions(changed))

goal = a.read('campaign-code/theory420/root/goal-continuation-v1.json')['goal']
a.same_goal(goal, goal)
tests['actual_existing_enclosing_goal_identity'] = True
for field, value in [('threadId','virtual-other-thread'),('status','complete'),('createdAt','virtual-other-creation')]:
    changed = copy.deepcopy(goal)
    changed[field] = value
    reject('changed_goal_' + field, lambda changed=changed:a.same_goal(goal, changed))

# These fixtures are intentionally not repository pins or actual readiness receipts.
head = 'a' * 40
virtual_ref = dict(path='VIRTUAL-NONEXISTENT-CLOSURE.json', bytes=1, sha256='b' * 64)
pointer = dict(active_campaign='Theory420', active_campaign_status='actual-clean-closed',
               authorized_campaigns=[418,419,420,421,422], campaign_index=3,
               goal_complete=False, enclosing_goal_still_active=True, actual_clean_closure=virtual_ref)
ready = dict(status='PASS', campaign=420, successor_campaign=421, head=head, upstream_head=head,
             remote_head=head, goal_complete=False, enclosing_goal_still_active=True,
             automatic_promotions=0, repository_writes=0, actual_clean_receipt=virtual_ref,
             **{k:True for k in ('clean_tree','actual_clean_receipt_verified','complete_successor_verified',
                                'documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor')})
a.validate_ready(pointer, ready, head)
tests['VIRTUAL_ONLY_expected_closure_gate_schema'] = True
for field,value in [('campaign',419),('successor_campaign',422),('remote_head','c'*40),
                    ('clean_tree',False),('documentary_receipt_committed',False),('goal_complete',True)]:
    changed = copy.deepcopy(ready)
    changed[field] = value
    reject('VIRTUAL_ONLY_wrong_readiness_' + field, lambda changed=changed:a.validate_ready(pointer, changed, head))
for field,value in [('active_campaign_status','open'),('active_campaign','Theory419'),('campaign_index',2)]:
    changed = copy.deepcopy(pointer)
    changed[field] = value
    reject('VIRTUAL_ONLY_wrong_pointer_' + field, lambda changed=changed:a.validate_ready(changed, ready, head))

# Fresh campaign namespaces are independently checked by the staged opening helper.
sys.path.insert(0, str(HERE / 'proposed-helpers-v1'))
spec = importlib.util.spec_from_file_location('theory421_opening_helper', HERE / 'proposed-helpers-v1/prepare_opening_scope_v2.py')
opening = importlib.util.module_from_spec(spec)
spec.loader.exec_module(opening)
opening.validate_blind_reference_namespace('campaign-code/theory421/blind-halo/advisory-v1.json')
tests['actual421_blind_namespace_required'] = True
for path in ['campaign-code/theory420/blind-halo/advisory-v1.json','/tmp/blind.json','campaign-code/theory421/blind-halo/../advisory.json']:
    reject('wrong_blind_namespace_' + path, lambda path=path:opening.validate_blind_reference_namespace(path))
assert opening.D == 'campaign-code/theory421/root/' and opening.A == 'campaign-code/theory421/root/opening/'
tests['opening_outputs_remain_root_owned421'] = True

stage_map = a.read(str((HERE / 'opening-helper-stage-map-v1.json').relative_to(a.R)))
assert len(stage_map['helpers']) == 7
for entry in stage_map['helpers']:
    assert a.pin(entry['source']['path']) == entry['source']
    assert a.pin(entry['proposed']['path']) == entry['proposed']
    assert entry['target'].startswith('campaign-code/theory421/publication-engineering/')
tests['seven_exact_source_and_stage_pins'] = True

report = dict(schema='Theory421OpeningPreparationTests-v1', status='PASS-ADVISORY',
              root_adjudicated=False, automatic_promotions=0, tests=tests,
              actual_advisory_portfolio=portfolio_ref,
              helper_stage_map=a.pin(str((HERE / 'opening-helper-stage-map-v1.json').relative_to(a.R))),
              routing_adapter=a.pin(str((HERE / 'prepare_successor_opening_v1.py').relative_to(a.R))),
              routing_template=a.pin(str((HERE / 'routing-template-v1.json').relative_to(a.R))),
              implementation=a.pin(str(Path(__file__).resolve().relative_to(a.R))),
              actual420_clean_closure_observed=False, actual421_opening_performed=False,
              virtual_closure_fixtures_never_actual=True, baseline_captured=False,
              mathematical_execution_credit=0, source_execution_credit=0,
              limits='Actual advisory identity checks plus virtual gate tests only. Root must invoke actual clean closure verification and exact committed predecessor capture after420 closes, followed by fresh421 blind and full root scope adjudication.')
raw = (json.dumps(report, sort_keys=True, indent=2) + '\n').encode()
target = HERE / 'preparation-test-report-v1.json'
assert not target.exists() or target.read_bytes() == raw
if not target.exists():
    target.write_bytes(raw)
print(json.dumps(dict(status=report['status'], checks=len(tests), counts=views['counts'], report=a.pin(str(target.relative_to(a.R))), actual_closure_observed=False, campaign_opened=False)))
