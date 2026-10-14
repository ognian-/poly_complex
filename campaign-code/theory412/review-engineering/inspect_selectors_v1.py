"""Bounded engineering inspection of exact newly generated Theory412 selectors.

No source reading, mathematics/checker replay, root mutation, or authority credit.
Only this directory receives the resulting advisory inspection receipt.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import copy
import gzip
import json
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / 'campaign-code/theory412/publication-engineering'),
                str(ROOT / 'campaign-code/theory412/publication-prep')]
from opening_completeness_v1 import exact_complete_contexts, literal_role_views, discovery_role_views
from compact_questions_v1 import context_inventory
from input_versions_v1 import validate_role_map
from campaign_authorization_v1 import validate_batch_authorization

PINS = {}
def pin(path):
    raw = (ROOT / path).read_bytes()
    ref = dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    PINS[path] = ref
    return ref

def read(path):
    raw = (ROOT / path).read_bytes()
    pin(path)
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)

def checked(ref):
    assert pin(ref['path']) == ref
    return read(ref['path'])

def rejected(fn):
    try:
        fn()
    except (ValueError, AssertionError):
        return True
    raise AssertionError('Expected hostile selector to be rejected')

def main():
    manifest_path = 'campaign-code/theory412/publication-engineering/implementation-manifest-v1.json'
    manifest = read(manifest_path)
    for row in manifest['outputs']:
        assert pin(row['output']['path']) == row['output']
        compile((ROOT / row['output']['path']).read_bytes(), row['output']['path'], 'exec')
        if row.get('origin'):
            assert pin(row['origin']['path']) == row['origin']
    cap = read('campaign-code/theory412/publication-engineering/predecessor-input-pins-v1.json')
    baseline = read('theory412-baseline.json')
    scope = checked(cap['roles']['complete_successor'])
    portfolio = checked(cap['roles']['successor_portfolio'])
    routing = {role: row['ordinal_list'] for role, row in scope['assignments'].items()}
    tests = portfolio['tests']
    binding_ref, routing_ref = (portfolio[k] for k in ('complete_binding_handoff', 'complete_receiver_routing'))
    bindings = checked(binding_ref)['rows']
    routes = checked(routing_ref)['rows']
    discovery_ref = portfolio['new_discovery_handoff']
    discovery = checked(discovery_ref)
    complete_ref = exact_complete_contexts(scope, cap, checked, context_inventory)
    complete = checked(complete_ref)
    view = checked(scope['operative_binding_view'])
    owned = literal_role_views(routing, tests, bindings, routes, binding_ref, routing_ref,
                               cap['roles']['successor_portfolio'])
    discovered = discovery_role_views(routing, tests, discovery, discovery_ref)
    opening = {tuple(x) for x in view['operative_pairs']}
    completed = {tuple(x) for x in view['completed_local_pairs']}
    occurrence_counts = Counter((x['commitment_id'], x['facet_id']) for x in complete['contexts'])
    assert set(occurrence_counts) == opening | completed and not opening & completed
    role_counts = {role: dict(tests=len(routing[role]), owned=len(v['owned_literal_binding_indices']),
        watched=len(v['watched_literal_binding_indices']), mandatory=len(v['mandatory_literal_binding_indices']),
        peer_only_owned=len(v['peer_only_owned_bindings']), discovery_consumers=len(discovered[role]))
        for role, v in owned.items()}
    historical_owner_counts = dict(Counter(row['execution_owner'] for row in routes))
    role_map = checked(cap['roles']['current_role_map'])
    validate_role_map(role_map, ROOT, campaign=411)
    auth = {k: baseline[k] for k in ('authorized_campaigns', 'requested_campaign_count', 'campaign_index')}
    # This predecessor-input inventory is not the later publication capture.
    # Test the pure guard using the exact baseline envelope, without fabricating
    # a completed current publication capture or opening scope.
    authorization = validate_batch_authorization(auth, auth, baseline)
    authorization['inspection_scope'] = 'Baseline authorization envelope only; later root publication capture is not yet available.'
    hostile = {}
    changed = dict(routes[0], execution_owner='renamed-historical-owner')
    altered_routes = [changed] + routes[1:]
    hostile['unmapped_historical_owner_rejected'] = rejected(lambda: literal_role_views(
        routing, tests, bindings, altered_routes, binding_ref, routing_ref, cap['roles']['successor_portfolio']))
    mapped = literal_role_views(routing, tests, bindings, altered_routes, binding_ref, routing_ref,
        cap['roles']['successor_portfolio'], {'renamed-historical-owner': routes[0]['execution_owner']})
    assert all(mapped[r]['mandatory_literal_binding_indices'] == owned[r]['mandatory_literal_binding_indices'] for r in routing)
    hostile['explicit_historical_owner_map_preserves_required_sets'] = True
    broken_discovery = copy.deepcopy(discovery)
    first = broken_discovery['questions'][0]['declared_primary_next_questions_by_consumer']
    first.pop(next(iter(first)))
    hostile['missing_discovery_consumer_rejected'] = rejected(lambda: discovery_role_views(
        routing, tests, broken_discovery, discovery_ref))
    hostile['duplicate_current_test_role_rejected'] = rejected(lambda: discovery_role_views(
        dict(routing, duplicate=[1]), tests, discovery, discovery_ref))
    wrong_index = dict(auth, campaign_index=2)
    hostile['wrong_goal_batch_index_rejected'] = rejected(lambda: validate_batch_authorization(wrong_index, auth, baseline))
    wrong_role_map = copy.deepcopy(role_map)
    wrong_role_map['inputs']['selected_records'] = role_map['inputs']['successor_portfolio']
    hostile['cross_role_filename_rejected'] = rejected(lambda: validate_role_map(wrong_role_map, ROOT, campaign=411))
    output = dict(schema='Theory412GeneratedSelectorEngineeringReview-v1', status='PASS-BOUNDED-ENGINEERING',
        repository_commit=baseline['repository_commit'], generated_implementations_exact_and_compile=len(manifest['outputs']),
        authority='Advisory selector and schema inspection only; no root/publication adoption.',
        complete_context_inventory=complete_ref, role_counts=role_counts, historical_owner_counts=historical_owner_counts,
        counts=dict(tests=len(tests), parents=cap['counts']['parents'], historical_contexts=len(complete['contexts']),
            historical_bindings=len(occurrence_counts), operative_bindings=len(opening), completed_inputs=len(completed),
            active_contexts=sum(occurrence_counts[x] for x in opening), completed_contexts=sum(occurrence_counts[x] for x in completed),
            discovery_groups=len(discovery['questions']), discovery_consumers=sum(map(len, discovered.values())),
            qualifications=cap['qualification_count'], services=cap['services']),
        predecessor_selected_versions={role: ref['path'] for role, ref in role_map['inputs'].items()},
        authorization=authorization, hostile_selector_checks=hostile, exact_input_pins=PINS,
        source_files_read=0, mathematical_checker_replays=0, official_commitment_checker_run=False,
        root_adjudicated=False, mathematical_execution_credit=0, source_execution_credit=0, automatic_promotions=0)
    raw = (json.dumps(output, sort_keys=True, indent=2) + '\n').encode()
    destination = HERE / 'selector-review-v1.json'
    if destination.exists():
        assert destination.read_bytes() == raw, 'Append-only review output differs'
    else:
        destination.write_bytes(raw)
    print(json.dumps(dict(status=output['status'], generated=len(manifest['outputs']), counts=output['counts'],
        role_counts=role_counts, hostile_checks=len(hostile), output=str(destination.relative_to(ROOT))), sort_keys=True))

if __name__ == '__main__':
    main()
