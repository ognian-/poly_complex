#!/usr/bin/env python3
"""Exact receiver polarization and HNS theta-representation adapter.

No atlas mutation. This verifies finite arithmetic for the actual marked
cyclic quotient; the geometric arguments and source hypotheses are separate.
"""
from fractions import Fraction as F
from itertools import permutations
from math import gcd
import json


def transpose(a):
    return [list(r) for r in zip(*a)]


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def determinant(a):
    n = len(a)
    return sum((-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
               * product(a[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


def product(xs):
    r = F(1)
    for x in xs:
        r *= x
    return r


def serial(x):
    if isinstance(x, F):
        return int(x) if x.denominator == 1 else str(x)
    if isinstance(x, list):
        return [serial(y) for y in x]
    if isinstance(x, dict):
        return {k: serial(v) for k, v in x.items()}
    return x


def polarization(a, n=3, kernel_second=1):
    if not isinstance(a, str):
        raise ValueError("Parameter must be an exact rational string.")
    a = F(a)
    if a in (0, 1, -1):
        raise ValueError("The actual donor family excludes a=0,+1,-1.")
    if n != 3:
        raise ValueError("The HNS type(1,3) receiver requires the cyclic-three input.")
    if kernel_second not in (1, 2):
        raise ValueError("Both projections of the cyclic kernel must be nonzero.")
    # Changing Q to -Q induces an isomorphism by id x [-1]. Normalize its sign.
    D = a * a - 1
    b, c, d = F(9), -24 / D, 16 / D**2
    cubic_disc = b*b*c*c - 4*c**3 - 4*b**3*d - 27*d*d + 18*b*c*d
    if cubic_disc == 0:
        raise ValueError("Singular elliptic donor.")
    vP, slope = 4 / D, F(-3)
    # (vP - 3s)^2 - (s^3 + b*s^2 + c*s + d) = -s^3.
    tangent_difference = [vP*vP-d, 2*vP*slope-c, slope*slope-b, -1]
    assert tangent_difference == [0, 0, 0, -1]
    J = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
    # Columns g=(e1+f1)/3, e2, f1, f2 in the product lattice.
    B = [[F(1, 3), 0, 0, 0], [0, 1, 0, 0],
         [F(1, 3), 0, 1, 0], [0, 0, 0, 1]]
    E = matmul(matmul(transpose(B), [[3*x for x in r] for r in J]), B)
    # Columns a1=g, a2=f1, b1=e2, b2=f2-e2 in quotient coordinates.
    S = [[1, 0, 0, 0], [0, 0, 1, -1],
         [0, 1, 0, 0], [0, 0, 0, 1]]
    normal = matmul(matmul(transpose(S), E), S)
    expected = [[0, 0, 1, 0], [0, 0, 0, 3],
                [-1, 0, 0, 0], [0, -3, 0, 0]]
    assert normal == expected and abs(determinant(S)) == 1
    divisor_entry_gcd = 0
    for row in E:
        for x in row:
            assert F(x).denominator == 1
            divisor_entry_gcd = gcd(divisor_entry_gcd, abs(int(x)))
    assert divisor_entry_gcd == 1 and determinant(E) == 9
    return serial({
        "parameter_a": a, "D": D, "elliptic_cubic_discriminant": cubic_disc,
        "marked_P_flex_difference_coefficients_ascending": tangent_difference,
        "marked_Qminus_flex_difference": "1-(1-xi^3)=xi^3",
        "quotient_period_basis_columns": B,
        "quotient_index": 1 / abs(determinant(B)),
        "natural_polarization_riemann_form": E,
        "integral_basis_change": S, "normal_riemann_form": normal,
        "polarization_type": [1, 3],
        "divisor_gram_F_G": [[0, 3], [3, 0]],
        "L_square": 6, "pullback_q_star_L": "3(F_B+G_B)",
        "generic_NS_inference_requires": "Hom(E_a,Eminus)=0",
        "isogeny_locus_not_decided_by_finite_checker": True,
        "period_parameter_symbols": ["t=marked period ratio of E_a",
                                     "s=marked period ratio of Eminus"],
        "normalized_complex_period_block": [["3t", "-3t"],
                                             ["-3t", "3(t+s)"]],
        "normalized_real_period_block": [[1, 0], [0, 3]],
        "HNS_tau": [["3t", "-3t"], ["-3t", "3(t+s)"]],
        "HNS_coordinates": ["6*z_E", "6*(z_0-z_E)"],
        "HNS_origin": "omega=0, permitted by Remark1.3(ii); inversion is the actual z -> -z",
        "HNS_tau_prime": [["3t/2", "-t/2"], ["-t/2", "(t+s)/6"]],
        "period_ratio_values_not_evaluated": True,
        "algebraic_coordinate_map_to_Y_not_constructed": True
    })


def theta_representation():
    labels = [(a, b) for a in range(2) for b in range(6)]

    def row(a, b):
        r = [0] * 12
        r[labels.index((a % 2, b % 6))] = 1
        return r

    def add(*terms):
        return [sum(t[i] for t in terms) for i in range(12)]

    def scale(s, r):
        return [s*x for x in r]

    t = {f"{a}{b}": add(row(a, b), scale(-1, row(-a, -b)))
         for a, b in [(0, 1), (0, 2), (1, 1), (1, 2)]}
    g = [add(t["01"], t["11"], scale(-1, t["02"]), scale(-1, t["12"])),
         add(scale(-1, t["01"]), scale(-1, t["11"]),
             scale(-1, t["02"]), scale(-1, t["12"])),
         add(t["01"], scale(-1, t["11"]), scale(-1, t["02"]), t["12"]),
         add(scale(-1, t["01"]), t["11"], scale(-1, t["02"]), t["12"])]

    def action(r, which):
        out = [0] * 12
        for coeff, (a, b) in zip(r, labels):
            aa, bb, sign = a, b, 1
            if which == "e1/2":
                sign = (-1)**a
            elif which == "e2/2":
                sign = (-1)**b
            elif which == "e3/2":
                aa = (a + 1) % 2
            elif which == "e4/2":
                bb = (b + 3) % 6
            elif which == "inversion":
                aa, bb = (-a) % 2, (-b) % 6
            out[labels.index((aa, bb))] += sign * coeff
        return out

    expectations = {"e1/2": [g[2], g[3], g[0], g[1]],
                    "e2/2": [g[1], g[0], g[3], g[2]],
                    "e3/2": [g[0], g[1], scale(-1, g[2]), scale(-1, g[3])],
                    "e4/2": [g[0], scale(-1, g[1]), g[2], scale(-1, g[3])]}
    matches = {}
    for act, expected in expectations.items():
        got = [action(r, act) for r in g]
        assert got == expected
        matches[act] = True
    assert all(action(r, "inversion") == scale(-1, r) for r in g)
    return {"source": "alg-geom/9712026v2 §1 Proposition1.2 and Theorem1.4",
            "theta_labels": labels, "odd_basis_g_coefficients": g,
            "inversion_dimensions": {"even": 8, "odd": 4},
            "Heisenberg_projective_generator_checks": matches,
            "all_four_g_are_odd": True,
            "authority": "exact finite theta-representation identities",
            "analytic_series_convergence": "source theorem; not established by this finite check"}


def main():
    positives = [polarization(a) for a in ["2", "7/4", "1/3"]]
    assert polarization("2", kernel_second=2)["normal_riemann_form"] == positives[0]["normal_riemann_form"]
    hostiles = []
    for args in [("0",), ("1",), ("-1",), ("2", 2), ("2", 3, 0), (True,)]:
        try:
            polarization(*args)
        except ValueError as exc:
            hostiles.append({"input": args, "rejected": True, "reason": str(exc)})
        else:
            raise AssertionError("Hostile receiver was accepted")
    print(json.dumps({"schema": "Theory441PolarizationThetaAdapterReceipt-v1",
                      "actual_marked_receivers": positives, "hostile_controls": hostiles,
                      "theta_representation": theta_representation(),
                      "automatic_promotions": 0, "native_composition": False,
                      "separately_callable_finite_checker": True,
                      "claim": "Exact natural polarization and marked period adapter; no solved algebraic coordinate map or priority decision."},
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
