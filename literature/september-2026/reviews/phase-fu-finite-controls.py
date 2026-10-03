"""Small exact/elementary guard controls, not verification of source theorems."""
from fractions import Fraction as F
from itertools import product
import json
import math


def rank(rows):
    a = [[F(x) for x in r] for r in rows]
    if not a:
        return 0
    k = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        divisor = a[k][j]
        a[k] = [x / divisor for x in a[k]]
        for i in range(len(a)):
            if i != k:
                m = a[i][j]
                a[i] = [x - m*y for x, y in zip(a[i], a[k])]
        k += 1
    return k


separation = []
for size in range(1, 8):
    coefficients = [[int(i == j) for j in range(size)] for i in range(size)]
    assert [rank(coefficients[:n]) for n in range(size+1)] == list(range(size+1))
    assert rank(coefficients) == size
    assert rank(coefficients[:-1]) < size
    separation.append(size)

cube_pairs = 0
for n in range(1, 7):
    vertices = list(product((0, 1), repeat=n))
    for u in vertices:
        for v in vertices:
            if all(x <= y for x, y in zip(u, v)) and sum(u) == sum(v):
                assert u == v
                cube_pairs += 1
assert (0, 1) != (1, 0) and sum((0, 1)) == sum((1, 0))
# Sum preservation alone does not preserve an addressed cube vertex.

windows = 0
for horizon in range(2, 11):
    for updates in range(1, 21):
        for depth in range(1, horizon):
            pairs = [(ell, k) for k in range(updates)
                     for ell in range(horizon)
                     if ell+updates-k == depth]
            assert len(pairs) == min(updates, depth)
            windows += 1
        assert all(ell+updates-k >= horizon
                   for k in range(max(0, updates-horizon+1))
                   for ell in range(horizon))

# Holding correlated metadata fixed differs from retaining only an outcome marginal.
actual = F(1)  # M=Z and label 1[M=Z].
redrawn = F(1, 2)  # Fresh fair Z, while original M is held fixed.
assert actual-redrawn == F(1, 2)

envelopes = 0
for observable in (0.01, 0.1, 0.5, 1, 2, 10, 100):
    alpha = 2-2*observable
    assert alpha < 2
    def envelope(a):
        t = 1-a/2
        return -a/2-t*math.log(t)-a/2*math.log(observable)
    optimum = observable-1-math.log(observable)
    assert math.isclose(envelope(alpha), optimum, abs_tol=1e-12, rel_tol=1e-12)
    assert optimum >= -1e-14
    for delta in (-0.01, -0.001, 0.001, 0.01):
        if alpha+delta < 2:
            assert envelope(alpha+delta) <= optimum+1e-12
    envelopes += 1

print(json.dumps({
    "schema": "SeptemberFiniteGuardControls-v1", "phase": "PhaseFU",
    "finite_separation_sizes": separation, "coordinatewise_cube_pairs": cube_pairs,
    "finite_clock_counts": windows, "parameter_envelopes": envelopes,
    "metadata_redraw_defect": str(actual-redrawn),
    "hostile_controls": ["missing coefficient prevents injectivity", "equal total degree does not fix cube vertex", "metadata correlation survives marginal correctness", "unavailable alpha range blocks the full envelope"],
    "source_theorems_verified": False, "automatic_promotions": 0,
    "native_checker_calls": 0
}, indent=2))
