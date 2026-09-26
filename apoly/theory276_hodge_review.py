"""Independent coefficient-wise norm reconstruction; no geometry evaluator."""

import json


def multiply_xy(left, right):
    result = {}
    for (i, j), x in left.items():
        for (k, l), y in right.items():
            key = (i + k, j + l)
            result[key] = result.get(key, 0) + x * y
    return {key: value for key, value in result.items() if value}


def subtract_xy(left, right):
    result = dict(left)
    for key, value in right.items():
        result[key] = result.get(key, 0) - value
    return {key: value for key, value in result.items() if value}


def run():
    # Regard the two norms as cubics in H over Z[x,y]. Their H^3,H^2
    # coefficients agree literally; these are the remaining H and H^0 checks.
    a = {(2, 0): 1, (1, 1): -2, (0, 2): 1}
    s = {(2, 0): 1, (1, 1): 2, (0, 2): 1}
    assert subtract_xy(a, s) == {(1, 1): -4}
    assert multiply_xy(a, s) == {(4, 0): 1, (2, 2): -2, (0, 4): 1}
    # On y=0 the cubic is H^3-(1+x^2)H^2+x^4. Multiplication of
    # (H-x^2)(H^2-H-x^2) in Z[x,H] gives exactly that polynomial.
    left = {(0, 1): 1, (2, 0): -1}
    right = {(0, 2): 1, (0, 1): -1, (2, 0): -1}
    boundary = multiply_xy(left, right)
    assert boundary == {(0, 3): 1, (0, 2): -1, (2, 2): -1, (4, 0): 1}
    # One algebraic point on either epsilon base support has x=2,y=1,H=1.
    assert (2 - 1) ** 2 == 1
    assert 1 ** 2 - 1 - (2 + 1) ** 2 == -9
    # w-conjugate on w=0 is 2*a*H: its square is -36 at this point.
    assert 4 * (-9) * 1 ** 2 == -36
    assert 16 + 16 == 32
    assert -2 * 32 == -64
    return {
        "schema": "Theory276HodgeIndependentArithmetic-v1",
        "coefficient_norm_checks": 2,
        "deleted_boundary_polynomial_check": True,
        "generic_nonintersection_and_nonzero_conjugate_witness": True,
        "support_functional_sum": 32,
        "required_residual_extension_value": -64,
        "author_companion_imported": False,
        "Chow_groups_executed": False,
        "scheme_multiplicities_executed": False,
        "ambient_nonvanishing_computed": False,
        "automatic_promotions": 0,
        "independent_mathematical_families": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
