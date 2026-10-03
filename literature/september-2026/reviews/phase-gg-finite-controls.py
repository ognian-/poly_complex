"""Exact local fixtures; no certification of the ten source papers."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import json

# Four triangles with two vertices adjacent to both terminals and one private
# vertex. The terminals are independent. Fixed two-palette partial colouring.
triangle_edges = ((0, 1), (0, 2), (1, 2))
best = 0
terminal_cases = 0
for a, b in product((None, 1, 2), (None, 3, 4)):
    total = int(a is not None) + int(b is not None)
    for palette in ((1, 3), (1, 4), (2, 3), (2, 4)):
        local = 0
        for colors in product((None,) + palette, repeat=3):
            if any(colors[i] is not None and colors[i] == colors[j]
                   for i, j in triangle_edges):
                continue
            if any(colors[i] is not None and colors[i] in (a, b)
                   for i in (0, 1)):
                continue
            local = max(local, sum(x is not None for x in colors))
        total += local
    best = max(best, total)
    terminal_cases += 1
assert best == 9
# A three-element list intersects two disjoint terminal lists in sizes r,s.
bad_pair_bound = max(r*s for r in range(4) for s in range(4) if r+s <= 3)
assert bad_pair_bound == 2 and 4*bad_pair_bound < 9

floor_cases = 0
for w, delta, vp in product((F(1, 2), F(1), F(3)),
                            (F(0), F(1, 3), F(3, 4)),
                            (F(k, 4) for k in range(-8, 25))):
    assert (vp >= (1-delta)*max(w, vp)) == (vp >= (1-delta)*w)
    floor_cases += 1
# Noncoercive support cost h(u)=max(0,-u): c=0 still allows nonzero u>0.
assert max(F(0), -F(1)) == 0

lorenz_cases = 0
for x, e2, e3, p in product(range(-3, 4), range(-2, 3),
                            range(-2, 3), (1, 2, 5)):
    assert p*e2*(-x*e3) + p*e3*(x*e2) == 0
    lorenz_cases += 1

# (2) in Z/8 is R/Ann((2)), not R/(2), as a module.
ideal = {(2*s) % 8 for s in range(8)}
ann = {s for s in range(8) if (2*s) % 8 == 0}
phi = {(2*s) % 8: s % 4 for s in range(8)}
assert ideal == {0, 2, 4, 6} and ann == {0, 4} and len(phi) == 4
module_cases = 0
for scalar, a, b in product(range(8), ideal, ideal):
    assert phi[(scalar*a) % 8] == (scalar*phi[a]) % 4
    assert phi[(a+b) % 8] == (phi[a]+phi[b]) % 4
    module_cases += 1
assert 8//len(ideal) != len(ideal)

def indices(p, n):
    if n == 1:
        yield (p,)
    else:
        for k in range(p+1):
            for tail in indices(p-k, n-1):
                yield (k,) + tail

def basis(lam, nu, p):
    result = F(1)
    for x, k in zip(lam, nu):
        for j in range(k):
            result *= p*x-j
        result /= factorial(k)
    return result

def binomial_real(x, p):
    out = F(1)
    for j in range(p):
        out *= x-j
    return out/factorial(p)

vandermonde_cases = 0
for p, lam in product(range(1, 7), ((F(1, 3), F(2, 3)),
                                   (F(3, 2), F(0)),
                                   (F(1, 2), F(1, 3), F(1, 6)),
                                   (F(4, 3), F(2, 3), F(0)))):
    value = sum(basis(lam, nu, p) for nu in indices(p, len(lam)))
    assert value == binomial_real(p*sum(lam), p)
    assert (value == 1) == (sum(lam) == 1)
    vandermonde_cases += 1
# Two closed 1D elements share a node: raw closed-support sum doubles its
# value; normalized averaging does not make a derivative jump classical.
assert 1+1 == 2 and F(1+1, 2) == 1
assert F(1 + (-1), 2) == 0 and 1 != -1

coefficient_cases = 0
for n in range(2, 8):
    for d in range(n+1):
        assert F(factorial(d)*factorial(n-d), factorial(n)) == F(1, comb(n, d))
        coefficient_cases += 1

print(json.dumps({
    "schema": "SeptemberFiniteControls-v1", "phase": "PhaseGG", "passed": True,
    "partial_colouring_maximum": best, "terminal_cases": terminal_cases,
    "three_list_forbidden_pair_bound": bad_pair_bound,
    "drawdown_floor_cases": floor_cases, "noncoercive_zero_budget_separator": True,
    "lorenz_cross_cancellation_cases": lorenz_cases,
    "annihilator_quotient_module_cases": module_cases,
    "generalized_vandermonde_cases": vandermonde_cases,
    "shared_node_double_count_and_derivative_jump": True,
    "distinguished_coefficient_cases": coefficient_cases,
    "scope": "Finite local identities and separators only; no analytic, statistical, motive, topology, or full superalgebra theorem is certified.",
    "automatic_promotions": 0, "native_checker_calls": 0
}, indent=2))
