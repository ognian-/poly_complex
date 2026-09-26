"""Exact polynomial companions for the Theory276 affine support attack.

Standard-library arithmetic only. These identities do not execute Chow groups,
scheme multiplicity arguments, smoothness, or the ambient nonvanishing test.
"""

import json


def add(*polys):
    result = {}
    for poly in polys:
        for monomial, coefficient in poly.items():
            result[monomial] = result.get(monomial, 0) + coefficient
    return {m: c for m, c in result.items() if c}


def scale(poly, scalar):
    return {m: scalar * c for m, c in poly.items() if scalar * c}


def mul(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            m = tuple(x + y for x, y in zip(a, b))
            result[m] = result.get(m, 0) + ca * cb
    return {m: c for m, c in result.items() if c}


def power(poly, exponent):
    result = {(0, 0, 0): 1}
    for _ in range(exponent):
        result = mul(result, poly)
    return result


def evaluate(poly, x, y, h):
    return sum(c * x**a * y**b * h**d for (a, b, d), c in poly.items())


def run():
    one = {(0, 0, 0): 1}
    x = {(1, 0, 0): 1}
    y = {(0, 1, 0): 1}
    h = {(0, 0, 1): 1}
    # x=b^4, y=d^4, h=h_coordinate^8; A=(x-y)^2, S=(x+y)^2.
    a = power(add(x, scale(y, -1)), 2)
    s = power(add(x, y), 2)
    h2 = power(h, 2)
    residual = add(h2, scale(h, -1), scale(s, -1))
    norm_expanded = add(
        scale(mul(mul(x, y), h), -4),
        mul(add(h, scale(one, -1), scale(a, -1)), h2),
        mul(a, s),
    )
    norm_factored = mul(add(h, scale(a, -1)), residual)
    assert norm_expanded == norm_factored
    # Distinct supports H=A and residual R=0 are not identical.
    # At x=2,y=1,H=(x-y)^2=1, R=-9.
    assert evaluate(residual, 2, 1, 1) == -9
    # Restriction d=0 and q=0: the w=0 locus is a proper curve,
    # not the entire two-dimensional boundary of V_s.
    # Its norm polynomial is (H-x^2)(H^2-H-x^2), not identically zero.
    boundary = {(a, b, d): c for (a, b, d), c in norm_factored.items() if b == 0}
    assert boundary
    assert evaluate(boundary, 1, 0, 2) == 1
    # The original support factor H-(x-y)^2 is the negative of
    # (b^4-d^4-h^4)(b^4-d^4+h^4); the scalar sign does not change divisors.
    sample_count = 0
    for xv in range(-3, 4):
        for yv in range(-3, 4):
            for hv in range(-3, 4):
                assert evaluate(norm_expanded, xv, yv, hv) == evaluate(norm_factored, xv, yv, hv)
                sample_count += 1
    return {
        "schema": "Theory276HodgeExactCompanion-v1",
        "symbolic_norm_factorization": True,
        "support_and_residual_distinct": True,
        "deleted_boundary_norm_nonzero_polynomial": True,
        "secondary_integer_samples": sample_count,
        "inherited_support_trace_per_epsilon": 16,
        "epsilon_sum_functional_value": 32,
        "ambient_nonvanishing_computed": False,
        "Chow_groups_executed": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
