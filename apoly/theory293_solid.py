"""Exact finite identities for the native quadratic skew-series embedding.

Native relation and all-order faithfulness are written arguments, not an
inference from the receiver's matrix relations.
"""
from __future__ import annotations

import json
import sympy as sp

try:
    from .theory291_solid import section, simplify_matrix
    from .theory292_solid import tower_guard
except ImportError:
    from theory291_solid import section, simplify_matrix
    from theory292_solid import tower_guard

theta, pi = sp.symbols("theta pi")


def reduce_quadratic(value):
    return sp.rem(sp.expand(value), theta ** 2 - theta + pi, theta)


def conjugate(value):
    return reduce_quadratic(sp.sympify(value).subs(theta, 1 - theta))


def skew_multiply(first, second, length):
    if type(length) is not int or length < 1:
        raise ValueError("positive finite truncation length required")
    out = [sp.Integer(0)] * length
    for i, e in enumerate(first):
        for j, f in enumerate(second):
            if i + j < length:
                out[i + j] += e * (conjugate(f) if i % 2 else f)
    return [reduce_quadratic(value) for value in out]


def receiver_audit(order=4):
    if type(order) is not int or order < 1:
        raise ValueError("positive receiver order required")
    h = sp.symbols(f"h0:{order + 1}")
    h_values = [h[i // 2] for i in range(2 * order + 1)]
    theta_values = [theta if ((i + 1) // 2) % 2 == 0 else 1 - theta
                    for i in range(2 * order + 1)]
    H = section(h_values)
    Theta = sp.diag(*theta_values)
    identity = sp.eye(2 * order + 1)
    d = simplify_matrix(H * Theta - Theta * H)
    assert simplify_matrix(d * Theta - (identity - Theta) * d) == sp.zeros(2 * order + 1)
    for entry in Theta ** 2 - Theta + pi * identity:
        assert reduce_quadratic(entry) == 0
    assert simplify_matrix(d ** (order + 1)) == sp.zeros(2 * order + 1)
    for r in range(1, order + 1):
        leading = sp.prod((theta_values[2 * j + 2] - theta_values[2 * j])
                          * (h[j + 1] - h[j]) for j in range(r))
        assert sp.expand((d ** r)[0, 2 * r] - leading) == 0
        assert leading != 0
        # Any left quadratic coefficient is read faithfully at first order.
        a, b = sp.symbols("a b")
        coefficient = a * identity + b * Theta
        assert sp.expand((coefficient * d ** r)[0, 2 * r]
                         - (a + b * theta) * leading) == 0
    return {"order": order, "quadratic_diagonal_checked": True,
            "native_derived_skew_relation_checked": True,
            "all_leading_entries_checked": True,
            "ordinary_actual_coefficient_scope": True}


def skew_product_audit():
    a0, a1, b0, b1, c0, c1 = sp.symbols("a0 a1 b0 b1 c0 c1")
    a, b, c = a0 + a1 * theta, b0 + b1 * theta, c0 + c1 * theta
    assert reduce_quadratic(conjugate(conjugate(a)) - a) == 0
    assert reduce_quadratic(conjugate(a * b) - conjugate(a) * conjugate(b)) == 0
    first, second, third = [a, b], [b, c], [c, a]
    lhs = skew_multiply(skew_multiply(first, second, 4), third, 4)
    rhs = skew_multiply(first, skew_multiply(second, third, 4), 4)
    assert all(sp.expand(x - y) == 0 for x, y in zip(lhs, rhs))
    assert skew_multiply([0, 1], [theta], 2) == [0, 1 - theta]
    assert skew_multiply([theta], [0, 1], 2) == [0, theta]
    assert skew_multiply([0, 0, 1], [theta], 3) == [0, 0, theta]
    return {"tau_squared_identity": True, "twisted_multiplication_associative_checked": True,
            "central_d_squared_checked": True, "ordinary_commutative_series_hostile_rejected": True}


def evidence():
    tower_guard(True, "algebraic-closure-of-actual-H", "ordinary-ideal-adic")
    return {"schema": "Theory293NativeQuadraticSkewSeries-v1", "automatic_promotions": 0,
            "baseline": "1b1ef28e29de58fc6d965c86274361dd31107352",
            "native_new_generator": "d=[Psi(h),theta]",
            "native_coefficient_field": "E=F(theta), theta^2-theta+pi=0 irreducible",
            "native_relation": "d*e=tau(e)*d; tau(theta)=1-theta",
            "relation_authority": "native quadratic commutator calculation BEFORE receiver use",
            "fixed_inherited_alpha_beta": True,
            "finite_receivers": [receiver_audit(n) for n in range(1, 5)],
            "skew_product": skew_product_audit(),
            "faithful_completion_subalgebra": "E[[d;tau]]",
            "strictly_contains": "F[[d]]",
            "center": "F[[d^2]]", "rank_over_center": 4,
            "contains_old_F_c_series_claimed": False,
            "old_c_L_coefficient_left_module_separated": True,
            "whole_native_algebra_separated": False,
            "explicit_nonzero_common_kernel_constructed": False,
            "solid_or_analytic_upgrade": False}


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
