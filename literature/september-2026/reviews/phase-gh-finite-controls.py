"""Exact finite mechanisms, not the analytic/probabilistic source theorems."""
from fractions import Fraction as F
from itertools import product, permutations
import json

bucket_cases = 0
for r, j in product((F(1, 8), F(1, 3), F(3, 4), F(1)), range(5)):
    m = 2**j
    a = (1-r)**(m-1)*(1-(1-r)**m)
    one_success = m*r*(1-r)**(m-1)
    assert one_success*(1-(1-r)**m) == m*r*a
    bucket_cases += 1
assert (1-F(1))**0 == 1

# Two actual densities encode a cardinality ratio, when the overlap is nonzero.
density_cases = 0
for na, nv, overlap in product(range(1, 9), range(1, 9), range(1, 9)):
    if overlap > min(na, nv):
        continue
    alpha, beta = F(overlap, na), F(overlap, nv)
    assert beta/alpha == F(na, nv)
    assert (beta > alpha) == (nv < na)
    density_cases += 1

# Characteristic-two proposal convolution and lazy rejection: symmetry,
# stochasticity and the uniform stationary law on a finite support.
A = (0, 1, 2)
mu = {0: F(1, 2), 1: F(1, 3), 2: F(1, 6)}
convolution = {z: sum(mu[u]*mu[v] for u, v in product(A, repeat=2)
                      if u ^ v == z) for z in range(4)}
P = {}
for x in A:
    for y in A:
        if x != y:
            P[x, y] = convolution[x ^ y]/2
    P[x, x] = 1-sum(P[x, y] for y in A if y != x)
for x, y in product(A, repeat=2):
    assert P[x, y] == P[y, x] and P[x, y] >= 0
for x in A:
    assert sum(P[x, y] for y in A) == 1
    assert sum(P[y, x]*F(1, len(A)) for y in A) == F(1, len(A))

# Constant p=2 supporting planes supply lower, not upper, operator bounds.
convexity_cases = 0
for u, v in product(range(-4, 5), repeat=2):
    energy_gap = F(u*u-v*v, 2)
    assert u*(u-v) >= energy_gap
    convexity_cases += 1
assert 1*(1-0) > F(1, 2)

# Scalar instance of the PSD block-Gram / Schur inequality.
schur_cases = 0
for sigma, weight, xi in product(((F(1), F(2)), (F(2), F(3))),
                                ((F(1), F(1)), (F(1), F(3))),
                                ((F(1), F(2)), (F(2), F(-1)))):
    variance = sum((s*w*x)**2 for s, w, x in zip(sigma, weight, xi))
    drift = sum(w*x*x for w, x in zip(weight, xi))
    optimum = sum((x/s)**2 for x, s in zip(xi, sigma))
    assert drift*drift <= variance*optimum
    optimal_weight = tuple(1/(s*s) for s in sigma)
    a = sum(w*x*x for w, x in zip(optimal_weight, xi))
    b = sum((s*w*x)**2 for s, w, x in zip(sigma, optimal_weight, xi))
    assert a*a/b == optimum
    schur_cases += 1

# Finite exchangeable rank calibration retains its B+1 resolution.
rank_cases = 0
for values in permutations(range(4)):
    pvalue = F(1+sum(v >= values[0] for v in values[1:]), 4)
    assert pvalue in (F(1, 4), F(1, 2), F(3, 4), F(1))
    rank_cases += 1
assert [sum(1 for v in permutations(range(4))
            if 1+sum(w >= v[0] for w in v[1:]) == r) for r in range(1, 5)] == [6]*4

# Unit-normal first derivative in a straight oriented chart: (-r',0).
assert F(-3)*F(0)+F(0)*F(1) == 0
# Unit normalization changes a nonunit target even at zero estimation error.
target = (F(2), F(0)); normalized = (F(1), F(0))
assert target != normalized and 1-sum(a*b for a, b in zip(target, normalized)) == -1

print(json.dumps({"schema": "SeptemberFiniteControls-v1", "phase": "PhaseGH",
 "passed": True, "geometric_bucket_cases": bucket_cases,
 "two_density_ratio_cases": density_cases, "finite_lazy_walk_pairs": len(P),
 "supporting_plane_direction_cases": convexity_cases,
 "scalar_schur_cases": schur_cases, "exchangeable_rank_cases": rank_cases,
 "nonunit_normalization_separator": True,
 "scope": "Local finite identities only; no algorithmic PFR, statistical CLT, PDE limit, geometric genericity, or discrepancy theorem certified.",
 "automatic_promotions": 0, "native_checker_calls": 0}, indent=2))
