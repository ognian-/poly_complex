#!/usr/bin/env python3
"""Preparation-only exact-reference Theory427 role projections.

This does not open a campaign, admit a claim, append a ledger, or install files.
The current 426 materializer and current 32-record producer lists govern; old
one-record-per-ordinal views are scheduling inputs only. No research credit.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import copy
import json
import sys

sys.dont_write_bytecode = True
OWN = 'campaign-code/theory427/opening/'
DEFAULT_SCOPE = 'planning/after-theory426/scope-v1.json'
DEPS = {
    'campaign-code/theory426/publication-engineering/common_v1.py':
        'd160afcd590aa07cfe04ca8727030585f2123e4d72284f7d80bc248fcde4ce82',
    'campaign-code/theory426/publication-engineering/materialize_successor_v1.py':
        'dffa4af1388103d3b6ac673323a2e4ee3f362edc450d67c64fc8acd87bd238d5',
}
EXPECTED = dict(tests=89, pending_bindings=2272, pending_facets=557,
                historical_contexts=5353, active_contexts=5067,
                completed_contexts=286, discussion_consumers=54,
                current_discoveries=1296, current_discovery_consumer_pairs=7567,
                current_source_identities=207, current_source_consumer_pairs=1581,
                qualifications=846, current_records=32)
ROLE_SIZES = {'root': 6, 'analytic': 25, 'geometry': 26, 'integral-history': 32}


def bootstrap(root):
    for path, digest in DEPS.items():
        if sha256((root / path).read_bytes()).hexdigest() != digest:
            raise ValueError('Changed dependency: ' + path)
    sys.path.insert(0, str(root / 'campaign-code/theory426/publication-engineering'))
    global Store, pin, ref, need, canonical, materialize_tests
    from common_v1 import Store, pin, ref, need, canonical, ROOT
    from materialize_successor_v1 import materialize_tests
    need(ROOT == root, 'Repository root differs from pinned materializer root')


def identity(row):
    return row['commitment_id'], row['facet_id'], row['current_array_index']


def escape(key):
    return str(key).replace('~', '~0').replace('/', '~1')


def inherited_routing(row, store, depth=0):
    need(depth < 64, 'Recursive routing depth/cycle')
    parent = row.get('inherited_full_routing')
    out = inherited_routing(store.resolve(parent), store, depth + 1) if parent else {}
    out.update(copy.deepcopy(row))
    return out


def validate_addenda(store, scope, registry_path):
    """Every supplied addendum is mandatory in every role until root schedules it.

    No question is synthesized and no inherited question is replaced. A separate
    registry lets root append the aggregate425 source audit before actual opening.
    An absent or unadjudicated registry keeps opening requirements blocked.
    """
    pins = copy.deepcopy(scope.get('mandatory_successor_addenda', []))
    registry = None
    complete = False
    if registry_path:
        registry = store.read(registry_path)
        need(registry.get('schema') == 'Theory427MandatoryOpeningAddenda-v1',
             'Unexpected mandatory addenda registry')
        need(registry.get('automatic_promotions') == 0, 'Addendum authority changed')
        pins.extend(copy.deepcopy(registry['mandatory_addenda']))
        complete = (registry.get('root_adjudicated') is True and
                    registry.get('adjudicated_by') == 'root' and
                    registry.get('completeness_adjudicated') is True)
    seen = set()
    for p in pins:
        store.observe(p)
        key = p['path'], p['sha256']
        need(key not in seen, 'Duplicate mandatory addendum')
        seen.add(key)
    return dict(complete_root_registry=complete,
                registry=pin(registry_path) if registry_path else None,
                mandatory_addenda=pins,
                all_addenda_mandatory_in_every_role=True,
                scheduling_does_not_discharge_addenda=True)


def project(root, scope_path, registry_path=None):
    store = Store()
    scope = store.read(scope_path)
    need(scope['campaign'] == 'Theory427' and scope['campaign_opened'] is False,
         'Expected unopened Theory427 successor')
    need(scope['successor_opened'] is False and scope['automatic_promotions'] == 0,
         'Unexpected successor authority')
    for key, expected in EXPECTED.items():
        need(scope['counts'].get(key) == expected, 'Changed scope count: ' + key)
    inputs = scope['complete_current_inputs']
    portfolio_pin = scope['current_execution_test_portfolio']
    need(inputs['portfolio'] == portfolio_pin, 'Portfolio alias mismatch')
    need(scope['current_execution_test_materializer'] == pin(next(
         p for p in DEPS if p.endswith('materialize_successor_v1.py'))),
         'Current materializer changed')
    portfolio = store.checked(portfolio_pin)
    tests = materialize_tests(portfolio, store)
    need(len(tests) == 89 and portfolio['distinct_mathematical_record_count'] == 32,
         'Current test/record multiplicity differs')
    for value in inputs.values():
        for p in value if isinstance(value, list) else [value]:
            store.observe(p)
    loaded = {key: store.checked(inputs[key]) for key in [
        'complete_binding_handoff', 'complete_receiver_routing', 'current_coverage',
        'source_followups', 'source_consumer_probes', 'new_discovery_handoff',
        'mandatory_discussion_consumer_results', 'current_qualifications',
        'current_completed_scoped_operands', 'complete_literal_variants']}
    binding = loaded['complete_binding_handoff']['rows']
    routing = loaded['complete_receiver_routing']['rows']
    coverage = loaded['current_coverage']['rows']
    bind_index = {identity(row): i for i, row in enumerate(binding)}
    route_index = {identity(row): i for i, row in enumerate(routing)}
    need(len(bind_index) == len(route_index) == len(binding) == len(routing) == 2272,
         'Incomplete or duplicated binding/routing inventory')
    need(bind_index.keys() == route_index.keys(), 'Binding/routing identity mismatch')
    need(coverage == binding, 'Current coverage differs from binding supplement')
    need(len({r['facet_id'] for r in binding}) == 557, 'Facet conservation failed')
    need(len(loaded['complete_literal_variants']['rows']) == 601, 'Variant loss')
    context_pin = scope['current_context_projection']['original_complete_context_inventory']
    contexts = store.checked(context_pin)['contexts']
    active_contexts = {n for row in binding for n in row['all_context_indices']}
    need(len(contexts) == 5353 and len(active_contexts) == 5067 and
         len(set(range(5353)) - active_contexts) == 286, 'Context conservation failed')
    need(active_contexts <= set(range(5353)), 'Context index out of range')

    completed_pin = inputs['current_completed_scoped_operands']
    completed = loaded['current_completed_scoped_operands']
    qualification_pin = inputs['current_qualifications']
    qualifications = loaded['current_qualifications']
    need(completed_pin == scope['completed_scoped_operand_metadata'] ==
         qualifications['current_completed_scoped_operands'], 'Completion precedence mismatch')
    need(len(completed['rows']) == 42 and len(qualifications['qualifications']) == 846,
         'Completed operand or qualification loss')
    store.observe(qualifications['current_guard_precedence'])
    need(all(q['current_completion_precedence'] == completed_pin
             for q in qualifications['qualifications']),
         'A current qualification has stale completed-input precedence')
    records_pin = qualifications['current_selection']
    records = store.checked(records_pin)['records']
    need(len(records) == len({r['id'] for r in records}) == 32, 'Expected32 distinct records')
    seen_records = set()
    for t in tests:
        need(t['completed_scoped_operands'] == completed_pin, 'Stale completed operand input')
        handoff = store.resolve(t['current_root_test_handoff'])
        for field in ['ordinal', 'current_statement', 'current_guards',
                      'current_qualified_producers', 'actual_receiver',
                      'remaining_operand', 'next_exact_test']:
            need(t[field] == handoff[field], 'Test/current handoff differs: ' + field)
        need(t['current_guards'] == t['guards'] == t['inherited_guards'],
             'Operative test guards diverge')
        for producer in t['current_qualified_producers']:
            need(producer['manifest'] == records_pin, 'Noncurrent producer list')
            seen_records.add(store.resolve(producer)['id'])
    need(seen_records == {r['id'] for r in records}, 'Current producer coverage loss')

    source_pin = inputs['source_followups']
    sources = loaded['source_followups']
    source_refs = {}
    for key, kind, id_field in [('source_actions', 'literal', 'source_action_ordinal'),
                                ('additional_source_followups', 'supplemental', 'id')]:
        for i, row in enumerate(sources[key]):
            ident = kind, row[id_field]
            need(ident not in source_refs, 'Duplicate source identity')
            source_refs[ident] = ref(source_pin, '/' + key + '/' + str(i))
    source_rows = loaded['source_consumer_probes']['rows']
    source_keys = {(r['source_kind'], r['source_id'], r['consumer_test_ordinal'])
                   for r in source_rows}
    need(len(source_refs) == 207 and len(source_rows) == len(source_keys) == 1581,
         'Source identity/consumer loss')
    need({(r['source_kind'], r['source_id']) for r in source_rows} == source_refs.keys(),
         'Source-to-consumer join differs')
    questions = loaded['new_discovery_handoff']['questions']
    discovery_keys = {(q['id'], n) for q in questions for n in q['tests']}
    need(len(questions) == len({q['id'] for q in questions}) == 1296 and
         len(discovery_keys) == sum(len(q['tests']) for q in questions) == 7567,
         'Discovery identity/consumer loss')
    for q in questions:
        need(set(q['declared_primary_next_questions_by_consumer']) ==
             {str(n) for n in q['tests']}, 'Discovery consumer join differs')
    discussion = loaded['mandatory_discussion_consumer_results']['rows']
    need(len(discussion) == len({(r['persistent_question_id'], r['consumer_test_ordinal'])
                              for r in discussion}) == 54, 'Discussion consumer loss')
    addenda = validate_addenda(store, scope, registry_path)
    need(registry_path and addenda['complete_root_registry'],
         'Complete root427 addendum registry required for current projections')
    from transport_v1 import merge_addenda
    effective_scope = merge_addenda(store, scope, pin(registry_path))
    additive_questions = []
    for ap in addenda['mandatory_addenda']:
        for i, q in enumerate(store.checked(ap)['questions']):
            need(q['id'] not in {x['id'] for x in questions}, 'Addendum question duplicates inherited question')
            additive_questions.append((q, ref(ap, '/questions/' + str(i))))
            for n in q['tests']:
                need((q['id'], n) not in discovery_keys, 'Duplicate addendum consumer')
                discovery_keys.add((q['id'], n))
    need(len(questions) + len(additive_questions) == 1297 and len(discovery_keys) == 7570,
         'Effective discovery/addendum conservation failed')

    roles = {}
    role_pins = {}
    for role, size in ROLE_SIZES.items():
        path = 'campaign-code/theory426/opening/' + role + '-view-v1.json'
        view = store.read(path)
        roles[role] = view['ordinals']
        role_pins[role] = pin(path)
        need(len(roles[role]) == len(set(roles[role])) == size, 'Role schedule changed')
    need(sorted(n for ns in roles.values() for n in ns) == list(range(1, 90)),
         'Role tests must partition89 ordinals')
    need(roles['root'] == [77, 79, 83, 87, 88, 89], 'Root test schedule differs')
    current_routes = [inherited_routing(row, store) for row in routing]
    projections = {}
    covered_bindings = set()
    actual_sources, actual_discoveries, actual_discussion = set(), set(), set()
    for role, ordinals in roles.items():
        wanted = set(ordinals)
        literal = []
        for key, i in bind_index.items():
            row = binding[i]
            ri = route_index[key]
            need(row['current_changed_producer_test_ordinals'] ==
                 routing[ri]['current_changed_producer_test_ordinals'],
                 'Binding/current routing producers differ')
            selected = sorted(wanted.intersection(row['current_changed_producer_test_ordinals']))
            owner = current_routes[ri].get('execution_owner')
            if not selected and owner != role and not(role == 'root' and owner == 'root-runtime'):
                continue
            covered_bindings.add(key)
            literal.append(dict(binding_index=row['binding_index'], commitment_id=key[0],
                facet_id=key[1], current_array_index=key[2], execution_owner=owner,
                selected_producer_ordinals=selected,
                current_changed_producer_test_ordinals=row['current_changed_producer_test_ordinals'],
                all_context_indices=row['all_context_indices'],
                current_binding=ref(inputs['complete_binding_handoff'], '/rows/' + str(i)),
                current_routing=ref(inputs['complete_receiver_routing'], '/rows/' + str(ri)),
                current_qualified_producers=ref(inputs['complete_binding_handoff'],
                                              '/rows/' + str(i) + '/current_qualified_producers'),
                current_test_handoffs=ref(inputs['complete_binding_handoff'],
                                         '/rows/' + str(i) + '/current_test_handoffs'),
                exact_original_question=row['exact_original_question'],
                exact_original_completion=row['exact_original_completion']))
        source_consumers = []
        for i, row in enumerate(source_rows):
            if row['consumer_test_ordinal'] in wanted:
                actual_sources.add((row['source_kind'], row['source_id'], row['consumer_test_ordinal']))
                source_consumers.append(dict(source_kind=row['source_kind'], source_id=row['source_id'],
                    consumer_test_ordinal=row['consumer_test_ordinal'],
                    exact_source=source_refs[(row['source_kind'], row['source_id'])],
                    current=ref(inputs['source_consumer_probes'], '/rows/' + str(i))))
        discovery_consumers = []
        for i, q in enumerate(questions):
            for n in q['tests']:
                if n in wanted:
                    actual_discoveries.add((q['id'], n))
                    base = '/questions/' + str(i)
                    discovery_consumers.append(dict(discovery_id=q['id'], consumer_test_ordinal=n,
                        exact_question=ref(inputs['new_discovery_handoff'], base),
                        current=ref(inputs['new_discovery_handoff'],
                                    base + '/declared_primary_next_questions_by_consumer/' + escape(n))))
        for q, qr in additive_questions:
            for n in q['tests']:
                if n in wanted:
                    actual_discoveries.add((q['id'], n))
                    discovery_consumers.append(dict(discovery_id=q['id'], consumer_test_ordinal=n,
                        exact_question=qr, current=qr, mandatory_opening_addendum=True,
                        original_question_and_completion_preserved=True))
        discussion_consumers = []
        for i, row in enumerate(discussion):
            if row['consumer_test_ordinal'] in wanted:
                actual_discussion.add((row['persistent_question_id'], row['consumer_test_ordinal']))
                discussion_consumers.append(dict(persistent_question_id=row['persistent_question_id'],
                    consumer_test_ordinal=row['consumer_test_ordinal'],
                    current=ref(inputs['mandatory_discussion_consumer_results'], '/rows/' + str(i))))
        projections[role] = dict(schema='Theory427ExactReferenceRolePreparation-v1',
            campaign=427, role=role, ordinals=ordinals, campaign_opened=False,
            status='PREPARATION-ONLY-NOT-FROZEN-NOT-ADMITTED', scope=pin(scope_path),
            scheduling_predecessor=role_pins[role], portfolio=portfolio_pin,
            materializer=scope['current_execution_test_materializer'],
            tests=[dict({k: copy.deepcopy(t[k]) for k in [
                'ordinal', 'id', 'actual_receiver', 'remaining_operand', 'next_exact_test',
                'current_statement', 'current_guards', 'current_qualified_producers',
                'current_root_test_handoff', 'current_operative_qualification']},
                exact_current_occurrence=ref(portfolio_pin, '/test_occurrences/' + str(t['ordinal'] - 1)),
                exact_historical_test=t['source']) for t in tests if t['ordinal'] in wanted],
            literal_obligations=literal, current_source_consumers=source_consumers,
            current_discovery_consumers=discovery_consumers,
            current_discussion_consumers=discussion_consumers,
            mandatory_addendum_pathway=addenda,
            effective_opening_counts=effective_scope['counts'],
            current_complete_inputs=inputs, complete_context_inventory=context_pin,
            completed_context_indices=sorted(set(range(5353)) - active_contexts),
            all846_current_qualifications=qualification_pin,
            all42_completed_scoped_operands=completed_pin,
            completed_scoped_operands=completed_pin,
            completed_input_precedence=completed['precedence'],
            current_guard_precedence=qualifications['current_guard_precedence'],
            current_record_selection=records_pin, distinct_current_records=32,
            current_qualification_precedence='Use current test handoffs, current_statement, '
                'current_guards, and qualified producer lists. Historical current_record and '
                'consumes_record_ids are provenance, not the current32-record assignment. '
                'Completed operands remain inputs; their exact scope does not close compound parents.',
            all_other_scope_obligations_remain_mandatory=True,
            automatic_promotions=0, mathematical_execution_credit=0,
            implementation_effort_accounted_separately=True, paper_to_execution_credit=0)
    need(covered_bindings == bind_index.keys(), 'Role union dropped binding')
    need(actual_sources == source_keys and actual_discoveries == discovery_keys,
         'Role union dropped source/discovery consumer')
    need(actual_discussion == {(r['persistent_question_id'], r['consumer_test_ordinal'])
                              for r in discussion}, 'Role union dropped discussion consumer')
    store.finish()
    return projections, dict(schema='Theory427OpeningPreparationCoverage-v1',
        status='PASS-PREPARATION-ONLY', scope=pin(scope_path), complete_counts=effective_scope['counts'],
        role_test_counts={r: len(ns) for r, ns in roles.items()},
        projected_binding_union=len(covered_bindings), source_consumer_union=len(actual_sources),
        discovery_consumer_union=len(actual_discoveries), discussion_consumer_union=len(actual_discussion),
        completed_scoped_operands=42, current_records=32,
        all_required_inputs=list(store.pins.values()), mandatory_addendum_pathway=addenda,
        opening_blocked_requirements=['root clean426 baseline and closure/push receipt',
            'fresh427 blind benchmark seal for all four standing clients',
            'root prospective427 contract and complete scope admission',
            'root final mandatory-addendum completeness determination',
            'independent transport review and separately authorized actual opening'],
        campaign_opened=False, automatic_promotions=0, implementation_effort_accounted_separately=True,
        mathematical_execution_credit=0, paper_to_execution_credit=0)


def write_immutable(directory, filename, obj):
    target = directory / filename
    raw = canonical(obj)
    need(len(raw) < 100_000_000, 'Physical cap')
    need(not target.exists() or target.read_bytes() == raw, 'Immutable output conflict: ' + str(target))
    if not target.exists():
        target.write_bytes(raw)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--scope', default=DEFAULT_SCOPE)
    parser.add_argument('--mandatory-addenda-registry')
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    root = args.root.resolve()
    output = args.output_dir.resolve()
    allowed = [Path('/tmp/poly-theory427-opening-preparation'), root / OWN]
    if not any(output == p or output.is_relative_to(p) for p in allowed):
        raise ValueError('Output must stay in owned preparation directory')
    bootstrap(root)
    projections, coverage = project(root, args.scope, args.mandatory_addenda_registry)
    output.mkdir(parents=True, exist_ok=True)
    for role, view in projections.items():
        write_immutable(output, role + '-view-v1.json', view)
    write_immutable(output, 'coverage-v1.json', coverage)
    write_immutable(output, 'mandatory-addenda-template-v1.json', dict(
        schema='Theory427MandatoryOpeningAddenda-v1', root_adjudicated=False,
        adjudicated_by=None, completeness_adjudicated=False, mandatory_addenda=[],
        all_addenda_mandatory=True, automatic_promotions=0))
    write_immutable(output, 'opening-admission-template-v1.json', dict(
        schema='Theory427OpeningAdmission-v1', root_adjudicated=False, adjudicated_by=None,
        automatic_promotions=0, baseline_commit=None, predecessor_clean_push_verified=False,
        clean_closure=None, blind_admission=None, prospective_contract=None, helper_review=None,
        implementation=None, preparation_projection_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        successor=pin(args.scope), complete_counts=coverage['complete_counts'],
        completed_scoped_operands=42, completed_campaigns=[424, 425, 426], goal_complete=False,
        all_complete_successor_obligations_admitted=False,
        mandatory_addenda_registry=None, mandatory_addenda_complete=False,
        predecessor_pointer=None, predecessor_authority_inputs=[],
        actual_opening_transport_requires_separate_root_admission=True))
    print(json.dumps({k: coverage[k] for k in ['status', 'role_test_counts',
        'projected_binding_union', 'source_consumer_union', 'discovery_consumer_union',
        'discussion_consumer_union', 'completed_scoped_operands', 'current_records']}))


if __name__ == '__main__':
    main()
