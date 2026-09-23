#!/usr/bin/env python3
"""Exact finite receiver checks for two unlike FilteredSPC clients.

The Lean module proves the abstract finite kernel; this script checks only
the displayed Hensel and two-term chain examples, not general Hensel/HPL.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory241_common import ROOT, seal, write_json


DEGREE = 7
ZERO = (Q(0),) * DEGREE
ONE = (Q(1),) + (Q(0),) * (DEGREE - 1)
T = (Q(0), Q(1)) + (Q(0),) * (DEGREE - 2)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    return tuple(sum((a[j] * b[i-j] for j in range(i+1)), Q(0))
                 for i in range(DEGREE))


def scale(a, c):
    return tuple(c*x for x in a)


def power(a, n):
    out = ONE
    for _ in range(n):
        out = mul(out, a)
    return out


def valuation(a):
    return next((i for i, x in enumerate(a) if x), DEGREE)


def serialize(a):
    return [str(x) for x in a]


def vadd(a, b):
    return tuple(add(x, y) for x, y in zip(a, b))


def vsub(a, b):
    return tuple(sub(x, y) for x, y in zip(a, b))


def d0(v):
    # Coordinates e,a,f,b; d(a)=b.
    return (ZERO, ZERO, ZERO, v[1])


def homotopy(v):
    # h(b)=a.
    return (ZERO, v[3], ZERO, ZERO)


def projection_inclusion(v):
    return (v[0], ZERO, v[2], ZERO)


def perturbed_d(v):
    return (ZERO, ZERO, mul(T, v[1]),
            add(mul(T, v[0]), mul(add(ONE, T), v[1])))


def build(write=False):
    # The frozen-derivative Hensel return: u |-> (t-u^2)/2.
    u = ZERO
    hensel = [u]
    for _ in range(4):
        u = scale(sub(T, mul(u, u)), Q(1, 2))
        hensel.append(u)
    predicted_u3 = add(add(scale(T, Q(1, 2)), scale(power(T, 2), Q(-1, 8))),
                       add(scale(power(T, 3), Q(1, 16)),
                           scale(power(T, 4), Q(-1, 128))))
    hensel_residuals = [valuation(sub(mul(add(ONE, x), add(ONE, x)), add(ONE, T)))
                        for x in hensel]

    # Chain example: D(e)=t b, D(a)=(1+t)b+t f.  The corrected inclusion
    # z_N=e+c_N a obeys c_{N+1}=-t-t*c_N, so c=-t/(1+t).
    c = ZERO
    chain = [c]
    for _ in range(4):
        c = neg(add(T, mul(T, c)))
        chain.append(c)
    b_coeffs = [add(T, mul(add(ONE, T), x)) for x in chain]
    f_coeffs = [mul(T, x) for x in chain]
    predicted_c3 = add(add(neg(T), power(T, 2)), neg(power(T, 3)))
    predicted_transfer = add(neg(power(T, 2)),
                             add(power(T, 3), neg(power(T, 4))))

    basis = [tuple(ONE if i == j else ZERO for i in range(4))
             for j in range(4)]
    zero_vector = (ZERO,) * 4
    contraction = all(
        vadd(d0(homotopy(v)), homotopy(d0(v))) ==
        vsub(v, projection_inclusion(v)) for v in basis)
    square_zero = all(perturbed_d(perturbed_d(v)) == zero_vector
                      for v in basis)

    # HPL contraction identities on the four displayed basis generators
    # are direct: d h(b)=b; h d(a)=a; p and i fix e,f and kill a,b.
    checks = {
        "hensel_first_iterate": hensel[1] == scale(T, Q(1, 2)),
        "hensel_third_iterate": hensel[3] == predicted_u3,
        "hensel_residual_gain": hensel_residuals[:4] == [1, 2, 3, 4],
        "hensel_target_grade_four": hensel_residuals[3] >= 4,
        "hensel_nonunique_multiple_root_guard": valuation(T) % 2 == 1,
        "chain_corrected_inclusion_third": chain[3] == predicted_c3,
        "chain_b_component_grade_four": valuation(b_coeffs[3]) == 4,
        "chain_f_component_transfer": f_coeffs[3][:5] == predicted_transfer[:5],
        "chain_differential_square_zero_on_basis": square_zero,
        "chain_contraction_identity_on_basis": contraction,
    }
    if not all(checks.values()):
        raise AssertionError([k for k, v in checks.items() if not v])
    receipt = seal({
        "schema": "Theory249-FilteredSPC-two-client-exact-v1",
        "authority": "finite polynomial calculations; not general Hensel or HPL",
        "hensel_iterates": [serialize(x) for x in hensel[:4]],
        "hensel_residual_valuations": hensel_residuals[:4],
        "chain_coefficients": [serialize(x) for x in chain[:4]],
        "chain_b_valuations": [valuation(x) for x in b_coeffs[:4]],
        "chain_f_coefficients": [serialize(x) for x in f_coeffs[:4]],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": 0,
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory249-filtered-clients.json", receipt)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "passed": row["passed"]})
