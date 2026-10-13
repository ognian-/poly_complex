"""Read-only independent current-packet and exact-continuity integrity audit.

The only outputs are under this directory.  Byte and decoded JSON caches last
one invocation; every supplied digest is compared to original file bytes.
No transitive traversal of historical mathematics and no authority writes.
"""
from pathlib import Path
import gzip
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BASE = ROOT / 'campaign-code/theory398'
raw_cache = {}
json_cache = {}
checked_refs = []
checks = []

def path(x):
    p = Path(x['path'] if isinstance(x, dict) else x)
    return p if p.is_absolute() else ROOT / p

def raw(x):
    p = path(x).resolve()
    if p not in raw_cache:
        b = p.read_bytes()
        raw_cache[p] = (b, hashlib.sha256(b).hexdigest())
    b, sha = raw_cache[p]
    if isinstance(x, dict):
        assert sha == x['sha256'], ('digest', x['path'])
        if 'bytes' in x:
            assert len(b) == x['bytes'], ('bytes', x['path'])
        checked_refs.append(str(p))
    return b

def read(x):
    b = raw(x)
    p = path(x).resolve()
    if p not in json_cache:
        json_cache[p] = json.loads(gzip.decompress(b) if p.suffix == '.gz' else b)
    return json_cache[p]

def pin(x):
    p = path(x).resolve()
    b = raw(p)
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b),
                sha256=hashlib.sha256(b).hexdigest())

def canonical(x):
    return (json.dumps(x, sort_keys=True, ensure_ascii=False,
                       separators=(',', ':'), allow_nan=False) + '\n').encode()

def save(name, x):
    p = HERE / name
    b = canonical(x)
    assert not p.exists() or p.read_bytes() == b, ('append-only', name)
    p.write_bytes(b)

def visit(x, pointers=False):
    if isinstance(x, dict):
        if isinstance(x.get('path'), str) and isinstance(x.get('sha256'), str):
            raw(x)
        if pointers and 'json_pointer' in x and 'manifest' in x:
            v = read(x['manifest'])
            for k in x['json_pointer'].split('/')[1:]:
                k = k.replace('~1', '/').replace('~0', '~')
                v = v[int(k)] if isinstance(v, list) else v[k]
        for y in x.values():
            visit(y, pointers)
    elif isinstance(x, list):
        for y in x:
            visit(y, pointers)

def require(x, label):
    assert x, label
    checks.append(label)

def pairs(rows):
    return [(r['commitment_id'], r['facet_id']) for r in rows]

def main():
    names = [
        'analytic/seal-v1.json', 'geometry/seal-v1.json',
        'integral-history/seal-v1.json', 'root/cantor-primary-seal-v1.json',
        'root/cantor-primary-packet-v1.json', 'review-analytic/seal-v1.json',
        'review-analytic/seal-v2.json', 'review-geometry/seal-v1.json',
        'review-integral-root/seal-v1.json', 'review-runtime/seal-v1.json',
        'surprise-continuity/memory-seal-v1.json',
        'root/selected-records-input-v2.json',
        'root/receiver-precision-adjudication-v1.json',
        'root/candidate-service-contracts-v1.json',
        'review-runtime/review-v1.json',
        'review-runtime/trajectory/evaluation-v1.json',
        'review-runtime/trajectory/publication-qualification-v1.json',
        'continuity-review/seal-v1.json',
        'continuity-review/current-role-map-v1.json',
        'continuity-review/final-inputs-v1.json',
        'continuity-review/source-action-addenda-v1.json',
        'root/publication-decisions-v1.json',
    ]
    for n in names:
        visit(read(BASE / n))
    sel = read(BASE / 'root/selected-records-input-v2.json')
    visit(sel, pointers=True)
    records = sel['records']
    require(len(records) == 75 and [r['ordinal'] for r in records] == list(range(1, 76)), '75 ordered current root records')
    require(len({r['id'] for r in records}) == 75, 'unique record identifiers')
    require(all(r['root_adjudicated'] and r['automatic_promotions'] == 0 for r in records), 'explicit root adjudication, no automatic promotions')
    require(all(not r['native_composable'] and r['native_ports'] == 0 and not r['full_parent_closed'] for r in records), 'no inferred native or whole-parent closure')
    require(all(r['actual_receiver'] and r['guards'] and r['remaining_operand'] and r['next_exact_test'] and r['evidence'] for r in records), 'all current records retain receiver, evidence, guards and successor')

    # Independently compare the complete identity and predicate view with the
    # frozen opening questions and previous operative/lifecycle objects.
    scope = read(BASE / 'execution-scope-v1.json')
    role = read(BASE / 'continuity-review/current-role-map-v1.json')
    rr = role['current_roles']
    require(role['root_selected'] == pin(BASE / 'root/selected-records-input-v2.json'), 'continuity consumes actual root selection v2')
    coverage = read(rr['complete_binding_supplement'])
    probes = read(rr['current_binding_probes'])
    questions = read(BASE / 'continuity-review/literal-producer-questions-v1.json.gz')['rows']
    rows = coverage['rows']
    expected = set(map(tuple, read(scope['operative_binding_view'])['operative_pairs']))
    require(len(rows) == len(set(pairs(rows))) == 2288 and set(pairs(rows)) == expected, 'all2288 exact operative pairs conserved without duplication')
    require(len({r['facet_id'] for r in rows}) == 555, 'all555 operative facets retained')
    parent = read(rr['current_parent_passes'])['parents']
    require(len(parent) == 63 and {r['commitment_id'] for r in parent} == {r['commitment_id'] for r in rows} == set(scope['must_attempt_commitment_ids']), 'all63 exact parents conserved')
    require(set(range(2290)) - {r['binding_index'] for r in rows} == {195, 1209}, 'historical index gaps preserved')
    require(len(probes['rows']) == len(questions) == len(rows), 'one question and investigation per exact pair')
    for i, (q, b, p) in enumerate(zip(questions, rows, probes['rows'])):
        assert pairs([b]) == pairs([q]) == pairs([p])
        assert b['binding_index'] == q['binding_index'] == p['binding_index']
        assert b['current_array_index'] == p['current_array_index'] == i
        assert b['all_context_indices'] == q['all_historical_context_indices']
        for old, current in [('literal_facet_question', 'original_question'),
                             ('literal_completion_test', 'original_completion_test'),
                             ('original_parent_question', 'original_parent_question'),
                             ('original_parent_completion_test', 'original_parent_completion_test')]:
            assert q[old] == b[current], (i, old)
        assert q['query_sha256'] == b['query_sha256'] == p['question_sha256']
        assert not b['facet_closed'] and not b['broader_parent_closed']
        assert not b['original_literal_guard_executed'] and not p['whole_binding_closed']
        assert b['automatic_promotions'] == 0
        for x in b['current_residual']['current_primary_remaining']:
            for key in ['root_record', 'remaining_operand_ref', 'next_exact_test_ref']:
                assert x[key]['manifest'] == role['root_selected']
    checks.append('all2288 original questions, parent predicates, query digests and current residual references agree')
    contexts = [i for r in rows for i in r['all_context_indices']]
    require(len(contexts) == len(set(contexts)) == 5211, 'all5211 distinct active context indices retained')
    lifecycle = read(rr['local_debt_lifecycle'])
    previous_lifecycle = read(scope['local_debt_lifecycle'])
    for key in ['completed_bindings', 'partial_completed_clauses', 'partial_transitions']:
        require(lifecycle[key] == previous_lifecycle[key], 'unchanged lifecycle prefix: ' + key)
    require(len(lifecycle['completed_bindings']) == 96 and len(lifecycle['new_completed_scoped_clauses']) == 75 and not lifecycle['new_exact_local_discharges'], '96 completed inputs and75 local clauses, zero whole-binding discharges')
    require(coverage['active_contexts'] + coverage['completed_input_contexts'] == coverage['historical_contexts'] == 5307, 'all5307 historical context occurrences conserved')

    sources = read(rr['source_followups'])
    old_sources = read(scope['complete_inputs']['literal_and_supplemental_sources'])
    require(sources['source_actions'] == old_sources['source_actions'] and len(sources['source_actions']) == 46, 'literal46 source records retained exactly')
    require(sources['additional_source_followups'][:25] == old_sources['additional_source_followups'] and len(sources['additional_source_followups']) == 27, 'supplemental25 prefix retained with exactly2 additions')
    tests = read(rr['successor_test_portfolio'])
    require(len(tests['tests']) == 75 and tests['successor_campaign'] == 399 and not tests['successor_opened'], 'complete75-test Theory399 successor frozen unopened')
    donors = read(BASE / 'continuity-review/reviewed-donor-guard-decisions-v1.json')['records']
    for c, t, d in zip(records, tests['tests'], donors):
        assert t['ordinal'] == c['ordinal'] and t['consumes_record_ids'] == [c['id']]
        assert t['current_exact_residuals'] == [c['remaining_operand']]
        assert t['current_qualified_guards'] == c['guards']
        assert t['next_exact_test'] == c['next_exact_test']
        for key, other in [('statement', 'current_statement'), ('actual_receiver', 'actual_receiver'), ('guards', 'guards'), ('remaining_operand', 'remaining_operand'), ('next_exact_test', 'next_exact_test')]:
            assert c[key] == d[other]
    checks.append('all75 source donor views and successor guards/residuals equal the root selection')
    inherited = read(BASE / 'opening-review/discovery-consumers-v1.json')
    consumers = read(rr['inherited_discovery_complete_consumers'])['rows']
    dpair = lambda xs: {(x['discovery_id'], x['consumer_test_ordinal']) for x in xs}
    require(len(consumers) == len(dpair(consumers)) == 287 and dpair(consumers) == dpair(inherited['consumer_pairs']), 'all287 inherited discovery-consumer pairs conserved')
    discoveries = read(rr['new_discovery_handoff'])['questions']
    require(len(discoveries) == len({d['id'] for d in discoveries}) == 102 and sum(len(d['tests']) for d in discoveries) == 548, '102 unique discovery groups and548 required consumer pairs')
    require({d['id'] for d in inherited['discoveries']} <= {d['id'] for d in discoveries}, 'all51 inherited discovery groups survive')
    for j, d in enumerate(discoveries):
        assert d['tests'] and d['next_exact_test'] and not d['whole_parent_closed']
        assert len(d['tests']) == len(set(d['tests']))
        for n in d['tests']:
            matches = [x for x in tests['tests'][n-1]['additional_discovery_questions'] if x['id'] == d['id']]
            assert len(matches) == 1 and matches[0]['next_exact_test'] == d['next_exact_test']
            assert matches[0]['question']['manifest'] == rr['new_discovery_handoff']
            assert matches[0]['question']['json_pointer'] == '/questions/' + str(j)
    checks.append('all548 discovery consumers carry the full exact next question in successor tests')
    primary = read(BASE / 'surprise-continuity/continuity-audit-v1.json')['new_primary_discoveries']
    byid = {d['id']: d for d in discoveries}
    require(len(primary) == 50, '50 new primary groups independently enumerated')
    for d in primary:
        q = byid[d['id']]
        assert q['tests'] == d['consumer_test_ordinals'] and q['full_primary_discovery_before_qualification'] == d['full_record']
        assert set(q['declared_primary_next_questions_by_consumer']) == {str(n) for n in d['consumer_test_ordinals']}
        assert all(q['declared_primary_next_questions_by_consumer'].values())
    checks.append('all50 new primary groups preserve their original per-consumer questions')
    residuals = read(rr['residual_decisions'])['residual_targets']
    require(set(residuals) == {c['id'] for c in records}, 'all75 selected results have residual decision targets')
    union = set()
    for v in residuals.values():
        assert not v['new_pending_records'] and not v['full_parent_closed']
        for key in ['existing_bindings', 'cross_line_guard_bindings']:
            union.update(pairs(v[key]))
    require(union == expected, 'residual decision union covers exactly all2288 original pairs')
    require(len(canonical(coverage)) == 95092041 < 100000000, 'complete projected coverage remains below decimal100MB')

    runtime = read(BASE / 'review-runtime/review-v1.json')
    old_registry = read('atlas-deltas/theory397/checked-source-services-v1.json')['services']
    proposed = read(runtime['proposed_service_registry'])['services']
    require(len(old_registry) == 198 and len(proposed) == 200 and proposed[:198] == old_registry, '198 inherited service rows unchanged and two appended candidates')
    require(len({x['id'] for x in proposed}) == 200 and runtime['admitted_native_ports'] == runtime['new_native_rules'] == runtime['new_native_interfaces'] == 0, '200 unique proposed services and zero native additions')
    require(not runtime['public_admission_performed'] and not runtime['registry_mutated'], 'runtime review remained advisory without registry mutation')
    require(runtime['case_status_counts'] == {'checked': 10, 'guard-rejected': 21, 'preflight-rejected': 2}, '33 runtime cases retain explicit status counts')
    trajectory = read(runtime['trajectory_evaluation'])
    require(trajectory['canonical_cases'] == 21 and trajectory['raw_trajectory_records'] == 42 and trajectory['actual_checker_calls'] == 24, 'trajectory21 canonical cases42 traces24 actual calls')
    require(trajectory['training_effective_sample_size'] == 0 and not trajectory['training_performed'] and not trajectory['learned_model_used'] and not trajectory['ranking_gain_claimed'] and not trajectory['readiness_gate'], 'no training, ranking gain or readiness inferred')
    require(trajectory['leakage_audit']['companion_receipts_grouped'] and not trajectory['leakage_audit']['blind'] and not trajectory['temporal_holdout']['unseen_research_claim'] and not trajectory['whole_lineage_holdout']['generalization_claim'], 'conditioned availability holdouts with companion-family leakage qualification')
    budgets = []
    for value in trajectory['policy_results'].values():
        budgets.append((value['allocated_checker_budget'], value['actual_checker_calls']))
        for t in value['outcomes']:
            tr = read(t['trace'])
            assert tr['terminal_class'] == t['terminal_class'] and tr['checker_calls'] == t['checker_calls']
            # The runtime state schema intentionally uses no trailing newline;
            # evidence-file serialization below uses a newline.
            assert hashlib.sha256(canonical(tr['state_before'])[:-1]).hexdigest() == tr['state_before_sha256']
    require(budgets == [(20, 12), (20, 12)], 'equal checker budget for the two deterministic policies')
    halo = read(runtime['conditioned_halo'])['clients']
    require({c['client_id'] for c in halo} == {'classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid'}, 'all four conditioned halo clients present')
    require(sum(len(c['hard_obligations']) for c in halo) == 15 and all(o['status'] == 'open' for c in halo for o in c['hard_obligations']), 'all15 standing hard obligations remain open')

    decisions = read(BASE / 'root/publication-decisions-v1.json')
    ids = {c['id'] for c in records}
    require(decisions['root_adjudicated'] and decisions['automatic_promotions'] == 0 and decisions['record_count'] == decisions['successor_test_count'] == 75, 'explicit publication authority on75 current records')
    require(set(decisions['families']) == ids and set(decisions['families'].values()) <= ids and len(set(decisions['families'].values())) == 37, '37 conservative mathematical families cover75 records')
    grouped = [rid for g in decisions['work_groups'] for rid in g['record_ids']]
    require(len(decisions['work_groups']) == 14 and len(grouped) == len(set(grouped)) == 75 and set(grouped) == ids, '14 work groups partition75 current records')
    require(len(decisions['coordinates']) == 75 and {r[1] for r in decisions['coordinates']} == ids, '75 current typed coordinate entries')
    byrecord = {c['id']: c for c in records}
    for _, rid, payload in decisions['coordinates']:
        for key in ['actual_receiver', 'guards', 'remaining_operand', 'statement']:
            assert payload[key] == byrecord[rid][key]
    require(decisions['new_checked_services'] == 2 and decisions['new_native_interfaces'] == decisions['new_native_rules'] == decisions['new_whole_binding_closures'] == 0 and not decisions['new_exact_local_discharges'], 'two checked instances only, no native or whole-binding promotions')
    effort = decisions['effort_rows']
    total = sum(e['total'] for e in effort)
    protected = sum(e['protected'] for e in effort)
    require(total == 434 and protected == 151 and protected * 4 >= total, '151/434 retrospective paper-to-execution effort exceeds25percent floor')
    require(all(e['protected'] == 0 for e in effort[5:]), 'all skeptical/runtime/continuity/root-review repetitions receive zero protected credit')
    require(decisions['source_context']['literal_source_actions'] == 46 and decisions['source_context']['additional_source_followups'] == 27 and decisions['source_context']['source_association_not_execution'], 'source association is explicitly distinct from source execution')
    require(set(decisions['source_growth_records']) == {r['id'] for r in sources['additional_source_followups'][25:]} and set(decisions['source_growth_records'].values()) == {75}, 'both new paper applications attach to actual memory record75')

    # Detect mutation during the invocation without doubling all reads. Paths
    # are now rehashed once at the boundary, independent of reference frequency.
    for p, (b, sha) in raw_cache.items():
        assert p.is_file() and p.stat().st_size == len(b)
        with p.open('rb') as f:
            now = hashlib.file_digest(f, 'sha256').hexdigest()
        assert now == sha, ('changed during audit', str(p))
    save('validation-v1.json', dict(
        schema='Theory398IndependentFinalIntegrityValidation-v1', status='PASS-ADVISORY',
        automatic_promotions=0, no_authority_writes=True,
        scope='Current frozen packet bytes, actual current selection and exact successor conservation; not re-proving primary mathematics or validating future activation.',
        roots=[pin(BASE / n) for n in names], current_root_selected=pin(BASE / 'root/selected-records-input-v2.json'),
        verified_reference_occurrences=len(checked_refs), unique_hashed_files=len(raw_cache),
        unique_hashed_bytes=sum(len(v[0]) for v in raw_cache.values()),
        checks=checks, parents=63, facets=555, pending_bindings=2288, completed_inputs=96,
        active_contexts=5211, historical_contexts=5307, current_records=75,
        literal_sources=46, supplemental_sources=27, discovery_groups=102,
        discovery_consumer_pairs=548, inherited_discovery_consumer_pairs=287,
        proposed_services=200, new_separately_callable_candidates=2, native_additions=0,
        independent_binding_experiments_claimed=0, projected_compact_coverage_bytes=95092041,
        declared_effort=dict(protected=151,total=434,fraction='151/434',retrospective_estimate=True,duplicate_review_protected_credit=0),
        publication_decisions=pin(BASE / 'root/publication-decisions-v1.json'),
        remaining_boundary='Serializer apply, public activation, actual published exact partition and campaign closure remain separate gates.'
    ))
    print('PASS-ADVISORY', len(checks), 'checks;', len(raw_cache), 'unique files;', len(checked_refs), 'reference occurrences')

if __name__ == '__main__':
    main()
