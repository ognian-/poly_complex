#!/usr/bin/env python3
"""Fresh client-only controls; no atlas, grammar, search backend, or source imports."""

from fractions import Fraction as Q
from math import factorial, lcm
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def mm(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def show(a):
    return [[str(x) for x in row] for row in a]


def main():
    # Hodge coefficient test on P^1: a monic rational root of x^2-2 must
    # be an integer divisor of 2; none of the four possibilities is a root.
    rational_root_candidates = [-2, -1, 1, 2]
    root_evaluations = {str(x): x * x - 2 for x in rational_root_candidates}
    assert all(v != 0 for v in root_evaluations.values())
    # An effective Q-zero-cycle has degree sum a_i [k(P_i):C] >= 0.
    # Thus the algebraic class -[point] is not an effective cycle class.
    hodge = {
        "test": "P1 coefficient and effectivity controls",
        "rational_root_candidates": rational_root_candidates,
        "x_squared_minus_2": root_evaluations,
        "excluded_positive_class": "sqrt(2) h in H^2(P1,C), h=[point]",
        "failed_guard": "not in H^2(P1,Q); cannot be a rational Chow cycle class",
        "negative_algebraic_class_degree": -1,
        "effectivity_lower_bound": 0,
        "claim_bound": "excludes coefficient/effectivity shortcuts, not a rational Hodge counterexample",
    }

    # Two rational positive-definite symmetric responses have identical
    # diagonal but different off-diagonal components.
    r0 = [[Q(1), Q(0)], [Q(0), Q(1)]]
    r1 = [[Q(1), Q(1, 2)], [Q(1, 2), Q(1)]]
    assert [r0[i][i] for i in range(2)] == [r1[i][i] for i in range(2)]
    assert det2(r0) == 1 and det2(r1) == Q(3, 4)
    assert r0[0][1] != r1[0][1]
    a = [[Q(1), Q(0)], [Q(0), Q(0)]]
    swap = [[Q(0), Q(1)], [Q(1), Q(0)]]
    assert mm(swap, a) != mm(a, swap)
    jet_order = 4
    f = [Q(0)] * (jet_order + 2)
    g = list(f)
    g[-1] = Q(1)
    assert f[:jet_order + 1] == g[:jet_order + 1] and f != g
    kahler = {
        "test": "diagonal ambiguity, failed naturality, finite-jet ambiguity",
        "R0": show(r0), "R1": show(r1),
        "determinants": [str(det2(r0)), str(det2(r1))],
        "diagonals_equal": True,
        "off_diagonals_equal": False,
        "square_left_swap_A": show(mm(swap, a)),
        "square_right_A_swap": show(mm(a, swap)),
        "naturality_square_commutes": False,
        "jet_order": jet_order,
        "polynomials": ["0", "t^5"],
        "jets_equal": True,
        "polynomials_equal": False,
        "claim_bound": "linear/formal hostile controls; no native Kahler construction",
    }

    # Oriented interval complex Q -> Q^2, d(e)=v1-v0. C2 acts by
    # endpoint swap in degree zero and multiplication by -1 in degree one.
    d = [[Q(-1)], [Q(1)]]
    s1 = [[Q(-1)]]
    f0 = [[Q(1), Q(1)], [Q(0), Q(0)]]
    f1 = [[Q(0)]]
    augmentation = [[Q(1), Q(1)]]
    assert mm(swap, d) == mm(d, s1)
    assert mm(f0, d) == mm(d, f1)
    assert mm(augmentation, f0) == augmentation
    assert mm(f0, swap) != mm(swap, f0)
    lie = {
        "test": "augmentation-preserving chain map can fail equivariance",
        "coefficient": "Q", "group": "C2", "complex": "oriented interval",
        "boundary": show(d), "F0": show(f0), "F1": show(f1),
        "action_is_chain_action": True,
        "chain_square_commutes": True,
        "augmentation_preserved": True,
        "F0_s0": show(mm(f0, swap)),
        "s0_F0": show(mm(swap, f0)),
        "equivariant": False,
        "coarse_quotient_control": {
            "actions": ["C2 on one point trivially", "C2 on itself by left translation"],
            "coarse_quotients": ["one point", "one point"],
            "isotropy_orders": [2, 1],
        },
        "claim_bound": "finite action/groupoid separator, not a lattice/building no-go theorem",
    }

    # Every element of Q tensor_Z prod Z is a finite sum of elementary
    # tensors and has one common denominator. (1/n!)_n has no such denominator.
    denominators = [factorial(n) for n in range(1, 11)]
    cumulative = []
    common = 1
    for value in denominators:
        common = lcm(common, value)
        cumulative.append(common)
    assert cumulative == denominators
    # The guarded finite-free positive control uses the two standard basis
    # vectors; its inverse interchanges a finite basis and coordinate products.
    points = [(1, 2), (3, 4), (-5, 6)]
    basis_coordinates = ([p[0] for p in points], [p[1] for p in points])
    reconstructed = list(zip(*basis_coordinates))
    assert reconstructed == points
    condensed = {
        "test": "ordinary tensor/product failure and finite-free positive control",
        "map": "Q tensor_Z product_n Z -> product_n Q",
        "target_element": "(1/n!)_(n>=1)",
        "image_necessary_condition": "one positive integer d clears every denominator",
        "first_ten_minimal_common_denominators": cumulative,
        "surjectivity": False,
        "finite_free_control_rank": 2,
        "finite_free_coordinates": basis_coordinates,
        "finite_free_reconstruction": reconstructed,
        "finite_free_control_passed": True,
        "claim_bound": "ordinary modules only; completed/solid and perfectoid receivers not supplied",
    }

    result = {
        "schema": "Theory368BlindExactControls-v1",
        "authority": "exact arithmetic checks plus independently reconstructed elementary arguments",
        "automatic_promotions": 0,
        "controls": {
            "classical-hodge": hodge,
            "categorical-kahler": kahler,
            "discrete-lie": lie,
            "condensed-perfectoid": condensed,
        },
        "checks_passed": 4,
        "hard_discharges": 0,
    }
    (HERE / "exact-controls-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"checks_passed": 4, "hard_discharges": 0, "output": str(HERE / "exact-controls-v1.json")}))


if __name__ == "__main__":
    main()
