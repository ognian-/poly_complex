"""Exact finite integer-moment controls; no original-clock evaluator."""
from fractions import Fraction
from functools import reduce
from math import factorial
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def compositions(n, k):
    if k == 1:
        yield (n,)
    else:
        for first in range(n + 1):
            for tail in compositions(n - first, k - 1):
                yield (first,) + tail


def rising(a, n):
    return reduce(lambda x, j: x * (a + j), range(n), Fraction(1))


def sum_moment(shapes, scales, n):
    total = Fraction(0)
    for ks in compositions(n, len(shapes)):
        term = Fraction(factorial(n))
        for a, theta, k in zip(shapes, scales, ks):
            term *= rising(a, k) * theta**k / factorial(k)
        total += term
    return total


def dirichlet_moment(shapes, scales, n):
    A = sum(shapes)
    c = Fraction(0)
    for ks in compositions(n, len(shapes)):
        term = Fraction(factorial(n), 1) / rising(A, n)
        for a, theta, k in zip(shapes, scales, ks):
            term *= theta**k * rising(a, k) / factorial(k)
        c += term
    return rising(A, n) * c


def laplace_coefficient_moment(shapes, scales, n):
    # Independent series multiplication of (1+theta*lambda)^(-a).
    coefficients = [Fraction(1)] + [Fraction(0)] * n
    for a, theta in zip(shapes, scales):
        factor = [(-theta)**j * rising(a, j) / factorial(j) for j in range(n+1)]
        coefficients = [sum(coefficients[k] * factor[j-k] for k in range(j+1))
                        for j in range(n+1)]
    return (-1)**n * factorial(n) * coefficients[n]


cases = []
for shapes, scales in [([Fraction(1), Fraction(1)], [Fraction(1), Fraction(1)]),
                       ([Fraction(1, 2), Fraction(3, 2)], [Fraction(2), Fraction(2)]),
                       ([Fraction(1, 2), Fraction(2), Fraction(3, 2)],
                        [Fraction(1), Fraction(2), Fraction(5)])]:
    for n in range(7):
        v = sum_moment(shapes, scales, n)
        assert v == dirichlet_moment(shapes, scales, n)
        assert v == laplace_coefficient_moment(shapes, scales, n)
        if len(set(scales)) == 1:
            assert v == scales[0]**n * rising(sum(shapes), n)
        cases.append({'shapes': list(map(str, shapes)), 'scales': list(map(str, scales)),
                      'moment_order': n, 'exact_sum_moment': str(v), 'status': 'PASS'})
assert sum_moment([Fraction(1)]*2, [Fraction(1)]*2, 1) == 2
assert sum_moment([Fraction(1)]*2, [Fraction(1)]*2, 2) == 6
proof = HERE / 'finite-Gamma-sum-Mellin-qualification-v1.md'
receipt = {'schema': 'Theory369FiniteGammaSumMellinQualification-v1', 'status': 'PASS',
           'exact_controls': cases, 'controls_count': len(cases),
           'sum_vs_product_hostile': {'sum_mean': 2, 'product_mean': 1,
                                     'sum_second_moment': 6, 'product_second_moment': 4},
           'analytic_proof': {'path': str(proof.relative_to(Path.cwd())),
                              'bytes': proof.stat().st_size,
                              'sha256': hashlib.sha256(proof.read_bytes()).hexdigest()},
           'authority': 'receiver-local written derivation plus exact rational finite moments',
           'original_clock_transfer': False, 'formal_verification': False,
           'automatic_promotions': 0}
(HERE / 'finite-Gamma-sum-Mellin-controls-v1.json').write_text(
    json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': 'PASS', 'exact_controls': len(cases)}))
