"""Read-only Theory405 continuity extraction; writes only this advisory directory."""
from __future__ import annotations

import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def read(path):
    path = ROOT / path
    return json.loads(gzip.decompress(path.read_bytes()) if path.suffix == '.gz' else path.read_bytes())


def pin(path):
    path = Path(path)
    if path.is_absolute():
        path = path.relative_to(ROOT)
    raw = (ROOT / path).read_bytes()
    return dict(path=str(path), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def write(name, value):
    (OUT / name).write_text(json.dumps(value, sort_keys=True, ensure_ascii=False, indent=2) + '\n')
    return pin(OUT / name)


def ref(manifest, pointer):
    return dict(manifest=manifest, json_pointer=pointer, full_record_preserved=True)


def collect_pins(value, target):
    if isinstance(value, dict):
        if {'path', 'sha256', 'bytes'} <= value.keys():
            old = target.setdefault(value['path'], {k: value[k] for k in ('path', 'sha256', 'bytes')})
            assert old == {k: value[k] for k in old}, value['path']
        for item in value.values():
            collect_pins(item, target)
    elif isinstance(value, list):
        for item in value:
            collect_pins(item, target)


def main():
    scope_pin = pin('planning/after-theory405/scope-v1.json')
    portfolio_pin = pin('campaign-code/theory405/root/successor-test-portfolio-v1.json')
    scope, portfolio = read(scope_pin['path']), read(portfolio_pin['path'])
    pointer = read('research-frontier-current.json')
    baseline_pointer = OUT / 'baseline-frontier-pointer-v1.json'
    if not baseline_pointer.exists():
        baseline_pointer.write_bytes((ROOT / 'research-frontier-current.json').read_bytes())
    baseline = 'd618f53e489194855d1c52b0d69e8623740bafd8'
    config = read('theory405-search-current-v1.json')
    bindings = read(portfolio['complete_binding_handoff']['path'])
    routing = read(portfolio['complete_receiver_routing']['path'])
    discoveries = read(portfolio['new_discovery_handoff']['path'])
    sources = read(portfolio['source_followups']['path'])
    source_pairs = read(portfolio['source_consumer_probes']['path'])
    contexts = read(bindings['context_inventory']['path'])
    prior_inventory = read('campaign-code/theory405/opening-continuity/inventory-v2.json')
    allocation = {k: list(v) for k, v in prior_inventory['role_test_ordinals'].items()}
    allocation['root-marking'] = [83, 88, 89]
    allocation['geometry'] = [n for n in allocation['geometry'] if n not in (88, 89)]
    allocation['integral-history'] = [n for n in allocation['integral-history'] if n != 83]
    assert sorted(n for values in allocation.values() for n in values) == list(range(1, 90))
    tests = portfolio['tests']
    assert [t['ordinal'] for t in tests] == list(range(1, 90))
    pending_pairs = {(r['commitment_id'], r['facet_id']) for r in bindings['rows']}
    completed_pairs = {(r['commitment_id'], r['facet_id']) for r in portfolio['completed_literal_inputs']}
    pending_contexts = {i for row in bindings['rows'] for i in row['all_context_indices']}
    # Historical occurrence_index is parent-local; array indices identify the
    # complete context view and match all_context_indices in binding rows.
    completed_contexts = {i for i, r in enumerate(contexts['contexts']) if (r['commitment_id'], r['facet_id']) in completed_pairs}
    assert not (pending_pairs & completed_pairs)
    assert not (pending_contexts & completed_contexts)
    assert pending_contexts | completed_contexts == set(range(len(contexts['contexts'])))
    assert len(routing['rows']) == len(bindings['rows']) == len(pending_pairs) == 2302
    for index, (route, binding) in enumerate(zip(routing['rows'], bindings['rows'])):
        assert route['binding_index'] == binding['binding_index']
        assert route['current_array_index'] == binding['current_array_index'] == index
        assert (route['commitment_id'], route['facet_id']) == (binding['commitment_id'], binding['facet_id'])
        assert binding['original_question'] and binding['original_completion_test']
        assert binding['original_question_ref'] and binding['literal_question_and_guard_input']
        assert route['current_changed_producer_test_ordinals']
    discovery_pairs = [(i, n) for i, question in enumerate(discoveries['questions']) for n in question['tests']]
    assert len(discovery_pairs) == len(set(discovery_pairs)) == 2195
    assert all(str(n) in discoveries['questions'][i]['declared_primary_next_questions_by_consumer'] for i, n in discovery_pairs)
    source_pair_keys = {(r['source_id'], r['consumer_test_ordinal']) for r in source_pairs['rows']}
    assert len(source_pair_keys) == len(source_pairs['rows']) == 332
    source_ids = {r['source_id'] for r in source_pairs['rows']}
    assert len(source_ids) == 104
    counts = dict(tests=len(tests), pending_pairs=len(pending_pairs), completed_input_pairs=len(completed_pairs),
                  all_historical_pairs=len(pending_pairs | completed_pairs), contexts=len(contexts['contexts']),
                  pending_contexts=len(pending_contexts), completed_contexts=len(completed_contexts),
                  pending_facets=len({r['facet_id'] for r in bindings['rows']}), pending_parents=len({r['commitment_id'] for r in bindings['rows']}),
                  discovery_groups=len(discoveries['questions']), discovery_consumer_pairs=len(discovery_pairs),
                  literal_sources=len(sources['source_actions']), supplemental_sources=len(sources['additional_source_followups']),
                  active_sources=len(source_ids), source_consumer_pairs=len(source_pair_keys))
    assert counts == dict(tests=89, pending_pairs=2302, completed_input_pairs=128, all_historical_pairs=2430,
                         contexts=5353, pending_contexts=5171, completed_contexts=182, pending_facets=563,
                         pending_parents=63, discovery_groups=420, discovery_consumer_pairs=2195,
                         literal_sources=46, supplemental_sources=58, active_sources=104, source_consumer_pairs=332)
    assert not pointer['pending_discussion_supplements'] and not scope['pending_discussion_supplements']
    complete_inputs = {
        'complete_successor_scope': scope_pin,
        'successor_test_portfolio': portfolio_pin,
        'baseline_frontier_pointer': pin(baseline_pointer),
        'complete_context_inventory': bindings['context_inventory'],
        'complete_discovery_handoff': portfolio['new_discovery_handoff'],
        'complete_literal_binding_handoff': portfolio['complete_binding_handoff'],
        'complete_literal_routing': portfolio['complete_receiver_routing'],
        'complete_receiver_coverage': scope['complete_current_inputs']['current_coverage'],
        'complete_source_consumer_probes': portfolio['source_consumer_probes'],
        'complete_source_followups': portfolio['source_followups'],
        'current_root_qualified_records': portfolio['current_root_qualified_records'],
        'active_search_configuration': pin('theory405-search-current-v1.json'),
        'active_search_manual': pin('theory405-search-manual-v1.md'),
        'current_written_atlas': config['current_written_atlas'],
        'current_written_grammar': config['current_written_grammar'],
        'current_written_coordinates': config['current_written_coordinates'],
        'source_context_authority': pointer['current_source_context_authority'],
        'count_qualification': pointer['current_count_semantics_qualification'],
        'operative_binding_view': pin('campaign-code/theory405/root/operative-successor-view-v1.json'),
        'runtime_observation': pointer['current_runtime_successor_observation'],
        'completed_public_validation': pin('campaign-code/theory405/root/public-validation/review-v1.json'),
        'campaign_label_adoption': pointer['current_work_label_adoption'],
        'campaign_label_qualification': pointer['current_work_label_qualification'],
    }
    complete_inputs.update({'scope_current_' + k: v for k, v in scope['complete_current_inputs'].items()})
    verification_pins = {}
    collect_pins(portfolio, verification_pins)
    collect_pins(complete_inputs, verification_pins)
    for expected in verification_pins.values():
        assert pin(expected['path']) == expected, expected['path']
    notes = [
        'Advisory opening extraction only. Root must freeze and adjudicate Theory406; no new mathematics, execution, closure or promotion is claimed.',
        'The operative successor is complete_current_inputs.portfolio / root_theory405_successor_test_portfolio. The scope current_execution_test_portfolio and wording about Theory405 tests are historical opening inputs, not Theory406 routing authority.',
        'All 89 tests have exactly one primary execution role. Literal bindings retain their inherited owner and full question, original completion predicate, every literal variant and all context occurrences via exact pinned records. Root-marking is additionally a shared producer role, not a replacement for parent-local passes.',
        'Current completed components are inputs: original C4x16, primitive kernel12 and projector, restricted original64 ideal adapter, conic pencil function, and actual reviewed finite components. Historical missing-operand wording cannot reopen these completed components.',
        'The completed405 public-validation receipt qualifies test87 historical prepublication wording. Extend receiver contracts and test equal primitive budgets; do not count repeated405 closure checks as new research.',
        'The source_context_manifest top-level configuration field retains historical Theory368 metadata; the explicit current source-context authority is Theory405. Source schur-2609.34751 is misbound and cannot justify Schur/Porteous; its append-only source qualification stays in force.',
        'A compact packet, watched producer match, source proximity, shared calculation or count does not answer a consumer. Every affected consumer needs a receiver-local mathematical pass or a precise missing-producer probe, with original guards and reopening conditions.',
        'No conditioned corpus material was consumed. Source metadata and pinned existing obligation records only were inspected.',
        'The inherited pointer still contains goal-state snapshots and old last_published_campaign metadata. Its own goal_tool_is_authoritative flag applies; these fields do not supersede actual Theory405 clean closure or the new goal tool.',
    ]
    mandatory = ['complete_literal_binding_obligations', 'inherited_discovery_consumer_followups',
                 'additional_discovery_questions', 'source_specific_consumer_followups', 'new_source_co_consumers',
                 'required_current_qualification_refs', 'inherited_hostile_controls', 'reopening_conditions',
                 'opening_execution_test', 'success_criteria']
    role_pins, role_counts = {}, {}
    summary_lines = ['# Theory406 opening routing advisory', '',
                     'This is an execution index, with zero mathematical credit. Full literal questions, variants, completion tests and current guards remain mandatory through the pinned JSON records. Every row below is pending until new receiver-local work is adjudicated.', '',
                     f'Baseline: `{baseline}`. 89 tests; 2302 pending bindings; 128 completed inputs; 5353 contexts; 420 discoveries / 2195 consumer pairs; 104 sources / 332 consumer pairs.', '',
                     'The original C4x16, algebraic kernel12, restricted original64 ideal service and conic pencil are inputs. Named divisor columns, full compact134 comparison, family/specialization and original octic24 excess remain. Test87 consumes the completed405 public receipt.', '']
    keep = ['ordinal', 'id', 'actual_receiver', 'next_exact_test', 'current_exact_residuals', 'current_qualified_guards',
            'cheapest_falsifier', 'missing_registered_producer', 'success_criteria', 'current_scoped_input_ref',
            'full_inherited_question_and_guards_ref']
    for role, ordinals in allocation.items():
        ordinal_set = set(ordinals)
        owned = [i for i, row in enumerate(routing['rows']) if row['execution_owner'] == role]
        watched = [i for i, row in enumerate(routing['rows']) if ordinal_set.intersection(row['current_changed_producer_test_ordinals'])]
        d_pairs = [(i, n) for i, n in discovery_pairs if n in ordinal_set]
        s_rows = [i for i, row in enumerate(source_pairs['rows']) if row['consumer_test_ordinal'] in ordinal_set]
        compact_tests = []
        summary_lines += [f'## {role}', '']
        for ordinal in ordinals:
            t = tests[ordinal - 1]
            row = {k: t[k] for k in keep}
            row.update(full_test=ref(portfolio_pin, f'/tests/{ordinal - 1}'), mandatory_full_test_fields=mandatory,
                       literal_binding_ref_count=len(t['complete_literal_binding_obligations']),
                       discovery_consumer_count=sum(n == ordinal for _, n in d_pairs),
                       source_consumer_count=sum(source_pairs['rows'][i]['consumer_test_ordinal'] == ordinal for i in s_rows),
                       automatic_promotions=0)
            compact_tests.append(row)
            summary_lines += [f'**{ordinal}.** {t["actual_receiver"]}', '',
                              f'Next probe: {t["next_exact_test"]}', '',
                              'Residual: ' + ' '.join(t['current_exact_residuals']), '',
                              f'Exact full test: `{portfolio_pin["path"]}#/tests/{ordinal - 1}`.', '']
        role_counts[role] = dict(tests=len(ordinals), owned_pending_pairs=len(owned), watched_producer_pairs=len(watched),
                                discovery_consumers=len(d_pairs), source_consumers=len(s_rows))
        packet = dict(schema='Theory406AdvisoryRolePortfolio-v1', role=role, baseline_commit=baseline,
                      automatic_promotions=0, root_adoption_required=True, authority_notes=notes,
                      complete_inputs=complete_inputs, test_ordinals=ordinals, tests=compact_tests,
                      owned_literal_binding_row_indices=owned, watched_producer_literal_binding_row_indices=watched,
                      discovery_question_index_and_consumer_ordinal=d_pairs, source_consumer_row_indices=s_rows,
                      full_parent_questions=ref(scope_pin, '/questions'), completed_inputs=ref(portfolio_pin, '/completed_literal_inputs'),
                      counts=role_counts[role])
        role_pins[role] = write(role + '-portfolio-v1.json', packet)
    inventory = dict(schema='Theory406OpeningContinuityInventory-v1', status='PASS-ADVISORY',
                     baseline_commit=baseline, automatic_promotions=0, root_adoption_required=True,
                     complete_inputs=complete_inputs, counts=counts, roles=role_pins, role_test_ordinals=allocation,
                     role_counts=role_counts, authority_notes=notes, mathematical_execution_credit=0,
                     corpus_source_reading_performed=False, no_context_payload_replication=True,
                     protected_paper_to_execution_floor='1/4', actual_effort_to_be_set_and_reconciled_by_root=True,
                     pending_discussion_supplements=[], incorporated_discussion_supplements=pointer['incorporated_discussion_supplements'],
                     preserved_completed_inputs=ref(portfolio_pin, '/completed_literal_inputs'),
                     preserved_full_parent_questions=ref(scope_pin, '/questions'),
                     discussion_clarification=dict(new_commitment_count=0,
                         original_marking='Original C4x16/kernel12/projector/restricted original64 equations completed; named divisor columns/full compact134/gluing/family remain.',
                         fixed_rho18_product='Rational degree-four Hodge algebraicity and geometric-marking full40 equations are completed inputs; extend original marking effectivity without reopening existence.',
                         deformation='Fixed-donor nonzero full graph class forces constant K3 period; moving donor and genuinely non-equivalent norm-zero Chow-compatible objects remain eligible.',
                         octic='Pointwise and stated relative existence remain inputs; refine actual exceptional excess and original24 class columns.',
                         integrality='Integral gluing and generation remain separately typed; they do not negate completed rational results.'))
    write('inventory-v1.json', inventory)
    (OUT / 'ordinal-frontier-v1.md').write_text('\n'.join(summary_lines))
    write('verification-v1.json', dict(schema='Theory406OpeningContinuityVerification-v1', status='PASS',
        inventory=pin(OUT / 'inventory-v1.json'), input_files_verified=len(verification_pins),
        verified_input_bytes=sum(p['bytes'] for p in verification_pins.values()), verified_pins=list(verification_pins.values()),
        counts=counts, role_counts=role_counts, all_tests_assigned_exactly_once=True,
        pending_and_completed_contexts_disjoint_and_complete=True,
        complete_original_question_and_completion_refs_present=True,
        all_discovery_consumer_declarations_present=True,
        inherited_literal_binding_primary_owner_preserved=True,
        root_marking_shared_producer_role_explicit=True, mathematical_execution_credit=0,
        automatic_promotions=0, source_reading_credit=0, global_mutations_performed=False))
    print(json.dumps(dict(status='PASS-ADVISORY', counts=counts, role_counts=role_counts,
                         inventory=pin(OUT / 'inventory-v1.json')), indent=2))


if __name__ == '__main__':
    main()
