"""Secondary-polytope machinery: triangulations, bistellar flips, and the
arithmetic defect of circuit flips (theory §15.3, §25.6; audit-1.md §4.1 / §7(4)).

Work-9's :mod:`apoly.incidence` gave us, for a single affine circuit, the two
triangulations of its convex hull and the arithmetic defect ``D_C`` of the
bistellar flip between them (theory eq. 25).  This module lifts that to the
*full* secondary-polytotope picture of a convex polygonal face — exactly the
machinery the audit's §4.1 says is missing from exp07's restricted
ear-clip-plus-single-fan patch search, and the object theory §25.6 ("incidence-
generated moves") is about.

What this module adds on top of :mod:`apoly.incidence`
------------------------------------------------------
* :func:`triangulations_convex_ngon` — **all** triangulations of a convex
  ``n``-gon (Catalan number ``C_{n-2}``); the exhaustive enumerator that
  retires the audit's §4.1 "restricted family" caveat.
* :func:`flip_graph` — the bistellar flip graph (the 1-skeleton of the
  associahedron); every triangulation has degree ``n-3`` and the graph is
  connected.
* :func:`flip_defect` / :func:`arithmetic_preserving_flips` — the arithmetic
  defect ``D_C`` (eq. 25) of every flip, and the ``D_C = 0`` subgraph (the
  *incidence-generated moves* of §25.6).
* :func:`phi_equivalence_classes` / :func:`generates_value_preserving` — the
  §25.6 generation check: are all ``Phi``-equivalent triangulations connected
  by ``D_C = 0`` flips?
* :func:`secondary_polytope_2faces` / :func:`cycle_coherence` — the
  coherence relation (defects sum to zero around each 2-face) that explains
  *why* the generation check can fail.
* :func:`carrier_face_label_seq` / :func:`carrier_face_move_analysis` — the
  bridge to the work-7 carrier: a boundary face is a labeled polygon,
  analysed as a convex ``n``-gon.

The headline (verified in ``exp25_secondary``)
----------------------------------------------
For a convex ``n``-gon with generic variable labels, **no** bistellar flip is
arithmetic-preserving (``D_C != 0`` on every edge of the flip graph) — the
§10.2 degree obstruction, now confirmed over the *full* triangulation space,
not just exp07's restricted family.  ``D_C = 0`` flips exist only where the
strategic constants ``{0, +-1}`` or repeated labels force specific algebraic
coincidences.

The §25.6 generation question has a **refined, honest answer**: ``D_C = 0``
circuit flips do **not**, in general, connect all ``Phi``-equivalent
triangulations of a fixed labeled polygon.  Concrete carrier-relevant
counterexample: the hexagon ``[1, a, b, 1, 1, 1]`` (the base of a monomial
pyramid realizing ``ab``) has triangulations ``T_0`` and ``T_9`` with
identical ``Phi = ab + a + b + 1``, but the two are connected only by a
three-flip path whose individual defects ``(b-1)``, ``(a-b)``, ``(1-a)`` are
all nonzero — they merely *cancel*.  This cancellation is a 2-face relation
of the secondary polytope (associahedron).  So the elementary value-preserving
circuit flips do **not** generate every value-preserving rule on a fixed
vertex set; the missing ingredient is stellar subdivision / macroface
refinement (theory §11), which changes the vertex set and turns a canceling-
defect flip sequence into a single macro-move.  This is theory §25.6's "if
not, what additional incidence structures are needed?" answered concretely.

Only Environment A is used (SymPy + Sage for the carrier bridge); the only
algebraic identity this layer rests on (``Phi`` as a sum of face monomials,
theory eq. 3 / 7) is already certified in ``Certs.lean``.
"""

from __future__ import annotations

from collections import defaultdict, deque
from itertools import combinations
from math import factorial
from typing import Sequence

import sympy as sp

from .core import Label, is_constant_label, is_variable_label, lab_sort_key

__all__ = [
    # triangulations of a convex n-gon
    "triangulations_convex_ngon",
    "catalan",
    "n_triangulations",
    # triangulation <-> diagonal-set conversions
    "triangulation_diagonals",
    "diagonals_to_triangles",
    "triangulation_triangles",
    # the flip graph (associahedron 1-skeleton)
    "chords_cross",
    "flip_graph",
    "flip_quadrilateral",
    # arithmetic of triangulations and flips (eq. 25)
    "triangulation_value",
    "flip_defect",
    "arithmetic_preserving_flips",
    "phi_equivalence_classes",
    # the §25.6 generation check
    "preserving_flip_components",
    "generates_value_preserving",
    "generation_report",
    # secondary-polytope 2-faces and coherence
    "secondary_polytope_2faces",
    "cycle_coherence",
    # stellar subdivision as a face->triangulation move (§10.1, §10.3)
    "face_triangulation_defects",
    # carrier bridge
    "carrier_face_label_seq",
    "carrier_face_move_analysis",
]


# ---------------------------------------------------------------------------
# Triangulations of a convex n-gon (Catalan number C_{n-2})
# ---------------------------------------------------------------------------


def catalan(n: int) -> int:
    """The Catalan number ``C_n = (2n)! / ((n+1)! n!)``."""
    if n < 0:
        return 0
    return factorial(2 * n) // (factorial(n + 1) * factorial(n))


def n_triangulations(n: int) -> int:
    """Number of triangulations of a convex ``n``-gon = ``C_{n-2}``."""
    if n < 3:
        return 1 if n == 2 else 0
    return catalan(n - 2)


def triangulations_convex_ngon(n: int) -> list[tuple[tuple[int, int, int], ...]]:
    """All triangulations of a convex ``n``-gon with vertices ``0, 1, ..., n-1``.

    Returns a list of triangulations, each a sorted tuple of triangles
    ``(i, j, k)`` with ``i < j < k``.  The count is the Catalan number
    ``C_{n-2}`` (``n=3: 1``, ``n=4: 2``, ``n=5: 5``, ``n=6: 14``, ``n=7: 42``).

    This is the exhaustive enumerator that audit-1.md §4.1 says exp07's
    ``enumerate_disk_patches`` (ear-clip + single interior-vertex fan) is
    missing.  Every triangulation of the polygon — not just fans — is produced,
    so the arithmetic-preserving analysis below is over the *full*
    triangulation space.
    """
    if n < 3:
        return []

    def rec(lo: int, hi: int) -> list[tuple[tuple[int, int, int], ...]]:
        # triangulate the sub-polygon lo..hi; fix edge (lo, hi), choose apex k
        if hi - lo + 1 < 3:
            return [tuple()]
        if hi - lo + 1 == 3:
            return [((lo, lo + 1, hi),)]
        out: list[tuple[tuple[int, int, int], ...]] = []
        for k in range(lo + 1, hi):
            tri = (lo, k, hi)
            for left in rec(lo, k):
                for right in rec(k, hi):
                    out.append((tri,) + left + right)
        return out

    raw = rec(0, n - 1)
    # canonicalise: each triangulation as a sorted tuple of sorted triples
    seen: set = set()
    uniq: list[tuple[tuple[int, int, int], ...]] = []
    for t in raw:
        norm = tuple(sorted(tuple(sorted(tri)) for tri in t))
        if norm not in seen:
            seen.add(norm)
            uniq.append(norm)
    return uniq


# ---------------------------------------------------------------------------
# Triangulation <-> diagonal-set conversions
# ---------------------------------------------------------------------------


def _is_boundary_edge(i: int, j: int, n: int) -> bool:
    """Is ``(i, j)`` (``i < j``) a boundary edge of the convex ``n``-gon?"""
    return (j == i + 1) or (i == 0 and j == n - 1)


def triangulation_diagonals(tri: Sequence[tuple[int, int, int]],
                            n: int) -> frozenset[tuple[int, int]]:
    """The set of *internal* diagonals of a triangulation of the ``n``-gon.

    A triangulation has exactly ``n - 3`` internal diagonals; the remaining
    edges of its triangles are boundary edges of the polygon.
    """
    diags: set[tuple[int, int]] = set()
    for (a, b, c) in tri:
        for e in ((a, b), (b, c), (a, c)):
            i, j = tuple(sorted(e))
            if not _is_boundary_edge(i, j, n):
                diags.add((i, j))
    return frozenset(diags)


def diagonals_to_triangles(diags: frozenset[tuple[int, int]], n: int):
    """Reconstruct the triangle set of a triangulation from its diagonals.

    The faces of the planar graph (polygon boundary ∪ diagonals) that are
    triangles are the triangulation's triangles.
    """
    # fan-reconstruct: a triangulation is determined by its diagonals; build
    # triangles by walking the polygon.  Simpler: re-derive from the full edge
    # set as the bounded triangular faces.
    boundary = {(i, (i + 1) % n) for i in range(n)} | {((i + 1) % n, i) for i in range(n)}
    edges = set(boundary)
    for (i, j) in diags:
        edges.add((i, j))
        edges.add((j, i))
    # adjacency
    adj: dict[int, list[int]] = {i: [] for i in range(n)}
    for (i, j) in edges:
        adj[i].append(j)
    for v in adj:
        adj[v].sort()  # not necessarily angular, but for convex position the
        # cyclic order around v is the sorted order of neighbours mod n
    # triangles: for each vertex i, for each pair of neighbours j,k that are
    # joined by an edge and appear consecutively, record (i,j,k).  Dedup.
    tris: set[tuple[int, int, int]] = set()
    for i in range(n):
        nb = sorted(set(adj[i]))
        for a in range(len(nb)):
            for b2 in range(a + 1, len(nb)):
                j, k = nb[a], nb[b2]
                if (j, k) in edges:
                    tris.add(tuple(sorted((i, j, k))))
    return tuple(sorted(tris))


def triangulation_triangles(tri: Sequence[tuple[int, int, int]]):
    """Identity-ish helper: return the triangle set of a triangulation."""
    return tuple(sorted(tuple(sorted(t)) for t in tri))


# ---------------------------------------------------------------------------
# The bistellar flip graph (associahedron 1-skeleton)
# ---------------------------------------------------------------------------


def chords_cross(ac: tuple[int, int], bd: tuple[int, int]) -> bool:
    """Do two chords ``(a, c)`` and ``(b, d)`` of a convex polygon cross?

    Two diagonals cross iff their endpoints interleave on the boundary circle.
    For vertices indexed ``0 .. n-1`` in cyclic order, with each chord written
    as the sorted pair, chord ``(a, c)`` and chord ``(b, d)`` cross iff exactly
    one of ``b, d`` lies strictly between ``a`` and ``c``.
    """
    a, c = sorted(ac)
    b, d = sorted(bd)
    # Chords incident at a boundary vertex meet at that endpoint; they do not
    # cross in the polygon interior.  The interleaving test alone misclassifies
    # the nested case (a,c), (b,c) because one strict interval membership is
    # true and the shared endpoint membership is false.
    if {a, c} & {b, d}:
        return False
    return (a < b < c) != (a < d < c)


def flip_quadrilateral(tri_a: Sequence[tuple[int, int, int]],
                       tri_b: Sequence[tuple[int, int, int]],
                       n: int) -> tuple[int, int, int, int] | None:
    """If ``tri_a`` and ``tri_b`` are one bistellar flip apart, return the four
    vertex indices of the quadrilateral whose diagonal is flipped; else None.

    Two triangulations differ by a single bistellar flip iff their internal-
    diagonal sets differ in exactly one diagonal each, and the two differing
    diagonals cross (they are the two diagonals of a convex quadrilateral).
    """
    da = triangulation_diagonals(tri_a, n)
    db = triangulation_diagonals(tri_b, n)
    only_a = da - db
    only_b = db - da
    if len(only_a) != 1 or len(only_b) != 1:
        return None
    d1 = next(iter(only_a))
    d2 = next(iter(only_b))
    if not chords_cross(d1, d2):
        return None
    return tuple(sorted(set(d1) | set(d2)))


def flip_graph(n: int) -> dict:
    """The bistellar flip graph of a convex ``n``-gon.

    Returns a dict with:
    * ``triangulations`` — the list of all triangulations;
    * ``adj`` — ``{tri_index: [neighbour_index, ...]}``;
    * ``edges`` — list of ``(i, j, quad)`` for each flip, where ``quad`` is the
      four vertex indices of the flipped quadrilateral.

    This is the 1-skeleton of the associahedron: for a convex ``n``-gon every
    triangulation has degree exactly ``n - 3`` and the graph is connected
    (verified in exp25 §A/§B).
    """
    tris = triangulations_convex_ngon(n)
    diags = [triangulation_diagonals(t, n) for t in tris]
    adj: dict[int, list[int]] = {i: [] for i in range(len(tris))}
    edges: list[tuple[int, int, tuple[int, int, int, int]]] = []
    for i in range(len(tris)):
        for j in range(i + 1, len(tris)):
            quad = flip_quadrilateral(tris[i], tris[j], n)
            if quad is not None:
                adj[i].append(j)
                adj[j].append(i)
                edges.append((i, j, quad))
    return {"triangulations": tris, "adj": adj, "edges": edges,
            "n": n, "degree": (n - 3) if n >= 3 else 0}


# ---------------------------------------------------------------------------
# Arithmetic of triangulations and flips (theory eq. 25)
# ---------------------------------------------------------------------------


def triangulation_value(tri: Sequence[tuple[int, int, int]],
                        labels: Sequence[Label]) -> sp.Expr:
    """``Phi`` of a triangulation = sum of its triangle face-monomials.

    ``labels`` is the vertex-label sequence of the ``n``-gon (index = vertex
    position).  For a triangle ``(i, j, k)`` the monomial is
    ``ell(i) * ell(j) * ell(k)`` (theory eq. 3 restricted to the triangulation's
    2-faces).
    """
    total: sp.Expr = sp.Integer(0)
    for (i, j, k) in tri:
        total = total + labels[i] * labels[j] * labels[k]
    return sp.expand(total)


def flip_defect(tri_from: Sequence[tuple[int, int, int]],
                tri_to: Sequence[tuple[int, int, int]],
                labels: Sequence[Label]) -> sp.Expr:
    """The arithmetic defect ``D_C = Phi(tri_to) - Phi(tri_from)`` (eq. 25).

    For a bistellar flip the two triangulations differ only in the two
    triangles of the flipped quadrilateral, so this equals the per-circuit
    ``D_C = Phi(C+) - Phi(C-)`` of :func:`apoly.incidence.arithmetic_defect`.
    ``D_C = 0`` means the flip is universally arithmetic-preserving.
    """
    return sp.expand(triangulation_value(tri_to, labels)
                     - triangulation_value(tri_from, labels))


def arithmetic_preserving_flips(n: int, labels: Sequence[Label]) -> list[dict]:
    """All bistellar flips of a convex ``n``-gon whose ``D_C = 0``.

    Each entry is ``{"i", "j", "quad", "defect", "tri_i", "tri_j"}``.
    These are the *incidence-generated moves* of theory §25.6: value-preserving
    bistellar flips discovered geometrically (as circuit flips) rather than by
    the restricted enumeration of exp07.
    """
    fg = flip_graph(n)
    tris = fg["triangulations"]
    out: list[dict] = []
    for (i, j, quad) in fg["edges"]:
        D = flip_defect(tris[i], tris[j], labels)
        if D == 0:
            out.append({"i": i, "j": j, "quad": quad, "defect": D,
                        "tri_i": tris[i], "tri_j": tris[j]})
    return out


def phi_equivalence_classes(n: int, labels: Sequence[Label]) -> list[list[int]]:
    """Partition of the triangulations into classes of equal ``Phi``.

    A ``Phi``-class with more than one triangulation is a *value-preserving
    move* (theory §9.1: two patches with the same outer interface and equal
    relative value).  Whether such a class is connected by ``D_C = 0`` flips
    is the §25.6 generation question (:func:`generates_value_preserving`).
    """
    tris = triangulations_convex_ngon(n)
    vals = [triangulation_value(t, labels) for t in tris]
    by_phi: dict[str, list[int]] = defaultdict(list)
    for idx in range(len(tris)):
        by_phi[str(vals[idx])].append(idx)
    return [v for v in by_phi.values()]


# ---------------------------------------------------------------------------
# The §25.6 generation check
# ---------------------------------------------------------------------------


def _d_c_zero_adjacency(n: int, labels: Sequence[Label]) -> dict[int, set[int]]:
    """Adjacency dict of the ``D_C = 0`` flip subgraph."""
    fg = flip_graph(n)
    tris = fg["triangulations"]
    adj: dict[int, set[int]] = {i: set() for i in range(len(tris))}
    for (i, j, _) in fg["edges"]:
        if flip_defect(tris[i], tris[j], labels) == 0:
            adj[i].add(j)
            adj[j].add(i)
    return adj


def preserving_flip_components(n: int, labels: Sequence[Label]) -> list[set[int]]:
    """Connected components of the ``D_C = 0`` flip subgraph."""
    tris = triangulations_convex_ngon(n)
    adj = _d_c_zero_adjacency(n, labels)
    seen: set[int] = set()
    comps: list[set[int]] = []
    for start in range(len(tris)):
        if start in seen:
            continue
        comp: set[int] = set()
        stack = [start]
        while stack:
            x = stack.pop()
            if x in comp:
                continue
            comp.add(x)
            seen.add(x)
            stack.extend(adj[x] - comp)
        comps.append(comp)
    return comps


def generates_value_preserving(n: int, labels: Sequence[Label]) -> bool:
    """The §25.6 generation check: do ``D_C = 0`` flips connect every
    ``Phi``-equivalence class?

    Returns True iff for every set of triangulations sharing a ``Phi``-value,
    those triangulations are in a single connected component of the
    ``D_C = 0`` flip subgraph.  When this fails, there exist value-preserving
    moves (``Phi``-equal triangulation pairs) not generated by elementary
    arithmetic-preserving circuit flips — the honest content of §25.6's "if
    not, what additional incidence structures are needed?".
    """
    classes = phi_equivalence_classes(n, labels)
    comps = preserving_flip_components(n, labels)
    # map triangulation -> component id
    comp_of: dict[int, int] = {}
    for ci, comp in enumerate(comps):
        for t in comp:
            comp_of[t] = ci
    for cls in classes:
        if len(cls) < 2:
            continue
        cids = {comp_of[t] for t in cls}
        if len(cids) > 1:
            return False
    return True


def generation_report(n: int, labels: Sequence[Label]) -> dict:
    """Detailed §25.6 report: ``Phi``-classes, components, and any
    disconnected ``Phi``-equivalent pairs (witnesses to the failure)."""
    tris = triangulations_convex_ngon(n)
    vals = [triangulation_value(t, labels) for t in tris]
    classes = phi_equivalence_classes(n, labels)
    comps = preserving_flip_components(n, labels)
    n_dczero = len(arithmetic_preserving_flips(n, labels))
    comp_of: dict[int, int] = {}
    for ci, comp in enumerate(comps):
        for t in comp:
            comp_of[t] = ci
    multi = [cls for cls in classes if len(cls) > 1]
    failures: list[dict] = []
    for cls in multi:
        cids = {comp_of[t] for t in cls}
        if len(cids) > 1:
            failures.append({
                "phi": str(vals[cls[0]]),
                "triangulations": list(cls),
                "component_ids": sorted(cids),
                "n_components": len(cids),
            })
    # for each failure, find a shortest canceling-defect path (full flip graph)
    canceling_paths: list[dict] = []
    if failures:
        full = flip_graph(n)["adj"]
        for f in failures:
            members = f["triangulations"]
            # shortest path in the FULL flip graph between the two components
            src, tgt = members[0], members[1]
            dist = {src: 0}
            q = deque([src])
            while q:
                x = q.popleft()
                for y in full[x]:
                    if y not in dist:
                        dist[y] = dist[x] + 1
                        q.append(y)
            # reconstruct
            if tgt in dist:
                path = [tgt]
                cur = tgt
                while cur != src:
                    for nb in full[cur]:
                        if dist.get(nb, -1) == dist[cur] - 1:
                            cur = nb
                            path.append(cur)
                            break
                path.reverse()
                defects = [sp.expand(vals[path[k + 1]] - vals[path[k]])
                           for k in range(len(path) - 1)]
                canceling_paths.append({
                    "phi": f["phi"],
                    "path": path,
                    "defects": defects,
                    "defect_sum": sp.expand(sum(defects)),
                })
    return {
        "n": n,
        "labels": list(labels),
        "n_triangulations": len(tris),
        "n_flips": len(flip_graph(n)["edges"]),
        "n_dczero_flips": n_dczero,
        "n_phi_classes": len(classes),
        "n_phi_classes_multi": len(multi),
        "n_components": len(comps),
        "generates": len(failures) == 0,
        "failures": failures,
        "canceling_defect_paths": canceling_paths,
    }


# ---------------------------------------------------------------------------
# Secondary-polytope 2-faces and coherence (§25.6 second sentence)
# ---------------------------------------------------------------------------


def secondary_polytope_2faces(n: int) -> list[list[int]]:
    """The *pentagonal* 2-faces of the secondary polytope of a convex ``n``-gon.

    For a convex ``n``-gon the secondary polytope is the ``(n-3)``-dimensional
    associahedron.  Every pentagonal 2-face corresponds to fixing ``n - 5``
    non-crossing diagonals that leave exactly one pentagonal sub-region, which
    is then triangulated in all ``Catalan(3) = 5`` ways; equivalently, in the
    flip graph it is a chordless 5-cycle.  Each 2-face is returned as a list of
    triangulation indices (into :func:`triangulations_convex_ngon`'s output),
    canonically rotated to start at the smallest index.

    (The associahedron also has *quadrilateral* 2-faces for ``n >= 6`` — 3 of
    them for ``n = 6`` — which are chordless 4-cycles; they are trivially
    coherent, so we focus on the pentagons, which give the nontrivial
    coherence relation.)  The defects around each pentagonal 2-face sum to
    zero — see :func:`cycle_coherence`.
    """
    fg = flip_graph(n)
    adj = fg["adj"]
    edges = {frozenset((i, j)) for i in range(len(fg["triangulations"])) for j in adj[i]}
    faces: list[list[int]] = []
    seen_faces: set[frozenset] = set()
    nv = len(fg["triangulations"])
    # enumerate chordless 5-cycles by their ordered vertex sequence
    for i in range(nv):
        for j in adj[i]:
            if j <= i:
                continue
            for a in adj[j]:
                if a in (i, j) or a <= i:
                    continue
                for b in adj[a]:
                    if b in (i, j, a):
                        continue
                    for c in adj[b]:
                        if c in (i, j, a, b):
                            continue
                        if c not in adj[i]:
                            continue
                        cyc = [i, j, a, b, c]
                        key = frozenset(cyc)
                        if key in seen_faces:
                            continue
                        # chordless: the only edges among the 5 are the 5 cycle edges
                        cyc_edges = {frozenset((cyc[k], cyc[(k + 1) % 5])) for k in range(5)}
                        induced = {e for e in edges if e <= key}
                        if induced == cyc_edges:
                            seen_faces.add(key)
                            mi = cyc.index(min(cyc))
                            faces.append(cyc[mi:] + cyc[:mi])
    return faces


def cycle_coherence(cycle: Sequence[int],
                    tris: Sequence[tuple[tuple[int, int, int], ...]],
                    labels: Sequence[Label]) -> dict:
    """Defects around a flip cycle and their sum (the coherence relation).

    For a 2-face of the secondary polytope, the flip defects around the cycle
    must sum to zero — this is the additive coherence of the arithmetic defect
    that explains why ``Phi``-equivalent triangulations can be disconnected by
    ``D_C = 0`` edges (their equivalence is realised by a *canceling*-defect
    path, not a zero-defect path).  Theory §25.6 second sentence.
    """
    defects: list[sp.Expr] = []
    L = len(cycle)
    for k in range(L):
        i = cycle[k]
        j = cycle[(k + 1) % L]
        defects.append(sp.expand(triangulation_value(tris[j], labels)
                                 - triangulation_value(tris[i], labels)))
    return {
        "cycle": list(cycle),
        "defects": defects,
        "sum": sp.expand(sum(defects)),
        "coherent": sp.expand(sum(defects)) == 0,
    }


# ---------------------------------------------------------------------------
# Stellar subdivision as a face -> triangulation move (§10.1)
# ---------------------------------------------------------------------------


def face_triangulation_defects(n: int, labels: Sequence[Label]) -> list[dict]:
    """Defect of replacing the raw ``n``-gon face by each of its triangulations.

    This is the face→patch move of theory §9.1 / §10.3 (eq. 21): the old
    ``n``-gon face contributes ``m(F) = prod labels``; a candidate replacement
    is any triangulation ``T`` of the same vertices, contributing
    ``Phi(T) = sum of triangle monomials``.  The defect is
    ``m(F) - Phi(T)``; ``defect = 0`` means the replacement is universally
    arithmetic-preserving.

    (The *strict* stellar subdivision of §10.1 is the special case where ``T``
    is the fan from a *new* central vertex of label ``t``; that operation
    changes the vertex set and is already covered by
    :func:`apoly.moves.stellar_defect`.  This function handles the fixed-
    vertex face→triangulation replacements, which is what the §25.6 generation
    question lives alongside the bistellar flips.)

    Returns one entry per triangulation, with ``defect = 0`` flagging the
    arithmetic-preserving face→triangulation moves.
    """
    face_value = sp.Integer(1)
    for lbl in labels:
        face_value = face_value * lbl
    face_value = sp.expand(face_value)
    tris = triangulations_convex_ngon(n)
    out: list[dict] = []
    for idx, tri in enumerate(tris):
        phi_tri = triangulation_value(tri, labels)
        D = sp.expand(face_value - phi_tri)
        out.append({"tri_index": idx, "tri": tri,
                    "face_value": face_value, "phi_tri": phi_tri,
                    "defect": D, "preserving": D == 0})
    return out


# ---------------------------------------------------------------------------
# Carrier bridge: a boundary face as a labeled convex n-gon
# ---------------------------------------------------------------------------


def carrier_face_label_seq(C, fid: int) -> tuple[Label, ...]:
    """The cyclic vertex-label sequence of one boundary face of a carrier.

    A boundary face of an :class:`apoly.cell.CellComplex` is a polygonal 2-face
    with vertex labels; read in the stored cyclic order, it is a labeled
    convex ``n``-gon and is the natural input to the flip/defect analysis
    above.  (For a cone-carrier the boundary faces are genuine polygons; their
    vertex *positions* are not stored, but for the arithmetic-defect analysis
    only the cyclic *label* sequence matters — any convex realization gives
    the same set of triangulations and the same ``D_C`` values.)
    """
    verts = C.faces[fid]
    return tuple(C.labels[v] for v in verts)


def carrier_face_move_analysis(C, fid: int) -> dict:
    """Full §15.3 / §25.6 move analysis of one boundary face of a carrier.

    Returns a :func:`generation_report` for the face's label sequence, plus the
    list of ``D_C = 0`` flips and stellar-preserving triangulations.  This is
    "enumerate the circuits of the carrier's vertex sets and keep the
    ``D_C = 0`` bistellar flips" (work-9 §6): the incidence-generated moves of
    a real carrier face, discovered geometrically.
    """
    labels = carrier_face_label_seq(C, fid)
    n = len(labels)
    if n < 3:
        return {"n": n, "labels": list(labels), "skipped": "face has < 3 vertices"}
    rep = generation_report(n, labels)
    rep["d_c_zero_flips"] = arithmetic_preserving_flips(n, labels)
    rep["stellar_preserving"] = [r for r in face_triangulation_defects(n, labels)
                                 if r["preserving"]]
    rep["face_value"] = sp.expand(sp.Mul(*labels))
    return rep
