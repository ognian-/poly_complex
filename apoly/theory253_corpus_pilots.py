"""Exact finite pilots suggested by pinned Theory 253 source readings.

These are independent small receivers, not proofs of the cited papers or an
identification of their objects with ETP histories or a BV algebra.
"""
from __future__ import annotations

from itertools import product


def f2_terminal_family() -> dict:
    """Two-arrow radical-square-zero quiver, one-dimensional terminal layer.

    A quotient of its projective at the source has a one-dimensional target
    space.  Arrow scalars are a nonzero linear functional F2^2 -> F2.
    """
    arrows = [tuple(bits) for bits in product((0, 1), repeat=2) if any(bits)]
    # F2 has no nontrivial one-dimensional rescalings, so the three distinct
    # arrow pairs are three distinct representation-isomorphism classes.
    return {
        "base_field": "F2", "radical_nilpotence": 2,
        "proper_truncation_d1": "simple module at source vertex",
        "terminal_arrow_pairs": arrows, "isomorphism_classes": len(arrows),
        "projective_line_F2_count": (2**2 - 1) // (2 - 1),
    }


BASIS = ("a", "b", "c", "d")


def _map(mapping: dict[str, str]) -> tuple[tuple[int, ...], ...]:
    return tuple(tuple(int(mapping.get(source) == target)
                       for source in BASIS) for target in BASIS)


def _mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))


def _add(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(4)) for i in range(4))


def _zero():
    return tuple((0, 0, 0, 0) for _ in range(4))


def bicomplex_page2() -> dict:
    """Four-generator bicomplex with a nonzero page-two zig-zag.

    Bidegrees: a=(0,1), b=(1,1), c=(1,0), d=(2,0).
    d0(c)=b, d1(a)=b, d1(c)=d, K(b)=c.  E1=E2=<a,d>.
    """
    d0 = _map({"c": "b"})
    d1 = _map({"a": "b", "c": "d"})
    k = _map({"b": "c"})
    pi = tuple(tuple(int(i == j and BASIS[i] in {"a", "d"})
                     for j in range(4)) for i in range(4))
    identity_minus_pi = tuple(tuple(int(i == j) - pi[i][j]
                                    for j in range(4)) for i in range(4))
    delta2 = _mul(_mul(d1, k), d1)
    return {
        "d0_squared_zero": _mul(d0, d0) == _zero(),
        "d1_squared_zero": _mul(d1, d1) == _zero(),
        "anticommute": _add(_mul(d0, d1), _mul(d1, d0)) == _zero(),
        "strong_retract": _add(_mul(d0, k), _mul(k, d0)) == identity_minus_pi,
        "side_conditions": (_mul(k, k) == _zero() and
                            _mul(pi, k) == _zero() and
                            _mul(k, pi) == _zero()),
        "page1_page2_basis": ["a", "d"],
        "page1_differential_zero": all(_mul(pi, _mul(d1, pi))[i][j] == 0
                                       for i in range(4) for j in range(4)),
        "delta2_a_to_d": delta2[3][0] == 1,
        "delta2_only_nonzero_entry": sum(abs(x) for row in delta2 for x in row) == 1,
        "e2_rank_over_Q": 2,
        "bv_rank_one_guard_met": False,
    }
