#!/usr/bin/env python3
"""Independent final415 -> opening416 continuity inventory; advisory only.

Reads immutable full records and writes compact indices in this directory.
Nothing here supplies mathematical execution, literature, or promotion credit.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import gzip
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = '9f8c45d7229060f8a5b2d83d32fb60437cc2e61a'


@lru_cache(maxsize=None)
def pin(path):
    data = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(data), sha256=sha256(data).hexdigest())


def verify(reference):
    assert pin(reference['path']) == {k: reference[k] for k in ('path', 'bytes', 'sha256')}, reference


@lru_cache(maxsize=None)
def read(path):
    data = (ROOT / path).read_bytes()
    return json.loads(gzip.decompress(data) if path.endswith('.gz') else data)


def digest(value):
    return sha256((json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode()).hexdigest()


def pair(row):
    return row['commitment_id'], row['facet_id']


def ref(path, pointer):
    return dict(manifest=pin(path), json_pointer=pointer, full_record_preserved=True)


def save(name, value):
    path = OUT / name
    data = (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode()
    assert not path.exists() or path.read_bytes() == data, 'Append-only conflict: ' + str(path)
    path.write_bytes(data)
    return pin(str(path.relative_to(ROOT)))


S = 'planning/after-theory415/scope-v1.json'
P = 'campaign-code/theory415/root/successor-test-portfolio-v1.json'
V = 'campaign-code/theory415/root/operative-successor-view-v1.json'
C = 'campaign-code/theory410/review-continuity/complete-context-inventory-v1.json'
CP = 'campaign-code/theory415/root/current-producer-precedence-v3.json'
CR = 'campaign-code/theory415/root/current-context-role-map-v2.json'
A = 'campaign-code/theory415/review-continuity/advisory-packet-v3.json'
SEAL = 'campaign-code/theory415/review-continuity/seal-v1.json'
H = 'campaign-code/theory415/review-continuity/historical-analytic-current-peer-handoff-v1.json'
ALIASES = 'campaign-code/theory415/review-continuity/source-alias-identity-evidence-v1.json'
HALO = 'campaign-code/theory415/root/conditioned-halo-v1.json'
scope, portfolio, view = read(S), read(P), read(V)
B = portfolio['current_opening_operative_coverage']['path']
RAW = portfolio['raw_complete_binding_handoff']['path']
Q = portfolio['current_root_qualified_records']['path']
D = portfolio['new_discovery_handoff']['path']
F = portfolio['source_followups']['path']
SP = portfolio['source_consumer_probes']['path']
RT = portfolio['complete_receiver_routing']['path']
LD = scope['complete_current_inputs']['local_debt_lifecycle']['path']
coverage, raw, selected, discovery = read(B), read(RAW), read(Q)['records'], read(D)['questions']
sources, source_probes, routing = read(F), read(SP)['rows'], read(RT)['rows']
contexts, qualifications = read(C)['contexts'], read(CP)['qualifications']
pending, complete, historical = (set(map(tuple, view[k])) for k in ('operative_pairs', 'completed_local_pairs', 'all_historical_pairs'))

# Verify the actual immutable authority pins, never the obsolete execution field.
pins = {
    'complete_successor_scope': S, 'complete_successor_portfolio': P,
    'operative_partition': V, 'complete_context_inventory': C,
    'current_operative_binding_coverage': B, 'raw_literal_binding_history': RAW,
    'current_root_qualified_records': Q, 'complete_discoveries': D,
    'complete_sources': F, 'complete_source_consumers': SP,
    'complete_literal_routing': RT, 'current_context_roles': CR,
    'current_producer_precedence': CP, 'sealed_continuity_advisory': A,
    'continuity_seal': SEAL, 'historical_owner_current_peer': H,
    'source_alias_identity_evidence': ALIASES, 'local_debt_lifecycle': LD,
    'source_identity_merge_audit': 'campaign-code/theory415/review-continuity/source-identity-merge-audit-v1.json',
    'source_role_qualification': 'campaign-code/theory415/root/continuity-source-role-qualification-v1.json',
    'root_residual_handoff': scope['complete_current_inputs']['residual_handoff']['path'],
    'root_residual_decisions': scope['complete_current_inputs']['residual_decisions']['path'],
    'historical_receiver_qualifications': 'campaign-code/theory415/root/historical-qualification-admission-v1.json',
    'broad_benchmark_gates': HALO,
}
for reference in scope['complete_current_inputs'].values():
    verify(reference)
for key in ('current_root_qualified_records', 'current_opening_operative_coverage', 'raw_complete_binding_handoff',
            'previous_advisory', 'new_discovery_handoff', 'source_consumer_probes', 'source_followups', 'current_context_role_map'):
    verify(portfolio[key])
assert portfolio['current_context_role_map']['path'] == CR
for reference in read(CR)['roles'].values():
    verify(reference)
assert read(CR)['roles']['current_producer_precedence']['path'] == CP
for reference in read(SEAL)['files']:
    verify(reference)
verify(read(SEAL)['advisory'])
assert read(SEAL)['advisory']['path'] == A
assert subprocess.check_output(['git', 'cat-file', '-t', BASELINE], cwd=ROOT, text=True).strip() == 'commit'

# Complete original binding and context partition, including completed inputs.
assert pending.isdisjoint(complete) and pending | complete == historical
assert (len(pending), len(complete), len(historical)) == (2275, 155, 2430)
assert len({p[0] for p in pending}) == 63 and len({p[1] for p in pending}) == 558
assert len(coverage['rows']) == 2275 and {pair(r) for r in coverage['rows']} == pending
assert len(raw['rows']) == len(routing) == 2299
raw_index = {pair(r): i for i, r in enumerate(raw['rows'])}
route_index = {pair(r): i for i, r in enumerate(routing)}
assert set(raw_index) == set(route_index) and set(raw_index) - pending <= complete
assert len(set(raw_index) - pending) == 24
assert all(pair(c) in historical for c in contexts)
assert (len(contexts), sum(pair(c) in pending for c in contexts), sum(pair(c) in complete for c in contexts)) == (5353, 5070, 283)
assert {pair(r) for r in portfolio['completed_literal_inputs']} == complete
assert {pair(r) for r in read(LD)['completed_bindings']} == complete
assert all(r.get('broader_parent_closed', False) is False for r in portfolio['completed_literal_inputs'])
assert read(LD)['all_broad_original_parents_pending'] and read(LD)['new_whole_binding_closures'] == 0

# Exact test owners are read from current selected integration roles, with the
# previous opening role partition as an independent consistency check.
tests = portfolio['tests']
assert len(tests) == len(selected) == 89
assert [t['ordinal'] for t in tests] == list(range(1, 90))
role_buckets = defaultdict(list)
for q in selected:
    role_buckets[q['integration_lane']].append(q['ordinal'])
roles = dict(role_buckets)
assert roles == read('campaign-code/theory415/root/opening/inventory-v1.json')['role_test_ordinals']
assert sorted(n for ns in roles.values() for n in ns) == list(range(1, 90))
owners = {n: role for role, ns in roles.items() for n in ns}
assert {r['record_id'] for r in portfolio['complete_consumption_mapping']} == {r['id'] for r in selected}
for i, (t, q) in enumerate(zip(tests, selected)):
    assert t['consumes_record_ids'] == [q['id']]
    assert t['next_exact_test'] == q['next_exact_test'] == t['preserved_current_next_exact_test']
    assert t['current_record_next_exact_test_is_historical_after_current_closure'] is False
    assert t['completed_results_are_inputs'] and t['historical_missing_operands_are_inputs_not_reasserted']
    assert t['broader_parents_remain_open']

# Reconstruct both consumer universes independently of inherited scope counts.
discovery_pairs = {(q['id'], n) for q in discovery for n in q['tests']}
assert len(discovery) == len({q['id'] for q in discovery}) == 813
assert len(discovery_pairs) == 4330
test_discovery_pairs = {(q['id'], t['ordinal']) for t in tests for q in t['additional_discovery_questions']}
assert test_discovery_pairs == discovery_pairs
old_discovery = read('campaign-code/theory414/review-continuity/complete-discovery-handoff-v1.json')['questions']
old_discovery_pairs = {(q['id'], n) for q in old_discovery for n in q['tests']}
assert len(old_discovery_pairs) == 4022 and old_discovery_pairs <= discovery_pairs
assert {q['id'] for q in old_discovery} <= {q['id'] for q in discovery}
source_pairs = {(r['source_kind'], str(r['source_id']), r['consumer_test_ordinal']) for r in source_probes}
assert len(source_pairs) == len(source_probes) == 847
test_source_pairs = {(r['source_kind'], str(r['source_id']), t['ordinal']) for t in tests for r in t['source_specific_consumer_followups']}
assert source_pairs == test_source_pairs
source_ids = {('literal', str(r['source_action_ordinal'])) for r in sources['source_actions']}
source_ids |= {('supplemental', str(r['id'])) for r in sources['additional_source_followups']}
assert len(sources['source_actions']) == 46 and len(sources['additional_source_followups']) == 105 and len(source_ids) == 151
assert {(k, i) for k, i, _ in source_pairs} == source_ids
old_source_pairs = {(r['source_kind'], str(r['source_id']), r['consumer_test_ordinal']) for r in read('campaign-code/theory414/review-continuity/source-consumer-probes-v1.json')['rows']}
assert len(old_source_pairs) == 761 and old_source_pairs <= source_pairs
alias_rows = read(ALIASES)['alias_rows']
assert len(alias_rows) == 9
assert all((r['source_kind'], str(r['canonical_id'])) in source_ids for r in alias_rows)
assert all(r['all_application_questions_and_consumers_preserved'] and r['new_paper_credit'] == 0 for r in alias_rows)

literal_rows, watched_rows = [], []
watch_roles, literal_owners = Counter(), Counter()
context_by_pair = defaultdict(list)
for i, c in enumerate(contexts):
    context_by_pair[pair(c)].append(i)
for i, row in enumerate(coverage['rows']):
    p = pair(row)
    assert raw['rows'][raw_index[p]] == row
    assert set(row['all_context_indices']) == set(context_by_pair[p])
    assert row['original_completion_test'] and row['original_parent_completion_test'] and row['original_question']
    assert row['broader_parent_closed'] is False and row['facet_closed'] is False
    ri = route_index[p]
    rr = routing[ri]
    consumer_tests = sorted(rr['current_changed_producer_test_ordinals'])
    assert consumer_tests and set(consumer_tests) <= set(owners)
    literal_owners[row['lane']] += 1
    item = dict(commitment_id=p[0], facet_id=p[1], operative_row=i,
        raw_row=raw_index[p], routing_row=ri, all_context_indices=context_by_pair[p],
        historical_owner=row['lane'], current_producer_test_ordinals=consumer_tests,
        current_producer_roles=sorted({owners[n] for n in consumer_tests}),
        original_question_sha256=digest(row['original_question']),
        original_completion_predicate_sha256=digest(row['original_completion_test']),
        original_parent_completion_predicate_sha256=digest(row['original_parent_completion_test']))
    literal_rows.append(item)
    if row['current_watched_producer_passes']:
        for w in row['current_watched_producer_passes']:
            watch_roles[w['role']] += 1
        watched_rows.append(dict(commitment_id=p[0], facet_id=p[1], operative_row=i,
            historical_owner=row['lane'], watched_passes=row['current_watched_producer_passes'],
            parent_level_producer_indices_field='/rows/'+str(i)+'/all_parent_level_new_producers',
            crosslane_join_field='/rows/'+str(i)+'/current_crosslane_join'))
assert len(read(H)['rows']) == 31 and all(pair(r) in pending for r in read(H)['rows'])

# Preserve original parent questions, dependencies, watches and completion tests.
assert len(scope['questions']) == 63 and {q['commitment_id'] for q in scope['questions']} == {p[0] for p in pending}
parent_rows = []
for i, q in enumerate(scope['questions']):
    assert q['status'] != 'completed' and q['completion_test']
    parent_rows.append(dict(commitment_id=q['commitment_id'], scope_question_index=i,
        original_full_question_ref=q['full_question_ref'],
        original_full_question_canonical_sha256=q['full_question_canonical_sha256'],
        original_completion_predicate_sha256=digest(q['completion_test']),
        watch_inputs=q['watch_inputs'], watch_lines=q['watch_lines'], dependencies=q['dependencies'],
        status=q['status']))

metric_path = 'campaign-code/theory415/review-continuity/bidomain-metric-consumer-addenda-v1.json'
delay_path = 'campaign-code/theory415/review-continuity/bidomain-delay-consumer-addenda-v1.json'
metric = {r['consumer_test_ordinal'] for r in read(metric_path)['rows']}
delay = {r['consumer_test_ordinal'] for r in read(delay_path)['rows']}
late = next(q for q in discovery if q['id'] == 't415-actual-bidomain-delayed-entropy-state-comparison')
assert len(metric) == 21 and len(delay) == 17 and delay < metric and set(late['tests']) == metric
assert metric - delay == {38, 39, 53, 83}
assert len(qualifications) == 27
halo = read(HALO)
assert len(halo['clients']) == 4 and halo['hard_gates'] == 15 and halo['hard_gates_closed'] == 0

counts = dict(tests=89, pending_parents=63, pending_pairs=2275, completed_input_pairs=155,
    all_historical_pairs=2430, pending_facets=558, contexts=5353, pending_contexts=5070,
    completed_contexts=283, literal_sources=46, supplemental_sources=105, source_identities=151,
    source_consumer_pairs=847, discovery_identities=813, discovery_consumer_pairs=4330,
    inherited_discovery_consumer_pairs=4022, added_discovery_consumer_pairs=308,
    inherited_source_consumer_pairs=761, added_source_consumer_pairs=86,
    raw_routed_bindings=2299, raw_rows_already_completed=24,
    source_aliases=9, current_producer_qualification_families=27,
    watched_pending_bindings=len(watched_rows), watched_pass_occurrences=sum(watch_roles.values()),
    historical_owner_current_peer_rows=31, broad_benchmark_gates=15, broad_gates_closed=0)
common = dict(automatic_promotions=0, root_adjudicated=False, root_adoption_required=True,
    substantive_research_effort=0, paper_execution_credit=0, new_mathematical_credit=0)

literal_pin = save('operative-opening-pairs-v1.json', dict(schema='Theory416OpeningLiteralInventory-v1', **common,
    exact_records=pin(B), raw_records=pin(RAW), routing_records=pin(RT), context_inventory=pin(C),
    rows=literal_rows, completed_inputs=ref(P, '/completed_literal_inputs'),
    all_completed_pairs=sorted(complete), original_fields_preserved_by_exact_reference=True))
watch_pin = save('watched-consumer-inventory-v1.json', dict(schema='Theory416OpeningWatchedConsumers-v1', **common,
    exact_records=pin(B), original_parent_records=pin(S), parents=parent_rows, rows=watched_rows,
    watched_pass_occurrences_by_role=dict(watch_roles), historical_literal_owner_counts=dict(literal_owners),
    historical_owner_current_peer=pin(H), historical_owner_is_not_exclusive_current_producer=True))
test_rows = []
for i, t in enumerate(tests):
    test_rows.append(dict(ordinal=t['ordinal'], id=t['id'], execution_role=owners[t['ordinal']],
        complete_original_test_ref=ref(P, '/tests/'+str(i)),
        current_completed_input_ref=ref(Q, '/records/'+str(i)),
        next_exact_test=t['next_exact_test'], missing_registered_producer=t['missing_registered_producer'],
        current_producer_qualification_indices=[j for j,q in enumerate(qualifications) if t['ordinal'] in q['consumer_test_ordinals']],
        literal_obligation_count=len(t['complete_literal_binding_obligations']),
        discovery_consumer_count=sum(n == t['ordinal'] for _,n in discovery_pairs),
        source_consumer_count=sum(n == t['ordinal'] for _,_,n in source_pairs)))
test_pin = save('test-role-inventory-v1.json', dict(schema='Theory416OpeningTestRoleInventory-v1', **common,
    role_test_ordinals=roles, full_portfolio=pin(P), current_producer_precedence=pin(CP), tests=test_rows))
source_rows=[]
for kind, key, idfield in [('literal','source_actions','source_action_ordinal'), ('supplemental','additional_source_followups','id')]:
    for i, row in enumerate(sources[key]):
        identity = str(row[idfield])
        source_rows.append(dict(kind=kind, id=row[idfield], full_source_pointer='/'+key+'/'+str(i),
            consumers=sorted(n for k, x, n in source_pairs if k==kind and x==identity)))
identity_pin = save('consumer-identity-inventory-v1.json', dict(schema='Theory416OpeningConsumerIdentityInventory-v1', **common,
    full_sources=pin(F), full_source_consumers=pin(SP), full_discoveries=pin(D),
    source_identities=source_rows, source_consumer_pairs=sorted(source_pairs),
    discovery_identities=[dict(id=q['id'], full_question_pointer='/questions/'+str(i), consumers=q['tests']) for i,q in enumerate(discovery)],
    explicit_aliases=read(ALIASES)['aliases'], exact_alias_evidence=pin(ALIASES),
    alias_dedup_never_discards_application_questions=True,
    new_followup_count_is_not_new_paper_count=True))

specific = save('current-producer-routing-v1.json', dict(schema='Theory416OpeningProducerRouting-v1', **common,
    current_context_roles=pin(CR), current_producer_precedence=pin(CP),
    qualification_consumers=[dict(id=q['id'], qualification_index=i, consumers=q['consumer_test_ordinals']) for i,q in enumerate(qualifications)],
    axis_bidomain_same_discovery=dict(id=late['id'], question_ref=ref(D,'/questions/'+str(discovery.index(late))),
        metric_consumers=sorted(metric), original_delayed_consumers=sorted(delay), added_metric_consumers=sorted(metric-delay),
        metric_comparisons=pin(metric_path), delayed_comparisons=pin(delay_path),
        distinct_original_and_changed_axis_receivers_preserved=True, new_discovery_identity=False),
    same_W_genus_two_correspondence=dict(
        proved_input='The involution (t,w)->(-t,-w) has quotient u=w/t, v=t²-4/t² with v²=(u³+1)(u³+9); this genus-two curve maps degree2 to Eplus and defines an explicit off-diagonal D×_Eplus D correspondence.',
        evidence=pin('campaign-code/theory415/geometry/same-W-conductor-derivation-v1.md'), evidence_start_line=84,
        geometry_consumers=[21,24,32,33,51,80,81,86],
        related_period_consumers=[32,52,80,81,84,85],
        potential_Fold_derived_composition_receiver='Retain this explicit curve correspondence as an available producer for genuine Fold/derived-composition comparison; its assembly maps and receiver-specific compatibility remain required.',
        guards=['The other sheet retains a square root; no rational automorphism of D is inferred.',
                'Not the original Work2 cochain marking or a new CM15 cycle.',
                'Global cross-Ext overlaps, ramification, local-to-global d2, Atiyah and reduced semiregularity remain pending.']),
    all15_broad_gates_remain_open=pin(HALO)))
phase_pin = save('opening-phase-qualification-v1.json', dict(schema='Theory416OpeningPhaseQualification-v1', **common,
    actual_clean_baseline_commit=BASELINE, actual_opening_counts=counts,
    frozen415_scope_counts=scope['counts'], historical_files_unchanged=True,
    qualifications=[
      'The frozen scope campaign/index/baseline describe Theory415; Theory416 is campaign3 of the active Theory414–417 goal.',
      'complete_current_inputs and root_theory415_successor_test_portfolio identify the full current inputs. current_execution_test_portfolio records executed415 and is historical for416.',
      'The frozen scope counts767discovery/4022consumers and144source/761consumers are inherited opening415 counts. Full final415 handoffs supply813/4330 and151/847 for opening416.',
      'The operative current mathematical context role map isv2; producer precedence isv3; sealed continuity advisory isv3 under seal-v1.',
      'required_lanes.current_freeze403 and predecessor blind freezes remain historical.416 requires its own fresh blind freeze before conditioned source/math work.',
      '155completed literal inputs and89current scoped records are consumed without replay credit.24raw literal rows already complete remain preserved inputs.',
      'All full original predicates, exact context occurrences, source aliases, consumer arguments and watched producer relations remain accessible by immutable references; no bare count substitutes for them.',
      'All15broad gates remain open. These indices are administrative continuity evidence only.']))
advisory = save('advisory-packet-v1.json', dict(schema='Theory416OpeningContinuityAdvisory-v1', **common,
    status='PASS-ADVISORY', actual_clean_baseline_commit=BASELINE, campaign_index=3,
    authorized_campaigns=[414,415,416,417], counts=counts, complete_inputs={k:pin(p) for k,p in pins.items()},
    role_test_ordinals=roles, operative_opening=literal_pin, watched_consumer_inventory=watch_pin,
    complete_test_inventory=test_pin, consumer_identity_inventory=identity_pin,
    current_producer_routing=specific, phase_qualification=phase_pin,
    no_global_files_modified=True, no_ledger_mutation=True,
    no_new_mathematical_or_literature_investigation=True,
    completed_inputs_consumed_without_reasserting_missing_operands=True,
    original_completion_predicates_preserved=True, no_silent_residual_loss=True,
    fresh_blind_work_is_separate=True, all15_broad_gates_remain_open=True,
    requirements=['Root must independently adopt current opening and role routing.',
      'Every retained commitment and consumer requires substantive current work under its exact original question and producer guards.',
      'At least25percent substantive effort must implement paper mechanisms; this inventory earns zero credit.']))
seal = save('seal-v1.json', dict(schema='Theory416OpeningContinuitySeal-v1', **common,
    advisory=advisory, files=[pin(str(p.relative_to(ROOT))) for p in sorted(OUT.iterdir()) if p.is_file() and p.name != 'seal-v1.json'],
    mutation_rule='Sealed bytes are immutable; corrections require a new version.'))
print(json.dumps(dict(status='PASS-ADVISORY', counts=counts, advisory=advisory, seal=seal), indent=2))
