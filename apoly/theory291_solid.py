"""Symbolic companions for the actual-field zigzag proof.

The independent symbols check universal matrix identities; assigning them
rational numbers does NOT instantiate the native infinite-field receiver.
"""
from __future__ import annotations

import json
import sympy as sp


def section(values):
    """S(h), in an odd-dimensional T/L alternating embedding zigzag."""
    n = len(values)
    if n < 3 or n % 2 != 1:
        raise ValueError("an odd zigzag dimension >=3 is required")
    out = sp.diag(*values)
    for j in range(2, n, 2):
        for i in range(j):
            out[i, j] = values[j] - values[j - 1]
    return out


def upper_ones(n):
    return sp.Matrix(n, n, lambda i, j: 1 if i <= j else 0)


def simplify_matrix(matrix):
    return matrix.applyfunc(sp.expand)


def native_zigzag_guard(coefficient, embeddings, native_splits):
    if coefficient != "algebraic-closure-of-actual-H":
        raise ValueError("finite-Q tables are not the native receiver")
    if embeddings != "actual-alternating-field-embeddings":
        raise ValueError("actual compatible field embeddings are required")
    if not native_splits:
        raise ValueError("actual H=L+T and native Psi identities are required")
    return True


def zigzag_audit(order):
    if order < 1:
        raise ValueError("positive order required")
    size = 2 * order + 1
    # L restrictions: sigma_(2j-1)|L=sigma_(2j)|L.
    ls = sp.symbols(f"s0:{order + 1}")
    lvals = [ls[0]] + [ls[(i + 1) // 2] for i in range(1, size)]
    # T restrictions: sigma_(2j)|T=sigma_(2j+1)|T.
    ts = sp.symbols(f"h0:{order + 1}")
    tvals = [ts[i // 2] for i in range(size)]
    hvals = sp.symbols(f"z0:{size}")
    L, T, S = section(lvals), section(tvals), section(hvals)
    P = upper_ones(size)
    assert simplify_matrix(L - sp.diag(*lvals)) == sp.zeros(size)
    assert simplify_matrix(T - P * sp.diag(*tvals) * P.inv()) == sp.zeros(size)
    assert simplify_matrix(S * L - section([a * b for a, b in zip(hvals, lvals)])) == sp.zeros(size)
    assert simplify_matrix(T * S - section([a * b for a, b in zip(tvals, hvals)])) == sp.zeros(size)
    comm = simplify_matrix(T * L - L * T)
    expected = sp.prod((ls[i] - ls[i - 1]) * (ts[i] - ts[i - 1]) for i in range(1, order + 1))
    top = sp.factor((comm ** order)[0, size - 1])
    assert sp.expand(top - expected) == 0
    assert comm ** (order + 1) == sp.zeros(size)
    # The entire ideal support, not just one commutator, has nilpotence bound.
    support = [(i, j) for j in range(2, size, 2) for i in range(j - 1)]
    longest = [0] * size
    for j in range(size):
        longest[j] = max([longest[i] + 1 for i, k in support if k == j] or [0])
    assert max(longest) == order
    return {"order": order, "matrix_dimension": size,
            "native_product_identities_symbolically_checked": True,
            "ideal_support_longest_path": max(longest),
            "top_commutator_power": str(top),
            "nonzero_native_value_authority": "written automorphism/field proof",
            "symbolic_numbers_are_not_native_coefficients": True}


def second_layer_audit():
    hs, ks, vs = [sp.symbols(f"{name}0:5") for name in ("h", "k", "v")]
    p = sp.zeros(5); p[0, 2] = 1
    q = sp.zeros(5); q[1, 4] = q[2, 4] = 1
    r = sp.zeros(5); r[0, 4] = 1
    S = section(hs)
    assert S * p == hs[0] * p
    assert simplify_matrix(p * S - hs[2] * p - (hs[4] - hs[3]) * r) == sp.zeros(5)
    assert simplify_matrix(S * q - hs[2] * q - (hs[2] - hs[1]) * r) == sp.zeros(5)
    assert q * S == hs[4] * q
    assert p * q == r and q * p == sp.zeros(5)
    f = lambda a, b: ((a[0] - a[1]) * (b[2] - b[1]),
                      (a[2] - a[3]) * (b[4] - b[3]))
    g = lambda a, b: (a[0] - a[1] + a[2] - a[3]) * (b[4] - b[3])
    hk = [a * b for a, b in zip(hs, ks)]
    kv = [a * b for a, b in zip(ks, vs)]
    fp, fq = f(hs, ks)
    defect = section(hs) * section(ks) - section(hk)
    assert simplify_matrix(defect - fp * p - fq * q - g(hs, ks) * r) == sp.zeros(5)
    # All nontrivial mixed equations; a,b are general J coefficients.
    a, b = sp.symbols("a b")
    lam = lambda h, m: (h[2] - h[1]) * m[1]
    rho = lambda m, h: m[0] * (h[4] - h[3])
    left = lambda h, m: (h[0] * m[0], h[2] * m[1])
    right = lambda m, h: (m[0] * h[2], m[1] * h[4])
    mu = lambda m, n: m[0] * n[1]
    m = (a, b)
    equations = {
        "HHJ": hs[0] * lam(ks, m) - lam(hk, m) + lam(hs, left(ks, m)) - mu(f(hs, ks), m),
        "JHH": rho(right(m, hs), ks) - rho(m, hk) + rho(m, hs) * ks[4] - mu(m, f(hs, ks)),
        "HJH": rho(left(hs, m), ks) + lam(hs, m) * ks[4] - hs[0] * rho(m, ks) - lam(hs, right(m, ks)),
        "HHH": hs[0] * g(ks, vs) - g(hk, vs) + g(hs, kv) - g(hs, ks) * vs[4] - rho(f(hs, ks), vs) + lam(hs, f(ks, vs)),
    }
    assert all(sp.expand(value) == 0 for value in equations.values())
    # Deleting either correction produces a nonzero polynomial obstruction.
    left_hostile = sp.factor(mu(f(hs, ks), (0, 1)))
    right_hostile = sp.factor(mu((1, 0), f(hs, ks)))
    assert left_hostile != 0 and right_hostile != 0
    return {"basis": ["p=E02", "q=E14+E24", "r=E04"],
            "all_four_associativity_shapes": {key: True for key in equations},
            "left_action_correction": "lambda(h,(a,b))=(h2-h1)*b",
            "right_action_correction": "rho((a,b),h)=a*(h4-h3)",
            "second_cocycle": str(g(hs, ks)),
            "delete_left_correction_obstruction": str(left_hostile),
            "delete_right_correction_obstruction": str(right_hostile),
            "authority": "symbolic check of written source-coefficient construction"}


def evidence():
    return {"schema": "theory291-native-zigzag-v1", "automatic_promotions": 0,
            "native_claims_require_written_proof": True,
            "orders_checked": [zigzag_audit(n) for n in range(1, 5)],
            "second_layer": second_layer_audit(),
            "finite_Q_native_representation_claimed": False,
            "solid_or_completed_representation_claimed": False}


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2, sort_keys=True))
