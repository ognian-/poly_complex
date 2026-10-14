#!/usr/bin/env python3
"""Read frozen Theory404 handoff; emit compact, advisory Theory405 opening views.

No authoritative scope, ledger, atlas, grammar or predecessor artifact is edited.
Full mathematical records stay in their pinned predecessor files.
"""
from __future__ import annotations

import collections
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = 'b41bc322153755a372445339cb88624c672f41e5'


def read(path):
    path = ROOT / path
    return json.loads(gzip.decompress(path.read_bytes()) if path.suffix == '.gz' else path.read_bytes())


def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())


def checked(ref):
    assert pin(ref['path']) == ref, ref
    return read(ref['path'])


def ref(manifest, pointer):
    return dict(manifest=manifest, json_pointer=pointer, full_record_preserved=True)


def write(name, value):
    path = OUT / name
    data = (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode()
    if path.exists():
        assert path.read_bytes() == data, f'Frozen output differs: {path}'
    else:
        path.write_bytes(data)
    return pin(path)


def main():
    scope_pin = pin('planning/after-theory404/scope-v1.json')
    scope = checked(scope_pin)
    frontier_path = OUT / 'baseline-frontier-pointer-v1.json'
    if not frontier_path.exists():
        frontier_path.write_bytes((ROOT / 'research-frontier-current.json').read_bytes())
    frontier_pin = pin(frontier_path)
    frontier = checked(frontier_pin)
    portfolio_pin = scope['complete_current_inputs']['portfolio']
    portfolio = checked(portfolio_pin)
    view_pin = scope['operative_binding_view']
    view = checked(view_pin)
    coverage_pin = scope['complete_current_inputs']['current_coverage']
    coverage = checked(coverage_pin)
    context_pin = coverage['context_inventory']
    contexts = checked(context_pin)['contexts']
    routing_pin = portfolio['complete_receiver_routing']
    routing = checked(routing_pin)['rows']
    binding_pin = portfolio['complete_binding_handoff']
    binding = checked(binding_pin)['rows']
    discovery_pin = portfolio['new_discovery_handoff']
    discoveries = checked(discovery_pin)['questions']
    source_pin = portfolio['source_followups']
    sources = checked(source_pin)
    source_consumer_pin = portfolio['source_consumer_probes']
    source_consumers = checked(source_consumer_pin)['rows']
    selected_pin = portfolio['current_root_qualified_records']
    checked(selected_pin)
    runtime_pin = frontier['current_runtime_successor_observation']
    runtime = checked(runtime_pin)
    label_pin = frontier['current_work_label_qualification']
    labels = checked(label_pin)
    label_adoption_pin = frontier['current_work_label_adoption']
    checked(label_adoption_pin)
    count_qualification_pin = frontier['current_count_semantics_qualification']
    checked(count_qualification_pin)
    source_authority_pin = frontier['current_source_context_authority']
    checked(source_authority_pin)

    pending = {tuple(p) for p in view['operative_pairs']}
    completed = {tuple(p) for p in view['completed_local_pairs']}
    all_pairs = {tuple(p) for p in view['all_historical_pairs']}
    assert not pending & completed
    assert pending | completed == all_pairs
    assert {(r['commitment_id'], r['facet_id']) for r in coverage['rows']} == pending
    assert {(r['commitment_id'], r['facet_id']) for r in routing} == pending
    assert {(r['commitment_id'], r['facet_id']) for r in binding} == pending
    context_pairs = [(r['commitment_id'], r['facet_id']) for r in contexts]
    assert set(context_pairs) == all_pairs
    pending_contexts = [i for i, p in enumerate(context_pairs) if p in pending]
    completed_contexts = [i for i, p in enumerate(context_pairs) if p in completed]
    assert {(r['commitment_id'], r['facet_id']) for r in portfolio['completed_literal_inputs']} == completed
    tests = portfolio['tests']
    assert [t['ordinal'] for t in tests] == list(range(1, 90))
    assert len({t['id'] for t in tests}) == 89
    parents = {p[0] for p in pending}
    assert {q['commitment_id'] for q in scope['questions']} == parents
    assert all(t['replay_completed_proofs_as_new_work'] is False for t in tests)
    assert all(t['automatic_promotions'] == 0 for t in tests)

    discovery_pairs = []
    for i, d in enumerate(discoveries):
        assert set(d['tests']) == {int(k) for k in d['declared_primary_next_questions_by_consumer']}
        for n in d['tests']:
            assert 1 <= n <= 89
            discovery_pairs.append((i, n))
    assert len(discovery_pairs) == len(set(discovery_pairs))
    assert len({d['id'] for d in discoveries}) == len(discoveries)
    source_pairs = [(s['source_kind'], s['source_id'], s['consumer_test_ordinal']) for s in source_consumers]
    assert len(source_pairs) == len(set(source_pairs))
    assert all(1 <= s['consumer_test_ordinal'] <= 89 for s in source_consumers)
    assert {s['source_id'] for s in source_consumers if s['source_kind'] == 'literal'} == set(range(len(sources['source_actions'])))
    assert {s['source_id'] for s in source_consumers if s['source_kind'] == 'supplemental'} == {s['id'] for s in sources['additional_source_followups']}
    assert runtime['existing_test_ordinal'] == labels['successor_obligation']['existing_test_ordinal'] == 87

    counts = dict(tests=len(tests), pending_pairs=len(pending), pending_facets=len({p[1] for p in pending}),
        pending_parents=len(parents), completed_input_pairs=len(completed), all_historical_pairs=len(all_pairs),
        contexts=len(contexts), pending_contexts=len(pending_contexts), completed_contexts=len(completed_contexts),
        discovery_groups=len(discoveries), discovery_consumer_pairs=len(discovery_pairs),
        literal_sources=len(sources['source_actions']), supplemental_sources=len(sources['additional_source_followups']),
        source_consumer_pairs=len(source_pairs))
    expected = dict(tests=89, pending_pairs=2302, pending_facets=563, pending_parents=63,
        completed_input_pairs=128, all_historical_pairs=2430, contexts=5353,
        pending_contexts=5171, completed_contexts=182, discovery_groups=382,
        discovery_consumer_pairs=2054, literal_sources=46, supplemental_sources=57, source_consumer_pairs=330)
    assert counts == expected, counts

    role_tests = {role: assignment['test_ordinals'] for role, assignment in scope['assignments'].items()}
    assert sorted(n for ns in role_tests.values() for n in ns) == list(range(1, 90))
    by_ordinal = {t['ordinal']: t for t in tests}
    input_pins = dict(complete_successor_scope=scope_pin, successor_test_portfolio=portfolio_pin,
        operative_binding_view=view_pin, complete_receiver_coverage=coverage_pin,
        complete_context_inventory=context_pin, complete_literal_routing=routing_pin,
        complete_literal_binding_handoff=binding_pin, complete_discovery_handoff=discovery_pin,
        complete_source_followups=source_pin, complete_source_consumer_probes=source_consumer_pin,
        current_root_qualified_records=selected_pin, baseline_frontier_pointer=frontier_pin,
        runtime_observation=runtime_pin, campaign_label_qualification=label_pin,
        campaign_label_adoption=label_adoption_pin, count_qualification=count_qualification_pin,
        source_context_authority=source_authority_pin)
    for key, value in scope['complete_current_inputs'].items():
        checked(value)
        input_pins.setdefault('scope_current_' + key, value)
    for key in ('current_written_atlas', 'current_written_grammar', 'current_written_coordinates'):
        config = read('search-current.json')
        checked(config[key])
        input_pins[key] = config[key]
    assert (ROOT / 'search-current.json').read_bytes() == (ROOT / 'theory404-search-current-v1.json').read_bytes()
    assert (ROOT / 'search-manual.md').read_bytes() == (ROOT / 'theory404-search-manual-v1.md').read_bytes()
    input_pins['active_search_configuration'] = pin('theory404-search-current-v1.json')
    input_pins['active_search_manual'] = pin('theory404-search-manual-v1.md')

    authority_notes = [
        'Advisory opening inventory only. Root must freeze and adjudicate Theory405 scope; no new mathematical execution or promotion is claimed.',
        'The operative Theory405 tests are complete_current_inputs.portfolio and root_theory404_successor_test_portfolio. The scope current_execution_test_portfolio points to Theory404 opening tests and is retained as historical input, not substituted for this successor.',
        'Scope assignments retain historical portfolio references. This partition reuses only their exact ordinal allocation and replaces the portfolio pointer with the complete Theory405 successor.',
        'Count headers in the scope preserve old inherited source/discovery counts. Fresh array-derived counts are operative for this opening inventory.',
        'Original literal questions, receiver qualifiers, source-specific questions, completion predicates, and all parent-local context occurrence indices remain mandatory via complete pinned records. Compact views cannot close a whole binding.',
        'Completed producer clauses are inputs. An inherited historical missing-input description cannot reopen a completed component.',
        'Test87 uses completed404 public validation as input. Historical prepublication guard/reopening wording is qualified by its explicit current next_exact_test and the actual public receipt.',
        'The active configuration top-level source_context_manifest is historical Theory368 metadata; current source authority is the pinned Theory404 source-context manifest.',
        'Frozen Theory404 work-label spellings and exact corrected views are qualified by the root-adopted campaign-label record; no frozen artifact is renamed or edited here.',
    ]
    role_outputs = {}
    for role, ordinals in role_tests.items():
        owned_indices = [i for i, r in enumerate(routing) if r['execution_owner'] == role]
        watched_indices = [i for i, r in enumerate(routing) if set(r['current_changed_producer_test_ordinals']) & set(ordinals)]
        source_indices = [i for i, r in enumerate(source_consumers) if r['consumer_test_ordinal'] in ordinals]
        role_discoveries = [[i, n] for i, n in discovery_pairs if n in ordinals]
        compact_tests = []
        for n in ordinals:
            t = by_ordinal[n]
            compact = {k: t[k] for k in ('ordinal', 'id', 'actual_receiver', 'current_exact_residuals',
                'current_qualified_guards', 'next_exact_test', 'missing_registered_producer',
                'current_scoped_input_ref', 'full_inherited_question_and_guards_ref',
                'success_criteria', 'cheapest_falsifier')}
            compact['full_test'] = ref(portfolio_pin, f'/tests/{n-1}')
            compact['mandatory_full_test_fields'] = ['complete_literal_binding_obligations',
                'inherited_discovery_consumer_followups', 'additional_discovery_questions',
                'source_specific_consumer_followups', 'required_current_qualification_refs',
                'inherited_hostile_controls', 'reopening_conditions']
            compact['literal_binding_ref_count'] = len(t['complete_literal_binding_obligations'])
            compact['discovery_consumer_count'] = sum(cn == n for _, cn in discovery_pairs)
            compact['source_consumer_count'] = sum(r['consumer_test_ordinal'] == n for r in source_consumers)
            compact['automatic_promotions'] = 0
            if n == 87:
                compact['mandatory_additional_inputs'] = [runtime_pin, label_pin, label_adoption_pin]
                compact['additional_existing_commitment_actions'] = [runtime['next_exact_test'], labels['successor_obligation']['action']]
            compact_tests.append(compact)
        role_outputs[role] = write(f'{role}-portfolio-v2.json', dict(
            schema='Theory405AdvisoryRolePortfolio-v1', baseline_commit=BASELINE, role=role,
            root_adoption_required=True, automatic_promotions=0, complete_inputs=input_pins,
            authority_notes=authority_notes, test_ordinals=ordinals, tests=compact_tests,
            owned_literal_binding_row_indices=owned_indices,
            watched_producer_literal_binding_row_indices=watched_indices,
            discovery_question_index_and_consumer_ordinal=role_discoveries,
            source_consumer_row_indices=source_indices,
            full_parent_questions=ref(scope_pin, '/questions'),
            completed_inputs=ref(portfolio_pin, '/completed_literal_inputs'),
            counts=dict(tests=len(ordinals), owned_pending_pairs=len(owned_indices),
                watched_producer_pairs=len(watched_indices), discovery_consumers=len(role_discoveries),
                source_consumers=len(source_indices))))

    result = write('inventory-v2.json', dict(schema='Theory405OpeningContinuityInventory-v2',
        status='PASS-ADVISORY', root_adoption_required=True, baseline_commit=BASELINE,
        previous_draft=pin(OUT / 'inventory-v1.json'),
        version_qualification='Version2 pins immutable baseline pointer/configuration/manual snapshots. Draft version1 pointed to mutable aliases; all mathematical counts and role contents are unchanged.',
        automatic_promotions=0, mathematical_execution_credit=0, corpus_source_reading_performed=False,
        complete_inputs=input_pins, counts=counts, roles=role_outputs,
        role_test_ordinals=role_tests, authority_notes=authority_notes,
        preserved_full_parent_questions=ref(scope_pin, '/questions'),
        preserved_completed_inputs=ref(portfolio_pin, '/completed_literal_inputs'),
        no_context_payload_replication=True,
        protected_paper_to_execution_floor='1/4',
        proposed_budget=portfolio['protected_paper_implementation_budget'],
        discussion_clarification=dict(new_commitment_count=0,
            fixed_rho18_product='Rational degree-four Hodge algebraicity and full40 equations in the specified geometric marking are completed inputs; original marking/effective inverse adapter remain.',
            octic='Rank24 projector-sector pointwise algebraicity and stated curved-branch relative existence are completed inputs; marked class columns, effective equations, bounds and other sectors remain distinct.',
            integrality='Two/three-primary saturation strengthens the rational target and is retained separately; it is not a missing hypothesis for the completed rational result.',
            deformation='Full semiregularity fails on the current nonzero object; test restricted actual Hodge-preserving directions or a genuinely different suitable object.')))
    print(json.dumps(dict(status='PASS-ADVISORY', inventory=result, counts=counts, roles=role_outputs), indent=2))


if __name__ == '__main__':
    main()
