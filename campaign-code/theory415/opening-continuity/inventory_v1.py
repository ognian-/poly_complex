#!/usr/bin/env python3
"""Read-only predecessor inventory; writes only this advisory directory."""
from pathlib import Path
import collections
import gzip
import hashlib
import json
from functools import lru_cache

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def read(path):
    p = ROOT / path
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix == '.gz' else p.read_bytes())


@lru_cache(maxsize=None)
def pin(path):
    p = ROOT / path
    b = p.read_bytes()
    return dict(path=str(path), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())


def verify(ref):
    assert pin(ref['path']) == ref, ref


def write(name, data):
    p = OUT / name
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    return pin(p.relative_to(ROOT))


def ref(p, pointer):
    return {'manifest': pin(p), 'json_pointer': pointer, 'full_record_preserved': True}


def pair(x):
    return (x['commitment_id'], x['facet_id'])


P = 'campaign-code/theory414/root/successor-test-portfolio-v1.json'
S = 'planning/after-theory414/scope-v1.json'
V = 'campaign-code/theory414/root/operative-successor-view-v1.json'
C = 'campaign-code/theory410/review-continuity/complete-context-inventory-v1.json'
Q = 'campaign-code/theory414/root/selected-records-input-v2.json'
B = 'campaign-code/theory414/review-continuity/complete-binding-supplement-v3.json.gz'
R = 'campaign-code/theory414/review-continuity/complete-binding-supplement-v1.json.gz'
D = 'campaign-code/theory414/review-continuity/complete-discovery-handoff-v1.json'
F = 'campaign-code/theory414/review-continuity/source-followups-v1.json'
SP = 'campaign-code/theory414/review-continuity/source-consumer-probes-v1.json'
IP = 'campaign-code/theory414/review-continuity/inherited-discovery-consumer-results-v1.json'
RT = 'campaign-code/theory414/review-continuity/literal-routing-repair-v1.json.gz'
portfolio, scope, view = read(P), read(S), read(V)
contexts, selected = read(C)['contexts'], read(Q)['records']
operative414, raw = read(B), read(R)
discovery, source, source_probes = read(D), read(F), read(SP)
inherited_discovery, routing = read(IP), read(RT)
pending = set(map(tuple, view['operative_pairs']))
complete = set(map(tuple, view['completed_local_pairs']))
historical = set(map(tuple, view['all_historical_pairs']))
assert pending.isdisjoint(complete) and pending | complete == historical
assert (len(pending), len(complete), len(historical)) == (2275,155,2430)
assert len(set(c['canonical_sha256'] for c in contexts)) <= len(contexts)
assert all(pair(c) in historical for c in contexts)
active_contexts = sum(pair(c) in pending for c in contexts)
completed_contexts = sum(pair(c) in complete for c in contexts)
assert (len(contexts), active_contexts, completed_contexts) == (5353,5070,283)
assert len({p[0] for p in pending}) == 63
assert len({p[1] for p in pending}) == 558
assert len(operative414['rows']) == 2287 and len(raw['rows']) == 2299
raw_index = {pair(x):(i,x) for i,x in enumerate(raw['rows'])}
assert len(raw_index) == 2299
assert all(raw_index[pair(x)][1] == x for x in operative414['rows'])
assert pending <= set(map(pair, operative414['rows']))
assert len(set(map(pair, operative414['rows'])) - pending) == 12
assert len(set(raw_index) - pending) == 24
assert (set(raw_index) - pending) <= complete
assert len(routing['rows']) == 2299
assert set(map(pair,routing['rows'])) == set(raw_index)
tests = portfolio['tests']
assert len(tests) == len(selected) == 89
assert [t['ordinal'] for t in tests] == list(range(1,90))
assert all(t['next_exact_test'] == selected[i]['next_exact_test'] for i,t in enumerate(tests))
assert all(t['preserved_current_next_exact_test'] == t['next_exact_test'] for t in tests)
assert all(t['current_record_next_exact_test_is_historical_after_current_closure'] is False for t in tests)
assert all(t['completed_results_are_inputs'] and t['historical_missing_operands_are_inputs_not_reasserted'] for t in tests)
assert len(portfolio['complete_consumption_mapping']) == 89
assert {r['record_id'] for r in portfolio['complete_consumption_mapping']} == {r['id'] for r in selected}
assert {pair(r) for r in portfolio['completed_literal_inputs']} == complete
questions = discovery['questions']
discovery_pairs = {(q['id'], t) for q in questions for t in q['tests']}
assert len(questions) == len({q['id'] for q in questions}) == 767
assert len(discovery_pairs) == 4022
old_discovery_pairs = {(r['discovery_id'], r['consumer_test_ordinal']) for r in inherited_discovery['rows']}
assert len(old_discovery_pairs) == 3798 and old_discovery_pairs <= discovery_pairs
assert len({i for i,t in old_discovery_pairs}) == 731
source_pairs = {(r['source_kind'],str(r['source_id']),r['consumer_test_ordinal']) for r in source_probes['rows']}
assert len(source_pairs) == len(source_probes['rows']) == 761
assert len(source['source_actions']) == 46 and len(source['additional_source_followups']) == 98
assert len({r['id'] for r in source['additional_source_followups']}) == 98
assert all(1 <= p[-1] <= 89 for p in source_pairs | discovery_pairs)
roles = read('campaign-code/theory414/root/opening/inventory-v1.json')['role_test_ordinals']
assert sorted(t for ts in roles.values() for t in ts) == list(range(1,90))
test_owner = {t:r for r,ts in roles.items() for t in ts}

role_paths = {
    'complete_successor_scope': S, 'successor_test_portfolio': P,
    'current_root_qualified_records': Q, 'operative_binding_view': V,
    'complete_context_inventory': C, 'complete_source_followups': F,
    'complete_source_consumer_probes': SP, 'complete_discovery_handoff': D,
    'inherited_discovery_consumer_results': IP, 'complete_literal_routing': RT,
    'historical_raw_binding_supplement_2299': R,
    'predecessor_opening_operative_supplement_2287': B,
    'current_coverage_count_qualification': 'campaign-code/theory414/root/count-semantics-qualification-v1.json',
    'current_qualified_coverage': 'campaign-code/theory414/root/complete-receiver-coverage-count-qualified-v1.json.gz',
    'current_input_versions': 'campaign-code/theory414/root/input-versions-v1.json',
    'current_noncyclic_mathematical_context_roles': 'campaign-code/theory414/root/current-context-role-map-v1.json',
    'current_producer_precedence': 'campaign-code/theory414/root/current-producer-precedence-v1.json',
    'current_mathematical_adjudication': 'campaign-code/theory414/root/mathematical-adjudication-v1.md',
    'current_continuity_advisory': 'campaign-code/theory414/review-continuity/advisory-packet-v3.json',
    'current_continuity_advisory_seal': 'campaign-code/theory414/review-continuity/seal-v3.json',
    'current_continuity_authority': 'campaign-code/theory414/root/continuity-authority-v2.md',
    'current_literal_variants': 'campaign-code/theory414/review-continuity/literal-variant-adjudications-v1.json',
    'current_historical_owner_reconciliation': 'campaign-code/theory414/review-continuity/historical-analytic-current-peer-handoff-v1.json',
    'current_late_discovery_reconciliation': 'campaign-code/theory414/review-continuity/late-inherited-discovery-reconciliation-v1.json',
    'current_discovery_identity_merges': 'campaign-code/theory414/review-continuity/discovery-view-identity-merges-v1.json',
    'current_successor_preservation': 'campaign-code/theory414/review-continuity/successor-preservation-v3.json',
    'current_source_alias_identity_evidence': 'campaign-code/theory414/review-continuity/source-alias-identity-evidence-v1.json',
    'current_source_identity_merge_audit': 'campaign-code/theory414/review-continuity/source-identity-merge-audit-v1.json',
    'current_50_historical_receiver_qualifications': 'campaign-code/theory414/root/reviewed-record-receiver-qualifications-v1.json',
    'current_local_debt_lifecycle': 'campaign-code/theory414/root/local-debt-lifecycle-v1.json',
    'current_residual_handoff': 'campaign-code/theory414/root/residual-handoff-v1.json',
    'current_runtime_admission': 'campaign-code/theory414/root/checked-service-admission-v1.json',
    'current_runtime_evidence_adoption': 'campaign-code/theory414/root/publication-evidence-adoption-v2.json',
    'current_source_role_qualification': 'campaign-code/theory414/root/continuity-source-role-qualification-v1.json',
    'current_source_growth_admission': 'campaign-code/theory414/root/source-growth-admission-v1.json',
    'current_historical_completion_admission': 'campaign-code/theory414/root/binding-completion-admission-v1.json',
}
pins = {k:pin(v) for k,v in role_paths.items()}
for r in scope['complete_current_inputs'].values(): verify(r)
for k in ['current_root_qualified_records','current_opening_operative_coverage','raw_complete_binding_handoff','previous_advisory','new_discovery_handoff','source_consumer_probes','source_followups','current_context_role_map']: verify(portfolio[k])

counts = dict(tests=89,pending_parents=63,pending_pairs=2275,completed_input_pairs=155,
    all_historical_pairs=2430,pending_facets=558,contexts=5353,pending_contexts=5070,
    completed_contexts=283,literal_sources=46,supplemental_sources=98,source_identities=144,
    source_consumer_pairs=761,discovery_identities=767,discovery_consumer_pairs=4022,
    inherited_discovery_consumer_pairs=3798,additional_discovery_consumer_pairs=224,
    inherited_source_consumer_pairs=647,additional_source_consumer_pairs=114,
    predecessor_raw_routed_bindings=2299,predecessor_opening_operative_bindings=2287,
    raw_rows_already_completed_before_415=24,literal_variants=601,
    historical_receiver_qualifications=50)
pending_rows = []
for i,x in enumerate(operative414['rows']):
    if pair(x) not in pending: continue
    pending_rows.append(dict(commitment_id=x['commitment_id'],facet_id=x['facet_id'],
        predecessor_operative_row_ref=ref(B,f'/rows/{i}'),
        predecessor_raw_array_index=raw_index[pair(x)][0],
        all_context_indices=x['all_context_indices']))
pending_pin = write('operative-opening-pairs-v1.json',dict(schema='Theory415AdvisoryOperativeOpeningPairs-v1',
    automatic_promotions=0,root_adoption_required=True,counts=counts,
    original_rows_preserved_by_exact_reference=True,rows=pending_rows,
    completed_local_pairs=sorted(complete),full_context_inventory=pin(C)))
test_rows=[]
for i,t in enumerate(tests):
    test_rows.append(dict(ordinal=t['ordinal'],id=t['id'],execution_role=test_owner[t['ordinal']],
       original_full_test_ref=ref(P,f'/tests/{i}'),current_qualified_record_ref=ref(Q,f'/records/{i}'),
       next_exact_test=t['next_exact_test'],current_completed_input_statement=selected[i]['statement'],
       original_test_all_fields_preserved=True,
       current_producer_qualification_refs=t['required_current_qualification_refs']))
test_pin=write('test-role-inventory-v1.json',dict(schema='Theory415AdvisoryTestRoleInventory-v1',
    automatic_promotions=0,root_adoption_required=True,roles=roles,tests=test_rows))
consumer_pin=write('consumer-identity-inventory-v1.json',dict(schema='Theory415AdvisoryConsumerIdentityInventory-v1',
    automatic_promotions=0,root_adoption_required=True,
    full_source_records=pin(F),full_source_consumer_records=pin(SP),full_discovery_records=pin(D),
    full_inherited_discovery_records=pin(IP),
    source_consumer_pairs=sorted(source_pairs),discovery_consumer_pairs=sorted(discovery_pairs),
    historical_execution_credit=0,current_execution_credit=0))
qualification=write('opening-phase-qualification-v1.json',dict(
    schema='Theory415AdvisoryOpeningPhaseQualification-v1',automatic_promotions=0,root_adoption_required=True,
    historical_files_unchanged=True,actual_415_opening_counts=counts,
    qualifications=[
      dict(id='scope-baseline-is-414-opening',historical_ref=ref(S,'/actual_clean_baseline_commit'),
           meaning='9056be6 is the frozen Theory414 opening baseline, not the Theory415 baseline. Root separately captured actual clean pushed Theory414 closure 2b853d8aef25d522f9d224df51fee018d18729b2.'),
      dict(id='scope-context-header-is-historical',historical_ref=ref(S,'/current_context_projection'),
           meaning='The frozen 182 completed / 5171 pending header is inherited history. The actual415 partition is 283 completed / 5070 pending, by exact pair membership in all5353 contexts.'),
      dict(id='scope-execution-portfolio-is-predecessor-execution',historical_ref=ref(S,'/current_execution_test_portfolio'),
           meaning='The execution-test-portfolio records414 execution.415 must consume the final root successor-test-portfolio, retaining all89 tests and their fields.'),
      dict(id='scope-current-input-description-retains-413-wording',historical_ref=ref(S,'/current_input_authority_qualification'),
           meaning='The frozen text says final413. Actual complete_current_inputs pins final414 artifacts; retain text as historical and use verified current pins for415.'),
      dict(id='raw2299-vs-414-opening2287-vs-415-opening2275',historical_ref=pin(R),
           meaning='Raw2299 includes12 predicates completed by413 and12 more recovered in414; 414 operative2287 includes the latter12.415 operative projection has2275. All24 removed rows remain completed inputs, with no415 proof or execution credit.'),
      dict(id='414-coverage-header-phase',historical_ref=pins['current_coverage_count_qualification'],
           meaning='414 investigation coverage describes its2287 opening rows/5119 active contexts; qualified234 completed opening contexts differs from283 completed at closure. Use415 operative projection and155/283 completed inputs.'),
      dict(id='all89-current-next-tests-operative',historical_ref=pin(P),
           meaning='Every final successor next_exact_test equals its selected-v2 mathematical next test and has historical-status false. Ordinal87 correction is already operative in final v3. No further rewriting of current tests is recommended.'),
      dict(id='historical-guards-current-producer-precedence',historical_ref=pins['current_producer_precedence'],
           meaning='Keep all historical source/discovery text and completion predicates. Apply all18 current producer families and50 historical receiver qualifications before interpreting missing operands; current constructions are supplied inputs, their broader receiver adapters remain pending.'),
      dict(id='selected-compact-Stein-v2',historical_ref=ref(Q,'/records/10'),
           meaning='Use selected-v2: law domain is connected open half-line (0,infinity), tests compactly supported, probability normalization fixed; singular laws allowed. Frozen selected-v1 sentence is historical and superseded.'),
      dict(id='old-blind-freeze-is-historical',historical_ref=ref(P,'/mandatory_recurrent_lanes/blind_benchmark_halo/current_freeze'),
           meaning='The403 blind packet is inherited history.415 requires its own fresh blind freeze before mathematical/literature research.'),
    ]))
advisory=write('advisory-packet-v1.json',dict(schema='Theory415OpeningContinuityInventory-v1',
    status='PASS-ADVISORY',root_adoption_required=True,automatic_promotions=0,
    counts=counts,complete_inputs=pins,role_test_ordinals=roles,operative_opening=pending_pin,
    complete_test_inventory=test_pin,consumer_identity_inventory=consumer_pin,phase_qualification=qualification,
    no_global_files_modified=True,no_ledger_mutation=True,no_new_mathematical_or_literature_investigation=True,
    substantive_research_effort=0,paper_execution_credit=0,
    inherited_qualified_mathematics_is_input=True,
    requirements=['Root adopt exact2275 operative pairs and155 completed inputs; retain all5353 contexts.',
      'Preserve all89 inherited full tests, all4022 discovery and761 source consumer pairs, all63 pending parents.',
      'Apply current producer precedence and historical-owner/current-peer reconciliation without changing historical guards.',
      'Freeze fresh415 blind packet before source/math investigation; retain at least25 percent actual substantive paper-to-execution effort.',
      'Do not count the12 historical365 proof recoveries or89 prior scoped conclusions as415 execution.']))
seal_paths=[str(p.relative_to(ROOT))for p in sorted(OUT.iterdir())if p.is_file() and p.name!='seal-v1.json']
write('seal-v1.json',dict(schema='Theory415AdvisoryInventorySeal-v1',automatic_promotions=0,
    root_adoption_required=True,files=[pin(p)for p in seal_paths]))
print(json.dumps({'status':'PASS-ADVISORY','counts':counts,'advisory':advisory},indent=2))
