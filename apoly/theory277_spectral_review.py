"""Independent exact weighted-root reconstruction; imports no author code."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from math import comb, factorial, prod


def boundary_energy(weights, moment):
    """Expand d^moment directly, then use sum of squared integral coefficients."""
    a, b, c = (x * moment for x in weights)
    coefficients = defaultdict(int)
    for i in range(a + 1):
        for j in range(b + 1):
            for k in range(c + 1):
                sign = -1 if (i + j + k) % 2 else 1
                coefficients[i + k, j + k] += sign * comb(a, i) * comb(b, j) * comb(c, k)
    return sum(v * v for v in coefficients.values())


def factorial_moment(weights, moment):
    a, b, c = (x * moment for x in weights)
    return Fraction(factorial(2 * a) * factorial(2 * b) * factorial(2 * c) * factorial(a + b + c),
                    factorial(a) * factorial(b) * factorial(c) * factorial(a + b) * factorial(b + c) * factorial(a + c))


def terminating_dixon(weights, moment):
    """Actual finite 3F2 term recursion, before invoking a summation formula."""
    A, B, C = sorted(x * moment for x in weights)
    term = total = Fraction(1)
    for k in range(2 * A):
        term *= Fraction((-2 * A + k) * (-A - B + k) * (-A - C + k),
                         (1 + B - A + k) * (1 + C - A + k) * (k + 1))
        total += term
    prefactor = (-1 if A % 2 else 1) * comb(2 * B, B - A) * comb(2 * C, C - A)
    return prefactor * total


def shapes(weights):
    a, b, c = weights
    numerator = (2 * a, 2 * b, 2 * c, a + b + c)
    denominator = (a, b, c, a + b, b + c, a + c)
    u = sorted(Fraction(j, n) for n in numerator for j in range(1, n + 1))
    v = sorted(Fraction(j, n) for n in denominator for j in range(1, n + 1))
    scale = Fraction(prod(n ** n for n in numerator), prod(n ** n for n in denominator))
    return u, v, scale


def exact_small_cover(weights, n):
    # These are exact squared chord lengths, not numerical Fourier samples.
    lengths = {2: (0, 4), 3: (0, 3, 3), 4: (0, 2, 4, 2)}[n]
    a, b, c = weights
    spectrum = [lengths[i] ** a * lengths[j] ** b * lengths[(i + j) % n] ** c
                for i in range(n) for j in range(n)]
    nonzero = sorted(x for x in spectrum if x)
    return {"weights": list(weights), "N": n, "nonzero_eigenvalues": nonzero,
            "rank": len(nonzero), "nullity": len(spectrum) - len(nonzero),
            "pdet": prod(nonzero), "normalized_trace": str(Fraction(sum(spectrum), n * n))}


def receipt():
    checks = 0
    for weights in product(range(1, 5), repeat=3):
        u, v, scale = shapes(weights)
        assert len(u) == len(v) == 3 * sum(weights)
        assert all(x <= y for x, y in zip(u, v))
        checks += 2
        for moment in range(4):
            actual = boundary_energy(weights, moment)
            assert actual == factorial_moment(weights, moment)
            assert actual == terminating_dixon(weights, moment)
            beta = scale ** moment
            for x, y in zip(u, v):
                for j in range(moment):
                    beta *= (x + j) / (y + j)
            assert beta == actual
            checks += 3
    covers = []
    for weights in ((1, 1, 1), (2, 1, 1), (2, 2, 2), (3, 2, 1), (4, 1, 1)):
        for n in (2, 3, 4):
            row = exact_small_cover(weights, n)
            assert row["rank"] == (n - 1) * (n - 2)
            assert row["nullity"] == 3 * n - 2
            assert row["pdet"] == n ** (2 * sum(weights) * (n - 2))
            checks += 3
            if sum(weights) == 6:
                covers.append(row)
    moments = [boundary_energy(w, 1) for w in ((2, 2, 2), (3, 2, 1), (4, 1, 1))]
    assert moments == [90, 120, 168]
    checks += 1
    return {"schema": "Theory277IndependentWeightedRootFinite-v1", "checks_passed": checks,
            "author_modules_imported": False, "moment_samples": 256, "shape_samples": 64,
            "exact_cover_samples": 15, "equal_total_group_first_moments": moments,
            "equal_total_cover_spectra": covers, "automatic_promotions": 0,
            "mathematical_family_count": 1, "analytic_theorem_proved_by_execution": False}


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
