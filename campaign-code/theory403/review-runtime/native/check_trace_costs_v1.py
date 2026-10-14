"""Read-only reconstruction of costs and exact finite-product enclosure checks."""
from fractions import Fraction as Q
from pathlib import Path
from review_native_v1 import D, R, read, save, pin, need


def inside(interval, value):
    return Q(interval['lo']) <= value <= Q(interval['hi'])


review = read(D / 'euler-review-v1.json')
rows = []
for p in review['native_execution_probes']:
    row = dict(case=p['id'], family='shared-Euler388',
        checker_budget=p['budget'], actual_checker_calls=p['actual_checker_calls'],
        native_receipt=p['receipt'], input=p['inputs']['given'],
        native_status=p['result_status'], incremental_arithmetic_nodes=[],
        shared_prefixes_preserved=True, finite_rational_factor_enclosures_checked=0,
        reciprocal_enclosure_checked=False)
    previous = []
    if p['expected_exit_code'] == 0:
        raw = read(p['raw_output']['path'])['result']['result']
        given = read(p['inputs']['given']['path'])[0]['value']
        for event in raw['events']:
            result = event['result']
            if result['status'] != 'constructed':
                row['incremental_arithmetic_nodes'].append(0)
                continue
            value = result['value']
            need(value['request'] == given, 'Native parameters differ from the typed supplied input')
            trace = value['trace']
            need(trace[:len(previous)] == previous, 'Shared trace prefix changed')
            row['incremental_arithmetic_nodes'].append(len(trace) - len(previous))
            previous = trace
            if value['sort'] == 'SharedEulerFactors388':
                a, b = Q(given['a']), Q(given['b'])
                for z, interval in zip((a, b, a + b), value['factors']):
                    exact = 1 / z
                    for j in range(1, given['n'] + 1):
                        exact *= Q(j) / (z + j)
                    need(inside(interval, exact), 'Exact rational finite product escaped enclosure')
                    row['finite_rational_factor_enclosures_checked'] += 1
            if value['sort'] == 'DirichletInterval388':
                interval, beta = value['interval'], value['Beta']
                need(Q(interval['lo']) <= 1 / Q(beta['hi']) and
                    Q(interval['hi']) >= 1 / Q(beta['lo']), 'Reciprocal enclosure failed')
                row['reciprocal_enclosure_checked'] = True
        need(len(raw['events']) == p['actual_checker_calls'], 'Callback count differs from event count')
    row['actual_arithmetic_nodes'] = sum(row['incremental_arithmetic_nodes'])
    row['terminal_class'] = ('invalid' if p['id'].startswith('hostile') else
        'validated' if p['result_status'] == 'constructed' else
        'useful-partial' if p['partial_construction_count'] else 'bounded-no-path')
    rows.append(row)
save('trajectory-cost-recommendations-v1.json', dict(
    schema='Theory403NativeTrajectoryCostRecommendations-v1', status='PASS',
    automatic_promotions=0, root_adjudicated=False, native_observations=pin(D / 'euler-review-v1.json'),
    implementation=pin(__file__), cases=rows,
    recommended_core_cases=['positive', 'beta-one-sixth-one-half', 'partial', 'hostile-zero-shape',
        'hostile-source-sort', 'zero-budget'],
    cumulative_trace_lengths_are_not_additive=True,
    actual_checker_calls=sum(r['actual_checker_calls'] for r in rows),
    actual_interval_arithmetic_nodes=sum(r['actual_arithmetic_nodes'] for r in rows),
    mathematical_families=1, training_effective_sample_size=0,
    authority='Exact rational finite-product and reciprocal enclosure checks plus callback/trace accounting only; no new Beta theorem, source-period identification, or native admission.',
    budget_qualification='Complete n192 execution costs3 callbacks and2334 interval primitives; two-call partial costs2333. Shared prefixes occur in companion receipts and count only once per invocation. Comparisons allocate the same per-case callback budget; service versus native primitive cost remains incommensurate unless separately reported.'))
print('PASS exact factor enclosures, reciprocal enclosures, and shared-prefix cost accounting.')
