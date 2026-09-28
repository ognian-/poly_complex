"""Exact finite linear shadows of the explicit nodal Prym proof.

No routine constructs a compactified Jacobian or proves a source theorem.
The geometric identifications are written in theory306-prym.md.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
import json


def rank(matrix):
    if not matrix:
        return 0
    a = [[Fraction(x) for x in row] for row in matrix]
    pivot = 0
    for col in range(len(a[0])):
        row = next((r for r in range(pivot, len(a)) if a[r][col]), None)
        if row is None:
            continue
        a[pivot], a[row] = a[row], a[pivot]
        scale = a[pivot][col]
        a[pivot] = [x / scale for x in a[pivot]]
        for r in range(len(a)):
            if r != pivot:
                scale = a[r][col]
                a[r] = [x - scale * y for x, y in zip(a[r], a[pivot])]
        pivot += 1
        if pivot == len(a):
            break
    return pivot


def determinant(matrix):
    if not matrix:
        return Fraction(1)
    return sum(((-1) ** j * Fraction(x) * determinant(
        [row[:j] + row[j + 1:] for row in matrix[1:]])
        for j, x in enumerate(matrix[0])), Fraction(0))


def exterior_matrix(matrix, degree):
    n = len(matrix)
    if isinstance(degree, bool) or not isinstance(degree, int) or not 0 <= degree <= n:
        raise ValueError("exterior degree must be an integer between zero and dimension")
    basis = list(combinations(range(n), degree))
    return [[determinant([[matrix[i][j] for j in cols] for i in rows])
             for cols in basis] for rows in basis]


def monodromy_invariants(nonzero=True):
    """T(e1)=e1+e0; all other ei fixed. Returns ker(wedge^k T - 1)."""
    t = [[int(i == j) for j in range(4)] for i in range(4)]
    if nonzero:
        t[0][1] = 1
    result = []
    for k in range(5):
        wedge = exterior_matrix(t, k)
        difference = [[v - int(i == j) for j, v in enumerate(row)]
                      for i, row in enumerate(wedge)]
        result.append(len(wedge) - rank(difference))
    return result


def central_cohomology():
    """Normalization exact sequence for a two-component elliptic cycle."""
    e = [1, 2, 1]
    at = lambda k: e[k] if 0 <= k < len(e) else 0
    trivial = [at(k) + at(k - 1) + at(k - 2) for k in range(5)]
    character = [at(k - 2) for k in range(5)]
    return {"trivial": trivial, "kappa_eta": character,
            "total": [a + b for a, b in zip(trivial, character)]}


def checks():
    # 5*a^4 is invertible modulo a^5-1, with inverse a/5.
    unit_product_mod_a5_minus_1 = Fraction(5) * Fraction(1, 5)
    d = [[1, -1], [-1, 1]]
    s = [[0, 1], [1, 0]]
    ds = [[sum(d[i][k] * s[k][j] for k in range(2)) for j in range(2)]
          for i in range(2)]
    sd = [[sum(s[i][k] * d[k][j] for k in range(2)) for j in range(2)]
          for i in range(2)]
    c = central_cohomology()
    return {
        "schema": "Theory306PrymLinearShadow-v1",
        "automatic_promotions": 0,
        "authority": "exact finite arithmetic only; geometry separately justified in written proof",
        "node_smoothing_derivative": "-5*zeta^4",
        "derivative_inverse_mod_zeta5_minus_1": "-zeta/5",
        "unit_product": str(unit_product_mod_a5_minus_1),
        "normalization_difference_matrix": d,
        "component_swap": s,
        "equivariant_difference": ds == sd,
        "difference_rank": rank(d),
        "difference_kernel_dimension": 2 - rank(d),
        "difference_cokernel_dimension": 2 - rank(d),
        "trivial_sector_difference_eigenvalue": 0,
        "nontrivial_sector_difference_eigenvalue": 2,
        "smooth_prym_betti": [comb(4, k) for k in range(5)],
        "monodromy_invariants": monodromy_invariants(),
        "central_cohomology": c,
        "trivial_punctual_excess": [x - y for x, y in
                                    zip(c["trivial"], monodromy_invariants())],
        "punctual_character_degrees": [2, 3, 4],
        "punctual_character_multiplicities": [1, 2, 1],
        "curve_IC_shift_convention": "IC_B(L)=j_*L[1]; unshifted degree-k piece IC_B(L_k)[-k-1]",
        "new_native_map_computed": False,
        "good_fibration_machine_proved": False,
    }


if __name__ == "__main__":
    print(json.dumps(checks(), indent=2, sort_keys=True))
