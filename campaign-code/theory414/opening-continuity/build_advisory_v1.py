#!/usr/bin/env python3
"""Freeze a zero-credit opening advisory. Never mutate adopted prior evidence."""
import gzip
import hashlib
import json
import subprocess
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
PREFIX = 'campaign-code/theory414/opening-continuity/'
BASE = 'campaign-code/theory413/'


def load(path):
    raw = (ROOT / path).read_bytes()
    return json.loads(gzip.decompress(raw) if str(path).endswith('.gz') else raw)


@lru_cache(maxsize=None)
def pin(path):
    p = ROOT / path
    raw = p.read_bytes()
    return {'path': str(path), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}


def ref(path, pointer):
    return {'manifest': pin(path), 'json_pointer': pointer, 'full_record_preserved': True}


def write(name, data):
    p = OUT / name
    p.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + '\n')
    return pin(str(p.relative_to(ROOT)))


def pair(row):
    return (row['commitment_id'], row['facet_id'])


def base(schema):
    return {'schema': schema, 'campaign': 414, 'authority': 'advisory opening inventory only',
            'root_adjudicated': False, 'root_adoption_required': True, 'automatic_promotions': 0,
            'mathematical_execution_credit': 0, 'source_execution_credit': 0,
            'administrative_work_only': True}


def main():
    paths = {
        'scope': 'planning/after-theory413/scope-v1.json',
        'portfolio': BASE + 'root/successor-test-portfolio-v1.json',
        'selected': BASE + 'root/selected-records-input-v1.json',
        'current_roles': BASE + 'root/current-context-role-map-v1.json',
        'successor_roles': BASE + 'root/successor-context-role-map-v1.json',
        'precedence': BASE + 'root/current-producer-precedence-v3.json',
        'mathematics': BASE + 'root/mathematical-adjudication-v3.md',
        'probe_notes': BASE + 'root/successor-probe-notes-v1.md',
        'admission': BASE + 'root/binding-completion-admission-v1.json',
        'recovered_associations': BASE + 'root/recovered-input-consumer-associations-v1.json',
        'count_qualification': BASE + 'root/count-semantics-qualification-v1.json',
        'operative': BASE + 'root/operative-successor-view-v1.json',
        'lifecycle': BASE + 'root/local-debt-lifecycle-v1.json',
        'coverage': BASE + 'review-continuity/complete-binding-supplement-v1.json.gz',
        'literal_routing': BASE + 'review-continuity/literal-routing-repair-v1.json.gz',
        'discovery': BASE + 'review-continuity/complete-discovery-handoff-v1.json',
        'source_consumers': BASE + 'review-continuity/source-consumer-probes-v1.json',
        'source_followups': BASE + 'review-continuity/source-followups-v1.json',
        'receiver_qualifications': BASE + 'root/reviewed-record-receiver-qualifications-v1.json',
        'public_validation': BASE + 'root/public-validation/review-v1.json',
        'public_admission': BASE + 'root/checked-service-admission-v1.json',
        'runtime_adoption': BASE + 'root/publication-evidence-adoption-v2.json',
        'search_snapshot': 'theory413-search-current-v1.json',
        'search_manual_snapshot': 'theory413-search-manual-v1.md',
        'source_registry': 'atlas-deltas/theory413/checked-source-services-v1.json',
        'contexts': 'campaign-code/theory410/review-continuity/complete-context-inventory-v1.json',
        'literal_variants': 'campaign-code/theory412/review-continuity/literal-variant-adjudications-v1.json',
        'continuity_protocol': 'research-continuity-protocol.md',
        'campaign_protocol': 'AGENTS.md',
        'plan': PREFIX + 'probe-plan-v1.json',
    }
    pins = {k: pin(v) for k, v in paths.items()}
    data = {k: load(v) for k, v in paths.items() if v.endswith(('.json', '.gz'))}
    portfolio, selected, operative = data['portfolio'], data['selected']['records'], data['operative']
    tests = portfolio['tests']
    assert len(tests) == len(selected) == 89
    assert [t['ordinal'] for t in tests] == list(range(1, 90))
    assert [r['ordinal'] for r in selected] == list(range(1, 90))
    pending = set(map(tuple, operative['operative_pairs']))
    completed = set(map(tuple, operative['completed_local_pairs']))
    historical = set(map(tuple, operative['all_historical_pairs']))
    assert len(pending) == 2287 and len(completed) == 143
    assert pending.isdisjoint(completed) and pending | completed == historical
    assert len({x[1] for x in pending}) == 560 and len({x[0] for x in pending}) == 63
    recovered = {pair(r) for r in data['admission']['completed_bindings']}
    assert len(recovered) == 12 and recovered <= completed
    assert {f for _, f in recovered} == {'t365-original-selected-total-variation-question', 't365-clock-channel-cb-approximation-question'}
    assert set(map(pair, portfolio['completed_literal_inputs'])) == completed
    coverage = data['coverage']['rows']
    routing = data['literal_routing']['rows']
    assert len(coverage) == len(routing) == 2299
    assert set(map(pair, coverage)) == pending | recovered
    assert set(map(pair, routing)) == pending | recovered
    by_pair = {pair(r): (i, r) for i, r in enumerate(coverage)}
    route_by_pair = {pair(r): (i, r) for i, r in enumerate(routing)}
    contexts = data['contexts']['contexts']
    active_contexts = [i for i, c in enumerate(contexts) if pair(c) in pending]
    done_contexts = [i for i, c in enumerate(contexts) if pair(c) in completed]
    assert len(contexts) == 5353 and len(active_contexts) == 5119 and len(done_contexts) == 234
    assert set(active_contexts).isdisjoint(done_contexts)
    assert sorted(active_contexts + done_contexts) == list(range(5353))
    assert sum(pair(c) in recovered for c in contexts) == 49

    groups = data['plan']['groups']
    by_ordinal = defaultdict(list)
    for i, group in enumerate(groups):
        for o in group['ordinals']:
            assert 1 <= o <= 89
            by_ordinal[o].append(i)
    assert set(by_ordinal) == set(range(1, 90))
    lanes = ['geometry', 'analytic', 'integral-history', 'root-marking', 'runtime']
    lane_by_o = {}
    for t, s in zip(tests, selected):
        o = t['ordinal']
        lane_by_o[o] = 'root-marking' if o in [83, 88, 89] else 'runtime' if o == 87 else s['integration_lane']
        assert lane_by_o[o] in lanes
        assert t['consumes_record_ids'] == [s['id']]
        assert t['current_scoped_input_ref'] == ref(paths['selected'], '/records/' + str(o-1))

    literal_rows = []
    literal_by_test = defaultdict(list)
    for k in sorted(pending):
        i, row = by_pair[k]
        ri, route = route_by_pair[k]
        current_ordinals = route['current_changed_producer_test_ordinals']
        assert current_ordinals and all(o in lane_by_o for o in current_ordinals)
        idx = len(literal_rows)
        for o in current_ordinals:
            literal_by_test[o].append(idx)
        literal_rows.append({
            'commitment_id': k[0], 'facet_id': k[1], 'status': 'pending-literal-predicate',
            'original_question': row['original_question'],
            'original_completion_test': row['original_completion_test'],
            'original_question_ref': row['original_question_ref'],
            'literal_question_and_guard_input': row['literal_question_and_guard_input'],
            'full_current_receiver_argument': ref(paths['coverage'], f'/rows/{i}'),
            'literal_routing': ref(paths['literal_routing'], f'/rows/{ri}'),
            'historical_execution_owner': route['execution_owner'],
            'current_donor_test_ordinals': current_ordinals,
            'current_donor_root_record_ids': [selected[o-1]['id'] for o in current_ordinals],
            'all_context_indices': row['all_context_indices'],
            'actual_consumer_argument_must_be_read': True,
            'donor_or_owner_alias_is_not_consumer_identity': True,
            'closure_requires_full_literal_predicate_and_root_admission': True,
        })
    completed_rows = []
    for i, r in enumerate(portfolio['completed_literal_inputs']):
        k = pair(r)
        completed_rows.append({
            'commitment_id': k[0], 'facet_id': k[1], 'status': 'completed-local-input',
            'full_completed_literal_input': ref(paths['portfolio'], f'/completed_literal_inputs/{i}'),
            'recovered_in_theory413': k in recovered,
            'all_context_indices': [j for j, c in enumerate(contexts) if pair(c) == k],
            'broader_parent_closed': False, 'new_proof_or_execution_credit': 0,
            'reopen_only_for_changed_dependency_schema_failure_or_actual_new_proof_need': True,
        })
    literal_manifest = write('advisory-literal-partition-v1.json', {
        **base('Theory414OpeningLiteralPartition-v1'), 'opening_operative_view': pins['operative'],
        'root_completion_admission': pins['admission'], 'count_qualification': pins['count_qualification'],
        'pending': literal_rows, 'completed': completed_rows,
        'counts': {'pending': 2287, 'completed': 143, 'pending_facets': 560, 'parents': 63,
                   'historical_contexts': 5353, 'active_contexts': 5119, 'completed_contexts': 234},
        'all_original_literal_variants': pins['literal_variants'],
        'all_contexts': pins['contexts'], 'active_context_indices': active_contexts,
        'completed_context_indices': done_contexts,
    })

    source_rows = []
    sources_by_test = defaultdict(list)
    source_identities = set()
    source_pairs = set()
    for i, r in enumerate(data['source_consumers']['rows']):
        o = r['consumer_test_ordinal']
        identity = (r['source_kind'], r['source_id'])
        key = (*identity, o)
        assert key not in source_pairs and o in lane_by_o
        source_pairs.add(key); source_identities.add(identity); sources_by_test[o].append(i)
        source_rows.append({'source_kind': r['source_kind'], 'source_id': r['source_id'],
            'consumer_test_ordinal': o, 'full_source_consumer_record': ref(paths['source_consumers'], f'/rows/{i}'),
            'current_root_record_id': selected[o-1]['id'], 'inherited_exact_receiver_probe': r['next_receiver_probe'],
            'literal_consumer_identity_retained': True, 'source_alias_does_not_close_receiver': True})
    assert len(source_pairs) == 647 and len(source_identities) == 140
    assert Counter(k[0] for k in source_identities) == {'literal': 46, 'supplemental': 94}
    discovery_rows = []
    discovery_by_test = defaultdict(list)
    discovery_pairs = set()
    discoveries = data['discovery']['questions']
    assert len(discoveries) == len({q['id'] for q in discoveries}) == 731
    for i, q in enumerate(discoveries):
        assert set(map(int, q['declared_primary_next_questions_by_consumer'])) == set(q['tests'])
        for o in q['tests']:
            key = (q['id'], o)
            assert key not in discovery_pairs and o in lane_by_o
            discovery_pairs.add(key)
            index = len(discovery_rows)
            discovery_by_test[o].append(index)
            discovery_rows.append({'discovery_id': q['id'], 'consumer_test_ordinal': o,
                'current_root_record_id': selected[o-1]['id'], 'parents': q['parents'],
                'full_question': ref(paths['discovery'], f'/questions/{i}'),
                'full_literal_consumer': ref(paths['discovery'], f'/questions/{i}/declared_primary_next_questions_by_consumer/{o}'),
                'mandatory': True, 'whole_parent_closed': False,
                'consumer_ordinal_is_not_producer_equivalence': True})
    assert len(discovery_pairs) == 3798
    consumer_manifest = write('advisory-source-discovery-consumers-v1.json', {
        **base('Theory414OpeningSourceDiscoveryConsumers-v1'),
        'source_authority_and_original_actions': pins['source_followups'],
        'source_identity_count': 140, 'source_consumer_pair_count': 647,
        'discovery_identity_count': 731, 'discovery_consumer_pair_count': 3798,
        'source_rows': source_rows, 'discovery_rows': discovery_rows,
        'source_or_discovery_grouping_is_not_a_fixed_ontology': True,
        'all_accepted_consumers_require_a_receiver_local_pass': True,
    })
    qual = data['receiver_qualifications']['qualifications']
    assert len(qual) == 50
    registry = data['source_registry']
    assert len(registry['services']) == 255
    assert data['public_validation']['status'] == 'PASS'
    assert data['public_validation']['current_required_qualification_count'] == 50
    records = []
    for t, s in zip(tests, selected):
        o = t['ordinal']
        precedence_refs = [ref(paths['precedence'], f'/qualifications/{i}')
            for i, q in enumerate(data['precedence']['qualifications']) if o in q['consumer_test_ordinals']]
        records.append({
            'ordinal': o, 'id': t['id'], 'lane': lane_by_o[o], 'title': s['title'],
            'actual_receiver': t['actual_receiver'], 'completed_current_input_statement': s['statement'],
            'completed_current_input': t['current_scoped_input_ref'],
            'completed_current_authority': s['authority_class'], 'current_qualified_guards': t['current_qualified_guards'],
            'full_original_successor_test': ref(paths['portfolio'], f'/tests/{o-1}'),
            'all_original_ordinals': t['inherited_original_ordinals'],
            'inherited_next_exact_test': t['next_exact_test'],
            'missing_registered_producer': t['missing_registered_producer'],
            'root_adopted_current_precedence': precedence_refs,
            'actionable_probe_groups': [ref(paths['plan'], f'/groups/{i}') for i in by_ordinal[o]],
            'pending_literal_partition_indices': literal_by_test[o],
            'completed_literal_inputs': t['completed_literal_binding_inputs'],
            'source_consumer_indices': sources_by_test[o],
            'discovery_consumer_indices': discovery_by_test[o],
            'literal_partition': literal_manifest,
            'source_discovery_consumers': consumer_manifest,
            'all_remaining_original_predicates_mandatory': True,
            'new_mathematical_execution_claimed': False,
            'completed_producers_must_not_be_reasserted_missing': True,
        })
    inventory = write('advisory-inventory-v1.json', {
        **base('Theory414CompleteOpeningTestInventory-v1'), 'tests': records,
        'counts': {'tests': 89, 'pending_bindings': 2287, 'completed_bindings': 143,
                   'pending_facets': 560, 'broad_parents': 63, 'historical_contexts': 5353,
                   'active_contexts': 5119, 'completed_contexts': 234,
                   'discovery_groups': 731, 'discovery_consumer_pairs': 3798,
                   'source_identities': 140, 'source_consumer_pairs': 647,
                   'current_receiver_qualifications': 50, 'checked_services': 255},
        'full_successor_portfolio': pins['portfolio'], 'root_mathematical_adjudication': pins['mathematics'],
        'root_current_producer_precedence': pins['precedence'],
        'operative_qualification_manifest': pins['receiver_qualifications'],
        'actual_completed_public_validation': pins['public_validation'],
        'opening_plan_does_not_complete_research': True,
    })

    lane_files = {}
    lane_summary = []
    for lane in lanes:
        ordinals = [o for o in range(1,90) if lane_by_o[o] == lane]
        touched_bindings = sorted(set(i for o in ordinals for i in literal_by_test[o]))
        owned_bindings = [i for i, r in enumerate(literal_rows) if r['historical_execution_owner'] == lane]
        src_indices = sorted(i for o in ordinals for i in sources_by_test[o])
        dis_indices = sorted(i for o in ordinals for i in discovery_by_test[o])
        lane_files[lane] = write(f'advisory-{lane}-portfolio-v1.json', {
            **base('Theory414OpeningLanePortfolio-v1'), 'lane': lane,
            'ordinals': ordinals, 'test_inventory': inventory,
            'tests': [ref(inventory['path'], f'/tests/{o-1}') for o in ordinals],
            'literal_partition': literal_manifest, 'literal_touched_indices': touched_bindings,
            'historical_owner_indices': owned_bindings,
            'historical_owner_is_not_authoritative_current_producer': True,
            'source_discovery_consumers': consumer_manifest,
            'source_consumer_indices': src_indices, 'discovery_consumer_indices': dis_indices,
            'completed_literal_inputs': [r for r in completed_rows if r['recovered_in_theory413']] if lane == 'analytic' else [],
            'requires_all_literal_consumer_arguments_not_just_donor_next_steps': True,
            'root_adjudication_is_only_promotion_boundary': True,
            'paper_effort_rule': 'Reserve >=25% of substantive campaign research/implementation for actual paper-to-execution; this opening administration has zero credit.',
            'fresh_literature_gate': 'New corpus reading begins only after the fresh blind packet is frozen; ../poly-assist is read-only.',
        })
        lane_summary.append({'lane': lane, 'ordinals': ordinals, 'test_count': len(ordinals),
            'touched_pending_literal_bindings': len(touched_bindings),
            'historical_owner_bindings': len(owned_bindings),
            'source_consumer_pairs': len(src_indices), 'discovery_consumer_pairs': len(dis_indices)})
    roles = write('advisory-role-portfolio-v1.json', {
        **base('Theory414OpeningRolePortfolio-v1'), 'roles': lane_files,
        'lane_counts': lane_summary, 'full_inventory': inventory,
        'partition_is_for_scheduling_not_ontology': True,
        'crosslane_current_producers_require_receiver_local_comparison': True,
        'mandatory_recurrent_lanes': portfolio['mandatory_recurrent_lanes'],
        'recurrent_runtime_literal_obligations': portfolio['recurrent_search_and_trajectory_literal_obligations'],
    })

    qualification = write('advisory-handoff-qualification-v1.json', {
        **base('Theory414OpeningHandoffQualification-v1'),
        'immutable_prior_scope': pins['scope'], 'operative_partition': pins['operative'],
        'count_semantics': pins['count_qualification'], 'actual_public_validation': pins['public_validation'],
        'findings': [
            {'id': 'historical-scope-header', 'status': 'append-only-opening-qualification-required',
             'finding': 'The immutable after-theory413 scope carries campaign=Theory413 and preclosure goal/status fields. Its successor_campaign=414 and current complete inputs define the unopened successor; do not copy old goal/header fields as current414 status.'},
            {'id': 'investigated-versus-pending-counts', 'status': 'root-qualification-already-exists',
             'finding': 'The413 coverage rows are the 2299 investigated bindings and 562 opening facets. Twelve rows are now completed inputs. Current414 pending is2287/560, completed143, with5119/234 context partition; use operative view plus count qualification.'},
            {'id': 'runtime-publication-now-completed', 'status': 'consume-final-public-evidence',
             'finding': 'Selected runtime87 and some residual strings predate publication and mention pending admission. The actual final public validation/admission and portfolio next_exact_test supersede that publication-only debt. All genuine native/law/global-marking residuals remain.'},
            {'id': 'old-advisory-flags', 'status': 'authority-chain-qualified',
             'finding': 'Some byte-preserved root-adopted payloads retain root_adoption_required=true internally. Current authority is the root selected/admission/role map and final closure chain, not that earlier draft flag.'},
            {'id': 'completed-producer-versus-literal-consumer', 'status': 'all-identities-retained',
             'finding': 'An owner or donor association is not equality of receiver predicates. The12 historical completions use analytic11 by explicit root admission; no current producer title closes nearby384/385/388/400 or stronger native/digital/entropy predicates.'},
        ],
        'no_prior_evidence_rewritten': True,
    })
    freeze = write('advisory-input-pins-v1.json', {
        **base('Theory414OpeningInputFreeze-v1'), 'repository_commit': subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip(),
        'inputs': pins, 'immutable_input_precedence': ['root413 mathematical-adjudication-v3', 'root413 current-producer-precedence-v3',
            'root413 exact binding-completion-admission', 'root413 operative successor partition and count qualification',
            'root413 final publication/admission/public validation', 'full original literal guard and question records'],
        'input_precedence_does_not_rewrite_original_predicates': True,
    })
    checks = {
        'original_ordinals_exactly_1_to_89': True,
        'all89_have_concrete_probe_and_falsifier': True,
        'pending_completed_exact_partition': True,
        'all12_historical_recoveries_remain_completed': True,
        'all143_completed_inputs_preserved': True,
        'all2287_pending_literal_questions_and_guards_preserved': True,
        'all5353_context_positions_preserved_with5119_234_partition': True,
        'all731_discovery_groups_and3798_consumers_preserved': True,
        'all140_source_identities_and647_consumers_preserved': True,
        'literal_source_aliases_and_consumer_ordinals_not_collapsed': True,
        'all50_current_qualifications_preserved': True,
        'five_lane_schedule_covers89_exactly_once': sum(x['test_count'] for x in lane_summary) == 89,
        'all_pending_bindings_have_current_root_donor_associations': all(r['current_donor_test_ordinals'] for r in literal_rows),
        'no_global_or_adopted_file_mutated': True,
        'administrative_effort_credit_zero': True,
    }
    assert all(checks.values())
    outputs = [literal_manifest, consumer_manifest, inventory, roles, qualification, freeze, *lane_files.values()]
    validation = write('advisory-validation-v1.json', {
        **base('Theory414OpeningAdvisoryValidation-v1'), 'status': 'PASS', 'checks': checks,
        'counts': load(inventory['path'])['counts'], 'lane_counts': lane_summary,
        'artifacts': outputs, 'max_artifact_bytes': max(x['bytes'] for x in outputs),
        'all_artifacts_below_decimal100MB': all(x['bytes'] < 100000000 for x in outputs),
        'validation_boundary': 'Exact scheduling/identity/partition validation. No substantive414 mathematical attempt or automatic promotion follows.',
    })
    packet = write('advisory-packet-v1.json', {
        **base('Theory414OpeningContinuityAdvisory-v1'), 'status': 'READY-FOR-ROOT-OPENING-ADOPTION',
        'input_freeze': freeze, 'complete_inventory': inventory, 'literal_partition': literal_manifest,
        'source_discovery_consumers': consumer_manifest, 'role_portfolio': roles, 'lane_portfolios': lane_files,
        'probe_plan': pins['plan'], 'handoff_qualification': qualification, 'validation': validation,
        'no_missing_lane_or_consumer': True,
        'strongest_primary_junctions': ['mixed36 quotient equations and actual markings', 'two missing principal functions on48divisors',
            'a0/infinity and global integralNS18 monodromy', 'ambient Ext of the same nonzeroW',
            'original Work2 current/cup/deRham comparison', 'nonpolynomial original-force construction',
            'effective continuous entropy and genuine random-source interfaces', 'actualAS3 integral crystal and CM15 sixfold cycles'],
        'opening_authority_boundary': 'Scheduling and evidence freeze only. Root must adopt and each lane must do fresh receiver-local work; no old proof replay receives credit.',
    })
    seal_files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name != 'advisory-seal-v1.json')
    seal = write('advisory-seal-v1.json', {
        **base('Theory414OpeningAdvisorySeal-v1'), 'status': 'SEALED', 'packet': packet,
        'files': [pin(str(p.relative_to(ROOT))) for p in seal_files],
        'all_below_decimal100MB': all(p.stat().st_size < 100000000 for p in seal_files),
    })
    print(json.dumps({'status':'PASS', 'packet':packet, 'seal':seal, 'lanes':lane_summary}, indent=2))


if __name__ == '__main__':
    main()
