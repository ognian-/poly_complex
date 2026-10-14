"""Read-only evidence audit and independent advisory serialization.

No publication, lifecycle mutation, atlas promotion, or proof inference.
The historical completion judgments are explicitly frozen in proposal v2.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter, defaultdict
import copy, gzip, importlib.util, json, sys

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory413/'
OUT = D + 'review-publication/'
CACHE = {}
PINS = {}
CHECKS = []


def read(p):
    if p not in CACHE:
        b = (R / p).read_bytes()
        CACHE[p] = json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
    return CACHE[p]


def pin(p):
    if p not in PINS:
        b = (R / p).read_bytes()
        PINS[p] = dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
    return PINS[p]


def need(ok, label):
    CHECKS.append(dict(check=label, passed=bool(ok)))
    if not ok:
        raise AssertionError(label)


def check(ref):
    need(pin(ref['path']) == {k: ref[k] for k in ('path', 'bytes', 'sha256')},
         'Exact input pin: ' + ref['path'])


def walk(obj):
    if isinstance(obj, dict):
        if {'path', 'bytes', 'sha256'} <= obj.keys():
            check(obj)
        for value in obj.values():
            walk(value)
    elif isinstance(obj, list):
        for value in obj:
            walk(value)


def pointer(obj, address):
    for key in address.strip('/').split('/'):
        key = key.replace('~1', '/').replace('~0', '~')
        obj = obj[int(key)] if isinstance(obj, list) else obj[key]
    return obj


def resolve(ref):
    check(ref['manifest'])
    return pointer(read(ref['manifest']['path']), ref['json_pointer'])


def freeze(name, obj):
    p = OUT + name
    b = (json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode()
    target = R / p
    if target.exists():
        assert target.read_bytes() == b, 'Frozen advisory: ' + p
    else:
        target.write_bytes(b)
    return pin(p)


selected_path = D + 'root/selected-records-input-v1.json'
selected = read(selected_path)
selected_ref = pin(selected_path)
rows = selected['records']
roles = read(D + 'root/current-context-role-map-v1.json')['roles']
precedence_ref = roles['current_producer_precedence']
precedence = read(precedence_ref['path'])
recovery_path = OUT + 'historical-completion-recovery-proposal-v2.json'
recovery = read(recovery_path)
accepted = recovery['completed_bindings']
opening_ref = recovery['opening_operative_view']
opening = read(opening_ref['path'])
binding_path = 'campaign-code/theory412/review-continuity/complete-binding-supplement-v1.json.gz'
bindings = read(binding_path)['rows']
variant_path = 'campaign-code/theory412/review-continuity/literal-variant-adjudications-v1.json'
variants = read(variant_path)['rows']
math_path = D + 'review-math/per-record-adjudications-v1.json'
runtime_path = D + 'review-runtime/per-record-review-v1.json'
math = read(math_path)['records']
runtime = read(runtime_path)['records']
runtime = list(runtime.values()) if isinstance(runtime, dict) else runtime
reviews = {q['ordinal']: (math_path, q) for q in math}
for q in runtime:
    need(q['ordinal'] not in reviews, 'Disjoint independent review roles')
    reviews[q['ordinal']] = runtime_path, q

need(selected['root_adjudicated'] is True and selected['automatic_promotions'] == 0,
     'Root-selected authority is explicit')
need([r['ordinal'] for r in rows] == list(range(1, 90)), 'Exactly all89 selected ordinals')
need(set(reviews) == set(range(1, 90)), 'Fresh mathematical88 plus runtime1 reviews')
need(len({r['id'] for r in rows}) == 89, 'Selected identities unique')
walk(roles)
walk(recovery)
walk(precedence)
summaries = []
for r in rows:
    n = r['ordinal']
    review_path, q = reviews[n]
    candidate = resolve(r['original_candidate'])
    old = resolve(r['current_receiver_ref'])
    test = resolve(r['opening_test_ref'])
    qid = q.get('id', q.get('record_id', q.get('source_record_id')))
    need(candidate['ordinal'] == n and candidate['id'] == r['id'] == qid,
         'Exact candidate/review identity ' + str(n))
    need(r['consumes_record_ids'] == [old['id']] and test['ordinal'] == n,
         'Exact inherited receiver and test ' + str(n))
    statement = q.get('qualified_statement', q.get('accepted_statement'))
    need(r['statement'].startswith(statement), 'Reviewed statement retained ' + str(n))
    need(r['actual_receiver'] == candidate.get('actual_receiver', candidate.get('receiver')),
         'Declared receiver preserved ' + str(n))
    need(set(q.get('qualifications', q.get('guards', []))) <= set(r['guards']),
         'Independent qualifications retained ' + str(n))
    need(r['original_candidate_next_exact_test'] == candidate['next_exact_test'],
         'Historical candidate test preserved ' + str(n))
    need(r['root_adjudicated'] is True and r['automatic_promotions'] == 0
         and r['native_ports'] == 0 and r['native_composable'] is False
         and r['semantic_executable'] is False and r['full_parent_closed'] is False,
         'Scoped authority boundary ' + str(n))
    for item in precedence['qualifications']:
        if n in item['consumer_test_ordinals']:
            need(item['qualification'] in r['guards'], 'Operative precedence guard ' + str(n))
    need(review_path in {e['path'] for e in r['evidence']}, 'Exact review evidence ' + str(n))
    walk(r)
    summaries.append(dict(ordinal=n, id=r['id'], independent_review=pin(review_path),
                          selected_row_sha256=sha256(json.dumps(r, sort_keys=True,
                          separators=(',', ':'), ensure_ascii=False).encode()).hexdigest(),
                          historical_literal_recovery_consumer=(n == 11),
                          broad_parent_closed=False))

need('recovered' in rows[10]['title'].lower() and 'zero new proof or execution credit' in rows[10]['statement'],
     'Selected11 carries explicit historical recovery and zero new proof credit')
need(all('normalizer' not in rows[n-1]['title'].lower() and 'CIR' in rows[n-1]['title']
         for n in (30, 65)), 'State/PF titles30 and65 are receiver-correct')
need(all(not rows[n-1]['callable_services'] for n in (30, 65)),
     'No stale normalizer service association for30 or65')
need('obligations' in rows[30]['title'].lower(), 'Ordinal31 title retains conductor obligation')
service_path = D + 'root/record-service-associations-v2.json'
if not (R / service_path).exists():
    service_path = D + 'root/record-service-associations-v1.json'
service_map = read(service_path)['by_ordinal']
need(all(r['callable_services'] == service_map.get(str(r['ordinal']), []) for r in rows),
     'Selected service associations match explicit current root map')

selected_review = freeze('selected-records-review-v1.json', dict(
    schema='Theory413IndependentSelectedRecordsReview-v1', status='PASS',
    automatic_promotions=0, root_adjudicated=False, independent_of_primary=True,
    selection=selected_ref, selected_count=89, rows=summaries,
    lane_counts=dict(Counter(r['lane'] for r in rows)), unique_evidence_pins_verified=len(PINS),
    operative_context_roles=pin(D + 'root/current-context-role-map-v1.json'),
    current_precedence=precedence_ref, historical_qualification=roles['historical_qualification_admission'],
    service_associations=pin(service_path),
    whole_bindings_recovered=12, whole_parents_closed=0, new_proof_credit_for_recovery=0,
    metadata_qualification='Selected original_completion_tests_pending and compound-predicates-remain metadata describe broader residual scope. The exact twelve admitted historical literal predicates are completed by the separately pinned admission; these flags cannot reassert all2299 pending.',
    family_accounting='Twenty work containers and36 reviewer aliases are navigation. A conservative shared-producer connected-component quotient is not a mathematical-independence or training-sample count. Four executed runtime service families and ESS0 remain separate.',
    service_meaning='A guarded callable consumer association executes only the supplied service contract. Monodromy service links do not execute conic principal functions, quotient equations or whole geometric records.',
    checks=CHECKS.copy()))

accepted_pairs = {(r['commitment_id'], r['facet_id']) for r in accepted}
old_pairs = {tuple(p) for p in opening['completed_local_pairs']}
pending_pairs = {tuple(p) for p in opening['operative_pairs']}
historical_pairs = {tuple(p) for p in opening['all_historical_pairs']}
need(old_pairs.isdisjoint(pending_pairs) and old_pairs | pending_pairs == historical_pairs,
     'Opening exact historical partition')
need(accepted_pairs <= pending_pairs and len(accepted_pairs) == 12,
     'Only12 exact opening pending pairs recovered')
need({(b['commitment_id'], b['facet_id']) for b in bindings} == pending_pairs,
     'All2299 literal binding identities compared')
need(len(variants) == 601, 'All601 historical literal variants retained')
by_facet = defaultdict(list)
for i, v in enumerate(variants):
    by_facet[v['facet_id']].append(i)
literal = read(recovery['literal_questions']['path'])
for row in accepted:
    original = pointer(literal, row['literal_reference']['json_pointer'])
    need((original['commitment_id'], original['facet_id']) == (row['commitment_id'], row['facet_id']),
         'Recovered exact literal identity ' + row['commitment_id'] + '/' + row['facet_id'])
    for new, old in [('literal_facet_question', 'literal_facet_question'),
                     ('literal_completion_test', 'literal_completion_test'), ('literal_guards', 'guards')]:
        need(row[new] == original[old], 'Unchanged literal operand: ' + new)
    need(row['record_ids'] == ['t413-analytic-11'] and row['new_mathematical_proof_credit'] == 0
         and row['new_execution_credit'] == 0, 'Historical recovery attribution')

variant_rows = []
for i, v in enumerate(variants):
    matching = [b for b in bindings if b['facet_id'] == v['facet_id']
                and b['original_question'] == v['literal_question']
                and b['original_completion_test'] == v['literal_completion_test']]
    # Historical variants with no active exact pair remain history, not a new closure.
    ordinals = sorted({int(z['json_pointer'].split('/')[2]) + 1
                       for z in v.get('current_completed_components_are_inputs', [])
                       if z.get('json_pointer', '').startswith('/records/')})
    recovered = [r for r in accepted if r['facet_id'] == v['facet_id']
                 and r['literal_facet_question'] == v['literal_question']
                 and r['literal_completion_test'] == v['literal_completion_test']]
    if recovered:
        ordinals = sorted(set(ordinals) | {11})
    variant_rows.append(dict(variant_index=i, facet_id=v['facet_id'],
        literal_reference=dict(manifest=pin(variant_path), json_pointer=f'/rows/{i}', full_record_preserved=True),
        literal_question=v['literal_question'], literal_completion_test=v['literal_completion_test'],
        exact_opening_pairs=[[b['commitment_id'], b['facet_id']] for b in matching],
        recovered_pairs=[[r['commitment_id'], r['facet_id']] for r in recovered],
        current_selected_ordinals=ordinals,
        completed_inputs=[dict(ordinal=n, selected_record_id=rows[n-1]['id'],
                         accepted_statement_ref=dict(manifest=selected_ref, json_pointer=f'/records/{n-1}/statement'))
                         for n in ordinals],
        current_residual_interfaces=[dict(ordinal=n, residual=rows[n-1]['remaining_operand']) for n in ordinals],
        decision='EXACT-HISTORICAL-LITERAL-COMPLETION' if recovered else 'NO-ADDITIONAL-FULL-COMPLETION-ESTABLISHED-IN-THIS-REVIEW',
        decision_boundary='An unadmitted historical predicate is not asserted mathematically unproved. Current receiver-local inputs and residuals remain explicit; further historical proof recovery requires an exact proof-to-literal audit.',
        full_parent_closed=False, automatic_promotions=0))
variant_ref = freeze('per-predicate-review-v1.json', dict(
    schema='Theory413IndependentLiteralPredicateReview-v1', automatic_promotions=0,
    status='PASS-ADVISORY', selected_records=selected_ref, literal_variants=pin(variant_path),
    review_depth='Full literal-question/test and current receiver-interface comparison; selective deep proof reconstruction for historicalTV/channel recovery and named changed-frontier candidates. Historical sources are not replayed merely for trust.',
    semantic_review=pin(OUT + 'semantic-binding-review-v1.md'), rows=variant_rows,
    all601_variants_preserved=True, recovered_predicate_count=2, recovered_binding_count=12))

pair_rows = []
for i, b in enumerate(bindings):
    pair = b['commitment_id'], b['facet_id']
    candidates = by_facet[b['facet_id']]
    exact = [j for j in candidates if variants[j]['literal_question'] == b['original_question']
             and variants[j]['literal_completion_test'] == b['original_completion_test']]
    need(bool(exact), 'Exact variant match for opening pair ' + str(i))
    pair_rows.append(dict(commitment_id=pair[0], facet_id=pair[1], opening_array_index=i,
                         literal_ref=b['literal_question_and_guard_input'],
                         original_question=b['original_question'], original_completion_test=b['original_completion_test'],
                         variant_indices=exact, all_context_indices=b['all_context_indices'],
                         disposition='RECOVER-COMPLETED-HISTORICAL-LITERAL' if pair in accepted_pairs else 'PRESERVE-PENDING-WITH-CURRENT-SCOPED-INPUTS',
                         per_predicate_review=variant_ref, full_parent_closed=False))
pair_ref = freeze('per-binding-review-v1.json', dict(
    schema='Theory413IndependentExactPairReview-v1', automatic_promotions=0,
    opening_binding_manifest=pin(binding_path), selected_records=selected_ref,
    pending_opening_pairs=len(pending_pairs), recovered_pairs=len(accepted_pairs), rows=pair_rows))

local_review = dict(schema='Theory413IndependentExactBindingReview-v1', status='PASS-ADVISORY',
    automatic_promotions=0, root_adjudicated=False, independent_of_primary=True,
    recommendation='ACCEPT-EXACT-LITERAL-BINDINGS', selected_records=selected_ref,
    opening_operative_view=opening_ref, literal_questions=recovery['literal_questions'],
    accepted_bindings=accepted, bindings=accepted, record_ids=['t413-analytic-11'],
    new_producers=['t413-analytic-11'], meaning_of_new_producers='Current recovery consumer only; original mathematical producers are the two Theory365 theorems. No new proof or execution credit.',
    new_whole_binding_closures=len(accepted_pairs), broad_parent_closures=0,
    old_completed_inputs=len(old_pairs), total_completed_inputs=len(old_pairs | accepted_pairs),
    pending_bindings=len(pending_pairs - accepted_pairs), literal_predicates_compared=len(bindings),
    literal_variants_compared=len(variants), completed_prefix_exactly_preserved=True,
    do_not_rewrite_historical_record_or_contexts=True,
    preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,
    selected_record_review=selected_review, per_predicate_review=variant_ref, per_binding_review=pair_ref,
    recovery_proposal=pin(recovery_path), semantic_review=pin(OUT + 'semantic-binding-review-v1.md'),
    historical_contexts_reclassified_as_completed=len({j for r in accepted for j in r['all_context_indices']}),
    historical_contexts_deleted=0, new_mathematical_proof_credit=0, new_execution_credit=0,
    all_other_scoped_advances_preserved_as_inputs=True,
    no_zero_closure_quota=True, no_completion_from_titles_or_counts=True)
local_ref = freeze('local-binding-review-v1.json', local_review)
print(json.dumps(dict(status='PASS', selected_records=89, exact_opening_pairs=len(bindings),
                     historical_variants=len(variants), recovered_bindings=len(accepted_pairs),
                     pending=len(pending_pairs-accepted_pairs), completed=len(old_pairs|accepted_pairs),
                     unique_pins=len(PINS), local_review=local_ref)))
