#!/usr/bin/env python3
"""Staged exact candidate: second Hodge response for an anti-plane octic.

This is deliberately not an authoritative Theory 242 receiver.  It computes
the Jacobian-socle part of the second Griffiths residue derivative on one
signed-Fermat slice, with an explicit annihilator observer.  The common
period/primitive-class normalization is not fixed; nonvanishing and rank are.
"""

import argparse
import json
from fractions import Fraction
from pathlib import Path


N = 6
ZERO = (0,) * N
SOCL = (6,) * N
SIGNS = (1, -1, 1, -1, 1, -1)


def monomial(coefficient=1, **powers):
    e = list(ZERO)
    for name, power in powers.items():
        e[int(name[1:])] = power
    return {tuple(e): Fraction(coefficient)}


def add(*polys):
    out = {}
    for poly in polys:
        for e, c in poly.items():
            out[e] = out.get(e, Fraction()) + c
    return {e: c for e, c in out.items() if c}


def scale(poly, scalar):
    return {e: scalar * c for e, c in poly.items() if c}


def mul(*polys):
    out = {ZERO: Fraction(1)}
    for poly in polys:
        nxt = {}
        for a, ca in out.items():
            for b, cb in poly.items():
                e = tuple(a[i] + b[i] for i in range(N))
                nxt[e] = nxt.get(e, Fraction()) + ca * cb
        out = {e: c for e, c in nxt.items() if c}
    return out


def in_jacobian_quotient(poly):
    return {e: c for e, c in poly.items() if all(k <= 6 for k in e)}


def binary_plane_polynomial(left, right, root):
    """det d(q,F/q), q=x_left-root*x_right, F=x_left^8-x_right^8."""
    terms = []
    for j in range(7):
        e = [0] * N
        e[left] = 6 - j
        e[right] = j
        terms.append({tuple(e): Fraction(8 * root ** (j + 1))})
    return add(*terms)


def period_socle(alpha, q):
    return mul(alpha, q).get(SOCL, Fraction())


def pole4_to_pole3_numerator(poly):
    """Canonical one-step Griffiths reduction when numerator is in J(F).

    If M=sum_i (partial_i F) A_i, Res(M Omega/F^4)
    equals Res((sum_i partial_i A_i) Omega/(3 F^3)).
    Every test monomial is in J(F); canonical division chooses the first
    variable whose exponent is at least 7.  A second Jacobian reduction is
    unnecessary because pairing with the primitive class kills J(F).
    """
    out = {}
    for e, c in poly.items():
        i = next((i for i, power in enumerate(e) if power >= 7), None)
        assert i is not None, (e, c)
        lowered = list(e)
        lowered[i] -= 8
        coefficient = c * Fraction(e[i] - 7, 24 * SIGNS[i])
        if coefficient:
            key = tuple(lowered)
            out[key] = out.get(key, Fraction()) + coefficient
    return {e: c for e, c in out.items() if c}


def polarized_second_period(alpha, p, v, w):
    """Second derivative of Res(p Omega/(F+t v+u w)^2), in socle units."""
    return 6 * period_socle(alpha, pole4_to_pole3_numerator(mul(p, v, w)))


def rank(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    pivot = 0
    for col in range(len(a[0])):
        found = next((r for r in range(pivot, len(a)) if a[r][col]), None)
        if found is None:
            continue
        a[pivot], a[found] = a[found], a[pivot]
        d = a[pivot][col]
        a[pivot] = [x / d for x in a[pivot]]
        for r in range(len(a)):
            if r != pivot and a[r][col]:
                c = a[r][col]
                a[r] = [x - c * y for x, y in zip(a[r], a[pivot])]
        pivot += 1
    return pivot


def main(write=False):
    h_plus = binary_plane_polynomial(0, 1, 1)
    h_minus = binary_plane_polynomial(0, 1, -1)
    h_1 = binary_plane_polynomial(2, 3, 1)
    h_2 = binary_plane_polynomial(4, 5, 1)
    alpha_anti = mul(add(h_plus, scale(h_minus, -1)), h_1, h_2)
    alpha_sum = mul(add(h_plus, h_minus), h_1, h_2)
    q = add(monomial(x0=2), monomial(-1, x1=2))
    b = monomial(x0=5, x1=1)
    s = monomial(x2=1)
    t = monomial(x4=1)
    directions = [mul(b, s, s), mul(b, s, t), mul(b, t, t)]
    observers = [mul(q, monomial(x2=6-a), monomial(x4=2+a))
                 for a in range(5)]

    assert all(not in_jacobian_quotient(mul(alpha_anti, v))
               for v in directions), "three directions must be Hodge tangent"
    assert all(not in_jacobian_quotient(mul(alpha_anti, p))
               for p in observers), "observers must kill every linear correction"
    assert all(not in_jacobian_quotient(mul(alpha_sum, p))
               for p in observers), "the same observers test the geometric sum"
    pairs = [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)]
    assert all(not in_jacobian_quotient(mul(p, directions[i], directions[j]))
               for p in observers for i, j in pairs), (
                   "hostile fixed-ring multiplication must be zero; the nonzero "
                   "second response is the pole-reduction correction"
               )
    response = [[polarized_second_period(alpha_anti, p, directions[i], directions[j])
                 for i, j in pairs] for p in observers]
    expected = [
        [0, 0, 0, 0, 0, 512],
        [0, 0, 0, 0, 512, 0],
        [0, 0, 512, 512, 0, 0],
        [0, 512, 0, 0, 0, 0],
        [512, 0, 0, 0, 0, 0],
    ]
    assert response == expected, response
    assert rank(response) == 5
    # The kernel is the equality of the two products s^2*t^2 and (s*t)^2.
    assert all(row[2] == row[3] for row in response)
    # For h=A s^2+B st+C t^2, the five diagonal equations are, up to
    # nonzero scalars: A^2, AB, B^2+2AC, BC, C^2.  The quadratic quotient
    # has basis 1,A,B,C,AC and Hilbert function (1,3,1).
    diagonal_quadrics = ("A^2", "AB", "B^2+2AC", "BC", "C^2")
    assert len(diagonal_quadrics) == rank(response)

    # Geometric positive control: q_h=q+t*h is a quadric in the P3 cut by
    # x2=x3, x4=x5, and F+t*g6*h restricts there to g6*q_h.
    g6 = add(*(monomial(**{f"x{0}": 6-2*j, f"x{1}": 2*j}) for j in range(4)))
    quadric_directions = [mul(g6, s, s), mul(g6, s, t), mul(g6, t, t)]
    assert all(not in_jacobian_quotient(mul(alpha_sum, v))
               for v in quadric_directions)
    plus_response = [[polarized_second_period(alpha_sum, p,
                                              quadric_directions[i], quadric_directions[j])
                      for i, j in pairs] for p in observers]
    assert not any(any(row) for row in plus_response), plus_response

    print("anti Hessian rows a=0..4, columns 00,01,02,11,12,22:")
    for row in response:
        print(" ", [int(x) for x in row])
    print("rank:", rank(response), "plus-control-zero:", not any(any(row) for row in plus_response))
    print("pure-W quadratic ideal:", diagonal_quadrics, "length: 5")
    print("guard: all entries are in a common nonzero primitive period normalization")
    if write:
        base = Path(__file__).resolve().parent
        evidence = {
            "schema": "Theory242-selected-second-response-v1",
            "receiver": "signed-Fermat smooth octic, anti-plane difference",
            "directions": ["x^5*y*s^2", "x^5*y*s*t", "x^5*y*t^2"],
            "observers": [f"(x^2-y^2)*s^{6-a}*t^{a+2}" for a in range(5)],
            "matrix_divided_by_common_nonzero_512C": [
                [int(x / 512) for x in row] for row in response
            ],
            "polarized_rank": rank(response),
            "pure_complement_quadratic_ideal": list(diagonal_quadrics),
            "pure_complement_quotient_basis": ["1", "A", "B", "C", "AC"],
            "pure_complement_length": 5,
            "plus_class_geometric_control_zero": True,
            "fixed_Jacobian_zero_is_false_second_response": True,
            "nonclaims": [
                "mixed Hessian with pair-incidence directions not computed",
                "full local Hodge-scheme ring not determined",
                "no global collision-to-smooth period transport",
                "no arbitrary-class Hodge conclusion",
            ],
        }
        checks = {
            "schema": "Theory242-selected-second-response-check-v1",
            "computed_30_entries_equal_hand_matrix": response == expected,
            "rank_five": rank(response) == 5,
            "five_first_order_annihilators": all(
                not in_jacobian_quotient(mul(alpha_anti, p)) for p in observers
            ),
            "three_first_order_tangents": all(
                not in_jacobian_quotient(mul(alpha_anti, v)) for v in directions
            ),
            "positive_sum_control_zero": not any(any(row) for row in plus_response),
            "hostile_fixed_ring_naive_zero": all(
                not in_jacobian_quotient(mul(p, directions[i], directions[j]))
                for p in observers for i, j in pairs
            ),
            "automatic_promotions": 0,
        }
        assert all(v for k, v in checks.items() if k not in {"schema", "automatic_promotions"})
        (base / "theory242-second-response.json").write_text(
            json.dumps(evidence, indent=2, sort_keys=True) + "\n"
        )
        (base / "theory242-second-response-check.json").write_text(
            json.dumps(checks, indent=2, sort_keys=True) + "\n"
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="write checked JSON evidence")
    main(**vars(parser.parse_args()))
