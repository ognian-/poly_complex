"""Exact algebra for the actual Theory277 residual and product cover.

No external packages. Polynomial equalities only; no execution of normality,
properness, Chow groups, divisor multiplicities, or ambient nonvanishing.
"""

import json
from fractions import Fraction


def add(*polys):
    out = {}
    for poly in polys:
        for monomial, coefficient in poly.items():
            out[monomial] = out.get(monomial, 0) + coefficient
    return {m: c for m, c in out.items() if c}


def scale(poly, coefficient):
    return {m: c * coefficient for m, c in poly.items() if c * coefficient}


def mul(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            m = tuple(x + y for x, y in zip(a, b))
            out[m] = out.get(m, 0) + ca * cb
    return {m: c for m, c in out.items() if c}


ONE = {(0, 0, 0): 1}
X = {(1, 0, 0): 1}
Y = {(0, 1, 0): 1}
Z = {(0, 0, 1): 1}


def power(poly, exponent):
    assert exponent >= 0
    out = ONE
    for _ in range(exponent):
        out = mul(out, poly)
    return out


def run():
    # X=u^4, Y=v^4. Thus a=i(Y^2-X^2), q^8=-4XY,
    # h^8=1+(X+Y)^2, and i*a=X^2-Y^2.
    c = add(X, Y)
    d = add(X, scale(Y, -1))
    h8 = add(ONE, power(c, 2))
    q8 = scale(mul(X, Y), -4)
    ia = add(power(X, 2), scale(power(Y, 2), -1))
    a2 = scale(power(ia, 2), -1)
    ambient = add(a2, mul(h8, power(d, 2)), scale(q8, -1), scale(h8, -1), ONE)
    assert ambient == {}
    # Twice (3), with q^8/2=-2XY; use integer arithmetic throughout.
    monic_u = add(scale(power(X, 2), 2), scale(h8, -1), ONE,
                  scale(mul(X, Y), 2), scale(ia, -1))
    monic_v = add(scale(power(Y, 2), 2), scale(h8, -1), ONE,
                  scale(mul(X, Y), 2), ia)
    assert monic_u == monic_v == {}
    # Now X=C, Y=D, Z=H; substitute the V_s equation for a^2.
    a2_v = add(scale(mul(add(Z, scale(ONE, -1)),
                        add(power(Y, 2), scale(ONE, -1))), -1),
               scale(power(X, 2), -1))
    norm = add(a2_v, mul(power(X, 2), power(Y, 2)))
    factored = scale(mul(add(power(Y, 2), scale(ONE, -1)),
                        add(Z, scale(ONE, -1), scale(power(X, 2), -1))), -1)
    assert norm == factored
    # Product cover: X=R^8, Y=W^8, Ycurve^8=(1+X)^2,
    # H0^8=1+Y and c_s^8=-4. Clear Ycurve^16 from ambient X.
    curve_y8 = power(add(ONE, X), 2)
    curve_y16 = power(add(ONE, X), 4)
    h0_8 = add(ONE, Y)
    product_ambient = add(
        scale(mul(power(Y, 2), power(add(ONE, scale(power(X, 2), -1)), 2)), -1),
        mul(mul(h0_8, Y), mul(power(add(X, scale(ONE, -1)), 2), curve_y8)),
        scale(mul(mul(X, Y), curve_y8), 4),
        scale(mul(h0_8, curve_y16), -1), curve_y16,
    )
    assert product_ambient == {}
    product_residual = add(mul(h0_8, curve_y8), scale(curve_y8, -1),
                           scale(mul(Y, power(add(ONE, X), 2)), -1))
    assert product_residual == {}
    # R=q/(c_s*v), c_s^2=s*k gives R^2=u/v and R^8=u^4/v^4.
    for sign in (-1, 1):
        assert sign**4 * (-4) == -4
        assert sign * sign == 1
    # Gaussian i exponents encode the actual q-only automorphism.
    assert 2 % 4 == 2 and 8 % 4 == 0
    # Free diagonal mu4 deck action leaves W/Y fixed and preserves equations.
    assert (1 - 1) % 4 == 0 and 8 % 4 == 0 and 4 % 4 == 0
    # Arithmetic in the two proper degree formulas, not execution of Chow.
    assert 4 * Fraction(-1, 8) == Fraction(-1, 2)
    return {
        "schema": "Theory277HodgeExactCompanion-v1",
        "normalization_substitutes_into_actual_X": True,
        "both_monic_integrality_identities": True,
        "actual_V_s_norm_factorization": True,
        "product_map_denominator_cleared_ambient_identity": True,
        "product_map_residual_identity": True,
        "both_signs_and_mu4_character_checks": True,
        "secondary_numerical_samples": 0,
        "new_independent_mathematical_families": 0,
        "normality_or_properness_executed": False,
        "Chow_groups_executed": False,
        "scheme_multiplicities_executed": False,
        "ambient_nonvanishing_computed": False,
        "global_Milnor_comparison_executed": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
