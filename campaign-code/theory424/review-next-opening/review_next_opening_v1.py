"""Independent bounded administrative review; never opens a campaign.

Actual files are read through exact pins. Structural hostile overlays are
explicitly synthetic and do not claim to alter or repin repository evidence.
Only this review directory receives files. No mathematical execution credit.
"""
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CANDIDATE = ROOT / 'campaign-code/theory424/next-opening-engineering'
spec = importlib.util.spec_from_file_location('independent425opening', CANDIDATE / 'prepare_next_opening_v1.py')
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)


def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


checks = []
boundaries = []


def positive(name, fn):
    try:
        fn()
        checks.append(dict(control=name, status='PASS'))
    except Exception as exc:
        checks.append(dict(control=name, status='FAIL', error=repr(exc)))


def reject(name, fn):
    try:
        fn()
    except (ValueError, KeyError, IndexError, TypeError) as exc:
        checks.append(dict(control=name, status='PASS', rejection=str(exc)))
    else:
        checks.append(dict(control=name, status='FAIL', error='Synthetic hostile input accepted'))


def require(ok, why):
    if not ok:
        raise AssertionError(why)


class Overlay:
    """Fault injection after physical-pin checks, for semantic guards only."""
    def __init__(self, base, changed):
        self.base, self.changed = base, changed
        self.root = base.root

    def checked(self, ref):
        return self.changed.get(ref['path'], self.base.checked(ref))

    def semantic(self, ref):
        node = self.checked(ref['manifest'])
        for key in ref['json_pointer'].split('/')[1:]:
            node = node[int(key)] if isinstance(node, list) else node[key.replace('~1', '/').replace('~0', '~')]
        return node


class VirtualBlindStore:
    """Synthetic pinned names only; never creates physical425 paths."""
    def __init__(self):
        self.values = {}
        self.root = HERE

    def add(self, name, value):
        path = 'campaign-code/theory425/blind/' + name
        raw = m.canonical(value)
        self.values[path] = value
        return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

    def checked(self, ref):
        return self.values[ref['path']]


def blind_fixture():
    store = VirtualBlindStore()
    rows, queries, artifacts = [], [], []
    for client in ('classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'):
        baseline = store.add(client + '-baseline.json', dict(client_id=client, synthetic=True))
        probe = store.add(client + '-probe.json', dict(probe=dict(guard='synthetic exact guard', value=False)))
        query_text = 'synthetic typed query ' + client
        query = store.add(client + '-query.json', dict(client_id=client, query=query_text, matches=[]))
        rows.append(dict(client_id=client, baseline_spec=baseline,
                         exact_probe=dict(receipt=probe, json_pointer='/probe'), query=dict(receipt=query, query=query_text),
                         hard_gates_discharged=0, reopening_condition='synthetic changed guard', residual='synthetic pending'))
        queries.append(dict(client_id=client, query=query_text))
        artifacts.extend([probe, query])
    freeze = store.add('freeze.json', dict(created_utc='2026-10-16T00:00:00Z', queries=queries))
    packet = store.add('packet.json', dict(schema='Theory425BlindAdvisoryPacket-v1', repository_commit='a'*40,
        automatic_promotions=0, all_four_ran=True, hard_gates=15, hard_gates_discharged=0, sentinels=rows,
        input_freeze=freeze, created_utc='2026-10-16T00:01:00Z', blindness=dict(new425_results_read=False,
        new425_scope_read=False, new_corpus_read=False, parent_expected_conclusions_read=False,
        prior_published_exposure=['synthetic424-publication'], qualification='Synthetic fixture, no actual425 execution')))
    seal = store.add('seal.json', dict(schema='Theory425BlindSeal-v1', packet=packet, automatic_promotions=0,
        policy='before any new corpus or425 frontier exposure', artifacts=[packet,freeze]+artifacts))
    root = dict(schema='Theory425BlindRootAdjudication-v1', root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
        source_phase_may_begin=True, all_four_clients_received_fresh_sentinel=True, blind_packet=packet, blind_seal=seal,
        blindness=dict(corpus_consulted=False, new_campaign_expected_conclusions_read=False, successor_mathematical_recommendations_read=False),
        basis='Synthetic structural guard fixture, not actual root adjudication')
    return store, root


def main():
    author_seal = json.loads((CANDIDATE / 'seal-v1.json').read_bytes())
    for ref in author_seal['artifacts'] + [author_seal['packet']]:
        require(pin(ROOT / ref['path']) == ref, 'Author seal changed: ' + ref['path'])
    template = json.loads((CANDIDATE / 'inputs-template-v1.json').read_bytes())
    store = m.Inputs(ROOT)
    refs = {k: template['refs'][k] for k in ('root_input_versions', 'complete_context_inventory', 'qualifications')}
    routing = template['role_test_ordinals']
    inventory = m.derive_inventory(store, refs, routing)
    expected = dict(tests=89, pending_bindings=2272, completed_bindings=158,
                    historical_contexts=5353, source_identities=195, source_consumer_pairs=1466,
                    discovery_groups=1219, discovery_consumer_pairs=7041,
                    discussion_consumers=54, qualifications=725, literal_variants=601)
    positive('exact-actual424-complete-inventory', lambda: require(all(inventory['counts'][k] == v for k, v in expected.items()), 'Count differs'))
    port_ref = inventory['successor_portfolio']
    port = store.checked(port_ref)
    port_before = pin(ROOT / port_ref['path'])
    view = m.execution_view(port_ref, port)
    resolved = m.materialize_tests(view, store)
    positive('all89-original-test-fields-and-order-preserved', lambda: require([
        {k: v for k, v in row.items() if k != 'source'} for row in resolved] == port['tests'], 'Original test differs'))
    positive('compact-test-view-full-exact-pointer-per-occurrence', lambda: require(all(
        occ['exact_inherited_test'] == dict(manifest=port_ref, json_pointer='/tests/' + str(i), full_record_preserved=True)
        for i, occ in enumerate(view['test_occurrences'])), 'Exact pointer differs'))
    positive('compact-view-under100000-bytes', lambda: require(len(m.canonical(view)) < 100000, 'View unnecessarily large'))
    for name, mutation in (
        ('test-view-omission', lambda v: v['test_occurrences'].pop()),
        ('test-view-wrong-pointer', lambda v: v['test_occurrences'][0]['exact_inherited_test'].update(json_pointer='/tests/1')),
        ('test-view-wrong-original-id', lambda v: v['test_occurrences'][0].update(id='foreign-test')),
        ('test-view-reorder', lambda v: v['test_occurrences'].reverse()),
    ):
        changed = deepcopy(view)
        mutation(changed)
        reject(name, lambda changed=changed: m.materialize_tests(changed, store))

    def inventory_mutation(name, ref, key, change):
        original = store.checked(ref)
        altered = dict(original)
        altered[key] = deepcopy(original[key])
        change(altered[key])
        reject(name, lambda: m.derive_inventory(Overlay(store, {ref['path']: altered}), refs, routing))

    inventory_mutation('omit-original-test', port_ref, 'tests', lambda rows: rows.pop())
    inventory_mutation('omit-pending-binding', port['complete_binding_handoff'], 'rows', lambda rows: rows.pop())
    inventory_mutation('omit-receiver-route', port['complete_receiver_routing'], 'rows', lambda rows: rows.pop())
    inventory_mutation('duplicate-receiver-route', port['complete_receiver_routing'], 'rows', lambda rows: rows.__setitem__(-1, deepcopy(rows[0])))
    inventory_mutation('omit-original-context', refs['complete_context_inventory'], 'contexts', lambda rows: rows.pop())
    roles = store.checked(refs['root_input_versions'])
    inventory_mutation('omit-completed-input', roles['inputs']['local_debt_lifecycle'], 'completed_bindings', lambda rows: rows.pop())
    inventory_mutation('omit-literal-source-identity', port['source_followups'], 'source_actions', lambda rows: rows.pop())
    inventory_mutation('omit-supplemental-source-identity', port['source_followups'], 'additional_source_followups', lambda rows: rows.pop())
    inventory_mutation('omit-source-consumer', port['source_consumer_probes'], 'rows', lambda rows: rows.pop())
    inventory_mutation('duplicate-source-consumer', port['source_consumer_probes'], 'rows', lambda rows: rows.__setitem__(-1, deepcopy(rows[0])))
    inventory_mutation('omit-discovery-group', port['new_discovery_handoff'], 'questions', lambda rows: rows.pop())
    inventory_mutation('omit-discussion-question', port['mandatory_discussion_supplement'], 'commitments', lambda rows: rows.pop())
    inventory_mutation('omit-receiver-qualification', refs['qualifications'], 'qualifications', lambda rows: rows.pop())
    inventory_mutation('omit-literal-variant', port['complete_literal_variants'], 'rows', lambda rows: rows.pop())
    for name, field, mutate in (
        ('source-current-result-pointer-not-revalidated', 'source_specific_consumer_followups', lambda items: items[0]['current_result'].update(json_pointer='/rows/0')),
        ('literal-test-obligation-projection-not-revalidated', 'complete_literal_binding_obligations', lambda items: items.pop()),
    ):
        altered_port = dict(port)
        altered_port['tests'] = list(port['tests'])
        altered_port['tests'][0] = dict(port['tests'][0])
        altered_port['tests'][0][field] = deepcopy(port['tests'][0][field])
        mutate(altered_port['tests'][0][field])
        outcome = m.derive_inventory(Overlay(store, {port_ref['path']: altered_port}), refs, routing)
        require(outcome['counts'] == inventory['counts'], 'Unexpected projection-boundary change')
        boundaries.append(dict(control=name, observed='ACCEPTED-SYNTHETIC-POST-PIN-OVERLAY',
            qualification='Physical pinned424 payloads cannot change undetected. Exact internal receiver projection validation of a freshly admitted/re-pinned portfolio remains a required root integration check.'))
    changed_routing = deepcopy(routing)
    next(iter(changed_routing.values())).pop()
    reject('omit-role-test-assignment', lambda: m.derive_inventory(store, refs, changed_routing))

    goal = dict(goal=dict(threadId='synthetic-thread', createdAt='synthetic-original', objective='synthetic424–427', status='active'))
    positive('same-active-goal-index2-no-completion', lambda: require(
        m.validate_same_goal(goal, deepcopy(goal)) == dict(authorized_campaigns=[424,425,426,427], requested_campaign_count=4, campaign_index=2,
        same_active_enclosing_goal_required=True, new_active_goal_required=False, new_goal=False, eligible_for_tool_goal_completion=False, automatic_promotions=0), 'Wrong continuation'))
    for key in ('threadId', 'createdAt', 'objective', 'status'):
        altered = deepcopy(goal)
        altered['goal'][key] = 'changed'
        reject('reject-goal-' + key, lambda altered=altered: m.validate_same_goal(goal, altered))
    reject('reject-new-goal-transition', lambda: m.validate_same_goal(goal, dict(goal=goal['goal'], new_goal=True)))
    commit = 'a' * 40
    observation = dict(clean_tree=True, head=commit, upstream_head=commit, remote_head=commit, predecessor_campaign=424, new_campaign_files_created=False)
    closure = dict(campaign=424, clean_tree=True, head='b' * 40)
    pointer = dict(active_campaign='Theory424', active_campaign_status='actual-clean-closed', authorized_campaigns=[424,425,426,427], campaign_index=1, enclosing_goal_still_active=True)
    positive('synthetic-baseline-keeps-documentary-head', lambda: require(m.validate_baseline_observation(observation, closure, pointer, commit) and closure['head'] == 'b'*40, 'Historical closure changed'))
    for key, value in [('clean_tree', False), ('head', 'c'*40), ('upstream_head', 'c'*40), ('remote_head', 'c'*40), ('predecessor_campaign', 423), ('new_campaign_files_created', True)]:
        reject('baseline-reject-' + key, lambda key=key, value=value: m.validate_baseline_observation(dict(observation, **{key:value}), closure, pointer, commit))
    for key, value in [('active_campaign_status', 'published-pending-closure'), ('authorized_campaigns', [425]), ('campaign_index', 2), ('enclosing_goal_still_active', False)]:
        reject('pointer-reject-' + key, lambda key=key,value=value: m.validate_baseline_observation(observation, closure, dict(pointer, **{key:value}), commit))
    reject('closure-reject-not-clean', lambda: m.validate_baseline_observation(observation, dict(closure, clean_tree=False), pointer, commit))
    reject('blind-empty-root-packet', lambda: m.validate_blind({}, store, commit))
    original_check_raw = m.check_raw
    # Faults are injected after physical pin verification; this isolates semantic
    # blind gates without creating files in the future campaign namespace.
    m.check_raw = lambda virtual, ref: m.canonical(virtual.checked(ref))
    try:
        blind_store, blind = blind_fixture()
        positive('synthetic-complete-fresh-blind-four-clients', lambda: m.validate_blind(blind, blind_store, commit))
        mutations = [
            ('empty-seal', lambda s,b: s.values[b['blind_seal']['path']].update(artifacts=[])),
            ('omit-sealed-packet', lambda s,b: s.values[b['blind_seal']['path']]['artifacts'].pop(0)),
            ('omit-client', lambda s,b: s.values[b['blind_packet']['path']]['sentinels'].pop()),
            ('duplicate-client', lambda s,b: s.values[b['blind_packet']['path']]['sentinels'][0].update(client_id='categorical-kahler')),
            ('old-baseline', lambda s,b: s.values[b['blind_packet']['path']].update(repository_commit='b'*40)),
            ('frontier-exposure', lambda s,b: s.values[b['blind_packet']['path']]['blindness'].update(new425_scope_read=True)),
            ('root-corpus-exposure', lambda s,b: b['blindness'].update(corpus_consulted=True)),
            ('empty-probe', lambda s,b: s.values[s.values[b['blind_packet']['path']]['sentinels'][0]['exact_probe']['receipt']['path']].update(probe={})),
            ('wrong-query-client', lambda s,b: s.values[s.values[b['blind_packet']['path']]['sentinels'][0]['query']['receipt']['path']].update(client_id='foreign-client')),
            ('wrong-query-content', lambda s,b: s.values[s.values[b['blind_packet']['path']]['sentinels'][0]['query']['receipt']['path']].update(query='different')),
            ('nonroot-adjudication', lambda s,b: b.update(adjudicated_by='reader')),
            ('no-source-gate', lambda s,b: b.update(source_phase_may_begin=False)),
        ]
        for name, mutate in mutations:
            blind_store, blind = blind_fixture()
            mutate(blind_store, blind)
            reject('blind-reject-' + name, lambda: m.validate_blind(blind, blind_store, commit))
    finally:
        m.check_raw = original_check_raw

    with tempfile.TemporaryDirectory(prefix='physical-', dir=HERE) as td:
        p = Path(td) / 'test.json'
        raw = b'{"exact":1}\n'
        p.write_bytes(raw)
        ref = dict(path='test.json', bytes=len(raw), sha256=sha256(raw).hexdigest())
        local = m.Inputs(td)
        positive('physical-pinned-read', lambda: require(local.checked(ref) == {'exact':1}, 'Read differs'))
        p.write_bytes(b'{"exact":2}\n')
        reject('stale-physical-pin-after-cache', lambda: local.checked(ref))
        reject('traversal-physical-pin', lambda: local.checked(dict(ref, path='../test.json')))

    # The installed ledger is read once; no synthetic campaign suffix is staged.
    alias = store.checked(pin(ROOT / m.ledger_adapter.transport.ALIAS))
    ledger = m.ledger_adapter.CampaignLedger(ROOT, alias['manifest'])
    logical = ledger.ledger_prefix()
    legacy = ledger.snapshot.manifest['segments'][0]
    positive('pinned-manifest-exact-global-prefix', lambda: require(ledger.verify_prefix(logical, ledger.event_count) == logical, 'Logical prefix changed'))
    legacy_ref = {key: legacy[key] for key in ('path','bytes','sha256','events')}
    positive('original-legacy-physical-prefix-supported', lambda: require(ledger.verify_prefix(legacy_ref, legacy['events']) == {key:legacy[key] for key in ('bytes','sha256')}, 'Legacy prefix changed'))
    wrong = deepcopy(logical)
    wrong['manifest']['sha256'] = '0'*64
    reject('logical-prefix-wrong-manifest', lambda: ledger.verify_prefix(wrong, ledger.event_count))
    reject('logical-prefix-count-boolean', lambda: ledger.verify_prefix(logical, True))
    reject('global-prefix-wrong-digest', lambda: ledger.verify_prefix(dict(logical, sha256='0'*64), ledger.event_count))
    legacy_after = pin(ROOT / legacy['path'])
    positive('legacy-original-bytes-unchanged', lambda: require(legacy_after == {key:legacy[key] for key in ('path','bytes','sha256')}, 'Legacy bytes changed'))
    ledger.finish()
    positive('original-test-portfolio-bytes-unchanged', lambda: require(pin(ROOT / port_ref['path']) == port_before, 'Original test bytes changed'))
    positive('sealed-author-artifacts-unchanged', lambda: require(all(pin(ROOT/ref['path']) == ref for ref in author_seal['artifacts'] + [author_seal['packet']]), 'Sealed author files changed'))

    result = dict(schema='Theory424IndependentNextOpeningEngineeringReview-v1', status='PASS-ADVISORY' if all(c['status']=='PASS' for c in checks) else 'CHANGES-REQUIRED',
                  controls=checks, required_integration_boundaries=boundaries,
                  author_seal=pin(CANDIDATE/'seal-v1.json'), author_advisory=pin(CANDIDATE/'advisory-packet-v1.json'),
                  exact_actual_counts=inventory['counts'], compact_test_view_bytes=len(m.canonical(view)),
                  actual_input_pins=inventory['complete_inputs'], predecessor_portfolio=port_ref,
                  ledger_manifest=alias['manifest'], ledger_global_prefix=logical, original_legacy=legacy_after,
                  implementation=pin(CANDIDATE / 'prepare_next_opening_v1.py'), review_implementation=pin(Path(__file__)),
                  dependency_pins=pin(CANDIDATE / 'dependency-pins-v1.json'),
                  independent_ledger_adapter_review=pin(ROOT / 'campaign-code/theory424/review-publication/independent-successor-adapter-review-v1.json'),
                  mathematical_execution_credit=0, source_execution_credit=0, automatic_promotions=0,
                  root_adjudicated=False, actual425_opening_executed=False, future425_fullflow_executed=False,
                  actual_clean425_baseline_observed=False, global_writes=0,
                  method='Actual pinned424 inventory plus synthetic post-pin fault injection, standalone goal/baseline rejection controls, exact-reference materialization and read-only installed logical-ledger validation. No future425 physical paths created.')
    output = HERE / 'independent-review-working-v1.json'
    output.write_bytes(m.canonical(result))
    print(json.dumps(dict(status=result['status'], controls=len(checks), failures=[c for c in checks if c['status']!='PASS'], output=str(output.relative_to(ROOT)))))


if __name__ == '__main__':
    main()
