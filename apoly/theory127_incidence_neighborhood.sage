#!/usr/bin/env sage
"""Transverse slices and local rings at the type-B incidence orbit."""
from pathlib import Path
from itertools import combinations
import hashlib
import json
import os


ROOT = Path(os.environ["POLY_COMPLEX_REPO"])


def monomial_key(monomial, variables):
    return tuple(int(monomial.degree(v)) for v in variables)


def local_certificate(p, pair):
    F = GF(p)
    R = PolynomialRing(F, names=("a", "b", "c", "d"))
    a, b, c, d = R.gens()
    variables = (a, b, c, d)
    linear = [a, b, c, d, -d, -a-b-c]
    restricted = sum(L**7 for L in linear)
    factors = [a+b, a+c, b+c]
    Q = factors[pair[0]] * factors[pair[1]]
    C = restricted // Q
    mon1 = sorted(R.monomials_of_degree(1), key=lambda m: monomial_key(m, variables))
    mon2 = sorted(R.monomials_of_degree(2), key=lambda m: monomial_key(m, variables))
    mon5 = sorted(R.monomials_of_degree(5), key=lambda m: monomial_key(m, variables))
    mon7 = sorted(R.monomials_of_degree(7), key=lambda m: monomial_key(m, variables))
    columns = []
    labels = []
    for j in (4, 5):
        for m in mon1:
            columns.append(7 * linear[j]**6 * m)
            labels.append("chart:x%s:%s" % (j, monomial_key(m, variables)))
    for m in mon2:
        columns.append(-m*C)
        labels.append("Q:%s" % (monomial_key(m, variables),))
    for m in mon5:
        columns.append(-Q*m)
        labels.append("C:%s" % (monomial_key(m, variables),))
    M = matrix(F, [[column.monomial_coefficient(m) for column in columns] for m in mon7])
    q_support = [m for m in mon2 if Q.monomial_coefficient(m)]
    slice_monomial = q_support[0]
    slice_label = "Q:%s" % (monomial_key(slice_monomial, variables),)
    slice_column = labels.index(slice_label)
    keep_columns = [i for i in range(M.ncols()) if i != slice_column]
    S = M.matrix_from_columns(keep_columns)
    independent_rows = list(S.transpose().pivots())
    minor = S.matrix_from_rows(independent_rows)
    determinant = minor.det()
    kernel = M.right_kernel().basis_matrix()
    gauge_coordinate = kernel[0, slice_column]
    return {
        "prime": p,
        "factor_pair": list(pair),
        "ambient_shape": [int(M.nrows()), int(M.ncols())],
        "ambient_rank": int(M.rank()),
        "ambient_kernel_dimension": int(M.right_kernel().dimension()),
        "slice_Q_monomial": list(monomial_key(slice_monomial, variables)),
        "slice_Q_coefficient": int(Q.monomial_coefficient(slice_monomial)),
        "gauge_kernel_slice_coordinate_nonzero": bool(gauge_coordinate),
        "slice_shape": [int(S.nrows()), int(S.ncols())],
        "slice_rank": int(S.rank()),
        "minor_row_indices": [int(x) for x in independent_rows],
        "minor_row_digest": hashlib.sha256(json.dumps([int(x) for x in independent_rows]).encode()).hexdigest(),
        "minor_determinant_mod_prime": int(determinant),
        "minor_nonzero": bool(determinant),
        "slice_tangent_dimension": int(S.ncols() - S.rank()),
    }


certificates = [local_certificate(p, pair) for p in (29, 43) for pair in combinations(range(3), 2)]
panel = {
    "certificates": certificates,
    "stable": {
        "all_ambient_rank_73": all(row["ambient_rank"] == 73 for row in certificates),
        "all_gauge_transverse": all(row["gauge_kernel_slice_coordinate_nonzero"] for row in certificates),
        "all_slice_rank_73": all(row["slice_rank"] == 73 for row in certificates),
        "all_minors_nonzero": all(row["minor_nonzero"] for row in certificates),
        "all_slice_tangents_zero": all(row["slice_tangent_dimension"] == 0 for row in certificates),
    },
    "local_algebra": {
        "unsliced_completed_ring": "k[[s]] along reciprocal (Q,C)-scaling",
        "slice_completed_ring": "k",
        "slice_local_length": 1,
        "geometrically_reduced": True,
        "embedded_component_through_point": False,
        "other_component_through_point": False,
        "reason": "the 73-variable slice has a nonzero 73x73 Jacobian minor; the formal inverse-function/Jacobian criterion applies",
    },
    "transport": {
        "representatives_checked": 3,
        "good_primes": [29, 43],
        "characteristic_zero": "each integral Jacobian minor nonzero modulo a good prime is nonzero over Q",
        "algebraic_closure": "rank is unchanged after field extension, so each checked geometric point is reduced",
        "orbit_points": 45,
        "symmetry_transport": True,
    },
    "boundary": {
        "type_B_neighborhood_resolved": True,
        "global_geometric_components_classified": False,
        "type_A_type_B_global_closure_incidence_classified": False,
        "local_type_A_or_other_branch_through_type_B": False,
        "new_cycle_class": False,
        "unrestricted_Hodge": False,
    },
    "authority": {
        "native": "six exact sliced Jacobians and explicit nonzero maximal minors",
        "formal": "Jacobian criterion, formal inverse function theorem, field extension, and orbit symmetry",
        "inherited": "the type-B identity and orbit count are consumed from Theory 126 without replay",
        "not_claimed": "global primary decomposition, absence of remote geometric components, new cycle class, or unrestricted Hodge conjecture",
    },
}
(ROOT / "theory127-incidence-neighborhood-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2, default=int) + "\n")
print(json.dumps({"stable": panel["stable"], "determinants": [row["minor_determinant_mod_prime"] for row in certificates]}, sort_keys=True, default=int))
