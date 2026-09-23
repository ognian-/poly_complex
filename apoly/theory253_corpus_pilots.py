"""Exact finite pilots suggested by pinned Theory 253 source readings.

These are independent small receivers, not proofs of the cited papers or an
identification of their objects with ETP histories or a BV algebra.
"""
from __future__ import annotations

from itertools import product
from fractions import Fraction


def _rank(matrix) -> int:
    """Exact rational rank; also valid for the displayed 0/1 F2 maps."""
    rows = [[Fraction(x) for x in row] for row in matrix]
    if not rows:
        return 0
    pivot = 0
    for col in range(len(rows[0])):
        hit = next((i for i in range(pivot, len(rows)) if rows[i][col]), None)
        if hit is None:
            continue
        rows[pivot], rows[hit] = rows[hit], rows[pivot]
        scale = rows[pivot][col]
        rows[pivot] = [x / scale for x in rows[pivot]]
        for i in range(len(rows)):
            if i != pivot and rows[i][col]:
                coeff = rows[i][col]
                rows[i] = [x - coeff * y for x, y in zip(rows[i], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def f2_terminal_family() -> dict:
    """Two-arrow radical-square-zero quiver, one-dimensional terminal layer.

    A quotient of its projective at the source has a one-dimensional target
    space.  Arrow scalars are a nonzero linear functional F2^2 -> F2.
    """
    arrows = [tuple(bits) for bits in product((0, 1), repeat=2) if any(bits)]
    # A representation has one-dimensional spaces at source and target and
    # two arrow maps.  Its radical is the target image of their joint map.
    # GL_1(F2) x GL_1(F2) is trivial, so distinct arrow pairs remain distinct.
    terminal = []
    for pair in arrows:
        radical_target_dimension = int(any(pair))
        terminal.append({"arrows": pair,
                         "radical_dimensions": [0, radical_target_dimension],
                         "proper_truncation_dimensions": [1, 1-radical_target_dimension]})
    truncations = {tuple(row["proper_truncation_dimensions"]) for row in terminal}
    return {
        "base_field": "F2", "radical_nilpotence": 2,
        "terminal_representations": terminal,
        "proper_truncation_d1": list(next(iter(truncations))),
        "proper_truncation_class_count": len(truncations),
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
    d0_rank = _rank(d0)
    e1_rank = 4 - 2 * d0_rank
    page1 = _mul(pi, _mul(d1, pi))
    e2_rank = e1_rank - 2 * _rank(page1)
    page2 = _mul(pi, _mul(delta2, pi))
    return {
        "d0_squared_zero": _mul(d0, d0) == _zero(),
        "d1_squared_zero": _mul(d1, d1) == _zero(),
        "anticommute": _add(_mul(d0, d1), _mul(d1, d0)) == _zero(),
        "strong_retract": _add(_mul(d0, k), _mul(k, d0)) == identity_minus_pi,
        "side_conditions": (_mul(k, k) == _zero() and
                            _mul(pi, k) == _zero() and
                            _mul(k, pi) == _zero()),
        "d0_rank_over_Q": d0_rank,
        "e1_rank_over_Q": e1_rank,
        "page1_page2_basis": ["a", "d"],
        "page1_differential_zero": _rank(page1) == 0,
        "delta2_a_to_d": page2[3][0] == 1,
        "delta2_only_nonzero_entry": sum(abs(x) for row in delta2 for x in row) == 1,
        "page2_differential_rank_over_Q": _rank(page2),
        "e2_rank_over_Q": e2_rank,
        "bv_rank_one_guard_met": False,
    }
