"""Newton-polytope and signed-measure viewpoint (theory-1.md §20).

The signature ``c_K`` is a signed atomic measure on the exponent lattice
(§20.1); its support's convex hull is the Newton polytope.  Multiplication of
complexes is convolution of measures, so Newton polytopes add by Minkowski sum
(eq. 35); addition can shrink the polytope via cancellation (eq. 36).

We represent a lattice polytope by its set of integer vertices (exact) in a
fixed, explicitly-tracked ambient variable order.  All computations use only
integer / float linear algebra; vertex sets are compared exactly as integer
tuples.
"""

from __future__ import annotations

from itertools import product
from typing import Iterable, Sequence

import sympy as sp

from .core import ArithComplex, Mono, phi, signature

__all__ = [
    "var_order",
    "support_points",
    "newton_vertices",
    "minkowski_sum",
    "newton_of_expr",
    "check_minkowski_multiplication",
    "polytope_report",
]


def var_order(*exprs) -> tuple[sp.Symbol, ...]:
    """Canonical ambient variable order for a collection of expressions /
    complexes / signatures: union of all symbols, sorted by name."""
    syms: set[sp.Symbol] = set()
    for e in exprs:
        if isinstance(e, ArithComplex):
            syms |= {v for m in e.signature() for v, _ in m.exps}
        elif isinstance(e, dict):
            for m in e:
                syms |= {v for v, _ in m.exps}
        elif isinstance(e, sp.Expr):
            syms |= set(e.free_symbols)
    return tuple(sorted(syms, key=lambda s: s.name))


def _exponent_points(obj, vorder: tuple[sp.Symbol, ...]) -> list[tuple[int, ...]]:
    """Return exponent vectors (in the coordinate system of ``vorder``) of the
    support of obj (an ArithComplex, a signature dict, or a sympy expr)."""
    vidx = {v: i for i, v in enumerate(vorder)}
    dim = len(vorder)
    pts: list[tuple[int, ...]] = []
    if isinstance(obj, ArithComplex):
        sig = obj.signature()
        for m in sig:
            v = [0] * dim
            for var, n in m.exps:
                v[vidx[var]] = n
            pts.append(tuple(v))
        return pts
    if isinstance(obj, dict):
        for m in obj:
            v = [0] * dim
            for var, n in m.exps:
                v[vidx[var]] = n
            pts.append(tuple(v))
        return pts
    expr = sp.expand(obj)
    if expr == 0:
        return []
    # use only the variables in vorder (others would be an error)
    poly = sp.Poly(expr, *vorder) if vorder else sp.Poly(expr, *sorted(expr.free_symbols, key=lambda s: s.name))
    return [tuple(int(x) for x in mon) for mon in poly.monoms()]


def support_points(obj, vorder: tuple[sp.Symbol, ...] | None = None) -> list[tuple[int, ...]]:
    if vorder is None:
        vorder = var_order(obj)
    return _exponent_points(obj, vorder)


def _convex_hull(points: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    """Exact convex hull of integer points; returns sorted vertex list."""
    points = list(set(points))
    if not points:
        return []
    if len(points) == 1:
        return points
    dim = len(points[0])
    if dim == 0:
        return [()]
    if dim == 1:
        xs = sorted({p[0] for p in points})
        return [(xs[0],)] if len(xs) == 1 else [(xs[0],), (xs[-1],)]
    # Qhull via scipy for dim >= 2 when we have enough points
    try:
        import numpy as np
        from scipy.spatial import ConvexHull
        pts = np.array(points, dtype=float)
        if len(points) >= dim + 1:
            hull = ConvexHull(pts)
            vtx = {tuple(int(round(x)) for x in pts[i]) for i in hull.vertices}
            return sorted(vtx)
    except Exception:
        pass
    # LP fallback
    vertices = [p for p in points if not _in_convex_hull(p, [q for q in points if q != p])]
    return sorted(vertices)


def _in_convex_hull(p, rest) -> bool:
    if not rest:
        return False
    import numpy as np
    from scipy.optimize import linprog
    dim = len(p)
    A = np.array(rest, dtype=float).T
    m = A.shape[1]
    A_eq = np.vstack([A, np.ones((1, m))])
    b_eq = np.array(list(p) + [1.0])
    res = linprog(np.zeros(m), A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)] * m, method="highs")
    return res.status == 0


def newton_vertices(obj, vorder: tuple[sp.Symbol, ...] | None = None) -> list[tuple[int, ...]]:
    if vorder is None:
        vorder = var_order(obj)
    return _convex_hull(_exponent_points(obj, vorder))


def newton_of_expr(expr: sp.Expr, vorder: tuple[sp.Symbol, ...] | None = None) -> list[tuple[int, ...]]:
    return newton_vertices(expr, vorder)


def minkowski_sum(A: list[tuple[int, ...]], B: list[tuple[int, ...]]) -> list[tuple[int, ...]]:
    if not A or not B:
        return []
    dim = len(A[0])
    assert all(len(b) == dim for b in B), "Minkowski sum needs equal ambient dimension"
    summed = [tuple(a[i] + b[i] for i in range(dim)) for a, b in product(A, B)]
    return _convex_hull(summed)


def check_minkowski_multiplication(K: ArithComplex, L: ArithComplex):
    """Verify eq. 35: Newt(K (x) L) == Newt(K) + Newt(L).

    All three polytopes are computed in the unified variable order of
    Phi(K) and Phi(L).  Returns ``(ok, Nprod, mink)``.
    """
    pK = K.value(); pL = L.value()
    vo = var_order(pK, pL)
    if not vo:
        return True, [], []
    NK = newton_vertices(pK, vo)
    NL = newton_vertices(pL, vo)
    Nprod = newton_vertices(sp.expand(pK * pL), vo)
    mink = minkowski_sum(NK, NL)
    return set(Nprod) == set(mink), Nprod, mink, vo


def polytope_report(K: ArithComplex) -> dict:
    vo = var_order(K)
    verts = newton_vertices(K, vo)
    pts = support_points(K, vo)
    return {
        "phi": str(K.value()),
        "var_order": [v.name for v in vo],
        "support_size": len(pts),
        "newton_vertices": verts,
        "n_vertices": len(verts),
        "dim": len(verts[0]) if verts else 0,
    }
