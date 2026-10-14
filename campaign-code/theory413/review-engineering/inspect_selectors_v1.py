"""Bounded inspection of installed Theory413 helpers and captured data selectors.

No official checker, mathematical execution, corpus reading, or authority writes.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import copy
import gzip
import importlib.util
import json
import subprocess
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
PREFIX = 'campaign-code/theory413/'
sys.path[:0] = [str(ROOT / (PREFIX + 'publication-engineering')),
                str(ROOT / (PREFIX + 'publication-prep'))]
from opening_completeness_v1 import exact_complete_contexts, literal_role_views, discovery_role_views
from compact_questions_v1 import context_inventory
from input_versions_v1 import validate_role_map
from campaign_authorization_v1 import validate_batch_authorization
from publication_evidence_v1 import ADOPTION

PINS = {}
def pin(path):
    raw = (ROOT / path).read_bytes()
    result = dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    PINS[path] = result
    return result

def read(path):
    raw = (ROOT / path).read_bytes()
    pin(path)
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)

def checked(ref):
    assert pin(ref['path']) == ref, ref['path']
    return read(ref['path'])

def rejected(fn):
    try:
        fn()
    except (ValueError, AssertionError):
        return True
    raise AssertionError('Expected hostile selector rejection')

def save(path, value):
    raw = (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + '\n').encode()
    destination = HERE / path
    if destination.exists():
        assert destination.read_bytes() == raw, 'Append-only review differs'
    else:
        destination.write_bytes(raw)

def main():
    manifest = read(PREFIX + 'publication-engineering/implementation-manifest-v1.json')
    capture = read(PREFIX + 'publication-engineering/predecessor-input-pins-v1.json')
    assert manifest['repository_commit'] == capture['repository_commit'] == '68e71f243d6690684fee9d886e5c0594790f048a'
    for ref in capture['inputs'].values():
        assert pin(ref['path']) == ref
    spec = importlib.util.spec_from_file_location('reviewed_parent_generator', ROOT / manifest['generator']['path'])
    generator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generator)
    generated, rows = generator.helper_plan(manifest['actual_final_closure_implementation'])
    assert len(manifest['outputs']) == len(rows) == len(generated) == 31
    assert {row['role'] for row in rows} == {row['role'] for row in manifest['outputs']}
    origins = set(capture['inputs'])
    for row in manifest['outputs']:
        assert pin(row['output']['path']) == row['output']
        assert pin(row['origin']['path']) == row['origin']
        raw = (ROOT / row['output']['path']).read_bytes()
        assert raw == generated[row['output']['path']], row['output']['path']
        compile(raw, row['output']['path'], 'exec')
        origins.add(row['origin']['path'])
    # Confirm committed origin content without re-running closure or the checker.
    for path in origins:
        committed = subprocess.check_output(['git', 'rev-parse', capture['repository_commit'] + ':' + path], cwd=ROOT).strip()
        current = subprocess.check_output(['git', 'hash-object', path], cwd=ROOT).strip()
        assert committed == current, path
    snapshot_path = PREFIX + 'publication-engineering/predecessor-current-pointer-snapshot-v1.json'
    snapshot = read(snapshot_path)
    assert (ROOT / snapshot_path).read_bytes() == subprocess.check_output(
        ['git', 'show', capture['repository_commit'] + ':research-frontier-current.json'], cwd=ROOT)
    observation = read(PREFIX + 'publication-engineering/baseline-observation-advisory-v1.json')
    readiness = capture['actual412_final_readiness']
    assert observation['observation_source'] == readiness
    assert readiness['status'] == 'PASS' and readiness['clean_tree'] is True
    assert readiness['head'] == readiness['remote_head'] == readiness['upstream_head'] == capture['repository_commit']
    assert snapshot['active_campaign'] == 'Theory412' and snapshot['active_campaign_status'] == 'actual-clean-closed'
    assert snapshot['next_campaign_opened'] is False and readiness['goal_complete'] is False
    context_map = checked(capture['context_role_map'])
    assert context_map['additional_roles'] == capture['additional_context_roles'] == manifest['additional_context_roles']
    assert all(capture['roles'][role] == ref for role, ref in context_map['roles'].items())
    for ref in capture['additional_context_roles'].values():
        assert pin(ref['path']) == ref
    assert {'cm_textual_qualification', 'source_execution_attribution', 'source_identity_alias_map'} <= set(capture['additional_context_roles'])
    scope = checked(capture['roles']['complete_successor'])
    portfolio = checked(capture['roles']['successor_portfolio'])
    routing = {role: row['ordinal_list'] for role, row in scope['assignments'].items()}
    tests = portfolio['tests']
    binding_ref, routing_ref = (portfolio[k] for k in ('complete_binding_handoff', 'complete_receiver_routing'))
    bindings, routes = checked(binding_ref)['rows'], checked(routing_ref)['rows']
    discovery_ref = portfolio['new_discovery_handoff']
    discovery = checked(discovery_ref)
    complete_ref = exact_complete_contexts(scope, capture, checked, context_inventory)
    complete = checked(complete_ref)
    view = checked(scope['operative_binding_view'])
    literal = literal_role_views(routing, tests, bindings, routes, binding_ref, routing_ref, capture['roles']['successor_portfolio'])
    discoveries = discovery_role_views(routing, tests, discovery, discovery_ref)
    pending, completed = ({tuple(x) for x in view[key]} for key in ('operative_pairs', 'completed_local_pairs'))
    occurrences = Counter((row['commitment_id'], row['facet_id']) for row in complete['contexts'])
    assert set(occurrences) == pending | completed and not pending & completed
    assert len(pending) == len(view['operative_pairs']) == len(bindings)
    assert len(completed) == len(view['completed_local_pairs'])
    sources = checked(portfolio['source_followups'])
    probes = checked(portfolio['source_consumer_probes'])
    source_keys = {('literal', x['source_action_ordinal']) for x in sources['source_actions']}
    source_keys |= {('supplemental', x['id']) for x in sources['additional_source_followups']}
    assert len(source_keys) == len(sources['source_actions']) + len(sources['additional_source_followups'])
    source_pairs = {(x['source_kind'], x['source_id'], x['consumer_test_ordinal']) for x in probes['rows']}
    expected_sources = {(x['source_kind'], x['source_id'], t['ordinal']) for t in tests for x in t['source_specific_consumer_followups']}
    assert source_pairs == expected_sources and len(source_pairs) == len(probes['rows']) == probes['current_consumer_pairs']
    assert {(kind, identity) for kind, identity, _ in source_pairs} == source_keys
    for test in tests:
        for source in test['source_specific_consumer_followups']:
            ref = source['current_result']
            assert ref['manifest'] == portfolio['source_consumer_probes']
            row = probes['rows'][int(ref['json_pointer'].removeprefix('/rows/'))]
            assert (row['source_kind'], row['source_id'], row['consumer_test_ordinal']) == (source['source_kind'], source['source_id'], test['ordinal'])
    qualifications = checked(capture['roles']['qualifications'])['qualifications']
    services = checked(capture['roles']['checked_services'])['services']
    assert len(qualifications) == len({x['record_id'] for x in qualifications}) == capture['qualification_count']
    assert len(services) == capture['services']
    current_map = checked(capture['roles']['current_role_map'])
    validate_role_map(current_map, ROOT, campaign=412)
    adoption = checked(capture['roles']['evidence_adoption'])
    runtime_map = checked(capture['roles']['runtime_role_map'])
    assert set(adoption['roles']) == set(runtime_map['roles']) | {'root_contracts'}
    assert all(adoption['roles'][role] == ref for role, ref in runtime_map['roles'].items())
    assert ADOPTION == PREFIX + 'root/publication-evidence-adoption-v2.json'
    assert capture['roles']['evidence_adoption']['path'].endswith('/publication-evidence-adoption-v2.json')
    auth = dict(authorized_campaigns=capture['authorized_campaigns'], requested_campaign_count=4, campaign_index=capture['campaign_index'])
    authorization = validate_batch_authorization(auth, auth, auth)
    assert authorization['campaign'] == 413 and authorization['eligible_for_tool_goal_completion'] is False
    assert scope['successor_campaign'] == 413 and portfolio['successor_opened'] is False
    wrapper = capture['official_checker_implementations']['sealed_wrapper']
    assert wrapper['path'] == 'campaign-code/theory410/review-publication/performance/sealed_commitment_check_v2.py'
    for ref in capture['official_checker_implementations'].values():
        assert pin(ref['path']) == ref
    finalizer = (ROOT / (PREFIX + 'publication-engineering/finish_campaign_v5.py')).read_text()
    assert 'C=413;NEXT=414' in finalizer
    assert "successor['successor_opened']is False" in finalizer
    assert "eligible_for_tool_goal_completion=False" in finalizer
    publisher = (ROOT / (PREFIX + 'publication-prep/publish_scoped_math_v2.py')).read_text()
    assert 'from publication_evidence_v1 import ADOPTION' in publisher
    assert "read(ADOPTION)['roles']['runtime']['path']" in publisher
    assert "read('campaign-code/theory413/root/publication-evidence-adoption-v1.json')" not in publisher
    shim = (ROOT / (PREFIX + 'publication-engineering/official_commitment_check_v1.py')).read_text()
    assert "refs['sealed_wrapper']['path']" in shim and "refs['predicate_cache']['path']," not in shim
    hostile = {}
    changed_routes = [dict(routes[0], execution_owner='unmapped-owner')] + routes[1:]
    hostile['unmapped_owner_rejected'] = rejected(lambda: literal_role_views(routing, tests, bindings, changed_routes, binding_ref, routing_ref, capture['roles']['successor_portfolio']))
    mapped = literal_role_views(routing, tests, bindings, changed_routes, binding_ref, routing_ref, capture['roles']['successor_portfolio'], {'unmapped-owner': routes[0]['execution_owner']})
    assert all(mapped[r]['mandatory_literal_binding_indices'] == literal[r]['mandatory_literal_binding_indices'] for r in routing)
    hostile['explicit_owner_map_preserves_required_sets'] = True
    changed_discovery = copy.deepcopy(discovery)
    consumer_map = changed_discovery['questions'][0]['declared_primary_next_questions_by_consumer']
    consumer_map.pop(next(iter(consumer_map)))
    hostile['missing_current_discovery_consumer_rejected'] = rejected(lambda: discovery_role_views(routing, tests, changed_discovery, discovery_ref))
    hostile['duplicate_test_role_rejected'] = rejected(lambda: discovery_role_views(dict(routing, duplicate=[1]), tests, discovery, discovery_ref))
    hostile['wrong_batch_index_rejected'] = rejected(lambda: validate_batch_authorization(dict(auth, campaign_index=3), auth, auth))
    hostile['boolean_batch_index_rejected'] = rejected(lambda: validate_batch_authorization(dict(auth, campaign_index=True), auth, auth))
    changed_map = copy.deepcopy(current_map)
    changed_map['inputs']['selected_records'] = current_map['inputs']['successor_portfolio']
    hostile['cross_role_file_rejected'] = rejected(lambda: validate_role_map(changed_map, ROOT, campaign=412))
    role_counts = {role: dict(tests=len(routing[role]), owned=len(v['owned_literal_binding_indices']), watched=len(v['watched_literal_binding_indices']), mandatory=len(v['mandatory_literal_binding_indices']), peer_only_owned=len(v['peer_only_owned_bindings']), discovery_consumers=len(discoveries[role]), source_consumers=sum(x['consumer_test_ordinal'] in routing[role] for x in probes['rows'])) for role, v in literal.items()}
    counts = dict(tests=len(tests), historical_contexts=len(complete['contexts']), historical_bindings=len(occurrences), pending_bindings=len(pending), completed_inputs=len(completed), active_contexts=sum(occurrences[x] for x in pending), completed_contexts=sum(occurrences[x] for x in completed), discovery_groups=len(discovery['questions']), discovery_consumers=sum(map(len, discoveries.values())), literal_sources=len(sources['source_actions']), supplemental_sources=len(sources['additional_source_followups']), active_sources=len(source_keys), source_consumers=len(source_pairs), qualifications=len(qualifications), services=len(services))
    assert counts == dict(tests=89,historical_contexts=5353,historical_bindings=2430,pending_bindings=2299,completed_inputs=131,active_contexts=5168,completed_contexts=185,discovery_groups=690,discovery_consumers=3559,literal_sources=46,supplemental_sources=89,active_sources=135,source_consumers=599,qualifications=45,services=251)
    assert all(v['mathematical_execution_credit'] == v['source_execution_credit'] == v['automatic_promotions'] == 0 for v in literal.values())
    assert all(x['own_line_execution_inferred'] is False for v in literal.values() for x in v['peer_only_owned_bindings'])
    output = dict(schema='Theory413InstalledHelperEngineeringReview-v1', status='PASS-BOUNDED-ENGINEERING', repository_commit=capture['repository_commit'], generated_helpers_exactly_regenerated_and_compiled=31, captured_inputs_exact=68, committed_origin_files_checked=len(origins), counts=counts, role_counts=role_counts, historical_owner_counts=dict(Counter(x['execution_owner'] for x in routes)), authorization=authorization, complete_context_inventory=complete_ref, preserved_additional_context_roles=capture['additional_context_roles'], current_evidence_adoption=capture['roles']['evidence_adoption'], adopted_runtime_role_map=capture['roles']['runtime_role_map'], official_checker_implementations=capture['official_checker_implementations'], hostile_checks=hostile, exact_input_pins=PINS, source_files_read=0, mathematical_checker_replays=0, official_commitment_checker_run=False, generated_helpers_modified=False, root_adjudicated=False, root_adoption_required=True, automatic_promotions=0, mathematical_execution_credit=0, source_execution_credit=0, authority='Advisory engineering checks only; neither a campaign opening nor mathematical/source credit. Role watches and duplicate consumer receipts are not independent execution.')
    save('selector-review-v1.json', output)
    print(json.dumps(dict(status=output['status'],counts=counts,role_counts=role_counts,hostile_checks=len(hostile)),sort_keys=True))

if __name__ == '__main__':
    main()
