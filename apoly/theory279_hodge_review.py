"""Independent Theory279 finite/algebraic audit, not a cycle trace.

Run directly with the pinned apoly-audit4 Python. No author or repository
mathematical implementation is imported. Geometry and Hodge functoriality
remain arguments in theory279-hodge-review.md.
"""

import json
from fractions import Fraction
from itertools import permutations, product

import sympy as sp


def run():
    # Coordinates are a,b,d,q,h. Exhaust all coordinate permutations using
    # the exponent support, then solve all eighth-root diagonal conditions.
    support = {
        (2, 0, 0, 0, 0), (0, 8, 0, 0, 0), (0, 0, 8, 0, 0),
        (0, 4, 4, 0, 0), (0, 0, 0, 8, 0), (0, 0, 0, 0, 8),
        (0, 0, 0, 0, 0),
    }
    permitted_permutations = []
    for perm in permutations(range(5)):
        transformed = {tuple(term[perm[n]] for n in range(5))
                       for term in support}
        if transformed == support:
            permitted_permutations.append(perm)
    assert len(permitted_permutations) == 4
    diagonal = [phase for phase in product(range(8), repeat=5)
                if all(sum(x * y for x, y in zip(term, phase)) % 8 == 0
                       for term in support)]
    assert len(diagonal) == 4096
    fixed = [p for p in diagonal
             if p[0] == 0 and (2 * (p[3] + p[4]) - p[1] - p[2]) % 8 == 0]
    swapped_bd = [p for p in diagonal
                  if p[0] == 4 and (2 * (p[3] + p[4]) - p[1] - p[2]) % 8 == 0]
    assert len(fixed) == len(swapped_bd) == 512

    def action(mode, phase):
        j, k, r, s, ell = mode
        aa, bb, dd, qq, hh = phase
        parity = bb % 2
        return (aa + j * qq + k * hh + r * (bb - parity)
                + s * (dd - parity) + ell * parity) % 8

    modes = [(j, k, r, s, ell)
             for j, k, r, s in product(range(1, 8), range(1, 8),
                                       range(1, 4), range(1, 4))
             for ell in ((r + s) % 8, (r + s + 4) % 8)]
    invariants = [mode for mode in modes
                  if all(action(mode, phase) == 0 for phase in fixed)]
    assert invariants == [(2, 2, 3, 3, 6), (4, 4, 2, 2, 4),
                          (6, 6, 1, 1, 2)]
    rows = []
    for j, k, r, s, ell in invariants:
        # Independent f calculation from weighted Jacobian spectral sums,
        # not the author's recursive one-variable twisted product.
        spectral_sum = Fraction(1, 2) + Fraction(j + k, 8)
        f_p = (3 - spectral_sum).__floor__()
        f_weight = 3 if spectral_sum.denominator == 1 else 2
        f_eigen = (4 + j + k) % 8
        g_p = int(r + s <= 4)
        g_weight = 2 if r + s == 4 else 1
        alpha = Fraction(f_eigen, 8) - 1 if f_eigen else Fraction(0)
        beta = Fraction(ell, 8) - 1 if ell else Fraction(0)
        p_out = f_p + g_p + int(alpha + beta <= -1)
        shift = (0 if alpha * beta == 0 else
                 2 if alpha + beta == -1 else 1)
        weight = f_weight + g_weight + shift
        assert (ell - r - s + 4) % 8 == 4  # swap is -1
        rows.append({"mode": [j, k, r, s, ell],
                     "type": [p_out, weight - p_out], "weight": weight,
                     "tau_q_exponent": 2 * j % 8})
    assert [row["type"] for row in rows] == [[2, 2], [3, 3], [2, 2]]
    assert [row["weight"] for row in rows] == [4, 6, 4]
    # tau_q^2 belongs to G; thus ((1-tau_q)/2)E_G is idempotent
    # on the whole representation, not only on the enumerated two lines.
    assert (0, 0, 0, 4, 0) in fixed

    a, u, v, h = sp.symbols("a u v h")
    ii = sp.I
    c = u**4 + v**4
    a_native = ii * (v**8 - u**8)
    quartic_native = (a_native * ((h*u)**4 + (h*v)**4)
                     + ii * c**2 * ((h*u)**4 - (h*v)**4))
    assert sp.expand(quartic_native) == 0
    # All exceptional directions are in h=1. Eliminate v via uv=q^2/(s*k).
    # Using q^8=a^2+1 and k^4=-4 gives the following polynomial.
    eliminated = (a - ii) * u**8 - (a + ii) * (a*a + 1) / 4
    simple_root_polynomial = u**8 - (a + ii)**2 / 4
    assert sp.expand(eliminated - (a - ii) * simple_root_polynomial) == 0
    assert sp.expand((a + ii)*(a - ii) - (a*a + 1)) == 0
    discriminant = sp.discriminant(simple_root_polynomial, u)
    assert sp.simplify(discriminant / (a + ii)**14) == -1024
    # Both factors are units on T degree-eight etale cover q != 0.
    assert sp.expand((a + ii)**2 - (a - ii)**2) == 4 * ii * a
    assert sp.expand((a + ii)**2 * (a - ii)**2 - (a*a + 1)**2) == 0

    c_value = 1 + 16
    h8_value = 1 + c_value**2
    q8_value = -4 * 16
    hostile_swap = q8_value**2 - q8_value - h8_value*c_value**2
    assert hostile_swap == -79650
    coefficient = Fraction(-1, 8) * (4 - (-4))
    assert coefficient == -1
    return {
        "schema": "Theory279IndependentHodgeCheck-v1",
        "coordinate_permutations_tested": 120,
        "coordinate_permutations_preserving_support": 4,
        "diagonal_order": len(diagonal),
        "ambient_coordinate_monomial_order": 4 * len(diagonal),
        "diagonal_cycle_stabilizer_order": len(fixed),
        "full_coordinate_monomial_cycle_stabilizer_order": len(fixed)+len(swapped_bd),
        "characters_tested": len(modes), "invariants": rows,
        "tau_q_squared_in_G": True,
        "additional_native_quartic_identity": True,
        "exceptional_elimination_identity": True,
        "boundary_root_discriminant": "-1024*(a+i)^14",
        "q_h_swap_hostile_residual": hostile_swap,
        "proper_graph_signed_coefficient": str(coefficient),
        "cycle_trace_evaluated": False, "Chow_computed": False,
        "scheme_geometry_executed": False, "MHS_functors_executed": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
