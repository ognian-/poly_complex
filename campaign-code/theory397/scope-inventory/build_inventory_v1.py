#!/usr/bin/env python3
"""Build a current, advisory-only Theory397 routing inventory. No research runs."""
import collections
import gzip
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASELINE = '16fbd11e58ea8b0a8c6aeca1f7769331277d83dc'
PATHS = {
    'scope': 'planning/after-theory396/scope-v1.json',
    'capture_manifest': 'campaign-code/theory395-398/engineering/captures-v1/theory397/capture-manifest-v1.json',
    'capture': 'campaign-code/theory397/prep/predecessor-capture-v1.json',
    'input_versions': 'campaign-code/theory396/root/input-versions-v1.json',
    'routing': 'campaign-code/theory396/root/reviewed-routing-input-v1.json',
    'continuity': 'campaign-code/theory396/continuity-review/advisory-packet-v2.json',
    'continuity_authority': 'campaign-code/theory396/root/continuity-authority-v2.md',
    'contexts': 'campaign-code/theory386/continuity-prep/generated/all-context-occurrences-v1.json',
    'literal_sources': 'campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json',
    'protocol': 'research-continuity-protocol.md',
}
cache, pins, checks = {}, {}, []


def check(value, label):
    if not value:
        raise AssertionError(label)
    checks.append(label)


def load(path):
    if path not in cache:
        data = (ROOT / path).read_bytes()
        cache[path] = json.loads(gzip.decompress(data) if path.endswith('.gz') else data)
    return cache[path]


def pin(path):
    path = str(path)
    if path not in pins:
        data = (ROOT / path).read_bytes()
        pins[path] = {'path': path, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    return pins[path]


def checked_pin(ref):
    actual = pin(ref['path'])
    check(actual['bytes'] == ref['bytes'] and actual['sha256'] == ref['sha256'], 'pin:' + ref['path'])
    return actual


def resolve(ref):
    checked_pin(ref['manifest'])
    value = load(ref['manifest']['path'])
    for part in ref['json_pointer'].split('/')[1:]:
        part = part.replace('~1', '/').replace('~0', '~')
        value = value[int(part)] if isinstance(value, list) else value[part]
    if ref.get('canonical_sha256'):
        canonical = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
        check(hashlib.sha256(canonical).hexdigest() == ref['canonical_sha256'], 'canonical:' + ref['json_pointer'])
    return value


def check_refs(value):
    if isinstance(value, dict):
        if 'manifest' in value and 'json_pointer' in value:
            resolve(value)
        elif {'path', 'bytes', 'sha256'} <= set(value):
            # A structural inventory never reads mirror/source bodies. Their inherited
            # provenance remains pinned inside its verified repository container.
            if not value['path'].startswith('../'):
                checked_pin(value)
        for item in value.values():
            check_refs(item)
    elif isinstance(value, list):
        for item in value:
            check_refs(item)


def ref(name, pointer):
    return {'manifest': pin(PATHS[name]), 'json_pointer': pointer, 'full_record_preserved': True}


def intervals(values):
    result = []
    for value in sorted(set(values)):
        if result and value == result[-1][1] + 1:
            result[-1][1] = value
        else:
            result.append([value, value])
    return result


def write(name, value):
    check_refs(value)
    (OUT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + '\n')


scope = load(PATHS['scope'])
capture = load(PATHS['capture'])
manifest = load(PATHS['capture_manifest'])
roles = load(PATHS['input_versions'])
continuity = load(PATHS['continuity'])
check(capture['repository_commit'] == manifest['repository_commit'] == BASELINE, 'actual clean396 baseline')
check(pin(PATHS['capture']) == manifest['outputs'][PATHS['capture']]['destination_pin'], 'capture installed exactly from manifest')
for item in roles['inputs'].values():
    checked_pin(item)
for item in scope['complete_current_inputs'].values():
    checked_pin(item)
for key in ['complete_predecessor_scope', 'actual_predecessor_closure', 'actual_predecessor_final_verification', 'predecessor_pointer', 'current_manual', 'current_search']:
    checked_pin(capture[key])
check_refs(capture['inputs'])

# Resolve current roles from their actual authority maps, not campaign-token substitutions.
PATHS.update({
    'portfolio': roles['inputs']['successor_portfolio']['path'],
    'selected': roles['inputs']['selected_records']['path'],
    'lifecycle': roles['inputs']['local_debt_lifecycle']['path'],
    'residuals': roles['inputs']['residual_handoff']['path'],
    'coverage': scope['complete_current_inputs']['current_coverage']['path'],
    'sources': scope['complete_current_inputs']['source_followups']['path'],
    'operative': scope['operative_binding_view']['path'],
    'parents': continuity['current_parent_passes']['path'],
    'source_addenda': continuity['source_action_addenda']['path'],
    'discoveries': continuity['new_discovery_handoff']['path'],
    'inherited_consumers': continuity['inherited_discovery_complete_consumers']['path'],
    'binding_probes': continuity['current_binding_probes']['path'],
    'guard_authority': continuity['current_guard_adjudication']['path'],
})
D = {key: load(path) for key, path in PATHS.items() if not path.endswith('.md')}
for path in PATHS.values():
    pin(path)
P, C, L, O, F, R, H = [D[k] for k in ['portfolio', 'coverage', 'lifecycle', 'operative', 'sources', 'selected', 'routing']]
check(P['root_continuity_decision'] == pin(PATHS['continuity_authority']), 'current continuity v2 authority')
check(P['current_root_qualified_records'] == pin(PATHS['selected']), 'current selected v4 authority')
check(P['new_discovery_handoff'] == pin(PATHS['discoveries']), 'current26 discovery source')
check(P['inherited_discovery_complete_consumer_review'] == pin(PATHS['inherited_consumers']), 'current77 inherited consumer source')
check(len(P['tests']) == len(R['records']) == 74, '74 current test/selected rows')
check(len(C['rows']) == len(O['operative_pairs']) == 2290, '2290 active bindings')
check(len({r['facet_id'] for r in C['rows']}) == 556, '556 active facets')
check(len(L['completed_bindings']) == len(O['completed_local_pairs']) == 94, '94 completed exact inputs')
check(len(scope['questions']) == len(D['parents']['parents']) == 63, '63 original parents')
check(L['all_broad_original_parents_pending'] and all(p['status'] == 'pending' for p in L['parent_lifecycle']), '63 broad parents pending')
active = set(map(tuple, O['operative_pairs']))
completed = set(map(tuple, O['completed_local_pairs']))
check(active.isdisjoint(completed) and active | completed == set(map(tuple, O['all_historical_pairs'])), '2384 exact historical pairs conserved')
check(active == {(r['commitment_id'], r['facet_id']) for r in C['rows']}, 'coverage exact pair equality')
check(completed == {(r['commitment_id'], r['facet_id']) for r in L['completed_bindings']}, 'completed exact pair equality')
check(C['new_whole_binding_closures'] == 0 and all(not r['facet_closed'] and not r['broader_parent_closed'] for r in C['rows']), 'no inferred binding/parent closure')
contexts = D['contexts']['contexts']
active_contexts = {n for r in C['rows'] for n in r['all_context_indices']}
check(len(contexts) == C['historical_contexts'] == 5307 and len(active_contexts) == C['active_contexts'] == 5213, '5307 contexts and5213 active contexts')
check(C['completed_input_contexts'] == 94 and {(contexts[n]['commitment_id'], contexts[n]['facet_id']) for n in set(range(5307)) - active_contexts} == completed, '94 exact completed context occurrences')
probes = D['binding_probes']['rows']
check(len(probes) == 2290 and sum(len(r['literal_subclause_probes']) for r in probes) == 3311, '3311 retained literal subclauses')
for index, row in enumerate(C['rows']):
    check(row['binding_index'] == probes[index]['binding_index'] == index, 'binding index:' + str(index))
    check((row['commitment_id'], row['facet_id']) == (probes[index]['commitment_id'], probes[index]['facet_id']), 'clause binding:' + str(index))
    for n in row['all_context_indices']:
        check((contexts[n]['commitment_id'], contexts[n]['facet_id']) == (row['commitment_id'], row['facet_id']), 'context binding:' + str(n))

owners = {field: {} for field in ['test_ordinals', 'literal_source_action_ordinals', 'supplemental_source_ids', 'binding_pairs']}
lanes = {}
for lane in ['analytic', 'integral-history', 'geometry', 'root-cantor']:
    old = H['lanes'][lane]
    for field in owners:
        for value in old[field]:
            value = tuple(value) if isinstance(value, list) else value
            check(value not in owners[field], 'unique owner:' + field + ':' + str(value))
            owners[field][value] = lane
    pairs = [[r['commitment_id'], r['facet_id']] for r in C['rows'] if r['lane'] == lane]
    check(old['binding_pairs'] == pairs, 'current unchanged exact binding owner:' + lane)
    indices = [r['binding_index'] for r in C['rows'] if r['lane'] == lane]
    lanes[lane] = {field: old[field].copy() for field in owners}
    lanes[lane].update(binding_count=len(indices), binding_row_intervals_inclusive=intervals(indices), historical_ownership_ref=ref('routing', '/lanes/' + lane))
new_supplements = {
    'pham-explicit-cycles-2609.27301': ('geometry', 'Current literal ordered-root K3 period and coinvariant consumers23/29.'),
    'insertion-tower-2609.36089v1': ('analytic', 'Current localized/weighted Roos receiver tests26/27; integral-history remains source13 co-owner context only.'),
    'oai-conditional-coordinate-memory-2026-09-26': ('root-cantor', 'Current AF classification/memory consumers71/74; analytic62 is an explicit co-consumer.'),
}
for sid, (lane, reason) in new_supplements.items():
    check(sid not in owners['supplemental_source_ids'], 'new supplement:' + sid)
    owners['supplemental_source_ids'][sid] = lane
    lanes[lane]['supplemental_source_ids'].append(sid)
check(set(owners['test_ordinals']) == set(range(1, 75)), '74 unique exact test owners')
check(set(owners['literal_source_action_ordinals']) == set(range(46)), '46 unique exact literal source owners')
check(set(owners['binding_pairs']) == active, '2290 unique exact active owners')
check(len(F['additional_source_followups']) == 23 and set(owners['supplemental_source_ids']) == {s['id'] for s in F['additional_source_followups']}, '23 unique exact supplement owners')
historical_sources = load(H['literal_and_supplemental_sources']['path'])
check(F['source_actions'] == historical_sources['source_actions'], '46 literal source records unchanged')
check(F['additional_source_followups'][:20] == historical_sources['additional_source_followups'], '20 inherited supplement records unchanged')
to = owners['test_ordinals']

source_rows, supplement_rows = [], []
for index, item in enumerate(F['source_actions']):
    check(item['source_action_ordinal'] == index, 'literal source ordinal:' + str(index))
    consumers = sorted(set(item['candidate_successor_test_ordinals']) | {t['ordinal'] for t in P['tests'] if index in t['source_action_ordinals']})
    original = D['literal_sources']['source_actions'][index]['literal_action']
    matches = []
    for source_ref in original.get('selected_candidate_refs', []):
        match = resolve(source_ref)
        matches.append({'paper_id': match.get('paper_id'), 'mechanism_id': match.get('mechanism_id', match.get('id')), 'original_match_ref': source_ref})
    source_rows.append({'source_action_ordinal': index, 'primary_owner': owners['literal_source_action_ordinals'][index],
        'registered_parent': item['registered_commitment_id'], 'current_test_ordinals': consumers,
        'literal_registered_test_ordinals': item['candidate_successor_test_ordinals'],
        'consumer_lanes': sorted({to[n] for n in consumers}), 'inherited_mechanisms': matches,
        'inherited_paper_ids': sorted({m['paper_id'] for m in matches if m['paper_id']}),
        'current_followup_ref': ref('sources', '/source_actions/' + str(index)),
        'current_source_addendum_ref': ref('source_addenda', '/rows/' + str(index)),
        'literal_question_remains_pending': True, 'historical_next_action_is_not_current_execution_order': True,
        'current_action_rule': 'Use current v4 addenda and qualified successor tests; preserve literal predicates and consume completed prerequisites as inputs.',
        'status': 'pending-not-executed-by-inventory'})
for index, item in enumerate(F['additional_source_followups']):
    sid = item['id']
    consumers = sorted(set(item['candidate_successor_test_ordinals']) | {t['ordinal'] for t in P['tests'] if sid in t.get('new_source_co_consumers', [])})
    lane = owners['supplemental_source_ids'][sid]
    supplement_rows.append({'id': sid, 'primary_owner': lane, 'consumer_lanes': sorted({to[n] for n in consumers}),
        'co_consumer_lanes': sorted({to[n] for n in consumers} - {lane}), 'current_test_ordinals': consumers,
        'literal_registered_test_ordinals': item['candidate_successor_test_ordinals'],
        'source_mechanism': item.get('source_mechanism'), 'next_application': item['next_source_application'],
        'cheapest_falsifier': item.get('cheapest_falsifier'), 'full_record_ref': ref('sources', '/additional_source_followups/' + str(index)),
        'new_primary_owner_reason': new_supplements[sid][1] if sid in new_supplements else None,
        'additional_guard_consumer_lanes': ['integral-history'] if sid == 'insertion-tower-2609.36089v1' else [],
        'status': 'pending-not-executed-by-inventory'})

test_rows = []
residual_by_id = {r['record_id']: (i, r) for i, r in enumerate(D['residuals']['rows'])}
check(len(residual_by_id) == 74, '74 distinct current residual record identities')
for index, (test, selected) in enumerate(zip(P['tests'], R['records'])):
    n = index + 1
    residual_index, residual = residual_by_id[selected['id']]
    check(test['ordinal'] == n and selected['ordinal'] == n and residual['record_id'] in test['consumes_record_ids'], 'test selected residual identity:' + str(n))
    check(test['actual_receiver'] == selected['actual_receiver'], 'current selected receiver equality:' + str(n))
    links = {}
    for key in ['existing_bindings', 'cross_line_guard_bindings']:
        for b in residual[key]:
            r = C['rows'][b['binding_index']]
            check((r['commitment_id'], r['facet_id']) == (b['commitment_id'], b['facet_id']), 'test binding:' + str(n) + ':' + str(b['binding_index']))
        links[key + '_intervals_inclusive'] = intervals(b['binding_index'] for b in residual[key])
        links[key + '_count'] = len(residual[key])
    ss = [s['id'] for s in supplement_rows if n in s['current_test_ordinals']]
    test_rows.append({'ordinal': n, 'id': test['id'], 'primary_owner': to[n], 'current_producer_title': selected['title'],
        'actual_receiver': test['actual_receiver'], 'required_producer': test['missing_registered_producer'],
        'mathematical_next_test': test['next_exact_test'], 'bounded_success': test['bounded_success'], 'cheapest_falsifier': test['cheapest_falsifier'],
        'current_guards': test['current_qualified_guards'], 'current_exact_residuals': test['current_exact_residuals'],
        'required_current_qualification_refs': test.get('required_current_qualification_refs', []),
        'literal_source_action_ordinals': test['source_action_ordinals'], 'supplemental_source_ids': ss,
        'source_crosslinks': [{'source_action_ordinal': s, 'primary_owner': owners['literal_source_action_ordinals'][s]} for s in test['source_action_ordinals'] if owners['literal_source_action_ordinals'][s] != to[n]],
        'supplement_crosslinks': [{'id': s, 'primary_owner': owners['supplemental_source_ids'][s]} for s in ss if owners['supplemental_source_ids'][s] != to[n]],
        'active_binding_links': links, 'full_test_ref': ref('portfolio', '/tests/' + str(index)),
        'full_binding_links_ref': ref('residuals', '/rows/' + str(residual_index)), 'full_new396_result_ref': ref('selected', '/records/' + str(index)),
        'additional_discovery_questions': test.get('additional_discovery_questions', []),
        'inherited_discovery_consumer_followups': test.get('inherited_discovery_consumer_followups', []),
        'inventory_is_substantive_attempt': False, 'whole_binding_coverage_from_test': False})

parents, outside_direct = [], []
registered = {cid for t in P['tests'] for cid in t['missing_registered_producer']['registered_commitment_ids']}
for question in scope['questions']:
    full = resolve(question['full_question_ref'])
    canonical = json.dumps(full, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode() + b'\n'
    check(full['commitment_id'] == question['commitment_id'] and hashlib.sha256(canonical).hexdigest() == question['full_question_canonical_sha256'], 'full question hash:' + question['commitment_id'])
    index, previous = next((i, p) for i, p in enumerate(D['parents']['parents']) if p['commitment_id'] == question['commitment_id'])
    indices = previous['all_binding_indices']
    lane_set = {C['rows'][i]['lane'] for i in indices}
    check(len(lane_set) == 1, 'single parent primary owner:' + question['commitment_id'])
    row = {'commitment_id': question['commitment_id'], 'primary_owner': next(iter(lane_set)),
        'original_question': question['question'], 'original_completion_test': question['completion_test'],
        'full_original_question_ref': question['full_question_ref'], 'full_question_canonical_sha256': question['full_question_canonical_sha256'],
        'binding_count': len(indices), 'binding_row_intervals_inclusive': intervals(indices),
        'watched_current_test_ordinals': previous['reviewed_changed_candidate_ordinals'], 'qualified396_parent_argument_ref': ref('parents', '/parents/' + str(index)),
        'current_selected_boundary_refs': previous['current_selected_boundary_refs'],
        'directly_registered_by_74_tests': question['commitment_id'] in registered,
        'required_substantive_pass': 'Investigate the full original question and every pending binding using changed current producers; a blocked pass needs the exact missing input and registered producer. Prior396 arguments and this inventory do not count.',
        'current_pass_required': True, 'inventory_is_substantive_attempt': False, 'status': 'pending'}
    parents.append(row)
    if not row['directly_registered_by_74_tests']:
        outside_direct.append(dict(row, precise_current_input_and_missing_comparison=previous['receiver_local_argument']))
check(sum(p['binding_count'] for p in parents) == 2290, 'all parent bindings covered')
for index, addon_pin in enumerate(scope['question_addenda']):
    checked_pin(addon_pin)
    addon = load(addon_pin['path'])
    check(addon['prior_addenda'] == scope['question_addenda'][:index] and addon['root_adjudicated'] and addon['automatic_promotions'] == 0, 'append-only current question annotation:' + str(index))
    check([q['commitment_id'] for q in addon['rows']] == [q['commitment_id'] for q in scope['questions']], 'all63 annotation identities:' + str(index))

# Explicit bounded ownership choices for cross-lane current questions, all advisory.
cross_owners = {
    'weighted-translation-closed-domain': 'analytic', 'graded95-mixed-weights-versus-pure-target': 'geometry',
    'cm15-invariant-lift-after-K1': 'geometry', 'work2-released-chamber-and-multiphase': 'integral-history',
    'native-two-bit-information-capacity': 'analytic', 'witt-derived-and-completion-memory': 'analytic',
    'fine-quotient-to-open-cube': 'root-cantor', 'actual-finite-matrix-to-infinite-AF': 'root-cantor',
    'source-search-unicode-and-ranking': 'integral-history', 'positive-heat-family-after800boxes': 'analytic',
    'metric-choice-and-actual-higher-attachments': 'integral-history',
}
discoveries = []
for index, q in enumerate(D['discoveries']['questions']):
    consumers = sorted(t['ordinal'] for t in P['tests'] if any(a['id'] == q['id'] for a in t.get('additional_discovery_questions', [])))
    check(consumers == sorted(q['tests']), 'current discovery exact consumer set:' + q['id'])
    consumer_lanes = sorted({to[n] for n in consumers})
    lane = consumer_lanes[0] if len(consumer_lanes) == 1 else cross_owners[q['id']]
    check(lane in consumer_lanes, 'discovery owner is current consumer:' + q['id'])
    discoveries.append({'id': q['id'], 'primary_owner': lane, 'consumer_test_ordinals': consumers, 'consumer_lanes': consumer_lanes,
        'co_consumer_lanes': sorted(set(consumer_lanes) - {lane}), 'registered_parents': q['parents'],
        'next_exact_test': q['next_exact_test'], 'full_record_ref': ref('discoveries', '/questions/' + str(index)),
        'current_qualified_consumer_operands': q['current_qualified_consumer_operands'],
        'ownership_basis': 'Sole consumer lane' if len(consumer_lanes) == 1 else 'Explicit current receiver-mechanism routing; cross-lane consumers retained separately.',
        'status': 'pending', 'independent_execution_credit': 0})
check(len(discoveries) == 26, 'all26 current discoveries')
inherited_owner = {'actual-interleaved-AF-checker-and-original-core': 'root-cantor', 'rees-haar-extension-full-nearby-cycles': 'geometry',
    'original-secondary-period-relative-carrier': 'integral-history', 'ordered-AF-shifted-geometric-Mellin-service': 'root-cantor'}
inherited_rows = []
portfolio_pairs = {(a['discovery_id'], t['ordinal']) for t in P['tests'] for a in t.get('inherited_discovery_consumer_followups', [])}
for index, item in enumerate(D['inherited_consumers']['rows']):
    sid, n = item['discovery_id'], item['consumer_test_ordinal']
    inherited_rows.append({'discovery_id': sid, 'consumer_test_ordinal': n, 'primary_owner': inherited_owner[sid], 'consumer_owner': to[n],
        'full_current_consumer_ref': ref('inherited_consumers', '/rows/' + str(index)), 'next_exact_test': item['next_exact_test'],
        'receiver_specific_guards': item['receiver_specific_guards'], 'remaining_consumer_operand': item['remaining_consumer_operand'],
        'status': 'pending', 'independent_execution_credit': 0})
check(len(inherited_rows) == len(portfolio_pairs) == 77 and {(r['discovery_id'], r['consumer_test_ordinal']) for r in inherited_rows} == portfolio_pairs, 'exact77 inherited discovery consumer pairs')

counts = {'parents': 63, 'facets': 556, 'active_bindings': 2290, 'literal_clauses': 3311, 'historical_contexts': 5307,
    'active_contexts': 5213, 'completed_inputs': 94, 'tests': 74, 'literal_sources': 46, 'supplemental_sources': 23,
    'current_discoveries': 26, 'inherited_discovery_consumer_pairs': 77, 'parents_without_direct_tests': len(outside_direct)}
common = {'root_adjudicated': False, 'root_adoption_required': True, 'automatic_promotions': 0, 'authority': 'advisory-only'}
inputs = {key: pin(path) for key, path in PATHS.items()}
write('discovery-consumers-v1.json', dict(common, schema='Theory397AdvisoryDiscoveryConsumerRouting-v1', inputs=inputs,
    discoveries=discoveries, inherited_consumer_pairs=inherited_rows, inherited_discovery_primary_owners=inherited_owner,
    association_is_not_execution=True, mathematical_or_paper_execution_credit=0))
write('source-obligations-v1.json', dict(common, schema='Theory397AdvisorySourceObligations-v1', inputs=inputs,
    literal_source_actions=source_rows, additional_sources=supplement_rows, new_paper_reads=0, implementation_effort_credited=0,
    source13_primary_owner='integral-history', source23_primary_owner='integral-history',
    source13_rule='Integral-history owns literal source13; analytic owns the new insertion supplement and retains the actual Ainf/Roos consumer guards. These are different obligations.',
    source23_rule='Integral-history owns literal source23; root trajectory evaluation remains a separately guarded co-consumer with no duplicated effort credit.',
    original_source_versions_and_later_supplements_not_merged=True))
write('routing-inventory-v1.json', dict(common, schema='Theory397AdvisoryOpeningRoutingInventory-v1', inputs=inputs, lanes=lanes,
    tests=test_rows, parents=parents, parents_not_directly_registered_by_tests=outside_direct, current_counts=counts,
    historical_scope_counts=scope['counts'], count_precedence='Captured current396 role maps and portfolio govern; the immutable scope top-level20 supplements describes the inherited opening metadata.',
    binding_index_semantics='Zero-based pinned current coverage rows; intervals inclusive. Exact pair, original predicates/guards and all contexts remain in verified current input references.',
    original_scope_and_evidence_mutated=False, research_completed_by_inventory=False, new_source_reading_performed=False, mirror_content_read=False))
routing = dict(common, schema='Theory397OpeningRoutingAdvisory-v1', campaign=397, baseline_commit=BASELINE,
    historical_ownership=inputs['routing'], complete_scope=inputs['scope'], selected_records=inputs['selected'], local_debt_lifecycle=inputs['lifecycle'],
    portfolio=inputs['portfolio'], literal_and_supplemental_sources=inputs['sources'], current_coverage=inputs['coverage'], current_root_roles=inputs['input_versions'],
    expected_counts=dict(tests=74, literal_sources=46, supplemental_sources=23, bindings=2290), complete_counts=counts, lanes=lanes,
    ownership_reassignments=[], newly_assigned_supplements=[{'id': sid, 'primary_owner': owner, 'reason': why} for sid, (owner, why) in new_supplements.items()],
    current_guard_authority=inputs['guard_authority'], continuity_authority=inputs['continuity_authority'],
    reason='Preserve every inherited test, exact binding, literal-source and20 supplemental owner. Route only three appended sources and26 current discovery groups; retain every77 inherited consumer pair and63 original parent passes. Current selected v4 and continuity v2 govern over explicitly historical copies.',
    inventory_is_substantive_research=False)
write('routing-advisory-v1.json', routing)
write('fullrouting-advisory-v1.json', dict(routing, complete_inventory=pin(OUT.relative_to(ROOT) / 'routing-inventory-v1.json'),
    discovery_consumers=pin(OUT.relative_to(ROOT) / 'discovery-consumers-v1.json'), source_obligations=pin(OUT.relative_to(ROOT) / 'source-obligations-v1.json')))
write('current-metadata-review-v1.json', dict(common, schema='Theory397InventoryCurrentMetadataReview-v1', current_receiver_mismatches=[],
    current_title_source='Exact selected-records-input-v4 title retained for each test; no title is used as theorem authority.',
    current_guard_precedence=inputs['guard_authority'], current_continuity_precedence=inputs['continuity_authority'],
    historical_field_cautions=['scope.counts.additional_source_followups=20 is inherited metadata; actual current count23.',
        'reviewed-routing-input-v1.json retains predecessor395 selected-records for ownership provenance only; current mathematics comes from input-versions396 selected v4.',
        'Binding historical_unqualified_primary_argument, inherited_controls and historical_previous_current_guard_view are historical evidence; current qualification references govern.'],
    audit_limit='Structural identity/reference audit only. No fresh mathematical or source-body review was performed.'))
write('validation-v1.json', dict(common, schema='Theory397OpeningInventoryValidation-v1', status='PASS-ADVISORY', counts=counts,
    check_count=len(checks), pin_checks=sum(s.startswith('pin:') for s in checks), verified_document_pins=list(pins.values()),
    all_current_input_roles_resolved=True, all63_full_original_questions_hash_checked=True, all5307_context_occurrences_matched_to_exact_pairs=True,
    all3311_literal_subclauses_bound_to_exact_pairs=True, all74_current_selected_receivers_match=True,
    all_output_full_record_references_resolved=True, ownership_changes=0, checks_are_engineering_inventory_only=True,
    lane_counts={lane: {field: len(item[field]) for field in owners} for lane, item in lanes.items()}))
print(json.dumps({'status': 'PASS-ADVISORY', 'counts': counts, 'checks': len(checks)}))
