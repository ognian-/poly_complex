"""Tropicalization and Newton-polytope factorization bounds
(theory-1.md §20, Open Q 25.11).

Stage I (``apoly.newton``) gave exact Newton polytopes and verified the
Minkowski-sum law ``Newt(K (x) L) = Newt(K) + Newt(L)`` (eq. 35).  This module
takes the next step:

  * **Tropicalization.**  Replacing ``+`` by ``min`` and ``*`` by ``+`` turns
    a polynomial into a concave piecewise-linear function

        trop(p)(v) = min_{alpha in supp(p)} <alpha, v>,

    the lower envelope of the support's linear forms.  The Newton polytope
    is recovered as the convex hull of the "active" exponents.  Tropical
    multiplication is addition of the support-min functions — exactly the
    Minkowski-sum law in disguise.

  * **Factorization obstruction.**  A factorization ``p = q * r`` forces
    ``Newt(p) = Newt(q) + Newt(r)`` (Minkowski).  Hence if ``Newt(p)`` is
    Minkowski-indecomposable, ``p`` is irreducible.  We implement a 2D
    lattice-polygon Minkowski-summand search (edge-direction enumeration with
    a closure test) and turn it into an irreducibility certificate.
"""

from __future__ import annotations

from itertools import product
from typing import Sequence

import sympy as sp

from .core import ArithComplex
from .newton import var_order, support_points, newton_vertices, minkowski_sum

__all__ = [
    "tropical_support",
    "tropical_eval",
    "tropical_active_set",
    "tropical_product_support",
    "polygon_edges_2d",
    "minkowski_summands_2d",
    "minkowski_indecomposable_2d",
    "factorization_obstructed",
    "tropical_report",
]


# ---- tropicalization -----------------------------------------------------

def tropical_support(obj, vorder=None) -> list[tuple[int, ...]]:
    """Exponent vectors of the support of ``obj`` (the linear forms of
    ``trop(p)``).  Coefficients are dropped (trivial valuation)."""
    if vorder is None:
        vorder = var_order(obj)
    pts = support_points(obj, vorder)
    # dedupe
    return list(dict.fromkeys(pts))


def tropical_eval(support: Sequence[tuple[int, ...]], v: Sequence[int]) -> int:
    """``trop(p)(v) = min_{alpha in support} <alpha, v>``."""
    return min(sum(a[i] * v[i] for i in range(len(a))) for a in support)


def tropical_active_set(support: Sequence[tuple[int, ...]],
                        v: Sequence[int]) -> list[tuple[int, ...]]:
    """Exponents attaining the tropical minimum at ``v`` (the "active" face of
    the Newton polytope in direction ``v``)."""
    m = tropical_eval(support, v)
    return [a for a in support if sum(a[i] * v[i] for i in range(len(a))) == m]


def tropical_product_support(suppA: Sequence[tuple[int, ...]],
                             suppB: Sequence[tuple[int, ...]]
                             ) -> list[tuple[int, ...]]:
    """Tropical multiplication = Minkowski sum of supports:
    ``trop(p*q)(v) = trop(p)(v) + trop(q)(v)``, attained at ``alpha+beta`` for
    active ``alpha in supp(p)``, ``beta in supp(q)``.  Returns the (deduped)
    pairwise sum support, matching Newt(p)+Newt(q)."""
    out = []
    seen = set()
    for a in suppA:
        for b in suppB:
            s = tuple(a[i] + b[i] for i in range(len(a)))
            if s not in seen:
                seen.add(s)
                out.append(s)
    return out


# ---- 2D lattice-polygon edges -------------------------------------------

def polygon_edges_2d(vertices: Sequence[tuple[int, int]]
                     ) -> list[tuple[tuple[int, int], int]]:
    """Cyclic edges of a 2D lattice polygon as ``(primitive_direction,
    lattice_length)``.

    ``vertices`` must be the hull vertices in cyclic order.  Each edge vector
    ``e = v_{i+1} - v_i`` is reduced to its primitive direction
    ``d = e / gcd(|e_x|, |e_y|)`` and lattice length ``gcd(|e_x|, |e_y|)``.
    """
    import math
    n = len(vertices)
    edges = []
    for i in range(n):
        ex = vertices[(i + 1) % n][0] - vertices[i][0]
        ey = vertices[(i + 1) % n][1] - vertices[i][1]
        g = math.gcd(abs(ex), abs(ey)) or 1
        edges.append(((ex // g, ey // g), g))
    return edges


def _hull_cyclic_2d(points: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Integer hull vertices in counter-clockwise cyclic order (Andrew's
    monotone chain), exact."""
    pts = sorted(set(points))
    if len(pts) <= 1:
        return pts
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


# ---- 2D Minkowski-summand search (factorization obstruction) ------------

def minkowski_summands_2d(vertices: Sequence[tuple[int, int]]
                          ) -> list[list[int]]:
    """Enumerate all nontrivial Minkowski summand length-vectors of the 2D
    lattice polygon with the given cyclic hull ``vertices``.

    A summand sharing the normal fan of P has edge vectors ``g_i * d_i`` where
    ``d_i`` is P's i-th primitive edge direction, ``0 <= g_i <= l_i`` (l_i the
    lattice length), and the polygon closes: ``sum_i g_i d_i = 0``.  Each such
    ``g`` (not all-zero = point, not all-l = P itself) is a genuine Minkowski
    summand; the remainder ``(l_i - g_i) d_i`` gives the co-summand.

    Returns the list of summand ``g``-vectors.  Empty list  <=>  P is
    Minkowski-indecomposable.
    """
    edges = polygon_edges_2d(vertices)
    dirs = [d for d, _ in edges]
    lens = [g for _, g in edges]
    n = len(edges)
    summands: list[list[int]] = []
    for gvec in product(*[range(l + 1) for l in lens]):
        # closure: sum g_i d_i = 0
        sx = sum(gvec[i] * dirs[i][0] for i in range(n))
        sy = sum(gvec[i] * dirs[i][1] for i in range(n))
        if sx != 0 or sy != 0:
            continue
        # exclude trivial: all-zero (point) and all-l (P itself)
        if all(g == 0 for g in gvec):
            continue
        if all(gvec[i] == lens[i] for i in range(n)):
            continue
        # also drop pure translations of P (homothetic, g_i proportional to l_i
        # with the same ratio): these correspond to k*l_i for integer k in
        # [1, ...) but since g_i <= l_i the only homothetic copy with ratio<1
        # is fractional — integer summands proportional to l exist only when
        # the ratio is rational; we keep all genuine lattice summands.
        summands.append(list(gvec))
    return summands


def minkowski_indecomposable_2d(vertices: Sequence[tuple[int, int]]) -> bool:
    """True iff the 2D lattice polygon is Minkowski-indecomposable (no
    nontrivial summand) — a sufficient condition for irreducibility of any
    polynomial with that Newton polytope."""
    return len(minkowski_summands_2d(vertices)) == 0


def factorization_obstructed(p: sp.Expr) -> tuple[bool, str]:
    """Decide whether ``Newt(p)`` obstructs factorization of ``p``.

    Returns ``(obstructed, reason)``.  Uses the lattice geometry of the
    Newton polytope:
      * segment (1D support in any number of variables): obstruction iff the
        segment has lattice length <= 1 (a single monomial, trivially a unit
        times a monomial);
      * genuine 2D polygon: obstruction iff Minkowski-indecomposable
        (no nontrivial lattice summand at all, homothetic included);
      * higher-dimensional / higher-arity: reported as 'not tested'.

    One-way implication: obstructed  =>  irreducible in ZZ[X].
    """
    vo = var_order(p)
    pts = support_points(p, vo)
    if not pts:
        return True, "zero polynomial"
    # rank of the support (affine dimension of the Newton polytope)
    import numpy as np
    arr = np.array(pts, dtype=int)
    centered = arr - arr.mean(axis=0)
    rank = int(np.linalg.matrix_rank(centered)) if len(pts) > 1 else 0
    if rank <= 1:
        # segment (or point): lattice length = gcd of the coordinate
        # differences of the two extreme support points  (the number of
        # lattice subdivisions of the Newton segment).
        if len(pts) == 1:
            return True, "Newton polytope is a point (monomial): irreducible up to units"
        import math
        # primitive direction from any two distinct support points
        distinct = list(dict.fromkeys(map(tuple, arr.tolist())))
        d0 = tuple(distinct[1][k] - distinct[0][k] for k in range(arr.shape[1]))
        g0 = math.gcd(*[abs(int(x)) for x in d0 if x]) or 1
        prim = tuple(int(x // g0) for x in d0)
        proj = {tuple(pt): sum(int(pt[k]) * prim[k] for k in range(len(prim)))
                for pt in distinct}
        pmin = min(proj, key=lambda pt: proj[pt])
        pmax = max(proj, key=lambda pt: proj[pt])
        diff = tuple(int(pmax[k]) - int(pmin[k]) for k in range(arr.shape[1]))
        L = math.gcd(*[abs(x) for x in diff if x]) or 1
        if L <= 1:
            return True, ("Newton segment is primitive (lattice length 1): "
                          "irreducible up to monomial/unit factors")
        return False, (f"Newton segment lattice-length {L}: "
                       "decomposable, no one-way obstruction")
    if len(vo) == 2 and rank == 2:
        hull = _hull_cyclic_2d([(int(x), int(y)) for x, y in pts])
        indecomp = minkowski_indecomposable_2d([(int(x), int(y)) for x, y in hull])
        if indecomp:
            return True, ("Newton polygon Minkowski-indecomposable "
                          f"(hull={hull}): irreducible")
        return False, ("Newton polygon has a nontrivial Minkowski summand "
                       f"(hull={hull}): no obstruction")
    return False, f"{len(vo)}-variate, rank-{rank} Newton polytope: not tested"


def tropical_report(p: sp.Expr) -> dict:
    vo = var_order(p)
    supp = tropical_support(p, vo)
    return {
        "phi": str(sp.expand(p)),
        "var_order": [v.name for v in vo],
        "support": supp,
        "newton_vertices_2d": (_hull_cyclic_2d([(int(x), int(y)) for x, y in supp])
                               if len(vo) == 2 else None),
        "factorization_obstructed": factorization_obstructed(p),
    }
