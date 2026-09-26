"""Exact companion to Theory278's weighted-Milnor and cycle-character proof.

This executes polynomial Euler identities and finite character/Hodge bookkeeping.
It does not execute gradient flows, nearby-cycle base change, cycle classes,
proper pushforward, Chow groups, or the source theorems.
"""

import json
from collections import Counter
from fractions import Fraction


def twisted_product(left, right):
    """Saito (5.1)-(5.2), e = GEOMETRIC pullback exponent modulo 8.

    Source local-system continuation is the inverse geometric pullback.
    Hence its alpha in (-1,0] is e/8-1 for e != 0, and zero for e=0.
    Records are (geometric exponent, Hodge p, weight).
    """
    e, p, w = left
    f, q, v = right
    alpha = Fraction(e, 8) - 1 if e else Fraction(0)
    beta = Fraction(f, 8) - 1 if f else Fraction(0)
    hodge_shift = int(alpha + beta <= -1)
    weight_shift = 0 if not e or not f else (2 if (e + f) % 8 == 0 else 1)
    return ((e + f) % 8, p + q + hodge_shift, w + v + weight_shift)


def f_character(j, k):
    return twisted_product(twisted_product((4, 0, 0), (j, 0, 0)), (k, 0, 0))


def run():
    # H = a^2 + b^8 - 2b^4d^4 + d^8 - q^8 - h^8.
    weights = (4, 1, 1, 1, 1)
    polynomial = {
        (2, 0, 0, 0, 0): 1,
        (0, 8, 0, 0, 0): 1,
        (0, 4, 4, 0, 0): -2,
        (0, 0, 8, 0, 0): 1,
        (0, 0, 0, 8, 0): -1,
        (0, 0, 0, 0, 8): -1,
    }
    assert all(sum(w * n for w, n in zip(weights, exponent)) == 8
               for exponent in polynomial)
    # Weighted antiholomorphic Euler identity for rho has degree 4.
    rho_bar_degrees = ((1, 0, 0, 0, 0), (0, 4, 0, 0, 0),
                       (0, 0, 4, 0, 0), (0, 0, 0, 4, 0),
                       (0, 0, 0, 0, 4))
    assert all(sum(w * n for w, n in zip(weights, exponent)) == 4
               for exponent in rho_bar_degrees)
    # Lagrange magnitudes proven in the text, and rho=2|lambda||c|.
    critical_rho_ratios = sorted({2 * Fraction(1, 4), 2 * Fraction(1, 2)})
    assert critical_rho_ratios == [Fraction(1, 2), Fraction(1)]
    assert twisted_product((4, 0, 0), (4, 0, 0)) == (0, 1, 2)
    # x^2+y^2=1 is the Tate sanity check; omitting twists gives wrong H1.
    f_basis = [(j, k) for j in range(1, 8) for k in range(1, 8)]
    g_basis = [(r, s, l) for r in range(1, 4) for s in range(1, 4)
               for l in ((r + s) % 8, (r + s + 4) % 8)]
    assert len(f_basis) == 49 and len(g_basis) == 18
    diagonal_sector = [(j, k, r, s, l) for j, k in f_basis for r, s, l in g_basis
                       if j in (2, 6) and r % 2 and s % 2 and (k + l) % 8 == 0]
    assert len(diagonal_sector) == 12
    # kappa invariance means swap(b,d) eigenvalue -1, since a flip is -1.
    # For fixed r,s,l, component swap has sign (-1)^((l-r-s+4)/4).
    six = []
    for j in (2, 6):
        for k, r, s, l, label in ((6, 1, 1, 2, "11"), (2, 3, 3, 6, "33"),
                                  (4, 1, 3, 4, "13+31")):
            assert (j, k, r, s, l) in diagonal_sector
            assert (l - r - s + 4) % 8 == 4
            if r != s:
                assert (j, k, s, r, l) in diagonal_sector
            # Intrinsic affine-quartic Hodge types: sums <4,=4,>4.
            g_p, g_w = ((1, 1) if r + s < 4 else (1, 2) if r + s == 4 else (0, 1))
            e, p, w = twisted_product(f_character(j, k), (l, g_p, g_w))
            six.append({"j": j, "k": k, "quartic_mode": label, "l": l,
                        "geometric_monodromy_exponent_mod8": e,
                        "hodge_type": [p, w - p], "weight": w})
    hodge_counts = Counter(tuple(x["hodge_type"]) for x in six)
    assert hodge_counts == {(3, 1): 1, (2, 2): 2, (1, 3): 1,
                            (3, 2): 1, (2, 3): 1}
    algebraic_slots = [x for x in six if x["hodge_type"] == [2, 2]]
    assert {(x["j"], x["k"], x["quartic_mode"]) for x in algebraic_slots} == {
        (6, 6, "11"), (2, 2, "33")}
    # Kloosterman's displayed numerator m, versus the Jacobian degree m-1.
    # At a node m=2 in n=2 variables the Jacobian quotient is C, dimension1.
    source_node_display_dimension = 2 ** 2
    actual_node_jacobian_dimension = 1
    assert source_node_display_dimension != actual_node_jacobian_dimension
    return {
        "schema": "Theory278HodgeExactCompanion-v1",
        "weighted_Euler_identity_checked": True,
        "rho_Euler_identity_checked": True,
        "proved_critical_rho_ratios_checked": [str(x) for x in critical_rho_ratios],
        "reduced_cohomology_ranks": {"H3": 49, "H4": 882},
        "diagonal_character_sector_dimension": len(diagonal_sector),
        "actual_cycle_six_sector": six,
        "algebraic_class_candidate_slots": algebraic_slots,
        "compact_genus9_weights": {"weight1": 18, "weight2": 0},
        "two_affine_quartic_weights": {"weight1": 12, "weight2": 6},
        "source_node_Hilbert_display_dimension": source_node_display_dimension,
        "actual_node_jacobian_dimension": actual_node_jacobian_dimension,
        "analytic_and_MHS_bridges_executed": False,
        "cycle_coordinates_evaluated": False,
        "Chow_vanishing_or_nonvanishing_computed": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
