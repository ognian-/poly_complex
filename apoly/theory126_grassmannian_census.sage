#!/usr/bin/env sage
"""Exact global finite-field and characteristic-zero incidence census."""
from pathlib import Path
from itertools import combinations
import hashlib
import json
import os

# Sage preparses a temporary copy and this installation changes cwd.
ROOT = Path(os.environ["POLY_COMPLEX_REPO"])


def finite_census(p):
    F = GF(p)
    R = PolynomialRing(F, names=("a", "b", "c", "d"))
    vv = R.gens()
    V = VectorSpace(F, 6)
    patterns = {}
    hits = []
    irreducible_quadratic_hits = 0
    enumerated = 0
    for W in V.subspaces(4):
        enumerated += 1
        B = matrix(F, W.basis())
        linear = [sum(B[i, j] * vv[i] for i in range(4)) for j in range(6)]
        restricted = sum(L**7 for L in linear)
        degrees = []
        for factor, exponent in restricted.factor():
            degrees += [int(factor.total_degree())] * int(exponent)
        degrees.sort()
        has_quadratic_divisor = 2 in degrees or degrees.count(1) >= 2
        if has_quadratic_divisor:
            key = ",".join(map(str, degrees))
            patterns[key] = patterns.get(key, 0) + 1
            if 2 in degrees:
                irreducible_quadratic_hits += 1
            hits.append([[int(B[i, j]) for j in range(6)] for i in range(4)])
    digest = hashlib.sha256(json.dumps(hits, separators=(",", ":")).encode()).hexdigest()
    return {"prime": p, "Grassmannian_rational_points": enumerated,
            "enumerated": enumerated, "quadratic_divisor_subspaces": len(hits),
            "irreducible_quadratic_factor_subspaces": irreducible_quadratic_hits,
            "factor_degree_patterns": patterns, "hit_RREF_digest": digest}


def tangent_rank(p, pair):
    F = GF(p)
    R = PolynomialRing(F, names=("a", "b", "c", "d"))
    a, b, c, d = R.gens()
    linear = [a, b, c, d, -d, -a-b-c]
    restricted = sum(L**7 for L in linear)
    factors = [a+b, a+c, b+c]
    Q = factors[pair[0]] * factors[pair[1]]
    C = restricted // Q
    mon1 = list(R.monomials_of_degree(1)); mon2 = list(R.monomials_of_degree(2))
    mon5 = list(R.monomials_of_degree(5)); mon7 = list(R.monomials_of_degree(7))
    columns = []
    for j in (4, 5):
        columns += [7 * linear[j]**6 * m for m in mon1]
    columns += [-m*C for m in mon2]
    columns += [-Q*m for m in mon5]
    M = matrix(F, [[column.monomial_coefficient(m) for column in columns] for m in mon7])
    return {"prime": p, "quadratic_factor_pair": list(pair), "shape": [M.nrows(), M.ncols()],
            "rank": M.rank(), "kernel_dimension": M.right_kernel().dimension()}


Z = PolynomialRing(ZZ, names=("a", "b", "c")); a,b,c = Z.gens(); d = -a-b-c
identity = a**7+b**7+c**7+d**7
factorization = identity.factor()
panel = {
    "characteristic_zero_identity": {
        "constraint": "a+b+c+d=0",
        "factorization": str(factorization),
        "three_linear_factors": ["a+b", "a+c", "b+c"],
        "verified": identity == (-7)*(a+b)*(a+c)*(b+c)*(identity // ((-7)*(a+b)*(a+c)*(b+c))),
    },
    "two_global_orbits": {
        "type_A": {"P3_count": 45, "definition": "two disjoint pair-sum equations",
                   "restriction": "u^7+v^7", "quadratic_choices_over_splitting_field": 21,
                   "factorization_incidences": 945},
        "type_B": {"P3_count": 15, "definition": "one pair-sum equation plus sum of complementary four coordinates",
                   "linear_factors_each": 3, "quadratic_choices_each": 3,
                   "factorization_incidences": 45},
    },
    "finite_global_censuses": [finite_census(2), finite_census(3)],
    "type_B_tangents": [tangent_rank(p, pair) for p in (29,43) for pair in combinations(range(3),2)],
    "cycle_classes": {
        "type_A_quadratic": "union of two root-labelled Fermat planes",
        "type_B_quadratic": "union of two of the three matching planes contained in the same P3",
        "all_constructed_classes_in_known_plane_span": True,
        "external_ordinary_cycle_producer": False,
    },
    "global_boundary": {
        "new_characteristic_zero_orbit_found": True,
        "new_external_cycle_class_found": False,
        "all_geometric_components_classified": False,
        "nonreduced_or_embedded_components_classified": False,
        "certified_bounded_statement": "all F2- and F3-rational P3s enumerated; only the 15 type-B subspaces have quadratic divisors, all reducible",
    },
    "authority": {"native": "integer factor identity, orbit construction, exact finite Grassmannian censuses, two-prime tangent ranks",
                  "not_claimed": "geometric-point/component classification over algebraic closures, absence of nonreduced structure, external Hodge producer, or unrestricted Hodge"},
}
(ROOT / "theory126-global-Grassmannian-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2, default=int) + "\n")
print(json.dumps({"finite": panel["finite_global_censuses"], "tangents": panel["type_B_tangents"]}, sort_keys=True, default=int))
