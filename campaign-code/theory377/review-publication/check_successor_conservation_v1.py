"""Audit the actual published complete successor, including every old parent field.

Run only after root publication. No authoritative file is written by this audit.
"""
import hashlib, json
from audit_support_v1 import *

opening_path = PREFIX + 'execution-scope-v1.json'
successor_path = 'planning/after-theory377/scope-v1.json'
opening, successor = read(opening_path), read(successor_path)
proposal = read(PREFIX + 'review-publication/coverage-proposal-v1.json')
coverage = read(PREFIX + 'root/complete-receiver-coverage-v1.json')
catalog = read('atlas-deltas/theory377/reviewed-records-v1.json')['records']
records = {r['id']: r for r in catalog}
view = read(PREFIX + 'root/operative-successor-view-v1.json')
lifecycle = read(PREFIX + 'root/local-debt-lifecycle-v1.json')
previous = read('campaign-code/theory376/root/local-debt-lifecycle-v1.json')
decisions=read(PREFIX+'root/root-lifecycle-decisions-v1.json')
declared_new={(r['commitment_id'],r['facet_id']):r for r in decisions['new_completed_bindings']}
oldq = {q['commitment_id']: q for q in opening['questions']}
newq = {q['commitment_id']: q for q in successor['questions']}
assert len(oldq) == len(newq) == proposal['parents'] and set(oldq) == set(newq)
old_done = {(r['commitment_id'], r['facet_id']) for r in previous['completed_bindings']}
done = {(r['commitment_id'], r['facet_id']) for r in lifecycle['completed_bindings']}
oldpairs = {(cid, f['facet_id']) for cid, q in oldq.items() for f in q['current_facet_receiver_interpretations']}
assert len(old_done) == proposal['completed_local_input_bindings'] and old_done <= done <= oldpairs
assert lifecycle['adjudicated_by'] == 'root' and lifecycle['automatic_promotions'] == 0
assert lifecycle['completed_bindings'][:len(previous['completed_bindings'])] == previous['completed_bindings']
proposals = {(r['commitment_id'], r['facet_id']): r for r in proposal['rows']}
assert set(proposals) == oldpairs - old_done and len(proposals) == proposal['bindings']
assert coverage['root_adjudicated'] is True and coverage['automatic_promotions'] == 0
assert len(coverage['rows']) == len(proposals)
assert {(r['commitment_id'], r['facet_id']) for r in coverage['rows']} == set(proposals)
history_hops = 0
for r in coverage['rows']:
    key = r['commitment_id'], r['facet_id']; p = proposals[key]
    assert r['root_adjudicated'] is True and r['original_parent_closed'] is False
    assert r['broader_original_completion_test_satisfied'] is False
    assert address(r['full_engineering_binding_ref']) == p
    assert address(p['full_original_parent_ref'])['completion_test'] == oldq[key[0]]['completion_test']
    for c in p['all_full_original_context_refs']: address(c)
    address(p['full_current_context_ref'])
    g = address(p['complete_literal_guards_and_aliases_ref'])
    assert g['original_operative_row']['guards'] == p['literal_original_operative_guards']
    for hop in p['original_operative_reconstruction_chain']:
        address(hop.get('full_row_ref', hop.get('full_registered_context_ref')), override=hop['document_pin'])
        history_hops += 1
    assert address(p['individually_authored_facet_ref'])['facet_id'] == key[1]
    address(p['pass_ref']); address(p['parent_pass_ref'])
    for action in p['source_action_pass_refs']: address(action)
for kind, key, full in [('parent_rows', 'commitment_id', 'full_engineering_parent_ref'),
                         ('source_action_rows', 'global_source_inventory_index', 'full_engineering_source_action_ref')]:
    original = {r[key]: r for r in proposal[kind]}
    assert len(coverage[kind]) == len(original) == proposal['parents' if kind=='parent_rows' else 'source_actions']
    assert {r[key] for r in coverage[kind]} == set(original)
    for r in coverage[kind]:
        assert r['root_adjudicated'] is True and r['broader_original_completion_test_satisfied'] is False
        assert address(r[full]) == original[r[key]]
        address(original[r[key]]['evidence'])
for r in lifecycle['completed_bindings'][len(previous['completed_bindings']):]:
    key = r['commitment_id'], r['facet_id']
    assert key in proposals and r['broader_parent_closed'] is False and r['status'] == 'completed-local-test'
    assert key in declared_new
    for field,value in declared_new[key].items():assert r[field]==value,('local-lifecycle-decision-loss',key,field)
    assert r['original_literal_operand'] and r['completed_local_test'] and r['reopening_condition']
    assert all(ident in records for ident in r['new_scoped_producers'])
    if 'full_original_binding_ref' in r:assert address(r['full_original_binding_ref'])==proposals[key]
    walk_pins(r)
assert set(declared_new)==done-old_done
assert len({f for c,f in declared_new})==decisions['whole_completed_facets']
assert lifecycle['partial_completed_clauses']==decisions['partial_completed_clauses']
assert not {r['facet_id'] for r in decisions['partial_completed_clauses']} & {f for c,f in declared_new}

field_checks, parent_checks, additions = [], [], []
for cid, q in oldq.items():
    s = newq[cid]
    for key, value in q.items():
        if key == 'current_facet_receiver_interpretations':
            assert s[key][:len(value)] == value, ('old-context-prefix', cid)
        else:
            assert key in s and s[key] == value, ('old-parent-field', cid, key)
        field_checks.append(dict(commitment_id=cid, key=key,
                                 canonical_sha256=hashlib.sha256(canonical(value)).hexdigest(), status='PASS'))
    n = len(q['current_facet_receiver_interpretations'])
    for f in s['current_facet_receiver_interpretations'][n:]:
        r = records[f['facet_id']]
        assert r['record_kind'] == 'pending-question' and cid in r['parents']
        assert f['current_remaining_operand'] == r['remaining_operand']
        assert f['literal_registered_guards'] == r['guards']
        assert f['original_parent_question'] == q['question']
        assert f['original_parent_completion_test'] == q['completion_test']
        assert f['original_facet_or_broader_parent_closed'] is False
        additions.append((cid, f['facet_id']))
    parent_checks.append(dict(commitment_id=cid, old_contexts=n,
                              new_contexts=len(s['current_facet_receiver_interpretations'])-n,
                              every_old_parent_field_and_context_prefix_preserved=True))
assert sum(r['old_contexts'] for r in parent_checks) == proposal['all_historical_context_occurrences']
assert len(additions) == len(set(additions))
assert set(additions) == {(cid, r['id']) for r in catalog if r['record_kind'] == 'pending-question' for cid in r['parents']}
newpairs = {(cid, f['facet_id']) for cid, q in newq.items() for f in q['current_facet_receiver_interpretations']}
assert newpairs - done == {tuple(x) for x in view['operative_pairs']}
assert done == {tuple(x) for x in view['completed_local_pairs']}
assert newpairs == {tuple(x) for x in view['all_historical_pairs']}

raw = local('discovery-frontier/commitments-v1.jsonl').read_bytes()
prefix = opening['opening_prefix']; oldbytes = raw[:prefix['bytes']]
assert hashlib.sha256(oldbytes).hexdigest() == prefix['sha256']
assert len(oldbytes.splitlines()) == opening['opening_event_count']
events = [json.loads(line) for line in raw.splitlines()]
added = events[opening['opening_event_count']:]
attempts = [e for e in added if e['event'] == 'attempt']
assert len(attempts) == len(oldq) and {e['commitment_id'] for e in attempts} == set(oldq)
assert all(e['full_parent_closed'] is False and e['outcome'] == 'partial' and e['adjudicated_by'] == 'root' for e in attempts)
assert successor['opening_prefix']['bytes'] == len(raw)
assert successor['opening_prefix']['sha256'] == hashlib.sha256(raw).hexdigest()
assert successor['opening_event_count'] == len(events)
assert successor['automatic_promotions'] == 0
receipt = save('successor-conservation-receipt-v1.json', dict(
    schema='Theory377IndependentCompleteSuccessorAudit-v1', status='PASS',
    authority='Complete literal conservation, reference integrity and scheduling only; root alone determines mathematical closure.',
    opening=pin(opening_path), successor=pin(successor_path), ledger=pin('discovery-frontier/commitments-v1.jsonl'),
    root_coverage=pin(PREFIX+'root/complete-receiver-coverage-v1.json'),
    operative_view=pin(PREFIX+'root/operative-successor-view-v1.json'),
    original_parents=len(oldq), original_source_actions=proposal['source_actions'], old_contexts=proposal['all_historical_context_occurrences'],
    old_operative_bindings=proposal['bindings'], previous_completed_inputs=len(old_done),
    new_exact_local_completions=len(done-old_done), completed_inputs=len(done),
    new_pending_facets=len({f for c,f in additions}), new_binding_contexts=len(additions),
    successor_operative_bindings=len(newpairs-done), successor_operative_facets=len({f for c,f in newpairs-done}),
    successor_context_occurrences=sum(len(q['current_facet_receiver_interpretations']) for q in newq.values()),
    original_parent_field_checks=field_checks, parent_checks=parent_checks,
    independently_resolved_reference_count=len(ADDRESS_CHECKS), paired_historical_hops=history_hops,
    ledger_opening_events=opening['opening_event_count'], ledger_final_events=len(events),
    ledger_historical_prefix_unchanged=True, broad_parent_closures=0,
    root_adjudicated=False, automatic_promotions=0, authoritative_mutations=0))
print(json.dumps(dict(status='PASS', receipt=receipt, successor_bindings=len(newpairs-done))))
