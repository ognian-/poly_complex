"""Render advisory assignments/request after transition_v10 captured a predecessor.

No capture, campaign activation, mathematical substitution, or authority write.
Root must supply reviewed routing and all opening evidence. Binding pairs, not
historical row numbers, determine the newly resolved binding_row_indices.
"""
import argparse
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
LANE_KEYS = ('test_ordinals', 'literal_source_action_ordinals',
             'supplemental_source_ids', 'binding_pairs')
EVIDENCE_KEYS = ('goal', 'blind_seal', 'blind_adjudication',
                 'mathematical_scope', 'baseline_observation')


def need(ok, message):
    if not ok:
        raise ValueError(message)


def exact_owners(lanes, field, expected):
    """Reject missing, extra and repeated ownership, including same-lane repeats."""
    expected = list(expected)
    need(len(set(expected)) == len(expected), 'Duplicate universe: ' + field)
    owners = {}
    for lane, row in lanes.items():
        values = row[field]
        need(isinstance(values, list), 'Ownership must be a list: ' + field)
        for value in values:
            if field == 'binding_pairs':
                need(isinstance(value, list) and len(value) == 2 and
                     all(isinstance(x, str) and x for x in value),
                     'Invalid binding identity')
                value = tuple(value)
            elif field in ('test_ordinals', 'literal_source_action_ordinals'):
                need(type(value) is int, 'Invalid ownership ordinal: ' + field)
            else:
                need(isinstance(value, str) and value, 'Invalid source identity')
            need(value not in owners, 'Duplicate ownership: ' + field + ': ' + str(value))
            owners[value] = lane
    need(set(owners) == set(expected), 'Missing/extra ownership: ' + field)
    return owners


def assignments(capture, routing, portfolio, sources, coverage):
    """Pure rendering; original test dictionaries are copied without alteration."""
    n = capture['campaign']
    need(n in (392, 393, 394), 'Only Theory392–394')
    need(routing['campaign'] == n, 'Routing campaign differs')
    need(routing['root_adjudicated'] is True and routing['automatic_promotions'] == 0,
         'Explicit root-reviewed routing required')
    inputs = capture['inputs']
    for key in ('portfolio', 'literal_and_supplemental_sources',
                'current_coverage', 'current_root_roles'):
        need(routing[key] == inputs[key], 'Stale routing input: ' + key)
    need(portfolio['source_followups'] == inputs['literal_and_supplemental_sources'],
         'Current source portfolio differs')
    tests = portfolio['tests']
    need([t['ordinal'] for t in tests] == list(range(1, len(tests) + 1)),
         'Test ordinals are not the complete ordered portfolio')
    need(len({t['id'] for t in tests}) == len(tests), 'Duplicate test identity')
    literal = [s['source_action_ordinal'] for s in sources['source_actions']]
    need(len(literal) == 46 and set(literal) == set(range(46)),
         'Literal source inventory must be exactly 0–45')
    supplemental = [s['id'] for s in sources['additional_source_followups']]
    pairs = [(r['commitment_id'], r['facet_id']) for r in coverage['rows']]
    counts = dict(tests=len(tests), literal_sources=len(literal),
                  supplemental_sources=len(supplemental), bindings=len(pairs))
    need(routing['expected_counts'] == counts, 'Reviewed routing counts differ')
    need(counts == dict(tests=capture['counts']['mandatory_tests'],
                       literal_sources=capture['counts']['source_actions'],
                       supplemental_sources=capture['counts']['additional_source_followups'],
                       bindings=capture['counts']['bindings']), 'Capture counts differ')
    lanes = routing['lanes']
    need(lanes and all(isinstance(lane, str) and lane and
         all(ch.isalnum() or ch == '-' for ch in lane) for lane in lanes),
         'Invalid lane names')
    expected = (range(1, len(tests) + 1), literal, supplemental, pairs)
    owners = {k: exact_owners(lanes, k, values) for k, values in zip(LANE_KEYS, expected)}
    pair_index = {pair: i for i, pair in enumerate(pairs)}
    result = {}
    for lane, row in sorted(lanes.items()):
        assigned_tests = [deepcopy(t) for t in tests if owners['test_ordinals'][t['ordinal']] == lane]
        cross = {}
        for test in assigned_tests:
            ordinals = test.get('source_action_ordinals', [])
            need(len(set(ordinals)) == len(ordinals) and all(i in owners['literal_source_action_ordinals'] for i in ordinals),
                 'Unknown/repeated test source action')
            cross[str(test['ordinal'])] = [dict(ordinal=i, primary_owner=owners['literal_source_action_ordinals'][i])
                for i in ordinals if owners['literal_source_action_ordinals'][i] != lane]
        lane_pairs = [p for p in pairs if owners['binding_pairs'][p] == lane]
        result[lane] = dict(
            schema=f'Theory{n}RootCompleteLaneAssignment-v1', lane=lane,
            inputs=deepcopy(inputs), tests=assigned_tests,
            binding_pairs=[list(p) for p in lane_pairs],
            binding_row_indices=[pair_index[p] for p in lane_pairs],
            literal_source_action_ordinals=sorted(row['literal_source_action_ordinals']),
            supplemental_source_ids=list(row['supplemental_source_ids']),
            cross_lane_source_consumers=cross,
            additional_accepted_scope=deepcopy(row.get('additional_accepted_scope', {})),
            routing=routing['reason'],
            instruction='Complete every owned test and literal/supplemental source application. '
                        'Tests sequence the full inherited universe; they never replace bindings, '
                        'source predicates or contexts. Preserve original completion semantics '
                        'and all historical evidence. Root alone admits claims. Cross-lane '
                        'sources require coordination; do not duplicate effort accounting.',
            root_adopted=True, root_adoption_required=False, automatic_promotions=0)
    need(Counter(t['ordinal'] for a in result.values() for t in a['tests']) ==
         Counter(t['ordinal'] for t in tests), 'Rendered tests differ')
    return result, counts


def preview(args):
    repository = Path(args.repository).resolve()
    engine_path = repository / 'campaign-code/theory390-394/engineering/transition_v10.py'
    spec = importlib.util.spec_from_file_location('opening_transition_v10', engine_path)
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)
    need(engine.ROOT == repository, 'Transition repository differs')
    implementation_pin = engine.pin(Path(__file__))  # Fail before writes if still in /tmp.
    transition_pin = engine.pin(engine_path)
    n = args.campaign
    need(n in (392, 393, 394), 'Only Theory392–394')
    manifest_path = f'campaign-code/theory390-394/engineering/captures-v10/theory{n}/capture-manifest-v1.json'
    manifest_pin = engine.pin(manifest_path)
    manifest = engine.read(manifest_pin)
    need(manifest['campaign'] == n, 'Wrong capture campaign')
    item = manifest['outputs'][f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']
    capture = engine.read(item['preview'])
    old = engine.read(capture['predecessor_pointer'])
    final = engine.read(capture['actual_predecessor_final_verification'])
    engine.state_gate(n, final, old)  # Reuse the existing clean/pushed capture contract.
    need(capture['repository_commit'] == manifest['repository_commit'] == final['head'] ==
         engine.git('rev-parse', 'HEAD'), 'Captured baseline HEAD changed')
    need(engine.read('research-frontier-current.json') == old, 'Captured predecessor pointer changed')
    need(engine.pin(capture['ledger_prefix']['path']) == capture['ledger_prefix'], 'Captured ledger changed')
    inputs = capture['inputs']
    # Pin-check shallow complete inputs; never recursively expand historical scope.
    for ref in inputs.values():
        if isinstance(ref, dict) and 'path' in ref:
            need(engine.pin(ref['path']) == ref, 'Stale captured input: ' + ref['path'])
        elif isinstance(ref, dict) and 'manifest' in ref:
            p = ref['manifest']
            need(engine.pin(p['path']) == p, 'Stale captured manifest: ' + p['path'])
    routing_pin = engine.pin(args.routing)
    routing = engine.read(routing_pin)
    evidence = {key: engine.pin(getattr(args, key)) for key in EVIDENCE_KEYS}
    goal = engine.read(evidence['goal'])['goal']
    old_goal = engine.read(old['campaign_goal'])['goal']
    need(goal['status'] == 'active' and all(goal[k] == old_goal[k] for k in ('threadId', 'objective')),
         'Same active enclosing goal required')
    observation = engine.read(evidence['baseline_observation'])
    need(observation.get('baseline_commit', observation.get('head')) == capture['repository_commit'] and
         observation.get('clean_tree_observed_before_campaign_writes', observation.get('clean_tree')) is True,
         'Actual clean captured baseline observation required')
    lane_values, counts = assignments(capture, routing,
        engine.read(inputs['portfolio']), engine.read(inputs['literal_and_supplemental_sources']),
        engine.read(inputs['current_coverage']))
    outputs = {}
    def put(destination, value):
        raw = engine.encode(value)
        need(len(raw) < 1_000_000, 'Compact artifact cap exceeded')
        outputs[destination] = raw
        return dict(path=destination, bytes=len(raw), sha256=sha256(raw).hexdigest())
    assigned = {lane: put(f'campaign-code/theory{n}/root/assignment-{lane}-v1.json', value)
                for lane, value in lane_values.items()}
    route = put(f'campaign-code/theory{n}/root/routing-adjudication-v1.json', dict(
        schema=f'Theory{n}RootRoutingAdjudication-v1', reviewed_routing=routing_pin,
        assignments=assigned, test_ordinals={lane: row['test_ordinals'] for lane, row in routing['lanes'].items()},
        counts=counts, all_tests_exactly_once=True, source_and_binding_ownership_retained=True,
        source13_primary_owner=next(lane for lane, row in routing['lanes'].items()
                                    if 13 in row['literal_source_action_ordinals']),
        binding_ownership_basis='Exact (commitment_id, facet_id); row positions resolved from pinned current coverage',
        reason=routing['reason'], root_adjudicated=True, automatic_promotions=0))
    request = dict(evidence, assignments=assigned, routing=route, root_adjudicated=True,
                   requested_campaign_count=5, authorized_campaigns=[390, 391, 392, 393, 394], automatic_promotions=0)
    put(f'campaign-code/theory{n}/root/opening-request-v1.json', request)
    staged = {}
    for destination, raw in outputs.items():
        ref = engine.store(f'opening-support/previews-v5/theory{n}/' + destination, raw)
        staged[destination] = dict(preview=ref, destination_pin=dict(ref, path=destination))
    report = dict(schema='SequentialOpeningSupportPreview-v1', campaign=n, capture_manifest=manifest_pin,
        reviewed_routing=routing_pin, evidence=evidence, implementation=implementation_pin,
        transition_implementation=transition_pin,
        outputs=staged, counts=counts, authority_writes_performed=False, root_review_and_install_required=True,
        automatic_promotions=0)
    ref = engine.store(f'opening-support/previews-v5/theory{n}/preview-manifest-v1.json', engine.encode(report))
    return dict(status='ADVISORY-ASSIGNMENT-AND-REQUEST-PREVIEW-ONLY', manifest=ref, counts=counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository', default='.')
    parser.add_argument('--campaign', type=int, required=True)
    parser.add_argument('--routing', required=True)
    for key in EVIDENCE_KEYS:
        parser.add_argument('--' + key.replace('_', '-'), required=True)
    args = parser.parse_args()
    print(json.dumps(preview(args), indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
