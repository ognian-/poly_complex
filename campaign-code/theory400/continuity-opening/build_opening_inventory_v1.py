#!/usr/bin/env python3
"""Structural Theory400 handoff, using captured current inputs without executing research."""
from pathlib import Path
from copy import deepcopy
from collections import Counter
import argparse
import gzip
import hashlib
import importlib.util
import json
import sys

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
CACHE, PINS, CHECKS = {}, {}, []
COMMON = dict(root_adjudicated=False, root_adoption_required=True, automatic_promotions=0,
              authority='Advisory structural routing. No mathematics, source implementation, substantive attempt or closure credit.')


def need(ok, label):
    if not ok:
        raise AssertionError(label)
    CHECKS.append(label)


def pin(path):
    path = str(path)
    if path not in PINS:
        data = (ROOT / path).read_bytes()
        PINS[path] = dict(path=path, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    return PINS[path]


def load(path):
    if path not in CACHE:
        data = (ROOT / path).read_bytes()
        CACHE[path] = json.loads(gzip.decompress(data) if path.endswith('.gz') else data)
    return CACHE[path]


def read(value):
    need(pin(value['path']) == value, 'exact pin: ' + value['path'])
    return load(value['path'])


def ref(path, pointer):
    return dict(manifest=pin(path), json_pointer=pointer, full_record_preserved=True)


def resolve(value):
    obj = read(value['manifest'])
    for part in value['json_pointer'].lstrip('/').split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        obj = obj[int(part)] if isinstance(obj, list) else obj[part]
    return obj


def local(name):
    return str((OUT / name).relative_to(ROOT))


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def write(name, value):
    data = encode(value)
    need(len(data) < 100_000_000, 'stored output below100MB: ' + name)
    (OUT / name).write_bytes(data)
    CACHE.pop(local(name), None)
    PINS.pop(local(name), None)


def spans(values):
    result = []
    for val in sorted(set(values)):
        if result and result[-1][1] + 1 == val:
            result[-1][1] = val
        else:
            result.append([val, val])
    return result


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--capture-manifest', required=True)
parser.add_argument('--renderer', required=True)
args = parser.parse_args()
M = load(args.capture_manifest)
need(M['campaign'] == 400, 'actual Theory400 capture')
capref = M['outputs']['campaign-code/theory400/prep/predecessor-capture-v1.json']['preview']
C = read(capref)
I = C['inputs']
names = ['portfolio', 'literal_and_supplemental_sources', 'current_coverage', 'current_root_roles',
         'full_scope', 'operative_binding_view', 'local_debt_lifecycle', 'historical_contexts']
P, F, V, H, Q, O, L, CTX = [read(I[k]) for k in names]
BASE = read(C['actual_predecessor_final_verification'])
need(C['repository_commit'] == M['repository_commit'] == BASE['head'] == BASE['remote_head'],
     'actual clean pushed Theory399 baseline preserved')
need(BASE['status'] == 'PASS' and BASE['actual_clean_receipt_verified'], 'actual predecessor closure verified')
need(H['inputs'] == C['predecessor_root_inputs'], 'actual captured root role identities')
for value in H['inputs'].values():
    need(pin(value['path']) == value, 'root input bytes: ' + value['path'])
routing_path = 'campaign-code/theory399/root/reviewed-routing-input-v2.json'
OLD = load(routing_path)
selected_ref = C['predecessor_root_inputs']['selected_records']
SELECTED = read(selected_ref)
N = read(P['new_discovery_handoff'])
INH = read(P['inherited_discovery_complete_consumers'])
source_addenda = F['current_source_addenda']
A = read(source_addenda)
need(P['current_root_qualified_records'] == V['current_selected'] == selected_ref, 'current selected v4 qualifications exact')
need(P['source_followups'] == I['literal_and_supplemental_sources'], 'current73source portfolio')
need(len(P['tests']) == len(SELECTED['records']) == 75, 'all75tests and scoped inputs')
pairs = [(row['commitment_id'], row['facet_id']) for row in V['rows']]
active = set(pairs)
completed = set(map(tuple, O['completed_local_pairs']))
need(len(pairs) == len(active) == 2288 and active == set(map(tuple, O['operative_pairs'])), '2288 exact pending identities')
need(len(completed) == 96 and not (completed & active), '96 completed inputs disjoint from pending identities')
need(len({r['facet_id'] for r in V['rows']}) == 555, '555 pending facets')
need(len(Q['questions']) == 63 and len(CTX['contexts']) == 5307, '63parents and5307 historical contexts')
active_contexts = {i for row in V['rows'] for i in row['all_context_indices']}
need(len(active_contexts) == 5211, '5211 active contexts')
need(all(not r['facet_closed'] and not r['broader_parent_closed'] for r in V['rows']), 'all pending predicates retained')
need(V['new_whole_binding_closures'] == L['new_whole_binding_closures'] == 0, 'Theory399 closed no whole binding')
original_coverage = read(C['opening_investigation_coverage'])
need(V['rows'] == original_coverage['rows'] and V['projection_omitted_completed_bindings'] == [],
     'captured operative projection preserves every full original399 row, index and context')
need(I['current_coverage'] == C['successor_coverage_projection'], 'use actual v3 captured coverage projection')
read(C['coverage_codec'])
lanes = deepcopy(OLD['lanes'])
for lane, row in lanes.items():
    lane_pairs = set(map(tuple, row['binding_pairs']))
    positions = [i for i, pair in enumerate(pairs) if pair in lane_pairs]
    row['binding_count'] = len(positions)
    row['binding_row_intervals_inclusive'] = spans(positions)
    row['historical_ownership_ref'] = ref(routing_path, '/lanes/' + lane)
    row['binding_index_semantics'] = 'Exact commitment/facet pair is identity. Intervals locate the captured current array. Historical binding_index and original predicates remain unchanged in the full pinned rows.'
    row['primary_role'] = {'integral-history': 'integral_history', 'root-cantor': 'root'}.get(lane, lane)
owners = {}
for field, universe in [('test_ordinals', set(range(1, 76))), ('literal_source_action_ordinals', set(range(46))),
                        ('supplemental_source_ids', {s['id'] for s in F['additional_source_followups']}), ('binding_pairs', active)]:
    items = [(tuple(value) if isinstance(value, list) else value, lane) for lane, row in lanes.items() for value in row[field]]
    owners[field] = dict(items)
    need(len(items) == len(owners[field]) and set(owners[field]) == universe, 'complete disjoint ownership: ' + field)
    need(all(row[field] == OLD['lanes'][lane][field] for lane, row in lanes.items()), 'exact inherited owner lists: ' + field)
need(len(F['source_actions']) == len(A['rows']) == 46 and len(F['additional_source_followups']) == len(A['supplemental_source_actions']) == 27,
     'all46literal and27supplemental obligations plus current addenda')
OLD_F = read(OLD['literal_and_supplemental_sources'])
need(F['source_actions'] == OLD_F['source_actions'] and F['additional_source_followups'] == OLD_F['additional_source_followups'],
     'all73 original source obligations exactly preserved')
testowner = owners['test_ordinals']

# Search snapshots are document history; the capture explicitly binds the operative v2 deployment.
PTR = read(C['predecessor_pointer'])
QUAL = read(PTR['current_scope_qualification'])
read(PTR['current_search_deployment_repair'])
need(QUAL['frozen_complete_successor'] == I['full_scope'], 'frozen scope identity preserved under search qualification')
need(QUAL['operative_search_configuration'] == C['current_search'] and QUAL['operative_search_manual'] == C['current_manual'],
     'actual captured operative search/manual v2 inherited')
need(not QUAL['mathematical_commitments_changed'] and not QUAL['scope_rewritten'] and QUAL['new_native_ports'] == 0,
     'search qualification changes no commitment or native authority')
for value in [C['current_search'], C['current_manual']]:
    need(pin(value['path']) == value, 'operative search bytes: ' + value['path'])
scope_ref = pin('campaign-code/theory400/root/mathematical-scope-v1.md')
budget_ref = pin('campaign-code/theory400/root/prospective-effort-budget-v1.json')
BUDGET = read(budget_ref)
need(BUDGET['campaign'] == 400 and BUDGET['total_substantive_units'] == 400 and BUDGET['protected_implementation_units'] == 160,
     'current root prospective400/160budget')
search_inheritance = dict(frozen_complete_scope=I['full_scope'], operative_search=C['current_search'], operative_manual=C['current_manual'],
                         captured_pointer=C['predecessor_pointer'], explicit_scope_qualification=PTR['current_scope_qualification'],
                         admitted_search_projection=PTR['current_search_deployment_repair'],
                         mathematical_selected_records=selected_ref, historical_snapshots_are_not_current_operational_search=True,
                         future_no_port_records_require_strict_integer_zero=True, original_selected_bytes_unchanged=True)

source_rows, source_pairs, source_pairset, supplemental_by_id = [], [], set(), {}
for kind, items, field in [('literal', F['source_actions'], 'literal_source_action_ordinals'),
                           ('supplemental', F['additional_source_followups'], 'supplemental_source_ids')]:
    for i, source in enumerate(items):
        ident = source['source_action_ordinal'] if kind == 'literal' else source['id']
        primary = owners[field][ident]
        testfield = 'source_action_ordinals' if kind == 'literal' else 'new_source_co_consumers'
        declared = set(source['candidate_successor_test_ordinals'])
        testdeclared = {t['ordinal'] for t in P['tests'] if ident in t[testfield]}
        consumers = declared | testdeclared
        addendum = A['rows'][i] if kind == 'literal' else A['supplemental_source_actions'][i]
        need(addendum['source_action_ordinal' if kind == 'literal' else 'id'] == ident, 'source current addendum identity: ' + str(ident))
        addendum_ref = ref(source_addenda['path'], ('/rows/' if kind == 'literal' else '/supplemental_source_actions/') + str(i))
        row = dict(kind=kind, id=ident, primary_owner=primary, current_test_ordinals=sorted(consumers),
                   consumer_lanes=sorted({testowner[n] for n in consumers}),
                   co_consumer_lanes=sorted({testowner[n] for n in consumers} - {primary}),
                   full_source_obligation_ref=ref(I['literal_and_supplemental_sources']['path'], ('/source_actions/' if kind == 'literal' else '/additional_source_followups/') + str(i)),
                   current_source_addendum_ref=addendum_ref, source_declared_consumers=sorted(declared),
                   additional_test_declared_consumers=sorted(testdeclared - declared), status='pending-not-executed-by-inventory')
        if ident == 'insertion-tower-2609.36089v1':
            row['additional_guard_consumer_lanes'] = ['integral-history']
        source_rows.append(row)
        if kind == 'supplemental':
            supplemental_by_id[ident] = row
        for n in sorted(consumers):
            key = kind, ident, n
            need(key not in source_pairset, 'unique source consumer: ' + str(key))
            source_pairset.add(key)
            source_pairs.append(dict(kind=kind, source_id=ident, source_primary_owner=primary, consumer_test_ordinal=n,
                                     consumer_owner=testowner[n], current_test=ref(I['portfolio']['path'], '/tests/' + str(n - 1)),
                                     current_selected_record=ref(selected_ref['path'], '/records/' + str(n - 1)),
                                     current_source_application=addendum_ref, original_source_obligation=row['full_source_obligation_ref'],
                                     association_origins=(['source-candidate-list'] if n in declared else []) + (['test-source-association'] if n in testdeclared else []),
                                     status='pending-not-executed-by-inventory'))
need(len(source_pairset) == 204, 'all204 source-consumer mappings')
need({(r['kind'], r['id'], n) for r in source_rows for n in r['additional_test_declared_consumers']} ==
     {('literal', 12, 74), ('literal', 30, 74), ('literal', 34, 74)}, 'three additional literal AF associations preserved')
write('source-obligations-v1.json', dict(COMMON, schema='Theory400SourceRoutingInventory-v1', literal_source_actions=source_rows[:46],
      additional_sources=source_rows[46:], consumer_pairs=source_pairs, counts=dict(literal=46, supplemental=27, total=73, consumer_pairs=204),
      source_bodies_read=0, source_reading_or_implementation_credit=0, original_and_current_source_predicates_retained=True))

discrows, pairrows, pairset = [], [], set()
inherited = {(r['discovery_id'], r['consumer_test_ordinal']) for r in INH['rows']}
origin_owner = {'new-primary-analytic': 'analytic', 'new-primary-geometry': 'geometry', 'new-primary-integral-history': 'integral-history',
                'independent-analytic-review': 'analytic', 'independent-geometry-review': 'geometry',
                'independent-integral-review-of-current-isogeny': 'integral-history', 'blind-independent-surprise-review': 'root-cantor',
                'root-adopted-current-AF-source-review': 'root-cantor', 'root-adopted-independent-root-addendum': 'root-cantor'}
for qi, q in enumerate(N['questions']):
    operands = [resolve(value) for value in q['current_qualified_consumer_operands']]
    consumers = {operand['ordinal'] for operand in operands}
    need(len(consumers) == len(operands) and consumers == set(q['tests']) and q['mandatory_successor_consumers'] is True,
         'discovery exact consumers: ' + q['id'])
    need(consumers == {t['ordinal'] for t in P['tests'] if any(a['id'] == q['id'] for a in t['additional_discovery_questions'])},
         'portfolio complete discovery consumers: ' + q['id'])
    need(not q['whole_parent_closed'], 'discovery preserves broad parent: ' + q['id'])
    consumer_lanes = sorted({testowner[n] for n in consumers})
    if q['origin'] in origin_owner:
        primary = origin_owner[q['origin']]
        basis = 'Coordination follows recorded producer/review role; consumer owners remain their exact test owners.'
    else:
        need(q['origin'] == 'inherited-discovery-complete-current-consumers', 'known discovery origin: ' + q['id'])
        histogram = Counter(testowner[n] for n in consumers)
        primary = min(consumer_lanes, key=lambda lane: (-histogram[lane], min(n for n in consumers if testowner[n] == lane)))
        basis = 'Structural coordination: most declared consumer tests, then earliest declared test. No reassignment of mathematical producer or execution credit.'
    discrows.append(dict(id=q['id'], primary_owner=primary, coordination_basis=basis, origin=q['origin'],
                         consumer_test_ordinals=sorted(consumers), consumer_lanes=consumer_lanes,
                         co_consumer_lanes=sorted(set(consumer_lanes) - {primary}),
                         full_current_question_ref=ref(P['new_discovery_handoff']['path'], '/questions/' + str(qi)),
                         full_current_qualification_refs=q['current_qualified_consumer_operands'], status='pending-not-executed-by-inventory'))
    for j, operand in enumerate(operands):
        n = operand['ordinal']
        key = q['id'], n
        need(key not in pairset, 'unique discovery consumer: ' + str(key))
        pairset.add(key)
        need(operand['current_selected_record']['manifest'] == selected_ref and operand['record_id'] == SELECTED['records'][n - 1]['id'],
             'current qualified operand: ' + str(key))
        need(operand['actual_receiver'] == SELECTED['records'][n - 1]['actual_receiver'], 'current discovery receiver: ' + str(key))
        pairrows.append(dict(discovery_id=q['id'], consumer_test_ordinal=n, primary_owner=testowner[n], coordination_owner=primary,
                             inherited_pair=key in inherited, current_qualified_operand_ref=q['current_qualified_consumer_operands'][j],
                             current_guard_ref=operand['current_guard_ref'],
                             exact_consumer_next_questions_ref=ref(P['new_discovery_handoff']['path'], '/questions/' + str(qi) + '/declared_primary_next_questions_by_consumer/' + str(n)),
                             full_discovery_question_ref=ref(P['new_discovery_handoff']['path'], '/questions/' + str(qi)),
                             status='pending-not-executed-by-inventory'))
        need(str(n) in q['declared_primary_next_questions_by_consumer'], 'perconsumer next questions retained: ' + str(key))
need(len(discrows) == 158 and len(pairset) == 755, '158 discovery groups755 unique consumers')
need(len(inherited) == 548 and inherited <= pairset, '548 inherited consumers form subset;207 new399 consumers retained')
need(inherited == {(q['discovery_id'], t['ordinal']) for t in P['tests'] for q in t['inherited_discovery_consumer_followups']},
     'all548 inherited portfolio consumers preserved')
write('discovery-consumers-v1.json', dict(COMMON, schema='Theory400DiscoveryConsumerOwnership-v1', discoveries=discrows, consumer_pairs=pairrows,
      inherited_consumer_pairs_are_subset=True, inherited_pair_count=548, new399_pair_count=207, union_pair_count=755,
      association_is_not_execution=True, inputs=dict(full_handoff=P['new_discovery_handoff'], inherited_subset=P['inherited_discovery_complete_consumers'])))

registered = {cid for t in P['tests'] for cid in t['missing_registered_producer']['registered_commitment_ids']}
parentrows = []
for i, q in enumerate(Q['questions']):
    positions = [j for j, r in enumerate(V['rows']) if r['commitment_id'] == q['commitment_id']]
    primary = {owners['binding_pairs'][pairs[j]] for j in positions}
    need(len(primary) == 1, 'one exact parent binding owner: ' + q['commitment_id'])
    parentrows.append(dict(commitment_id=q['commitment_id'], primary_owner=next(iter(primary)), pending_binding_count=len(positions),
                           binding_row_intervals_inclusive=spans(positions), full_original_question_ref=q['full_question_ref'],
                           original_completion_test=q['completion_test'], current_parent_ref=ref(I['full_scope']['path'], '/questions/' + str(i)),
                           directly_registered_by_tests=q['commitment_id'] in registered, status='pending',
                           current_substantive_pass_required=True, inventory_is_substantive_attempt=False))
parentowner = {p['commitment_id']: p['primary_owner'] for p in parentrows}
testrows = []
for i, (test, record) in enumerate(zip(P['tests'], SELECTED['records'])):
    n = i + 1
    need(test['ordinal'] == record['ordinal'] == n and record['id'] in test['consumes_record_ids'], 'current test identity: ' + str(n))
    need(test['actual_receiver'] == record['actual_receiver'], 'current test receiver: ' + str(n))
    co = []
    for cid in test['missing_registered_producer']['registered_commitment_ids']:
        need(cid in parentowner, 'test registered parent preserved: ' + cid)
        co.append(dict(lane=parentowner[cid], basis='registered-parent-owner', commitment_id=cid))
    for r in source_pairs:
        if r['consumer_test_ordinal'] == n:
            co.append(dict(lane=r['source_primary_owner'], basis='source-owner', kind=r['kind'], source_id=r['source_id']))
    for r in discrows:
        if n in r['consumer_test_ordinals']:
            co.extend(dict(lane=lane, basis='same-discovery-consumer', discovery_id=r['id']) for lane in r['consumer_lanes'])
            co.append(dict(lane=r['primary_owner'], basis='discovery-coordination', discovery_id=r['id']))
    co = [row for row in co if row['lane'] != testowner[n]]
    testrows.append(dict(ordinal=n, id=test['id'], primary_owner=testowner[n], co_consumer_lanes=sorted({r['lane'] for r in co}),
                         co_consumer_basis=co, full_test_ref=ref(I['portfolio']['path'], '/tests/' + str(i)),
                         current_selected_record=ref(selected_ref['path'], '/records/' + str(i)),
                         actual_receiver=test['actual_receiver'], next_exact_test=test['next_exact_test'],
                         current_guards=test['current_qualified_guards'], current_exact_residuals=test['current_exact_residuals'],
                         source_action_ordinals=test['source_action_ordinals'], supplemental_source_ids=test['new_source_co_consumers'],
                         current_qualification_refs=test['required_current_qualification_refs'], original_clause_ref=test.get('full_inherited_question_and_guards_ref'),
                         status='pending-not-executed-by-inventory'))

# Carry discussion identity and its complete historical record, rebinding current operands.
# Historical guard prose is not asserted as a fresh result or a current missing producer.
HD = read(OLD['postclosure_discussion'])
discussionrows = []
for i, row in enumerate(HD['rows']):
    ns = row['test_ordinals']
    parents = sorted({cid for n in ns for cid in P['tests'][n - 1]['missing_registered_producer']['registered_commitment_ids']})
    discussionrows.append(dict(id=row['id'], primary_owner=row['primary_owner'], test_ordinals=ns,
                               co_consumer_lanes=sorted({testowner[n] for n in ns} - {row['primary_owner']}),
                               historical_full_discussion=ref(OLD['postclosure_discussion']['path'], '/rows/' + str(i)),
                               current_test_refs=[ref(I['portfolio']['path'], '/tests/' + str(n - 1)) for n in ns],
                               current_selected_refs=[ref(selected_ref['path'], '/records/' + str(n - 1)) for n in ns],
                               current_registered_parent_ids=parents,
                               exact_pending_binding_pairs=[list(pair) for pair in pairs if pair[0] in parents],
                               current_guard_authority=selected_ref, current_prospective_scope=scope_ref,
                               historical_prose_is_not_a_current_missing_producer=True, new_parent_required=False,
                               disposition='carry-question-identity-and-current-qualified-operands; no new result'))
prospective = [
    dict(id='t400-prospective-actual-AF-gap-theorem-route', primary_owner='root-cantor', co_consumer_lanes=['analytic'],
         test_ordinals=[74], scope_section='Analytic operators, positive laws and the AF boundary',
         question='Isolate the actual irregular block-zeta sparse leading series and test a precise gap theorem including the remainder domain; continuation or a natural boundary remains a question.'),
    dict(id='t400-prospective-initialized-nested-memory-composition', primary_owner='root-cantor', co_consumer_lanes=['analytic', 'integral-history'],
         test_ordinals=[56, 63, 75], scope_section='Retained memory, Work2 and the marked cable',
         question='Compare direct and iterated initialized elimination for two declared nested partitions, beginning with pair-to-triple if useful; retain hidden initial terms, Gram matrices, literal integral basis, and separate positive-process and microscopic-history obligations.')]
for row in prospective:
    row.update(origin='root400 prospective scope; not inherited discovery metadata or executed evidence', root_scope=scope_ref,
               current_test_refs=[ref(I['portfolio']['path'], '/tests/' + str(n - 1)) for n in row['test_ordinals']],
               new_discovery_group_added=False, mathematical_claim_promoted=False, substantive_credit=0)
write('postclosure-discussion-map-v1.json', dict(COMMON, schema='Theory400DiscussionAndProspectiveQuestionRouting-v1',
      historical_discussions=discussionrows, root_prospective_scope_annotations=prospective,
      historical_discussion_count=len(discussionrows), new_parents_created=0, source_and_research_credit=0))

counts = dict(parents=63, facets=555, active_bindings=2288, completed_inputs=96, historical_contexts=5307, active_contexts=5211,
              tests=75, current_clauses=75, literal_sources=46, supplemental_sources=27, source_consumer_mappings=204,
              discovery_groups=158, discovery_consumer_pairs=755, inherited_discovery_consumer_pairs_subset=548,
              new399_discovery_consumer_pairs=207, parents_without_direct_tests=sum(not r['directly_registered_by_tests'] for r in parentrows))
write('routing-inventory-v1.json', dict(COMMON, schema='Theory400CompleteOpeningInventory-v1', current_counts=counts, tests=testrows, parents=parentrows,
      parents_not_directly_registered_by_tests=[r for r in parentrows if not r['directly_registered_by_tests']],
      complete75_clause_consumption=ref(I['portfolio']['path'], '/complete_consumption_mapping'), historical_contexts=I['historical_contexts'],
      current_coverage=I['current_coverage'], full_predecessor_investigation_coverage=C['opening_investigation_coverage'],
      completed_inputs=I['local_debt_lifecycle'], completed_pair_identities=sorted(map(list, completed)),
      all73_source_obligations=pin(local('source-obligations-v1.json')), all755_discovery_consumers=pin(local('discovery-consumers-v1.json')),
      postclosure_discussion=pin(local('postclosure-discussion-map-v1.json')), search_inheritance=search_inheritance,
      current_root_scope=scope_ref, prospective_effort_budget=budget_ref,
      fresh_blind_gate='A separate fresh blind agent must freeze all four client sentinels before literature consumption; this structural role is not the blind pass.',
      mirror_content_read=False, mathematical_or_source_execution_credit=0))
for lane, row in lanes.items():
    row['additional_accepted_scope'] = dict(complete_inventory=pin(local('routing-inventory-v1.json')),
        discovery_consumer_ownership=pin(local('discovery-consumers-v1.json')), source_co_consumers=pin(local('source-obligations-v1.json')),
        postclosure_discussion=pin(local('postclosure-discussion-map-v1.json')),
        mandatory_current_discovery_pairs=[dict(discovery_id=r['discovery_id'], consumer_test_ordinal=r['consumer_test_ordinal']) for r in pairrows if r['primary_owner'] == lane],
        no_completion_or_execution_inferred=True)
routing = dict(COMMON, schema='Theory400CompleteOpeningRoutingCandidate-v1', campaign=400, baseline_commit=C['repository_commit'],
    reason='Preserve all exact Theory399 owners and original predicates:2288 pending pairs,96 completed inputs,75 qualified tests,73 sources with204 mappings,158 discoveries with755 consumer pairs. The548 inherited discovery pairs are a subset. Use actual v3 coverage and current selectedv4; explicitly inherit operative searchv2 under frozen-scope qualification. Current root400 scope annotations are prospective questions, not new inherited outcomes.',
    lanes=lanes, expected_counts=dict(tests=75, literal_sources=46, supplemental_sources=27, bindings=2288), complete_counts=counts,
    complete_inventory=pin(local('routing-inventory-v1.json')), discovery_consumers=pin(local('discovery-consumers-v1.json')),
    source_obligations=pin(local('source-obligations-v1.json')), postclosure_discussion=pin(local('postclosure-discussion-map-v1.json')),
    historical_ownership=pin(routing_path), complete_scope=I['full_scope'], portfolio=I['portfolio'],
    literal_and_supplemental_sources=I['literal_and_supplemental_sources'], current_coverage=I['current_coverage'], current_root_roles=I['current_root_roles'],
    selected_records=selected_ref, local_debt_lifecycle=I['local_debt_lifecycle'], continuity_authority=P['root_continuity_decision'],
    current_guard_authority=pin('campaign-code/theory399/root/mathematical-adjudication-v4.md'), current_root_scope=scope_ref,
    prospective_effort_budget=budget_ref, search_inheritance=search_inheritance, newly_assigned_supplements=[],
    ownership_reassignments=[], completed_pairs_omitted=[], inventory_is_substantive_research=False)
write('routing-candidate-v1.json', routing)

# Import and call only the pure assignment renderer, never its staging/opening entry point.
sys.path.insert(0, str((ROOT / args.renderer).parent))
spec = importlib.util.spec_from_file_location('t400_opening_renderer', ROOT / args.renderer)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
renderer = module.renderer if hasattr(module, 'renderer') else module
rendered, rendercounts = renderer.assignments(C, routing, P, F, V)
need(rendercounts == routing['expected_counts'], 'actual prepare_opening_v3 renderer accepts advisory candidate')
need(Counter(t['ordinal'] for lane in rendered.values() for t in lane['tests']) == Counter(range(1, 76)), 'renderer retains all75 full tests once')
render_sizes = {}
for lane, assignment in rendered.items():
    need(assignment['tests'] == [t for t in P['tests'] if testowner[t['ordinal']] == lane], 'full test dictionaries unchanged: ' + lane)
    need(assignment['binding_pairs'] == [list(pair) for pair in pairs if owners['binding_pairs'][pair] == lane], 'exact binding projection: ' + lane)
    need(assignment['root_adopted'] is False and assignment['root_adoption_required'] is True, 'renderer remains advisory: ' + lane)
    render_sizes[lane] = len(encode(assignment))
    need(render_sizes[lane] < 1_000_000, 'renderer individual assignment below1MB: ' + lane)

owner_files = []
for lane, row in lanes.items():
    name = 'owner-' + lane + '-v1.json'
    owner_files.append(name)
    effort_role = 'root' if lane == 'root-cantor' else lane
    effort = [r for r in BUDGET['rows'] if r['role'] == effort_role]
    need(len(effort) == 1, 'one current prospective effort row: ' + lane)
    write(name, dict(COMMON, schema='Theory400CompactOwnerManifest-v1', lane=lane, primary_role=row['primary_role'],
        mathematical_scope=scope_ref, test_ordinals=row['test_ordinals'],
        tests=[dict(ordinal=n, id=P['tests'][n - 1]['id'], full_test_ref=ref(I['portfolio']['path'], '/tests/' + str(n - 1)),
                    next_exact_test=P['tests'][n - 1]['next_exact_test']) for n in row['test_ordinals']],
        literal_source_action_ordinals=row['literal_source_action_ordinals'], supplemental_source_ids=row['supplemental_source_ids'],
        all_full_source_obligations=pin(local('source-obligations-v1.json')),
        mandatory_source_consumers=[r for r in source_pairs if r['consumer_owner'] == lane],
        primary_discovery_groups=[r['id'] for r in discrows if r['primary_owner'] == lane],
        mandatory_discovery_consumers=[p for p in pairrows if p['primary_owner'] == lane],
        binding_pairs=row['binding_pairs'], binding_identity_policy=row['binding_index_semantics'],
        complete_pinned_coverage=I['current_coverage'], full_original_scope=I['full_scope'], historical_contexts=I['historical_contexts'],
        completed_inputs=I['local_debt_lifecycle'],
        mandatory_parents_without_direct_test_registration=[p for p in parentrows if p['primary_owner'] == lane and not p['directly_registered_by_tests']],
        postclosure_discussion=pin(local('postclosure-discussion-map-v1.json')), prospective_effort_budget=budget_ref,
        prospective_effort_units=effort[0], protected_effort_credit_from_this_inventory=0,
        search_inheritance=search_inheritance,
        execution_rule='Give every original binding, source-specific question, test and discovery consumer a substantive changed pass. Completed399 local results are operands. A shared construction counts once, with exact receiver/guard comparison at each consumer. Follow changed producers with later passes; retain original completion predicates and unfinished questions.'))
lane_counts = {k: dict(tests=len(v['tests']), bindings=len(v['binding_pairs']), literal_sources=len(v['literal_source_action_ordinals']),
                      supplemental_sources=len(v['supplemental_source_ids']), discovery_consumers=sum(r['primary_owner'] == k for r in pairrows),
                      source_consumers=sum(r['consumer_owner'] == k for r in source_pairs), rendered_bytes=render_sizes[k]) for k, v in rendered.items()}
write('validation-v1.json', dict(COMMON, schema='Theory400OpeningInventoryValidation-v1', status='PASS-ADVISORY', checks=CHECKS.copy(),
      counts=counts, renderer=pin(args.renderer), rendered_lane_counts=lane_counts, captured_manifest=pin(args.capture_manifest),
      captured_predecessor=capref, no_source_bodies_read=True, only_owned_directory_written=True))
files = ['build_opening_inventory_v1.py', 'source-obligations-v1.json', 'discovery-consumers-v1.json', 'postclosure-discussion-map-v1.json',
         'routing-inventory-v1.json', 'routing-candidate-v1.json', 'validation-v1.json'] + owner_files
write('advisory-packet-v1.json', dict(COMMON, schema='Theory400OpeningOwnershipAdvisory-v1', status='PASS-ADVISORY',
      candidate=pin(local('routing-candidate-v1.json')), counts=counts, lane_counts=lane_counts,
      findings=['Every exact pending pair and all73 source obligations retain their inherited primary owners and original predicates.',
                'All158 discovery groups and755 consumer pairs, including548 inherited and207 new399 pairs, have exact consumer owners and current qualified operand/next-question references.',
                'All204 source mappings include the three additional test-declared literal12/30/34 associations to test74.',
                'The actual v3 captured coverage preserves all399 investigation row values. Completed local operands stay completed; no whole binding closed399.',
                'Frozen successor scope identity is preserved with its explicit searchv2 qualification and actual captured current pointers.',
                'Current root400 gap-theorem and nested initialized-memory routes are prospective questions; no inherited discovery counts or historical evidence were invented.',
                'Fresh blind, literature execution, substantive passes and root adoption remain required. This inventory claims zero research or implementation credit.'],
      artifacts=[pin(local(name)) for name in files], ownership_reassignments=0, source_execution_credit=0, mathematical_execution_credit=0))
write('seal-v1.json', dict(COMMON, schema='Theory400OpeningOwnershipSeal-v1', files=[pin(local(name)) for name in files + ['advisory-packet-v1.json']],
      only_owned_directory_written=True, git_operations=False))
print(json.dumps(dict(status='PASS-ADVISORY-SEALED', counts=counts, lanes=lane_counts, checks=len(CHECKS)), sort_keys=True))
