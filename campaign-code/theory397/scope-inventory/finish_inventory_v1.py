#!/usr/bin/env python3
"""Reconstruct generated routing sets separately, then seal the advisory packet."""
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
checks = []


def load(path):
    return json.loads((ROOT / path).read_text())


def local(name):
    return str((OUT / name).relative_to(ROOT))


def pin(path):
    data = (ROOT / path).read_bytes()
    return {'path': str(path), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


def check(value, label):
    if not value:
        raise AssertionError(label)
    checks.append(label)


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + '\n')


A = load(local('fullrouting-advisory-v1.json'))
I = load(A['complete_inventory']['path'])
D = load(A['discovery_consumers']['path'])
S = load(A['source_obligations']['path'])
P = load(A['portfolio']['path'])
C = load(A['current_coverage']['path'])
H = load(A['historical_ownership']['path'])
F = load(A['literal_and_supplemental_sources']['path'])
R = load(A['selected_records']['path'])
L = load(A['local_debt_lifecycle']['path'])
Q = load(A['complete_scope']['path'])
for name, obj in [('routing', A), ('inventory', I), ('discovery', D), ('source', S)]:
    check(obj['root_adjudicated'] is False and obj['automatic_promotions'] == 0, 'advisory authority:' + name)
for key in ['complete_inventory', 'discovery_consumers', 'source_obligations', 'portfolio', 'current_coverage', 'historical_ownership', 'literal_and_supplemental_sources', 'selected_records', 'local_debt_lifecycle', 'complete_scope']:
    check(pin(A[key]['path']) == A[key], 'current exact pin:' + key)
owners = {}
for field, count in [('test_ordinals', 74), ('literal_source_action_ordinals', 46), ('supplemental_source_ids', 23), ('binding_pairs', 2290)]:
    pairs = [(tuple(v) if isinstance(v, list) else v, lane) for lane, data in A['lanes'].items() for v in data[field]]
    check(len(pairs) == len(dict(pairs)) == count, 'complete disjoint owners:' + field)
    owners[field] = dict(pairs)
    for lane, old in H['lanes'].items():
        check(all(owners[field][tuple(v) if isinstance(v, list) else v] == lane for v in old[field]), 'every inherited owner preserved:' + lane + ':' + field)
check(set(owners['binding_pairs']) == {(r['commitment_id'], r['facet_id']) for r in C['rows']}, 'exact active binding identities')
check(set(owners['test_ordinals']) == set(range(1, 75)), 'exact test identities')
check(set(owners['literal_source_action_ordinals']) == set(range(46)), 'exact literal source identities')
check(set(owners['supplemental_source_ids']) == {x['id'] for x in F['additional_source_followups']}, 'exact supplemental identities')
for row, test, selected in zip(I['tests'], P['tests'], R['records']):
    n = test['ordinal']
    check(row['id'] == test['id'] and row['ordinal'] == n and row['primary_owner'] == owners['test_ordinals'][n], 'current test:' + str(n))
    check(row['current_guards'] == test['current_qualified_guards'] and row['current_exact_residuals'] == test['current_exact_residuals'], 'current guards/residuals:' + str(n))
    check(row['actual_receiver'] == selected['actual_receiver'] and row['current_producer_title'] == selected['title'], 'current receiver/title:' + str(n))
    target = row['full_binding_links_ref']
    residual = load(target['manifest']['path'])['rows'][int(target['json_pointer'].rsplit('/', 1)[1])]
    check(residual['record_id'] == selected['id'] and residual['record_id'] in test['consumes_record_ids'], 'residual by exact identity, not row order:' + str(n))
parent_ids = {q['commitment_id'] for q in Q['questions']}
registered = {cid for t in P['tests'] for cid in t['missing_registered_producer']['registered_commitment_ids']}
check(len(parent_ids) == 63 and {x['commitment_id'] for x in I['parents_not_directly_registered_by_tests']} == parent_ids - registered, 'all original parents including seven outside direct tests')
check(all(x['status'] == 'pending' and x['current_pass_required'] and not x['inventory_is_substantive_attempt'] for x in I['parents']), 'all63 new substantive passes required')
check(len(L['completed_bindings']) == 94, '94 completed inputs unchanged')
for row in D['discoveries']:
    expected = sorted(t['ordinal'] for t in P['tests'] if any(q['id'] == row['id'] for q in t.get('additional_discovery_questions', [])))
    check(row['consumer_test_ordinals'] == expected and row['consumer_lanes'] == sorted({owners['test_ordinals'][n] for n in expected}), 'current discovery complete consumers:' + row['id'])
check(len(D['discoveries']) == 26, '26 current discovery questions')
expected = {(q['discovery_id'], t['ordinal']) for t in P['tests'] for q in t.get('inherited_discovery_consumer_followups', [])}
check(len(D['inherited_consumer_pairs']) == len(expected) == 77 and {(q['discovery_id'], q['consumer_test_ordinal']) for q in D['inherited_consumer_pairs']} == expected, '77 inherited consumer pairs exactly conserved')
for row in S['literal_source_actions']:
    n = row['source_action_ordinal']
    expected = sorted(set(F['source_actions'][n]['candidate_successor_test_ordinals']) | {t['ordinal'] for t in P['tests'] if n in t['source_action_ordinals']})
    check(row['current_test_ordinals'] == expected and row['primary_owner'] == owners['literal_source_action_ordinals'][n], 'literal source ownership and consumers:' + str(n))
for row in S['additional_sources']:
    original = next(x for x in F['additional_source_followups'] if x['id'] == row['id'])
    expected = sorted(set(original['candidate_successor_test_ordinals']) | {t['ordinal'] for t in P['tests'] if row['id'] in t.get('new_source_co_consumers', [])})
    check(row['current_test_ordinals'] == expected and row['primary_owner'] == owners['supplemental_source_ids'][row['id']], 'supplement ownership and consumers:' + row['id'])
check(S['source13_primary_owner'] == S['source23_primary_owner'] == 'integral-history', 'source13 and23 exact primary ownership')
counts = A['complete_counts']
common = {'root_adjudicated': False, 'root_adoption_required': True, 'automatic_promotions': 0, 'authority': 'advisory-only'}
write('separate-validation-v1.json', dict(common, schema='Theory397SeparateInventoryValidation-v1', status='PASS-ADVISORY', counts=counts,
    checks=checks, validation_kind='Separate exact reconstruction by the same inventory agent; engineering consistency only.'))
lines = ['# Theory397 advisory routing inventory', '',
    'The captured clean Theory396 baseline is `' + A['baseline_commit'] + '`. Current roles resolve from the published396 input map, selected-records v4, continuity v2 and complete successor portfolio.', '',
    'All63 parents,556 facets,2290 active bindings,3311 literal clauses,5307 contexts,94 completed inputs,74 tests,46 literal sources,23 supplements,26 current discovery questions and77 inherited discovery-consumer pairs are retained. All inherited ownership is exact. Only the three appended source supplements receive new primary assignments.', '',
    '| Lane | Tests | Bindings | Literal sources | Supplements |', '|---|---:|---:|---:|---:|']
for lane, row in A['lanes'].items():
    lines.append(f"| {lane} | {len(row['test_ordinals'])} | {len(row['binding_pairs'])} | {len(row['literal_source_action_ordinals'])} | {len(row['supplemental_source_ids'])} |")
lines += ['', 'Pham routes to geometry; insertion to analytic with an integral-history guard consumer; coordinate memory to root-cantor with analytic test62 co-consumption. Literal source13 and source23 remain integral-history. Shared associations receive no duplicated execution credit.', '',
    'Current residual rows are sorted differently from tests; every test-to-residual link is resolved by exact record ID. All74 current receiver strings match the selected v4 records. Titles are retained from those records as display metadata. The immutable scope header20 supplement count is historical; current23 controls. The predecessor routing selected395 pointer controls ownership provenance only.', '',
    'Seven parents lack direct registration by the74 producer tests and still require full substantive passes: ' + ', '.join('`' + r['commitment_id'] + '` (' + r['primary_owner'] + ')' for r in I['parents_not_directly_registered_by_tests']) + '.', '',
    'This packet is a structural inventory with zero mathematical, source-reading or paper-to-execution credit. All original parent questions and partial bindings remain pending. Root alone may adopt routing or adjudicate mathematical claims. Fresh benchmark, source, continuity and trajectory lanes remain campaign obligations.', '',
    'Reproduce with `python campaign-code/theory397/scope-inventory/build_inventory_v1.py`, then `python campaign-code/theory397/scope-inventory/finish_inventory_v1.py`.', '']
(OUT / 'producer-watches-v1.md').write_text('\n'.join(lines))
names = ['build_inventory_v1.py', 'finish_inventory_v1.py', 'routing-advisory-v1.json', 'fullrouting-advisory-v1.json', 'routing-inventory-v1.json',
    'discovery-consumers-v1.json', 'source-obligations-v1.json', 'current-metadata-review-v1.json', 'validation-v1.json', 'separate-validation-v1.json', 'producer-watches-v1.md']
artifacts = [pin(local(name)) for name in names]
write('advisory-packet-v1.json', dict(common, schema='Theory397ScopeInventoryAdvisory-v1', status='PASS-ADVISORY', baseline_commit=A['baseline_commit'],
    counts=counts, artifacts=artifacts, ownership_reassignments=0, mathematical_research_completed=False, new_paper_reads=0,
    source_reading_or_implementation_credit=0, material_findings=['All inherited owners preserved; three appended sources explicitly routed.',
        '26 current discovery questions and77 inherited consumer pairs exactly covered.', 'All2290 bindings and3311 literal clauses retained with original predicates and current guards.',
        'Residual links use record identity because current residual ordering differs from test ordering.', 'All63 original parents still require substantive397 passes; seven have no direct test registration.']))
write('seal-v1.json', dict(common, schema='Theory397ScopeInventorySeal-v1', files=artifacts + [pin(local('advisory-packet-v1.json'))],
    only_owned_directory_written=True, no_commit_or_push=True, mathematical_attempt_or_promotion=False))
print(json.dumps({'status': 'PASS-ADVISORY-SEALED', 'checks': len(checks), 'files_sealed': len(artifacts) + 1,
    'sealed_bytes': sum(item['bytes'] for item in artifacts) + pin(local('advisory-packet-v1.json'))['bytes']}))
