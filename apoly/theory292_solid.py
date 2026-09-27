"""Exact finite checks for the fixed-automorphism ordinary pro-receiver.

Symbols check identities, not an effective implementation of native fields.
The infinite statements and their topology guards are proved in the companion.
"""
from __future__ import annotations

import json
import sympy as sp

try:
    from .theory291_solid import section, simplify_matrix
except ImportError:
    from theory291_solid import section, simplify_matrix


def basis(order, a, b):
    if not isinstance(order, int) or not 0 <= a < b <= order:
        raise ValueError("require integral 0 <= a < b <= order")
    out = sp.zeros(2 * order + 1)
    out[2 * a, 2 * b] = 1
    if a:
        out[2 * a - 1, 2 * b] = 1
    return out


def truncate(matrix, order):
    if order < 1 or matrix.rows < 2 * order + 1 or matrix.cols != matrix.rows:
        raise ValueError("valid upper-left receiver order required")
    if any(matrix[i, j] != 0 for i in range(matrix.rows) for j in range(i)):
        raise ValueError("upper-left truncation is multiplicative only on triangular receiver")
    return matrix[:2 * order + 1, :2 * order + 1]


def tower_guard(fixed_automorphisms, coefficient, topology):
    if not fixed_automorphisms:
        raise ValueError("one fixed alpha/beta pair is required at every stage")
    if coefficient != "algebraic-closure-of-actual-H":
        raise ValueError("native source coefficient extension required")
    if topology not in ("ordinary-pro-discrete", "ordinary-ideal-adic"):
        raise ValueError("no solid/topological comparison or continuity input supplied")
    return True


def finite_receiver(order):
    if order < 1:
        raise ValueError("positive order required")
    pairs = [(a, b) for a in range(order) for b in range(a + 1, order + 1)]
    vs = {ab: basis(order, *ab) for ab in pairs}
    h, k = (sp.symbols(f"{letter}0:{2 * order + 1}") for letter in ("h", "k"))
    H, K = section(h), section(k)
    zero = sp.zeros(2 * order + 1)
    for (a, b), v in vs.items():
        left = h[2 * a] * v
        if a:
            left += (h[2 * a] - h[2 * a - 1]) * sum((vs[r, b] for r in range(a)), zero)
        right = h[2 * b] * v + sum(((h[2 * d] - h[2 * d - 1]) * vs[a, d]
                                                  for d in range(b + 1, order + 1)), zero)
        assert simplify_matrix(H * v - left) == zero
        assert simplify_matrix(v * H - right) == zero
        for (c, d), w in vs.items():
            assert v * w == (vs[a, d] if b == c else zero)
    defect = sum((sum(h[2 * r] - h[2 * r + 1] for r in range(a, b))
                  * (k[2 * b] - k[2 * b - 1]) * v for (a, b), v in vs.items()), zero)
    assert simplify_matrix(H * K - section([x * y for x, y in zip(h, k)]) - defect) == zero
    layer_dimensions = [order + 1 - r for r in range(1, order + 1)]
    assert sum(layer_dimensions) == len(vs)
    return {"order": order, "ideal_dimension_over_Omega": len(vs),
            "conormal_layer_dimensions_over_Omega": layer_dimensions,
            "basis_product": "v_ab*v_cd=delta_bc*v_ad",
            "all_mixed_actions_and_section_defect_checked": True,
            "native_conormal_dimension_inferred": False}


def truncation_audit(big=4):
    if big < 2:
        raise ValueError("at least two levels required")
    size = 2 * big + 1
    h, k = sp.symbols(f"h0:{size}"), sp.symbols(f"k0:{size}")
    H, K = section(h), section(k)
    tests = []
    for small in range(1, big):
        assert truncate(H, small) == section(h[:2 * small + 1])
        assert simplify_matrix(truncate(H * K, small) - truncate(H, small) * truncate(K, small)) == sp.zeros(2 * small + 1)
        for a in range(big):
            for b in range(a + 1, big + 1):
                target = basis(small, a, b) if b <= small else sp.zeros(2 * small + 1)
                assert truncate(basis(big, a, b), small) == target
        tests.append({"from": big, "to": small, "section_and_product_and_basis_commute": True})
    # Projection on a general matrix algebra is NOT an algebra homomorphism.
    A, B = sp.zeros(5), sp.zeros(5)
    A[0, 4] = B[4, 0] = 1
    assert (A * B)[:3, :3] != A[:3, :3] * B[:3, :3]
    return {"maps": tests, "full_matrix_algebra_hostile_rejected": True}


def formal_series_audit(order=4):
    if order < 1:
        raise ValueError("positive order required")
    ls, ts, coeffs = (sp.symbols(f"{name}0:{order + 1}") for name in ("s", "h", "a"))
    lvals = [ls[0]] + [ls[(i + 1) // 2] for i in range(1, 2 * order + 1)]
    tvals = [ts[i // 2] for i in range(2 * order + 1)]
    L, T = section(lvals), section(tvals)
    C = simplify_matrix(T * L - L * T)
    for leading in range(1, order + 1):
        value = sum((coeffs[j] * C ** j for j in range(leading, order + 1)), sp.zeros(2 * order + 1))
        expected = coeffs[leading] * sp.prod((ls[j] - ls[j - 1]) * (ts[j] - ts[j - 1]) for j in range(1, leading + 1))
        assert sp.expand(value[0, 2 * leading] - expected) == 0
    return {"orders_checked": order, "first_nonzero_coefficient_detected": True,
            "all_order_injectivity_authority": "written native nonzero-product proof",
            "whole_native_algebra_faithfulness_claimed": False}


def evidence():
    return {"schema": "Theory292OrdinaryCompatibleTower-v1", "automatic_promotions": 0,
            "fixed_alpha_beta": True,
            "finite_receivers": [finite_receiver(n) for n in range(1, 5)],
            "truncations": truncation_audit(), "formal_series": formal_series_audit(),
            "pro_and_K_adic_topologies_equal": False,
            "native_I_adic_separation_claimed": False,
            "solid_or_inherited_topological_completion_claimed": False}


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
