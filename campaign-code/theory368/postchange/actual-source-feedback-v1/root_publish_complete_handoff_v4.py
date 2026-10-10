"""Root publication of reviewed continuity; no search or native execution."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import gzip
import json
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
OWN = ROOT / 'campaign-code/theory368/postchange'
PRIVATE = OWN / 'actual-source-feedback-v1'
sys.path.insert(0, str(ROOT))
import importlib.util
_checker_spec = importlib.util.spec_from_file_location('root_commitment_checker', ROOT / 'apoly/research_commitments.py')
_checker = importlib.util.module_from_spec(_checker_spec)
_checker_spec.loader.exec_module(_checker)
project, validate_scope = _checker.project, _checker.validate_scope


def raw(path):
    return Path(path).read_bytes()


def read(path):
    path = Path(path)
    b = raw(path)
    return json.loads(gzip.decompress(b) if path.suffix == '.gz' else b)


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()


def pin(path):
    path = Path(path)
    b = raw(path)
    return dict(path=str(path.relative_to(ROOT)), bytes=len(b), sha256=sha256(b).hexdigest())


def require(value, message):
    if not value:
        raise ValueError(message)


def pinned(ref):
    path = ROOT / ref['path']
    require(pin(path) == {k: ref[k] for k in ('path', 'bytes', 'sha256')}, 'Changed pin: ' + ref['path'])
    return read(path)


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    b = encode(value) + b'\n'
    require(len(b) < 100000000, 'Individual GitHub file exceeds 100MB')
    with path.open('xb') as f:
        f.write(b)
    return pin(path)


def latest(scope):
    out = {}
    for parent in scope['questions']:
        for row in parent['current_facet_receiver_interpretations']:
            out[(parent['commitment_id'], row['facet_id'])] = row
    return out


def reference(container, pointer, value):
    return dict(manifest=container, json_pointer=pointer,
                canonical_sha256=sha256(encode(value)).hexdigest(), full_record_preserved=True)


def action_text(action, cid):
    if action['status'] == 'pending':
        require(action['commitment_id'] == cid, 'Changed pending action parent')
        result = action['next_action']
    elif action['status'] == 'pending-source-watched':
        require(action['existing_parent_id'] == cid and
                action['actual_construction_completed'] is False and
                action['actual_receiver_pass_completed'] is False, 'Source action promoted')
        result = action['action'] + ' Actual next test: ' + action['falsifier_next_actual_test']
    else:
        raise ValueError('Unknown root-retained source action schema')
    require(isinstance(result, str) and result.strip(), 'Missing exact next action')
    return result


report_path = OWN / 'late-halo-root-continuity-actual-v2-report-UNADJUDICATED.json'
report = read(report_path)
ready = pinned(report['consumed_actual_base_ready'])
scope = pinned(report['scope_draft'])
prepared = pinned(report['substantive_receiver_preparation'])
amendment_path = PRIVATE / 'continuity-existing-refinements-and-source-actions-amendment-v1.json'
amendment = read(amendment_path)
amendment_pin = pin(amendment_path)
original = deepcopy(scope)
parents = {q['commitment_id']: q for q in scope['questions']}
before = latest(scope)
require(len(parents) == 63 and len(before) == 1035 and len({k[1] for k in before}) == 228,
        'Incomplete operative scope')
require(len(amendment['refinements']) == 4 and len(amendment['source_actions']) == 46,
        'Admitted follow-ups omitted')
watch_path = OWN / 'current-watch-output-v1/receipt.json'
late_path = OWN / 'late-watch-output-v1/receipt.json'
watch, late = read(watch_path), read(late_path)
require(watch['status'] == late['status'] == 'PASS' and
        watch['request_count'] == 373 and late['request_count'] == 19 and
        watch['final_complete_index_digest'] == late['final_complete_index_digest'], 'Current captures changed')
queries = {x['request_id']: x for x in watch['requests'] + late['requests']}
additional_rows = [x for x in prepared['receiver_rows'] if x['lineage'] in ('supplement32', 'late16')]
require(len(additional_rows) == 48, 'Missing additional receiver passes')
reviews = []
pending_clones = {}
for item in additional_rows:
    cid, fid = item['commitment_id'], item['facet_id']
    require((cid, fid) in before and item['original_question'] == parents[cid]['question'] and
            item['original_completion_test'] == parents[cid]['completion_test'], 'Changed receiver question')
    rid = ('supplement-binding.' + fid + '.' + cid if item['lineage'] == 'supplement32'
           else fid + '.binding.' + cid)
    captured = queries[rid]
    proposal = pinned(captured['raw'])
    require(proposal['status'] == 'PASS' and proposal['native_checker_calls'] == 0 and
            proposal['full_Source_called'] is False and
            watch['native_constructor_calls'] == late['native_constructor_calls'] == 0,
            'Unexpected actual metadata authority')
    direction = item['prepared_scoped_direction_input']
    require(direction['authority_class'] == 'pending-research-question', 'Question promoted')
    review = dict(commitment_id=cid, facet_id=fid, lineage=item['lineage'],
        full_prepared_receiver=reference(report['substantive_receiver_preparation'],
            '/receiver_rows/' + str(prepared['receiver_rows'].index(item)), item),
        actual_current_query=captured['raw'], actual_request_id=rid,
        actual_receiver_local_math=item['prepared_receiver_local_math'],
        exact_guard_analysis=deepcopy(item['prepared_typed_guard_analysis_inputs']),
        full_remaining_operand=deepcopy(item['receiver_pending_mathematics']),
        root_disposition='Scoped changed input and actual later proposal reviewed; complete named original map/test remains pending.',
        actual_receiver_pass_completed=True, full_original_parent_closed=False,
        native_adapter_completed=False, automatic_promotions=0)
    reviews.append(review)
    cloned = deepcopy(before[(cid, fid)])
    cloned['actual_theory368_supplement_or_late_receiver_review'] = review
    pending_clones[(cid, fid)] = cloned

coverage_path = OWN / 'root-actual-complete1035-receiver-adjudication-v2.json'
coverage_pin = save(coverage_path, dict(schema='Theory368RootComplete1035ReceiverAdjudication-v1',
    adjudicated_by='root', status='PASS-BOUNDED-COMPLETE-RECEIVER-PASS',
    primary987_actual_feedback=ready['actual_receiver_feedback'], additional48_reviews=reviews,
    actual373=pin(watch_path), actual19=pin(late_path), inherited835_prefix_preserved=True,
    operative_incidences=1035, operative_facets=228, original_questions=63,
    full_parent_closures=0, new_native_ports=0, automatic_promotions=0,
    amendment_input=amendment_pin, root_execution_code=pin(__file__),
    exact_qualification='Actual source investigation, scoped producer application and later metadata feedback. Missing original/native/benchmark maps remain pending.'))

attached_pairs = set()
for cid, amend in amendment['parent_amendments'].items():
    require(cid in parents and parents[cid]['question'] == amend['original_question'] and
            parents[cid]['completion_test'] == amend['original_completion_test'], 'Parent conservation failed')
    parent = parents[cid]
    refs = amend['current_root_admitted_refinement_refs']
    # Copy catalog entries rather than mutating any original record.
    parent['root_admitted_existing_subtest_refinements_from_theory368'] = [
        dict(full_root_record=deepcopy(amendment['refinements'][r['existing_subtest_id']]),
             status='pending-full-subtest', automatic_promotions=0) for r in refs]
    action = amendment['source_actions'].get(cid)
    parent['accepted_pending_source_actions_from_theory368'] = [deepcopy(action)] if action else []
    if action:
        a = action['full_root_retained_source_action']['action']
        parent['current_next_action_from_theory368_source_feedback'] = action_text(a, cid)
    parent['actual_complete_theory368_receiver_review'] = coverage_pin
    for fid, addition in amend['existing_incidence_additions'].items():
        pair = (cid, fid)
        require(pair in before, 'Manufactured receiver incidence')
        attached_pairs.add(pair)
        cloned = pending_clones.setdefault(pair, deepcopy(before[pair]))
        cloned['root_admitted_existing_refinement_and_source_action_addendum'] = deepcopy(addition)
        cloned['root_admitted_existing_refinement_and_source_action_addendum']['full_catalog'] = amendment_pin
        cloned['actual_complete_theory368_receiver_review'] = coverage_pin
for (cid, fid), cloned in pending_clones.items():
    parents[cid]['current_facet_receiver_interpretations'].append(cloned)
require(len(attached_pairs) == 68, 'Amendment pair count changed')
after = latest(scope)
require(set(after) == set(before), 'Operative incidence added or dropped')
for prior in original['questions']:
    current = parents[prior['commitment_id']]
    require(current['current_facet_receiver_interpretations'][:len(prior['current_facet_receiver_interpretations'])]
            == prior['current_facet_receiver_interpretations'], 'Historical row prefix changed')
    for key in ('question', 'completion_test', 'retained_facets', 'retained_guards', 'watch_inputs', 'watch_lines'):
        require(current[key] == prior[key], 'Original parent guard/facet field rewritten: ' + key)

ledger_plan = pinned(ready['ledger_plan'])
ledger_path = ROOT / ledger_plan['prior_prefix']['path']
old_ledger = raw(ledger_path)
require(len(old_ledger) == ledger_plan['prior_prefix']['bytes'] and
        sha256(old_ledger).hexdigest() == ledger_plan['prior_prefix']['sha256'] and
        len(old_ledger.splitlines()) == 835, 'Actual835 ledger changed')
events = [json.loads(x) for x in raw(ROOT / ledger_plan['append_data']['path']).splitlines()]
require(len(events) == 64 and events[0]['event'] == 'change', 'Unexpected append')
events[0]['evidence'] += [coverage_pin, amendment_pin]
events[0]['changes']['commitment_ids'] = sorted(parents)
events[0]['changes']['inputs'] += [coverage_pin['path'], amendment_pin['path']]
events[0]['root_append_authorized'] = True
events[0]['reason'] += ' Root additionally admitted four existing-subtest refinements and46 pending existing-parent source actions, with actual32 supplemental/16 late receiver passes.'
for event in events[1:]:
    cid = event['commitment_id']
    event['root_append_authorized'] = True
    event['evidence'] += [coverage_pin, amendment_pin]
    event['actual_complete1035_receiver_review'] = coverage_pin
    event['root_existing_subtest_refinements'] = deepcopy(parents[cid]['root_admitted_existing_subtest_refinements_from_theory368'])
    event['accepted_pending_source_actions'] = deepcopy(parents[cid]['accepted_pending_source_actions_from_theory368'])
    if cid in amendment['source_actions']:
        event['next_action'] += ' Accepted source follow-up: ' + action_text(amendment['source_actions'][cid]['full_root_retained_source_action']['action'], cid)
    event['actual_current_disposition'] = 'Root-reviewed scoped construction/source/guard feedback; original completion test and unresolved facets remain pending.'
append_bytes = b''.join(encode(e) + b'\n' for e in events)
future_bytes = old_ledger + append_bytes
future_events = [json.loads(x) for x in future_bytes.splitlines()]
state = project(future_events)
require(len(future_events) == 899 and sum(s['status'] != 'closed' for s in state.values()) == 63 and
        all(state[cid]['attempts'][-1]['sequence'] > state[cid]['revisit_after'] for cid in parents), 'Actual coverage missing')
scope['opening_event_count'] = 899
scope['opening_prefix'] = dict(path=str(ledger_path.relative_to(ROOT)), bytes=len(future_bytes),
                               sha256=sha256(future_bytes).hexdigest())
scope['scope_id'] = 'after-theory368-complete-scope-v1'
scope['execution_status'] = 'FULL-MATHEMATICAL-SUCCESSOR-PUBLISHED; CLEAN-COMMIT-OPENING-GATE-PENDING'
scope['historical_inherited_campaign_baseline_requirement'] = scope.get('campaign_baseline_requirement')
scope['campaign_baseline_requirement'] = 'OpenTheory369 only after actualTheory368 phase/synthesis commits and verified clean tree; no invented successor baseline.'
scope['clean_successor_baseline_commit'] = None
scope['campaign_index'] = 2
scope['actual_theory368_complete_receiver_review'] = coverage_pin
scope['accepted_existing_refinement_and_source_action_catalog'] = amendment_pin
scope['successor_opened'] = False
scope['automatic_promotions'] = 0
validate_scope(future_events, scope, future_bytes)
scope_bytes = encode(scope) + b'\n'
require(len(scope_bytes) < 100000000, 'Successor scope exceeds100MB')
new_path = ROOT / 'planning/after-theory368/scope-v1.json'
require(not new_path.exists(), 'Successor already exists')
append_path = OWN / 'root-complete-reviewed-ledger-append-v1.jsonl'
with append_path.open('xb') as f:
    f.write(append_bytes)
require(raw(ledger_path) == old_ledger, 'Actual835 prefix changed before append')
with ledger_path.open('ab') as f:
    f.write(append_bytes)
require(raw(ledger_path) == future_bytes, 'Ledger append differs from reviewed bytes')
scope_pin = save(new_path, scope)
save(OWN / 'root-actual-complete-successor-publication-v1.json', dict(
    schema='Theory368RootActualCompleteSuccessorPublication-v1', adjudicated_by='root', status='PASS',
    actual_ledger_append_completed=True, old_events=835, appended_events=64, current_events=899,
    original835_prefix=ledger_plan['prior_prefix'], current_ledger=pin(ledger_path), actual_append_data=pin(append_path),
    full_successor=scope_pin, complete_receiver_review=coverage_pin, amendment=amendment_pin,
    questions=63, operative_incidences=1035, operative_facets=228, preserved_historical_variants=1508,
    pending_source_actions=46, scoped_existing_subtest_refinements=4,
    historical_rows_exact_prefix=True, new_native_ports=0, broad_parent_closures=0,
    campaign_closed=False, successor_opened=False, actual_clean_commit_boundary=False,
    automatic_promotions=0, root_execution_code=pin(__file__)))
print(json.dumps(dict(status='PASS-ACTUAL-SUCCESSOR-AND-LEDGER', successor=scope_pin,
    events=899, operative_incidences=1035, campaign_closed=False, successor_opened=False)))
