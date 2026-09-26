"""Finite symmetry and boundary-algebra companion, not a cycle computation.

All groups and character tests are exact modular arithmetic.  The manual text
supplies geometry, MHS functoriality and compact-support trace arguments.
"""

import json
from fractions import Fraction
from itertools import product


def twisted(left, right):
    e, p, w = left
    f, q, v = right
    alpha = Fraction(e, 8) - 1 if e else Fraction(0)
    beta = Fraction(f, 8) - 1 if f else Fraction(0)
    return ((e + f) % 8, p + q + int(alpha + beta <= -1),
            w + v + (0 if not e or not f else
                     2 if (e + f) % 8 == 0 else 1))


def diagonal_group():
    return [(a, b, d, q, h) for a in range(2)
            for b, d, q, h in product(range(8), repeat=4)
            if (b + d) % 2 == 0]


def stabilizer(group):
    return [g for g in group if g[0] == 0 and
            (2 * (g[3] + g[4]) - g[1] - g[2]) % 8 == 0]


def exponent(mode, element):
    j, k, r, s, ell = mode
    a, b, d, q, h = element
    parity = b % 2
    assert d % 2 == parity
    return (4 * a + j * q + k * h + ell * parity +
            r * (b - parity) + s * (d - parity)) % 8


def modes():
    return [(j, k, r, s, ell)
            for j, k in product(range(1, 8), repeat=2)
            for r, s in product(range(1, 4), repeat=2)
            for ell in ((r + s) % 8, (r + s + 4) % 8)]


def mode_hodge(mode):
    j, k, r, s, ell = mode
    f = twisted(twisted((4, 0, 0), (j, 0, 0)), (k, 0, 0))
    gp, gw = (1, 1) if r + s < 4 else (1, 2) if r + s == 4 else (0, 1)
    e, p, w = twisted(f, (ell, gp, gw))
    return {"mode": list(mode), "geometric_monodromy_exponent": e,
            "hodge_type": [p, w - p], "weight": w}


def gauss_mul(x, y):
    return (x[0] * y[0] - x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


def poly_add(*terms):
    result = {}
    for term in terms:
        for n, c in term.items():
            old = result.get(n, (0, 0))
            result[n] = (old[0] + c[0], old[1] + c[1])
    return {n: c for n, c in result.items() if c != (0, 0)}


def poly_mul(left, right):
    result = {}
    for n, a in left.items():
        for m, b in right.items():
            result = poly_add(result, {n + m: gauss_mul(a, b)})
    return result


def boundary_identities():
    # Exact Gaussian-integer polynomials in a. U=4u^8, V=4v^8.
    plus = {1: (1, 0), 0: (0, 1)}
    minus = {1: (1, 0), 0: (0, -1)}
    u = poly_mul(plus, plus)
    v = poly_mul(minus, minus)
    q8 = {2: (1, 0), 0: (1, 0)}
    neg = {0: (-1, 0)}
    assert poly_add(u, poly_mul(neg, v)) == {1: (0, 4)}
    assert poly_mul(u, v) == poly_mul(q8, q8)
    assert poly_add(u, v) == {2: (2, 0), 0: (-2, 0)}
    assert poly_mul(plus, minus) == q8
    # 2u^4=eps(a+i), 2v^4=-eps(a-i), so C=eps*i.
    assert poly_add(plus, poly_mul(neg, minus)) == {0: (0, 2)}
    return True


def run():
    group = diagonal_group()
    fix = stabilizer(group)
    assert len(group) == 4096 and len(fix) == 512
    all_modes = modes()
    assert len(all_modes) == 882
    invariant = [m for m in all_modes if all(exponent(m, g) == 0 for g in fix)]
    assert invariant == [(2, 2, 3, 3, 6), (4, 4, 2, 2, 4), (6, 6, 1, 1, 2)]
    # a-flip times b/d-swap fixes all three: the swap sign is -1.
    assert all(m[2] == m[3] and (m[4] - m[2] - m[3] + 4) % 8 == 4
               for m in invariant)
    rows = [mode_hodge(m) for m in invariant]
    assert [r["hodge_type"] for r in rows] == [[2, 2], [3, 3], [2, 2]]
    assert [r["weight"] for r in rows] == [4, 6, 4]
    algebraic = [m for m, r in zip(invariant, rows) if r["weight"] == 4]
    assert all(exponent(m, (0, 0, 0, 2, 0)) == 4 for m in algebraic)
    # Rational projector E_A=(1-tau_q^*) E_fix / 2; h->q swap fails.
    # Actual normalization witness u=1,v=2 gives C=17,D=-15.
    c, d = 17, -15
    h8, q8 = 1 + c * c, d * d - c * c
    swapped_residual = q8 * q8 - q8 - h8 * c * c
    assert swapped_residual == -79650
    # q/h swap, even with allowed phases, therefore does not stabilize K.
    assert boundary_identities()
    assert Fraction(-1, 8) * (4 - (-4)) == -1
    return {
        "schema": "Theory279HodgeExactCompanion-v1",
        "diagonal_group_order": len(group),
        "single_cycle_diagonal_stabilizer_order": len(fix),
        "ambient_monomial_group_order": 4 * len(group),
        "single_cycle_monomial_stabilizer_order": 2 * len(fix),
        "H4_character_count": len(all_modes),
        "single_cycle_invariants": rows,
        "algebraic_candidate_dimension": len(algebraic),
        "tau_q_on_algebraic_receiver": -1,
        "signed_class_to_single_normalization_coefficient": "-1",
        "q_h_swap_counterexample_residual": swapped_residual,
        "boundary_Gaussian_polynomial_identities": True,
        "generic_boundary_sheet_count": 8,
        "generic_boundary_exceptional_class": "8*xi^2 for each sign",
        "cycle_coordinates_evaluated": False,
        "Chow_value_computed": False,
        "analytic_or_MHS_functors_executed": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
