#!/usr/bin/env python3
"""Preserve the qualified Theory401 handoff as advisory Theory402 ownership.

This is inventory only. It does not run the opening renderer, execute research,
read source bodies, or edit authority destinations. Exact pairs identify work;
old test ordinals identify scheduling only, never mathematical applicability.
"""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import gzip
import json
import runpy
import sys

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
CACHE, PINS, CHECKS = {}, {}, []
COMMON = dict(root_adjudicated=False, root_adoption_required=True,
              automatic_promotions=0, mathematical_execution_credit=0,
              source_execution_credit=0,
              authority='Advisory structural ownership; no substantive attempt, result, source execution, or closure credit.')


def need(ok, reason):
    if not ok:
        raise AssertionError(reason)
    CHECKS.append(reason)


def pin(path):
    path = str(path)
    if path not in PINS:
        raw = (ROOT / path).read_bytes()
        PINS[path] = dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    return PINS[path]


def read(value):
    path = value if isinstance(value, str) else value['path']
    if not isinstance(value, str):
        need(pin(path) == value, 'exact input pin: ' + path)
    if path not in CACHE:
        raw = (ROOT / path).read_bytes()
        CACHE[path] = json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
    return CACHE[path]


def ref(manifest, pointer):
    return dict(manifest=pin(manifest) if isinstance(manifest, str) else manifest,
                json_pointer=pointer, full_record_preserved=True)


def resolve(value):
    obj = read(value['manifest'])
    for part in value['json_pointer'].lstrip('/').split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        obj = obj[int(part)] if isinstance(obj, list) else obj[part]
    return obj


def write(name, value):
    path = str((OUT / name).relative_to(ROOT))
    raw = (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode()
    stored = gzip.compress(raw, mtime=0) if name.endswith('.gz') else raw
    need(len(stored) < 100_000_000, 'artifact below100MB: ' + name)
    (ROOT / path).write_bytes(stored)
    PINS.pop(path, None)
    CACHE.pop(path, None)
    return pin(path)


def spans(indices):
    result = []
    for i in sorted(set(indices)):
        if result and result[-1][1] + 1 == i:
            result[-1][1] = i
        else:
            result.append([i, i])
    return result


manifest_path = 'campaign-code/theory399-402/engineering/captures-v4/theory402/capture-manifest-v1.json'
M = read(manifest_path)
capref = M['outputs']['campaign-code/theory402/prep/predecessor-capture-v1.json']['preview']
C = read(capref)
I = C['inputs']
P, F, V, H, Q, O, L, CTX = [read(I[k]) for k in (
    'portfolio', 'literal_and_supplemental_sources', 'current_coverage',
    'current_root_roles', 'full_scope', 'operative_binding_view',
    'local_debt_lifecycle', 'historical_contexts')]
BASE = read(C['actual_predecessor_final_verification'])
need(C['campaign'] == M['campaign'] == 402, 'actual Theory402 capture')
need(C['repository_commit'] == M['repository_commit'] == BASE['head'] == BASE['remote_head'] ==
     '700e4ea78f8db963dec19bd3d5621ad00c2d6ed7', 'actual clean pushed Theory401 baseline')
need(BASE['status'] == 'PASS' and BASE['actual_clean_receipt_verified'], 'actual predecessor closure')
need(H['inputs'] == C['predecessor_root_inputs'], 'captured current root role identities')
for value in H['inputs'].values():
    need(pin(value['path']) == value, 'root input bytes: ' + value['path'])
selected_ref = C['predecessor_root_inputs']['selected_records']
SELECTED = read(selected_ref)
need(P['current_root_qualified_records'] == V['current_selected'] == selected_ref,
     'fully qualified selected-v4 receivers')
need(P['source_followups'] == I['literal_and_supplemental_sources'], 'current full source portfolio')
need(len(P['tests']) == len(SELECTED['records']) == 75, 'all75 current tests and records')

qualification = read(I['coverage_count_qualification'])
admission = read(I['coverage_count_qualification_admission'])
need(admission['qualification'] == I['coverage_count_qualification'] and
     qualification['qualified_coverage'] == C['opening_investigation_coverage'], 'count qualification explicitly consumed')
need(qualification['status'] == 'PASS' and qualification['root_adjudicated'] and admission['root_adjudicated'],
     'count interpretation explicitly root admitted')
qualified = read(C['opening_investigation_coverage'])
historical = read(qualification['coverage'])
need(qualified['rows'] == historical['rows'], 'count qualification preserves every mathematical row')
pairs = [(r['commitment_id'], r['facet_id']) for r in V['rows']]
active = set(pairs)
completed = set(map(tuple, O['completed_local_pairs']))
need(len(pairs) == len(active) == 2259 and active == set(map(tuple, O['operative_pairs'])), '2259 exact pending pairs')
need(len(completed) == 125 and not active & completed, '125 completed inputs disjoint from pending')
need(len({p[1] for p in pairs}) == 550 and len(Q['questions']) == 63, '550 facets and63 parents')
contexts = {i for r in V['rows'] for i in r['all_context_indices']}
need(len(CTX['contexts']) == 5307 and len(contexts) == 5131 and 5307 - len(contexts) == 176,
     '5307 contexts partition into5131 pending and176 completed')
need(all(not r['facet_closed'] and not r['broader_parent_closed'] for r in V['rows']), 'pending rows remain open')
need(V['rows'] == [r for r in qualified['rows'] if (r['commitment_id'], r['facet_id']) in active],
     'pending projection preserves full qualified row values')
need(qualification['newly_completed_binding_count'] == V['new_whole_binding_closures'] == 29,
     '29 closures consumed as completed operands')

old_path = 'campaign-code/theory401/root/reviewed-routing-input-v1.json'
OLD = read(old_path)
lanes = deepcopy(OLD['lanes'])
new_source_owners = {
    'james-roynette-yor-0708.3932v2': ('analytic', 'Original-law retained native finite program and certified stochastic/arithmetic error.'),
    'schuett-shioda-2010-elliptic-surfaces': ('geometry', 'Integral section fields, pairings and primitive K3 gluing.'),
    'kedlaya-2001-monsky-washnitzer': ('geometry', 'Actual Cech Frobenius and filtered/derived comparison with distinct complex and3-adic completions.'),
    'fu-herbaut-2007-hyperelliptic-chow': ('geometry', 'Specific rational CM11 norm equality and integral torsion/marking comparison.'),
    'beauville-1986-chow-fourier': ('geometry', 'Codimension-sensitive Fourier/Pontryagin formulas and exceptional cycle producer.'),
    'hesselholt-big-de-rham-witt-notes': ('integral-history', 'Singular W2 one-form Frobenius, coefficient kernel and higher derived Nygaard transitions.'),
    'milne-abelian-varieties': ('integral-history', 'Characteristic3 connected degree27 AS isogeny kernel and polarization as a finite group scheme.'),
    'yao-2609.17303v1-free-group-lsi': ('analytic', 'Complete conditional Gross LSI on LF570 tensor flatT4 and actual Gamma subordination.'),
    'steinberg-yale-notes-unitary-generation': ('geometry', 'Finite SU3 generation in the actual good-prime Weil lattice and retained surface/H1 guards.'),
}
for ident, (lane, basis) in new_source_owners.items():
    need(all(ident not in r['supplemental_source_ids'] for r in lanes.values()), 'new source identity: ' + ident)
    lanes[lane]['supplemental_source_ids'].append(ident)
old_pairs = {tuple(p) for lane in lanes.values() for p in lane['binding_pairs']}
need(len(old_pairs) == 2288 and len(old_pairs - active) == 29 and old_pairs - active <= completed,
     'inherit all exact pair owners minus29 admitted closures')
for lane, row in lanes.items():
    row['binding_pairs'] = [p for p in row['binding_pairs'] if tuple(p) in active]
    indices = [i for i, p in enumerate(pairs) if list(p) in row['binding_pairs']]
    row['binding_count'] = len(indices)
    row['binding_row_intervals_inclusive'] = spans(indices)
    row['historical_ownership_ref'] = ref(old_path, '/lanes/' + lane)
    row['binding_index_semantics'] = 'Exact commitment/facet pair identifies ownership; current array intervals locate pinned rows. Test ordinals schedule work and never imply mathematical applicability.'
    row['primary_role'] = {'integral-history': 'integral_history', 'root-cantor': 'root'}.get(lane, lane)
    row.pop('additional_accepted_scope', None)
owners = {}
for field, universe in [('test_ordinals', set(range(1, 76))), ('literal_source_action_ordinals', set(range(46))),
                        ('supplemental_source_ids', {s['id'] for s in F['additional_source_followups']}), ('binding_pairs', active)]:
    assignments = [(tuple(v) if isinstance(v, list) else v, lane) for lane, row in lanes.items() for v in row[field]]
    owners[field] = dict(assignments)
    need(len(assignments) == len(owners[field]) and set(owners[field]) == universe, 'complete disjoint ownership: ' + field)
testowner = owners['test_ordinals']
OLD_F = read(OLD['literal_and_supplemental_sources'])
need(F['source_actions'] == OLD_F['source_actions'] and F['additional_source_followups'][:29] == OLD_F['additional_source_followups'],
     'all inherited source predicates exact')
need(len(F['source_actions']) == 46 and len(F['additional_source_followups']) == 38 and
     set(F['new_sources_appended']) == set(new_source_owners), '46 literal and38 supplemental sources')

scope_ref = dict(path='campaign-code/theory402/root/mathematical-scope-v1.md', bytes=6345,
                 sha256='8f1c8178613c095fb934da4e395c1b928ba83f10f2d90e51efc4ed8d4a4bd77d')
budget_ref = dict(path='campaign-code/theory402/root/prospective-effort-budget-v1.json', bytes=1597,
                  sha256='8224bf33e23ea183183aaffac9d71739b49b48efa1025e16c37076cedc477ee3')
need(pin(scope_ref['path']) == scope_ref, 'actual supplied root scope pin')
BUDGET = read(budget_ref)
need(BUDGET['campaign'] == 402 and BUDGET['protected_implementation_units'] * 4 >= BUDGET['total_substantive_units'],
     'current prospective budget protects at least25percent')
PTR = read(C['predecessor_pointer'])
need(PTR['current_manual'] == C['current_manual'] and PTR['operational_search'] == C['current_search'], 'actual current search/manual inherited')
for value in [C['current_manual'], C['current_search']]:
    need(pin(value['path']) == value, 'current search bytes: ' + value['path'])
search_inheritance = dict(operative_search=C['current_search'], operative_manual=C['current_manual'],
                         captured_pointer=C['predecessor_pointer'], frozen_complete_scope=I['full_scope'],
                         original_selected_bytes_unchanged=True, historical_snapshots_are_not_current_operational_search=True,
                         future_no_port_records_require_strict_integer_zero=True)

# Preserve the receiver-sensitive repair and all thirty literal overrides.
LR = read(P['complete_receiver_routing'])
family_ref = pin('campaign-code/theory401/continuity-review/literal-family-applicability-v1.json')
FAMILY = read(family_ref)
override_path = 'campaign-code/theory401/continuity-review/literal_clause_overrides_v2.py'
overrides = runpy.run_path(str(ROOT / override_path))['OVERRIDES']
need(len(overrides) == 30, 'all30 exact semantic literal overrides')
literal_by_pair = {(r['commitment_id'], r['facet_id']): (i, r) for i, r in enumerate(LR['rows'])}
need(set(literal_by_pair) == old_pairs and len(literal_by_pair) == 2288, 'semantic repair covers full opening pair identity')
runtime_refs = P['recurrent_search_and_trajectory_literal_obligations']
runtime_pairs = {(r['commitment_id'], r['facet_id']) for r in map(resolve, runtime_refs)}
need(len(runtime_refs) == len(runtime_pairs) == 20 and runtime_pairs <= active, 'all20 root runtime obligations pending')
semantic_rows = []
for pair in pairs:
    i, row = literal_by_pair[pair]
    need(all(resolve(a)['id'] in row['family_ids'] for a in row['family_arguments']), 'exact family references: ' + str(pair))
    need((not row['current_changed_producer_test_ordinals']) == (pair in runtime_pairs), 'only runtime obligations have no mathematical producer: ' + str(pair))
    semantic_rows.append(dict(commitment_id=pair[0], facet_id=pair[1], historical_primary_owner=owners['binding_pairs'][pair],
        execution_owner='root-runtime' if pair in runtime_pairs else owners['binding_pairs'][pair],
        current_array_index=len(semantic_rows), full_semantic_literal_row=ref(P['complete_receiver_routing'], '/rows/' + str(i)),
        family_ids=row['family_ids'], family_arguments=row['family_arguments'],
        semantic_consumer_test_ordinals=row['current_changed_producer_test_ordinals'],
        semantic_consumer_lanes=sorted({testowner[n] for n in row['current_changed_producer_test_ordinals']}),
        completed_literal_clauses=row['completed_literal_clauses'], literal_variant_adjudication=row['literal_variant_adjudication'],
        completed_predicates_are_inputs_not_missing=True, ordinal_bucket_is_not_mathematical_routing=True))
semantic_ref = write('semantic-ownership-v1.json.gz', dict(COMMON, schema='Theory402SemanticLiteralOwnership-v1',
    rows=semantic_rows, family_applicability=family_ref, full_receiver_routing=P['complete_receiver_routing'],
    exact_literal_overrides=[dict(facet_inventory_index=k[0], literal_variant_index=k[1], **v) for k, v in sorted(overrides.items())],
    literal_override_implementation=pin(override_path), manual_family_implementation=FAMILY['manual_routes'],
    completed_binding_rows=[ref(P['complete_receiver_routing'], '/rows/' + str(literal_by_pair[p][0])) for p in sorted(old_pairs - active)],
    runtime_obligations=[r for r in semantic_rows if r['execution_owner'] == 'root-runtime'],
    runtime_owner='root-runtime', runtime_mathematical_test_matches=[], ordinal_only_routing_reused=False))

source_addenda = F['current_source_addenda']
A = read(source_addenda)
source_rows, source_pairs = [], []
for kind, items, field, array in [('literal', F['source_actions'], 'literal_source_action_ordinals', 'source_actions'),
                                 ('supplemental', F['additional_source_followups'], 'supplemental_source_ids', 'additional_source_followups')]:
    for i, source in enumerate(items):
        ident = source['source_action_ordinal'] if kind == 'literal' else source['id']
        primary = owners[field][ident]
        testfield = 'source_action_ordinals' if kind == 'literal' else 'new_source_co_consumers'
        declared = set(source['candidate_successor_test_ordinals'])
        testdeclared = {t['ordinal'] for t in P['tests'] if ident in t[testfield]}
        consumers = declared | testdeclared
        addarray = 'rows' if kind == 'literal' else 'supplemental_source_actions'
        need(A[addarray][i]['source_action_ordinal' if kind == 'literal' else 'id'] == ident, 'source addendum identity: ' + str(ident))
        row = dict(kind=kind, id=ident, primary_owner=primary, current_test_ordinals=sorted(consumers),
                   consumer_lanes=sorted({testowner[n] for n in consumers}),
                   co_consumer_lanes=sorted({testowner[n] for n in consumers} - {primary}),
                   full_source_obligation_ref=ref(I['literal_and_supplemental_sources'], '/' + array + '/' + str(i)),
                   current_source_addendum_ref=ref(source_addenda, '/' + addarray + '/' + str(i)),
                   source_declared_consumers=sorted(declared), additional_test_declared_consumers=sorted(testdeclared - declared))
        if ident == 'insertion-tower-2609.36089v1':
            row['additional_guard_consumer_lanes'] = ['integral-history']
        if ident in new_source_owners:
            row['new_source_owner_basis'] = new_source_owners[ident][1]
        source_rows.append(row)
        for n in sorted(consumers):
            source_pairs.append(dict(kind=kind, source_id=ident, consumer_test_ordinal=n, source_primary_owner=primary,
                consumer_owner=testowner[n], current_test=ref(I['portfolio'], '/tests/' + str(n - 1)),
                current_source_application=row['current_source_addendum_ref'], original_source_obligation=row['full_source_obligation_ref'],
                association_origins=(['source-candidate-list'] if n in declared else []) + (['test-source-association'] if n in testdeclared else [])))
source_keys = {(r['kind'], r['source_id'], r['consumer_test_ordinal']) for r in source_pairs}
old_source_inventory = read(OLD['source_obligations'])
old_source_keys = {(r['kind'], r['source_id'], r['consumer_test_ordinal']) for r in old_source_inventory['consumer_pairs']}
need(len(source_keys) == len(source_pairs) and old_source_keys <= source_keys, 'all source associations unique and inherited pairs retained')
source_ref = write('source-obligations-v1.json', dict(COMMON, schema='Theory402SourceRoutingInventory-v1',
    literal_source_actions=source_rows[:46], additional_sources=source_rows[46:], consumer_pairs=source_pairs,
    counts=dict(literal=46, supplemental=38, total=84, consumer_pairs=len(source_pairs)),
    original_and_current_source_predicates_retained=True, source_bodies_read=0))

N = read(P['new_discovery_handoff'])
INH = read(P['inherited_discovery_complete_consumers'])
inherited = {(r['discovery_id'], r['consumer_test_ordinal']) for r in INH['rows']}
old_discoveries = read(OLD['discovery_consumers'])
old_coordination = {r['id']: r['primary_owner'] for r in old_discoveries['discoveries']}
discovery_rows, discovery_pairs = [], []
role_owner = {'new-analytic': 'analytic', 'new-integral-history': 'integral-history', 'new-geometry': 'geometry',
              'new-analytic-review': 'analytic', 'new-integral-review': 'integral-history', 'new-geometry-review': 'geometry'}
for qi, q in enumerate(N['questions']):
    operands = [resolve(value) for value in q['current_qualified_consumer_operands']]
    consumers = {o['ordinal'] for o in operands}
    need(len(consumers) == len(operands) and consumers == set(q['tests']) and q['mandatory_successor_consumers'], 'exact discovery consumers: ' + q['id'])
    need(consumers == {t['ordinal'] for t in P['tests'] if any(a['id'] == q['id'] for a in t['additional_discovery_questions'])},
         'complete portfolio discovery consumers: ' + q['id'])
    primary = old_coordination.get(q['id'], role_owner.get(q['origin'], 'root-cantor'))
    basis = 'Exact inherited coordination owner.' if q['id'] in old_coordination else (
        'Recorded producer/review lane coordinates; exact test owners execute every consumer.' if q['origin'] in role_owner else
        'Root coordinates cross-role, runtime or reopening discovery; mathematical consumers remain exact receiver-test owners.')
    question_ref = ref(P['new_discovery_handoff'], '/questions/' + str(qi))
    discovery_rows.append(dict(id=q['id'], primary_owner=primary, origin=q['origin'], coordination_basis=basis,
        consumer_test_ordinals=sorted(consumers), consumer_lanes=sorted({testowner[n] for n in consumers}),
        co_consumer_lanes=sorted({testowner[n] for n in consumers} - {primary}),
        full_current_question_ref=question_ref, full_current_qualification_refs=q['current_qualified_consumer_operands']))
    for j, operand in enumerate(operands):
        n = operand['ordinal']
        need(operand['current_selected_record']['manifest'] == selected_ref and operand['record_id'] == SELECTED['records'][n - 1]['id'],
             'current discovery operand identity: ' + q['id'] + ':' + str(n))
        need(operand['actual_receiver'] == SELECTED['records'][n - 1]['actual_receiver'] and operand['guards'] == SELECTED['records'][n - 1]['guards'],
             'current discovery receiver and guards: ' + q['id'] + ':' + str(n))
        need(str(n) in q['declared_primary_next_questions_by_consumer'], 'exact discovery next question: ' + q['id'] + ':' + str(n))
        discovery_pairs.append(dict(discovery_id=q['id'], consumer_test_ordinal=n, primary_owner=testowner[n], coordination_owner=primary,
            inherited_pair=(q['id'], n) in inherited, current_qualified_operand_ref=q['current_qualified_consumer_operands'][j],
            exact_consumer_next_questions_ref=ref(P['new_discovery_handoff'], '/questions/' + str(qi) + '/declared_primary_next_questions_by_consumer/' + str(n)),
            full_discovery_question_ref=question_ref))
discovery_keys = {(r['discovery_id'], r['consumer_test_ordinal']) for r in discovery_pairs}
need(len(discovery_rows) == 260 and len(discovery_pairs) == len(discovery_keys) == 1357, '260 groups and1357 discovery pairs')
need(len(inherited) == 968 and inherited <= discovery_keys, 'all968 inherited discovery pairs retained')
need(inherited == {(q['discovery_id'], t['ordinal']) for t in P['tests'] for q in t['inherited_discovery_consumer_followups']},
     'complete inherited discovery portfolio association')
discovery_ref = write('discovery-consumers-v1.json.gz', dict(COMMON, schema='Theory402DiscoveryConsumerOwnership-v1',
    discoveries=discovery_rows, consumer_pairs=discovery_pairs, inherited_pair_count=968, new401_pair_count=389,
    union_pair_count=1357, inherited_consumer_pairs_are_subset=True, association_is_not_execution=True,
    inputs=dict(full_handoff=P['new_discovery_handoff'], inherited_subset=P['inherited_discovery_complete_consumers'])))

registered = {cid for t in P['tests'] for cid in t['missing_registered_producer']['registered_commitment_ids']}
parent_rows = []
for i, q in enumerate(Q['questions']):
    positions = [j for j, pair in enumerate(pairs) if pair[0] == q['commitment_id']]
    primary = {owners['binding_pairs'][pairs[j]] for j in positions}
    need(len(primary) == 1, 'exact parent coordination: ' + q['commitment_id'])
    parent_rows.append(dict(commitment_id=q['commitment_id'], primary_owner=next(iter(primary)), pending_binding_count=len(positions),
        binding_row_intervals_inclusive=spans(positions), full_original_question_ref=q['full_question_ref'],
        original_completion_test=q['completion_test'], current_parent_ref=ref(I['full_scope'], '/questions/' + str(i)),
        directly_registered_by_tests=q['commitment_id'] in registered, status='pending', inventory_is_substantive_attempt=False))
test_rows = []
for i, (test, record) in enumerate(zip(P['tests'], SELECTED['records'], strict=True)):
    n = i + 1
    need(test['ordinal'] == record['ordinal'] == n and record['id'] in test['consumes_record_ids'], 'test identity: ' + str(n))
    need(test['actual_receiver'] == record['actual_receiver'] and test['current_qualified_guards'] == record['guards'] and
         test['next_exact_test'] == record['next_exact_test'] and test['current_exact_residuals'] == [record['remaining_operand']],
         'exact current literal receiver guards residual and next question: ' + str(n))
    test_rows.append(dict(ordinal=n, id=test['id'], primary_owner=testowner[n], full_test_ref=ref(I['portfolio'], '/tests/' + str(i)),
        current_selected_record=ref(selected_ref, '/records/' + str(i)), actual_receiver=test['actual_receiver'],
        next_exact_test=test['next_exact_test'], current_guards=test['current_qualified_guards'], current_exact_residuals=test['current_exact_residuals'],
        receiver_sensitive_family_assignments=test['receiver_sensitive_family_assignments'],
        complete_literal_binding_obligations_ref=ref(I['portfolio'], '/tests/' + str(i) + '/complete_literal_binding_obligations'),
        original_clause_ref=test['full_inherited_question_and_guards_ref'], current_qualification_refs=test['required_current_qualification_refs'],
        completed_results_are_inputs=True, historical_ordinal_mapping_is_not_ontology=True))

counts = dict(parents=63, facets=550, active_bindings=2259, completed_inputs=125, historical_contexts=5307,
    active_contexts=5131, completed_contexts=176, new_whole_binding_closures=29, tests=75, current_clauses=75,
    literal_sources=46, supplemental_sources=38, source_consumer_mappings=len(source_pairs), discovery_groups=260,
    discovery_consumer_pairs=1357, inherited_discovery_consumer_pairs_subset=968, new401_discovery_consumer_pairs=389,
    runtime_obligations=20, literal_overrides=30, parents_without_direct_tests=sum(not r['directly_registered_by_tests'] for r in parent_rows))
discussion_ref = write('postclosure-discussion-map-v1.json', dict(COMMON, schema='Theory402PreservedDiscussionReferences-v1',
    historical_discussion_map=OLD['postclosure_discussion'], all_current_discussion_consumers=discovery_ref,
    complete_current_scope=I['full_scope'], complete_current_portfolio=I['portfolio'], current_scope=scope_ref,
    historical_prose_is_not_current_missing_producer=True, current_qualified_guards=selected_ref,
    no_new_discussion_candidates_invented=True))
inventory_ref = write('routing-inventory-v1.json', dict(COMMON, schema='Theory402CompleteOpeningInventory-v1', current_counts=counts,
    tests=test_rows, parents=parent_rows, parents_not_directly_registered_by_tests=[r for r in parent_rows if not r['directly_registered_by_tests']],
    complete75_clause_consumption=ref(I['portfolio'], '/complete_consumption_mapping'),
    full_inherited75_clause_consumption=ref(I['portfolio'], '/complete_inherited75_clause_consumption'),
    historical_contexts=I['historical_contexts'], current_coverage=I['current_coverage'], full_predecessor_investigation_coverage=C['opening_investigation_coverage'],
    completed_inputs=I['local_debt_lifecycle'], completed_pair_identities=sorted(map(list, completed)),
    all_source_obligations=source_ref, all_discovery_consumers=discovery_ref, semantic_literal_ownership=semantic_ref,
    root_runtime_obligations=runtime_refs, root_runtime_owner='root-runtime', root_runtime_mathematical_test_matches=[],
    count_semantics_qualification=I['coverage_count_qualification'], count_qualification_admission=I['coverage_count_qualification_admission'],
    historical_discussion=discussion_ref, search_inheritance=search_inheritance, current_root_scope=scope_ref, prospective_effort_budget=budget_ref,
    fresh_blind_gate='Fresh blind seal and root adjudication required before renderer execution or literature intake.', mirror_content_read=False))
for lane, row in lanes.items():
    row['additional_accepted_scope'] = dict(complete_inventory=inventory_ref, discovery_consumer_ownership=discovery_ref,
        source_co_consumers=source_ref, semantic_literal_ownership=semantic_ref, postclosure_discussion=discussion_ref,
        mandatory_current_discovery_pairs=[dict(discovery_id=r['discovery_id'], consumer_test_ordinal=r['consumer_test_ordinal']) for r in discovery_pairs if r['primary_owner'] == lane],
        completed_inputs_are_not_missing=True, ordinal_only_mathematical_routing_forbidden=True,
        root_runtime_obligations=runtime_refs if lane == 'root-cantor' else [], runtime_execution_owner='root-runtime',
        no_completion_or_execution_inferred=True)
routing = dict(COMMON, schema='Theory402CompleteOpeningRoutingCandidate-v1', campaign=402, baseline_commit=C['repository_commit'],
    reason='Preserve all75 current literal tests and exact pair ownership minus29 admitted closures; consume selected-v4, count qualifications, receiver-sensitive semantic families and30 literal overrides. Carry46 literal plus38 supplemental sources, all260 discovery groups/1357 consumer pairs, and20 separately owned root runtime obligations. Completed predicates remain inputs. Root adoption and fresh substantive work remain required.',
    lanes=lanes, expected_counts=dict(tests=75, literal_sources=46, supplemental_sources=38, bindings=2259), complete_counts=counts,
    complete_inventory=inventory_ref, discovery_consumers=discovery_ref, source_obligations=source_ref, postclosure_discussion=discussion_ref,
    semantic_literal_ownership=semantic_ref, root_runtime_obligations=runtime_refs, runtime_execution_owner='root-runtime',
    historical_ownership=pin(old_path), complete_scope=I['full_scope'], portfolio=I['portfolio'],
    literal_and_supplemental_sources=I['literal_and_supplemental_sources'], current_coverage=I['current_coverage'], current_root_roles=I['current_root_roles'],
    selected_records=selected_ref, local_debt_lifecycle=I['local_debt_lifecycle'], continuity_authority=P['root_continuity_decision'],
    current_guard_authority=V['current_qualification'], current_root_scope=scope_ref, prospective_effort_budget=budget_ref,
    count_semantics_qualification=I['coverage_count_qualification'], count_qualification_admission=I['coverage_count_qualification_admission'],
    search_inheritance=search_inheritance, newly_assigned_supplements=[dict(id=k, owner=v[0], mechanism=v[1]) for k, v in new_source_owners.items()],
    ownership_reassignments=[], completed_pairs_omitted=sorted(map(list, old_pairs-active)),
    completed_pairs_omitted_from_pending_only=True, completed_predicates_preserved_as_inputs=True, inventory_is_substantive_research=False)
routing_ref = write('routing-candidate-v1.json', routing)
owner_refs = []
lane_counts = {}
for lane, row in lanes.items():
    lane_counts[lane] = dict(tests=len(row['test_ordinals']), bindings=len(row['binding_pairs']),
        literal_sources=len(row['literal_source_action_ordinals']), supplemental_sources=len(row['supplemental_source_ids']),
        source_consumers=sum(r['consumer_owner'] == lane for r in source_pairs), discovery_consumers=sum(r['primary_owner'] == lane for r in discovery_pairs))
    owner_refs.append(write('owner-' + lane + '-v1.json', dict(COMMON, schema='Theory402CompactOwnerManifest-v1', lane=lane,
        primary_role=row['primary_role'], test_ordinals=row['test_ordinals'], tests=[r for r in test_rows if r['primary_owner'] == lane],
        binding_pairs=row['binding_pairs'], binding_row_intervals_inclusive=row['binding_row_intervals_inclusive'],
        literal_source_action_ordinals=row['literal_source_action_ordinals'], supplemental_source_ids=row['supplemental_source_ids'],
        complete_inventory=inventory_ref, semantic_literal_ownership=semantic_ref, all_full_source_obligations=source_ref,
        all_discovery_consumers=discovery_ref, source_consumer_selection=dict(field='consumer_owner', equals=lane),
        discovery_consumer_selection=dict(field='primary_owner', equals=lane), current_scope=scope_ref, prospective_effort_budget=budget_ref,
        root_runtime_obligations=runtime_refs if lane == 'root-cantor' else [], runtime_execution_owner='root-runtime',
        execution_rule='Consume exact literal/family/override rows and completed inputs. Every pending pair, source and discovery consumer needs a substantive receiver-local pass. A lane owns scheduling, never an inferred mathematical adjacency.')))

renderer_ref = pin('campaign-code/theory399-402/engineering/prepare_opening_v4.py')
validation_ref = write('validation-v1.json', dict(COMMON, schema='Theory402OpeningInventoryValidation-v1', status='PASS-ADVISORY-STRUCTURAL',
    checks=sorted(set(CHECKS)), counts=counts, lane_counts=lane_counts, captured_manifest=pin(manifest_path), captured_predecessor=capref,
    intended_renderer=renderer_ref, renderer_executed=False, renderer_deferred_until_fresh_blind_seal_and_root_adjudication=True,
    no_source_bodies_read=True, only_owned_directory_written=True))
artifacts = [pin(str(Path(__file__).relative_to(ROOT))), source_ref, discovery_ref, semantic_ref, discussion_ref,
             inventory_ref, routing_ref, validation_ref] + owner_refs
advisory_ref = write('advisory-packet-v1.json', dict(COMMON, schema='Theory402OpeningOwnershipAdvisory-v1', status='PASS-ADVISORY-SEALED',
    candidate=routing_ref, counts=counts, lane_counts=lane_counts, artifacts=artifacts, ownership_reassignments=0,
    completed_pairs_removed_from_pending=29, renderer_executed=False,
    findings=['Exact captured successor/count/selected-v4 pins consumed.',
              'Current semantic families and30 literal overrides preserved with every original predicate; old ordinal buckets are not mathematical routing.',
              'All source and discovery consumers retained; nine new source owners assigned by recorded mechanism.',
              'Twenty runtime obligations are explicitly root-owned and have no invented mathematical test matches.',
              'Renderer execution awaits the fresh blind seal and root adjudication. Inventory earns zero research and source-execution credit.']))
write('seal-v1.json', dict(COMMON, schema='Theory402OpeningOwnershipSeal-v1', files=artifacts + [advisory_ref],
    only_owned_directory_written=True, git_operations=False))
print(json.dumps(dict(status='PASS-ADVISORY-SEALED', counts=counts, lanes=lane_counts, renderer_executed=False), sort_keys=True))
