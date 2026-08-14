"""Pachner moves and topological state sums on the geometric carrier
(theory-1.md §12; audit-1.md §5 "untouched" / §7 step (1)-extension).

This module is the natural consumer of the work-7 carrier
(:mod:`apoly.cell`) and the work-8 Morse layer (:mod:`apoly.morse`): both
work logs name, verbatim, the step this module takes —

  work-7 §6: "The natural extension is to upgrade ``ConeCell`` boundaries to
  oriented 2-face lists and add the 2–3 and 1–4 Pachner moves as
  carrier-level rewrites".

  work-8 §6: "The Morse machinery here is orientation-free at the carrier but
  derives a consistent orientation on ``dK`` on demand — exactly the seam §12
  needs.  … adding the 2–3 / 1–4 Pachner moves as carrier rewrites, with
  state-sum weights, is the natural consumer of both work-7 and this log."

Theory §12 makes three statements; this module realizes and checks all three:

  (i)  an **interior** Pachner move is automatically harmless — it leaves the
       external boundary (and hence ``Phi``) unchanged;
  (ii) a **boundary** Pachner move must additionally satisfy the local
       conservation law (eq. 21): ``m(F) = sum_G m(G)`` over the patch that
       replaces the old boundary face(s);
  (iii) the **state-sum** "major extension": assign categorical weights to
        internal cells, sum over internal labels, choose tetrahedral weights
        so the state sum is invariant under all Pachner moves (Turaev–Viro).
        This module derives the precise condition — the **Biedenharn–Elliott
        (pentagon) identity is exactly 2↔3 invariance** — and exhibits
        ``Phi`` as the boundary specialization.

Substrate — the tetrahedral 3-ball.  The 3-dimensional Pachner moves are
inherently *simplicial*: they operate on tetrahedra.  Every tetrahedron is a
cone over its opposite triangular face, so a tetrahedral complex maps cleanly
to / from the work-7 :class:`~apoly.cell.CellComplex` (each tet → one
:class:`~apoly.cell.ConeCell`).  The carrier's incidence and homology screens
therefore apply unchanged; they are not PL-recognition predicates.  ``Phi``
on a tetrahedral ball is the
*simplicial* face polynomial

    Phi(B) = sum_{T in dB} prod_{v in T} ell(v)        (sum over boundary tris)

This is the fine / fully-triangulated face polynomial.  It is related to the
coarse (polygonal-face) ``Phi`` of work-1..7 by the §11.1 semantic-macroface
principle (evaluate on the coarse complex ``S``, not the triangulation ``T``)
or, equivalently, by the §11.2 independent-weight transfer
(:func:`transfer_macroface_weights`).

Orientation.  The carrier is orientation-free (face *identity* is the
rotation/reversal-invariant cyclic key); :func:`apoly.morse.orient_boundary`
derives a consistent boundary orientation on demand.  The Pachner moves
themselves need no orientation (they are PL moves), so this module stores
tetrahedra as un-oriented vertex 4-sets and recovers orientation only where
the state sum (6j-symbol weights) requires it.

Scope note on Pachner invariance (refined by exp50 / §25.3).  The BARE state
sum ``prod_T w(edges(T))`` is invariant under the 2<->3 move iff ``w``
satisfies the pentagon identity (the load-bearing condition derived below).
Full Pachner invariance (also the 1<->4 move) additionally requires the
per-interior-vertex quantum-dimension normalization ``D^{-2} = |G|^{-1}``;
without it the 1<->4 move of the bare sum is invariant only for the degenerate
monochromatic weights (exp50 §C).  For ``Phi`` itself (the boundary
specialization), exp50 proves only the total-degree-``<=3`` statement over
characteristic zero: the kernel is the Vandermonde line and its symmetric
part is zero.  Vandermonde is not the all-degree answer; work 41 constructs
the full coboundary family.  At the bulk layer exp50 exhausts only the binary
0/1, geometric-S4-constant, unweighted ansatz (9 points), not spherical or
categorical moduli.
"""

from __future__ import annotations

import itertools
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Callable, Iterable, Sequence

import sympy as sp

from .core import Label, face_value, is_constant_label

__all__ = [
    # substrate
    "TetBall",
    "tetrahedron",
    "bipyramid_2",
    "bipyramid_3",
    "subdivided_tetrahedron",
    "from_cell_complex",
    "to_cell_complex",
    # incidence / invariants
    "face_counts",
    "boundary_triangles",
    "internal_faces",
    "interior_vertices",
    "interior_edges",
    "phi_tet",
    "passes_homology_ball_screen",
    "is_ball",
    "ball_record",
    "boundary_label_multiset",
    "boundary_unchanged",
    # Pachner moves
    "pachner_1_4",
    "pachner_4_1",
    "pachner_2_3",
    "pachner_3_2",
    "find_2_3_pairs",
    "find_3_2_edges",
    "find_4_1_vertices",
    "is_valid_1_4",
    "is_valid_2_3",
    "is_valid_3_2",
    # boundary moves + the conservation law (eq. 21)
    "boundary_1_3",
    "boundary_3_1",
    "find_boundary_3_1_vertices",
    "conservation_defect",
    "preserves_phi",
    # Pachner connectivity
    "pachner_sequence_record",
    # state sum (§12 "major extension")
    "state_sum",
    "pentagon_pair",
    "biedenharn_elliott_holds",
    # macroface weight transfer (§11.1 / §11.2)
    "transfer_macroface_weights",
]


# ----------------------------------------------------------------------
# Substrate: a tetrahedral 3-ball
# ----------------------------------------------------------------------

@dataclass
class TetBall:
    """A tetrahedral 3-complex (the simplicial substrate for Pachner moves).

    Attributes
    ----------
    labels : dict[int, Label]
        Vertex id -> label (shared convention with
        :class:`~apoly.cell.CellComplex`).
    tets : list[frozenset[int]]
        Each element is a 4-element frozenset of vertex ids (a tetrahedron).
        Identity is the vertex set; orientation is recovered on demand.
    name : str
    """
    labels: dict[int, Label] = field(default_factory=dict)
    tets: list[frozenset] = field(default_factory=list)
    name: str = ""
    _ctr: itertools.count = field(
        default_factory=lambda: itertools.count(0), repr=False, compare=False)

    def __post_init__(self) -> None:
        start = (max(self.labels) + 1) if self.labels else 0
        object.__setattr__(self, "_ctr", itertools.count(start))
        # normalize tets to frozensets, dedup, drop non-tetrahedra
        seen: set[frozenset] = set()
        norm: list[frozenset] = []
        for t in self.tets:
            fs = frozenset(t)
            if len(fs) == 4 and fs not in seen:
                seen.add(fs)
                norm.append(fs)
        object.__setattr__(self, "tets", norm)

    # -- mutation ----------------------------------------------------------
    def add_vertex(self, label: Label) -> int:
        vid = next(self._ctr)
        self.labels[vid] = label
        return vid

    def copy(self) -> "TetBall":
        B = TetBall(labels=dict(self.labels),
                    tets=list(self.tets), name=self.name)
        return B

    def _replace_tets(self, remove: Iterable[frozenset],
                      add: Iterable[frozenset]) -> "TetBall":
        """Return a copy with the listed tets removed then added."""
        rem = {frozenset(t) for t in remove}
        new_tets = [t for t in self.tets if t not in rem]
        for t in add:
            fs = frozenset(t)
            if fs not in rem and fs not in set(new_tets):
                new_tets.append(fs)
        return TetBall(labels=dict(self.labels), tets=new_tets,
                       name=self.name)

    # -- incidence ---------------------------------------------------------
    def num_tets(self) -> int:
        return len(self.tets)

    def num_verts(self) -> int:
        return len(self.labels)


# ----------------------------------------------------------------------
# Incidence helpers
# ----------------------------------------------------------------------

def _triangles_of(tet: frozenset) -> list[frozenset]:
    """The four triangular 2-faces of a tetrahedron (3-subsets)."""
    return [frozenset(c) for c in itertools.combinations(sorted(tet), 3)]


def _edges_of(tet: frozenset) -> list[frozenset]:
    """The six edges of a tetrahedron (2-subsets)."""
    return [frozenset(c) for c in itertools.combinations(sorted(tet), 2)]


def face_counts(B: TetBall) -> Counter:
    """How many tetrahedra contain each triangular 2-face (the incidence)."""
    c: Counter = Counter()
    for t in B.tets:
        for tri in _triangles_of(t):
            c[tri] += 1
    return c


def boundary_triangles(B: TetBall) -> list[frozenset]:
    """Boundary 2-faces: those contained in exactly one tetrahedron."""
    return sorted((f for f, n in face_counts(B).items() if n == 1),
                  key=lambda fs: tuple(sorted(fs)))


def internal_faces(B: TetBall) -> list[frozenset]:
    """Internal 2-faces: those contained in exactly two tetrahedra."""
    return sorted((f for f, n in face_counts(B).items() if n == 2),
                  key=lambda fs: tuple(sorted(fs)))


def interior_vertices(B: TetBall) -> set[int]:
    """Vertices that appear in no boundary triangle (strictly interior)."""
    bverts: set[int] = set()
    for tri in boundary_triangles(B):
        bverts.update(tri)
    return set(B.labels) - bverts


def interior_edges(B: TetBall) -> list[frozenset]:
    """Edges both of whose endpoints are... no — edges in no boundary tri."""
    bedges: set[frozenset] = set()
    for tri in boundary_triangles(B):
        bedges.update(_edges_of(tri))
    all_edges: set[frozenset] = set()
    for t in B.tets:
        all_edges.update(_edges_of(t))
    return sorted((e for e in all_edges if e not in bedges),
                  key=lambda fs: tuple(sorted(fs)))


# ----------------------------------------------------------------------
# The simplicial face polynomial Phi(B)
# ----------------------------------------------------------------------

def _tri_value(B: TetBall, tri: frozenset) -> sp.Expr:
    """prod_v ell(v) over the vertices of a boundary triangle."""
    return face_value([B.labels[v] for v in sorted(tri)])


def phi_tet(B: TetBall) -> sp.Expr:
    """The simplicial face polynomial ``Phi(B) = sum_{T in dB} prod_v ell(v)``.

    Sum over boundary triangles of the product of vertex labels (a 0-vertex
    kills its triangle, a -1-vertex flips the sign).  This is the fine /
    fully-triangulated analogue of :meth:`apoly.core.ArithComplex.value`.
    """
    return sp.expand(sum(_tri_value(B, tri) for tri in boundary_triangles(B)))


# ----------------------------------------------------------------------
# Conversions to / from the work-7 carrier
# ----------------------------------------------------------------------

def to_cell_complex(B: TetBall):
    """Embed a tetrahedral ball into a :class:`~apoly.cell.CellComplex`.

    Each tetrahedron becomes one cone cell (apex = its smallest vertex, base =
    the opposite triangle); lateral triangles are materialised and deduped by
    face identity, so the incidence and homology screens carry over.
    """
    from .cell import CellComplex
    C = CellComplex(name=B.name)
    C.labels = dict(B.labels)
    start = (max(C.labels) + 1) if C.labels else 0
    object.__setattr__(C, "_vctr", itertools.count(start))
    object.__setattr__(C, "_fctr", itertools.count(0))
    object.__setattr__(C, "_cctr", itertools.count(0))
    for tet in B.tets:
        vs = sorted(tet)
        apex = vs[0]
        base_fid = C.add_face(tuple(vs[1:]))
        C.add_cell(apex, base_fid)
    return C


def from_cell_complex(C) -> TetBall:
    """Triangulate a :class:`~apoly.cell.CellComplex` carrier into a TetBall.

    Each cone 3-cell (apex over a polygonal base) is fan-triangulated: the
    base polygon is split into triangles from its first vertex, each coned to
    the apex.  The result is a tetrahedral ball realising the same carrier.

    Note (§10 / §11.1): fan-triangulation generally changes the *fine* face
    polynomial :func:`phi_tet` (subdivision alters the vertex-product sum); the
    coarse polygonal ``Phi`` is recovered by the §11.2 independent-weight
    transfer (:func:`transfer_macroface_weights`), not by re-evaluating vertex
    products on the triangulation.
    """
    tets: list[frozenset] = []
    for cid, cell in C.cells.items():
        apex = cell.apex
        base = C.faces[cell.base]
        if len(base) < 3:
            continue
        v0 = base[0]
        for i in range(1, len(base) - 1):
            tets.append(frozenset((apex, v0, base[i], base[i + 1])))
    return TetBall(labels=dict(C.labels), tets=tets, name=C.name)


# ----------------------------------------------------------------------
# Ball predicate (simplicial, cross-checked against work-7)
# ----------------------------------------------------------------------

def _simplicial_complex_solid(B: TetBall):
    from sage.all import SimplicialComplex
    maximal = [tuple(sorted(t)) for t in B.tets]
    covered = set()
    for t in maximal:
        covered.update(t)
    # add isolated vertices only if they belong to some tet's vertex set but
    # are not yet covered (cannot happen for a valid ball); never inject
    # labelled-but-unused vertices, which would corrupt H_0.
    for v in covered:
        if v not in covered:
            maximal.append((v,))
    return SimplicialComplex(maximal_faces=maximal)


def _simplicial_complex_boundary(B: TetBall):
    from sage.all import SimplicialComplex
    tris = [tuple(sorted(t)) for t in boundary_triangles(B)]
    # the boundary complex is built ONLY from boundary triangles; every
    # boundary vertex lies in some triangle, so no isolated-vertex injection
    # is needed (injecting an interior vertex would disconnect the surface
    # and corrupt H_0).
    return SimplicialComplex(maximal_faces=tris)


def _homology_dict(SC):
    H = SC.homology()
    return {deg: _group_label(g) for deg, g in H.items()}


def _group_label(g) -> str:
    try:
        inv = tuple(g.invariants())
    except Exception:
        return str(g)
    free = sum(1 for x in inv if x == 0)
    torsion = [x for x in inv if x != 0]
    parts: list[str] = []
    if free == 1:
        parts.append("Z")
    elif free > 1:
        parts.append(f"Z^{free}")
    parts += [f"Z/{t}" for t in torsion]
    return " + ".join(parts) if parts else "0"


def _group_is_zero(g) -> bool:
    try:
        return tuple(g.invariants()) == ()
    except Exception:
        try:
            return g.order() == 1
        except Exception:
            return g == 0


def passes_homology_ball_screen(B: TetBall) -> bool:
    """Necessary incidence/homology screen for a tetrahedral PL 3-ball.

    Checks that the complex is a pseudomanifold with boundary (every
    triangle in at most two tets; some boundary triangles), the boundary is a
    closed surface with the homology of ``S^2``, and the solid carrier is
    acyclic.  It does not check links, ``pi_1``, or recognize a 3-ball.  A
    punctured homology sphere can pass.  For objects produced by certified
    Pachner histories, that history supplies the separate PL certificate.
    """
    fc = face_counts(B)
    if any(n > 2 for n in fc.values()):
        return False                    # non-manifold
    bt = boundary_triangles(B)
    if not bt:
        return False                    # a ball has a non-empty boundary
    # boundary is a closed surface: every boundary edge in exactly 2 boundary tris
    bedge: Counter = Counter()
    for tri in bt:
        for e in _edges_of(tri):
            bedge[e] += 1
    if any(n != 2 for n in bedge.values()):
        return False
    Hsolid = _simplicial_complex_solid(B).homology()
    if not all(_group_is_zero(g) for g in Hsolid.values()):
        return False                    # not contractible
    Hbdry = _simplicial_complex_boundary(B).homology()
    realized = {deg: _group_label(g) for deg, g in Hbdry.items()
                if not _group_is_zero(g)}
    return realized == {2: "Z"}         # boundary is S^2


def is_ball(B: TetBall) -> bool:
    """Compatibility alias for :func:`passes_homology_ball_screen`."""
    return passes_homology_ball_screen(B)


def ball_record(B: TetBall) -> dict:
    """Snapshot of homology-screen data, ``Phi``, and cell counts."""
    bt = boundary_triangles(B)
    return {
        "name": B.name,
        "passes_homology_ball_screen": passes_homology_ball_screen(B),
        "is_ball": is_ball(B),  # historical field name
        "H_solid": _homology_dict(_simplicial_complex_solid(B)),
        "H_boundary": _homology_dict(_simplicial_complex_boundary(B)),
        "phi": phi_tet(B),
        "n_tets": B.num_tets(),
        "n_verts": B.num_verts(),
        "n_boundary_tri": len(bt),
        "n_internal_faces": len(internal_faces(B)),
    }


def _tri_label_cycle(B: TetBall, tri: frozenset) -> tuple:
    """Canonical (sorted-by-label-token) key of a boundary triangle."""
    toks = sorted((_label_token(B.labels[v]) for v in tri))
    return tuple(toks)


def _label_token(lbl: Label):
    if is_constant_label(lbl):
        return (0, lbl, "")
    return (1, 0, lbl.name)


def boundary_label_multiset(B: TetBall) -> Counter:
    """Multiset of canonical label-cycles of the boundary triangles."""
    return Counter(_tri_label_cycle(B, tri) for tri in boundary_triangles(B))


def boundary_unchanged(B_before: TetBall, B_after: TetBall) -> bool:
    """The two balls have identical boundary triangles (as label-multisets)."""
    return boundary_label_multiset(B_before) == boundary_label_multiset(B_after)


# ----------------------------------------------------------------------
# The four Pachner moves (1<->4, 2<->3) as carrier rewrites
# ----------------------------------------------------------------------

def is_valid_1_4(B: TetBall, tet: frozenset) -> bool:
    """``tet`` is a tetrahedron of ``B``."""
    return frozenset(tet) in set(B.tets)


def is_valid_2_3(B: TetBall, face: frozenset) -> bool:
    """``face`` is an internal triangular face whose 2->3 flip is PL-valid.

    Valid iff (i) ``face`` is shared by exactly two tetrahedra, and (ii) the
    edge ``pq`` joining the two apices is **not already an edge** of ``B``.
    Condition (ii) is the Pachner admissibility condition: if ``pq`` already
    existed, the three new triangles ``{p,q,a},{p,q,b},{p,q,c}`` would collide
    with existing faces and the result would be non-manifold.  (A 1->4 move is
    always valid: its new vertex is fresh, so all new faces are fresh.)
    """
    fc = face_counts(B)
    if fc.get(frozenset(face), 0) != 2:
        return False
    owners = [t for t in B.tets if frozenset(face) <= t]
    p = next(iter(owners[0] - frozenset(face)))
    q = next(iter(owners[1] - frozenset(face)))
    pq = frozenset({p, q})
    all_edges: set[frozenset] = set()
    for t in B.tets:
        all_edges.update(_edges_of(t))
    return pq not in all_edges


def pachner_1_4(B: TetBall, tet: frozenset, label: Label = 0) -> TetBall:
    """The 1->4 Pachner move: subdivide one tetrahedron into four.

    Insert a new interior vertex ``v`` (labelled ``label``, default ``0``) in
    the interior of ``tet = {a,b,c,d}`` and replace it by the four tetrahedra
    ``{v,b,c,d}, {v,a,c,d}, {v,a,b,d}, {v,a,b,c}``.  The boundary of ``tet``
    (its four triangular faces) is unchanged, so the move is an *interior*
    PL move: the external boundary, and hence ``Phi``, are untouched.
    """
    tet = frozenset(tet)
    if not is_valid_1_4(B, tet):
        raise ValueError(f"{tet} is not a tetrahedron of B")
    verts = sorted(tet)
    B2 = B.copy()
    v = B2.add_vertex(label)
    new = [frozenset({v} | (tet - {u})) for u in verts]
    return B2._replace_tets(remove=[tet], add=new)


def find_4_1_vertices(B: TetBall) -> list[tuple[int, frozenset]]:
    """Interior vertices that are the tip of a 1->4 subdivision.

    Returns ``[(v, outer_tet)]`` where ``v`` is interior, exactly four tets
    meet at ``v``, and those four tets' other four vertices form a tetrahedron
    (so the 4->1 inverse is valid).
    """
    fc = face_counts(B)
    # vertex -> set of tets containing it
    vtets: dict[int, list[frozenset]] = defaultdict(list)
    for t in B.tets:
        for v in t:
            vtets[v].append(t)
    out: list[tuple[int, frozenset]] = []
    for v, ts in vtets.items():
        if len(ts) != 4:
            continue
        # the four tets around v must share faces pairwise forming a ball
        outer = frozenset().union(*(t - {v} for t in ts))
        if len(outer) != 4:
            continue
        # validity: the four tets are exactly {v}+each 3-subset of `outer`,
        # and `outer` is currently absent (so 4->1 produces a single tet)
        expected = [frozenset({v} | frozenset(s))
                    for s in itertools.combinations(outer, 3)]
        if set(ts) == set(expected):
            # additionally `outer` must not already be a tet
            if outer not in set(B.tets):
                out.append((v, outer))
    return out


def pachner_4_1(B: TetBall, v: int) -> TetBall:
    """The 4->1 Pachner move (inverse of 1->4): collapse four tetrahedra
    meeting at interior vertex ``v`` back to a single tetrahedron."""
    cand = [(vv, outer) for (vv, outer) in find_4_1_vertices(B) if vv == v]
    if not cand:
        raise ValueError(f"vertex {v} is not the tip of a 1->4 subdivision")
    _, outer = cand[0]
    fc = face_counts(B)
    ts_around = [t for t in B.tets if v in t]
    B2 = B._replace_tets(remove=ts_around, add=[outer])
    # remove the now-isolated interior vertex
    B2.labels.pop(v, None)
    return B2


def pachner_2_3(B: TetBall, face: frozenset) -> TetBall:
    """The 2->3 Pachner move: flip two tetrahedra sharing a face to three.

    Given an internal triangular face ``F = {a,b,c}`` shared by two tetrahedra
    ``{p,a,b,c}`` and ``{q,a,b,c}`` (apices ``p != q``), remove both and insert
    the three tetrahedra around the new internal edge ``pq``:
    ``{p,q,a,b}, {p,q,b,c}, {p,q,c,a}``.  The six boundary triangles are
    unchanged, so this is an interior move.
    """
    face = frozenset(face)
    if not is_valid_2_3(B, face):
        raise ValueError(f"{face} is not a PL-valid 2->3 site (not an "
                         f"internal face, or its apex edge already exists)")
    owners = [t for t in B.tets if face <= t]
    assert len(owners) == 2
    p = next(iter(owners[0] - face))
    q = next(iter(owners[1] - face))
    a, b, c = sorted(face)
    new = [frozenset({p, q, a, b}),
           frozenset({p, q, b, c}),
           frozenset({p, q, c, a})]
    return B._replace_tets(remove=owners, add=new)


def find_2_3_pairs(B: TetBall) -> list[frozenset]:
    """All internal triangular faces eligible (PL-valid) for a 2->3 move."""
    return [f for f in internal_faces(B) if is_valid_2_3(B, f)]


def find_3_2_edges(B: TetBall) -> list[frozenset]:
    """Internal edges eligible (PL-valid) for a 3->2 move: contained in exactly
    3 tets whose five vertices form a triangular bipyramid, **and** whose
    resulting equatorial face is not already a face of another tet.

    The second condition is the symmetric PL-admissibility guard to
    :func:`is_valid_2_3` (whose apex edge must be *new*): collapsing the 3 tets
    around ``edge`` produces a new internal face ``{a,b,c}`` shared by the two
    replacement tets.  If ``{a,b,c}`` were already a face of some *other* tet,
    it would then lie in three tetrahedra and the result would be
    non-manifold.  (Surfaced by the work-31 completeness enumeration: without
    this guard a 3->2 on a non-2->3-originating configuration silently produces
    a non-ball — the §12 instance of the recurring as-defined/as-needed
    correction, here at the inverse move.)
    """
    etets: dict[frozenset, list[frozenset]] = defaultdict(list)
    for t in B.tets:
        for e in _edges_of(t):
            etets[e].append(t)
    out: list[frozenset] = []
    for e, ts in etets.items():
        if len(ts) != 3:
            continue
        verts = frozenset().union(*ts)
        if len(verts) != 5:
            continue
        # the 3 tets must be {e ∪ each adjacent pair}; opposite vertices
        ends = set(e)
        others = sorted(verts - ends)
        if len(others) != 3:
            continue
        a, b, c = others
        expected = [frozenset(ends | {a, b}),
                    frozenset(ends | {b, c}),
                    frozenset(ends | {c, a})]
        if set(ts) != set(expected):
            continue
        # PL-admissibility guard (symmetric to is_valid_2_3): the new
        # equatorial face {a,b,c} must not already be a face of any tet.
        if not is_valid_3_2(B, e):
            continue
        out.append(e)
    return out


def is_valid_3_2(B: TetBall, edge: frozenset) -> bool:
    """``edge`` is the spine of a PL-valid 3->2 move.

    Holds iff ``edge`` is contained in exactly 3 tetrahedra forming a
    triangular bipyramid (equator ``{a,b,c}``) **and** the resulting internal
    face ``{a,b,c}`` is not already a face of any tetrahedron of ``B`` (the
    guard preventing the move from producing a triangle in three tetrahedra).
    """
    e = frozenset(edge)
    ts = [t for t in B.tets if e <= t]
    if len(ts) != 3:
        return False
    verts = frozenset().union(*ts)
    if len(verts) != 5:
        return False
    ends = set(e)
    others = sorted(verts - ends)
    if len(others) != 3:
        return False
    a, b, c = others
    equator = frozenset({a, b, c})
    # the equatorial face must not be a face of ANY tet (the 3 around `edge`
    # do not contain it; any other tet containing it would collide).
    for t in B.tets:
        if equator <= t:
            return False
    return True


def pachner_3_2(B: TetBall, edge: frozenset) -> TetBall:
    """The 3->2 Pachner move (inverse of 2->3): collapse three tetrahedra
    around internal ``edge`` back to two sharing a face."""
    e = frozenset(edge)
    cand = [ee for ee in find_3_2_edges(B) if ee == e]
    if not cand:
        raise ValueError(f"{edge} is not the spine of a PL-valid 3->2 site "
                         f"(not a 3-around-an-edge bipyramid, or its "
                         f"equatorial face is already shared)")
    ts = [t for t in B.tets if e <= t]
    p, q = sorted(e)
    others = sorted(frozenset().union(*ts) - e)
    a, b, c = others
    face = frozenset({a, b, c})
    new = [frozenset({p} | face), frozenset({q} | face)]
    return B._replace_tets(remove=ts, add=new)


# ----------------------------------------------------------------------
# Boundary Pachner moves and the local conservation law (eq. 21)
# ----------------------------------------------------------------------

def boundary_1_3(B: TetBall, tri: frozenset, label_new: Label = 1) -> TetBall:
    """A boundary 1->3 stellar subdivision of one boundary triangle.

    Insert a new vertex ``v`` (labelled ``label_new``) on the boundary
    triangle ``tri = {a,b,c}`` and replace the single bulk tetrahedron behind
    it (``{p,a,b,c}``) by three tetrahedra ``{p,v,a,b},{p,v,b,c},{p,v,c,a}``.
    The boundary triangle ``tri`` is replaced by the three triangles
    ``{v,a,b},{v,b,c},{v,c,a}``.  This is the boundary analogue of 1->4 and is
    the canonical setting for the local conservation law (eq. 21): ``Phi``
    changes by ``m(abc) - (m(vab)+m(vbc)+m(vca))``.
    """
    tri = frozenset(tri)
    bt = set(boundary_triangles(B))
    if tri not in bt:
        raise ValueError(f"{tri} is not a boundary triangle")
    bulk = [tet for tet in B.tets if tri <= tet]
    if len(bulk) != 1:
        raise ValueError("boundary triangle must bound exactly one tet")
    tet = bulk[0]
    p = next(iter(tet - tri))
    a, b, c = sorted(tri)
    B2 = B.copy()
    v = B2.add_vertex(label_new)
    new = [frozenset({p, v, a, b}),
           frozenset({p, v, b, c}),
           frozenset({p, v, c, a})]
    return B2._replace_tets(remove=[tet], add=new)


def find_boundary_3_1_vertices(B: TetBall) -> list[tuple[int, frozenset]]:
    """Boundary vertices of degree exactly 3 eligible (PL-valid) for a 3->1
    collapse.

    A boundary vertex ``v`` whose three incident boundary triangles are
    ``{v,a,b},{v,b,c},{v,c,a}`` (forming one larger triangle ``{a,b,c}``) and
    whose bulk is the three tetrahedra ``{p,v,a,b},{p,v,b,c},{p,v,c,a}`` for a
    single interior apex ``p``.  Collapsing recovers the single bulk tet
    ``{p,a,b,c}`` and the single boundary triangle ``{a,b,c}``.

    **PL-admissibility guard** (symmetric to the stellar-subdivision
    precondition): the resulting outer triangle ``{a,b,c}`` must not already
    be a face of any tetrahedron of ``B``.  If it were, the collapse would
    either turn a boundary face internal (shrinking the boundary — in the
    extreme closing it up into a 3-sphere) or create a non-manifold face in
    three tetrahedra.  (Surfaced by the work-31 completeness enumeration.)
    """
    bt = set(boundary_triangles(B))
    # boundary vertex -> incident boundary triangles
    vtri: dict[int, list[frozenset]] = defaultdict(list)
    for tri in bt:
        for v in tri:
            vtri[v].append(tri)
    out: list[tuple[int, frozenset]] = []
    for v, tris in vtri.items():
        if len(tris) != 3:
            continue
        ring = frozenset().union(*tris) - {v}
        if len(ring) != 3:
            continue
        a, b, c = sorted(ring)
        expected = [frozenset({v, a, b}),
                    frozenset({v, b, c}),
                    frozenset({v, c, a})]
        if set(tris) != set(expected):
            continue
        # PL-admissibility guard: the outer ring {a,b,c} must not already be
        # a face of any tet (else the collapse closes / corrupts the boundary).
        if any(ring <= t for t in B.tets):
            continue
        # bulk: three tets {p,v,a,b},{p,v,b,c},{p,v,c,a} with one common apex p
        bulk = [tet for tet in B.tets if v in tet]
        if len(bulk) != 3:
            continue
        # each bulk tet must be {apex, v, <two ring verts>}
        ok = all(len(tet - {v} - ring) == 1 for tet in bulk)
        if not ok:
            continue
        ps = [next(iter(tet - {v} - ring)) for tet in bulk]
        if len(set(ps)) == 1:
            out.append((v, frozenset({a, b, c})))
    return out


def boundary_3_1(B: TetBall, v: int) -> TetBall:
    """The inverse of :func:`boundary_1_3`: collapse three boundary triangles
    around boundary vertex ``v`` back to one, and the three bulk tetrahedra
    behind them back to a single tetrahedron."""
    cand = [(vv, tri) for (vv, tri) in find_boundary_3_1_vertices(B) if vv == v]
    if not cand:
        raise ValueError(f"vertex {v} is not the tip of a boundary 1->3 "
                         f"subdivision")
    _, outer = cand[0]
    a, b, c = sorted(outer)
    bulk = [tet for tet in B.tets if v in tet]
    p = next(iter(bulk[0] - {v} - outer))
    B2 = B._replace_tets(remove=bulk, add=[frozenset({p, a, b, c})])
    B2.labels.pop(v, None)
    return B2


def conservation_defect(B_before: TetBall, B_after: TetBall) -> sp.Expr:
    """``Delta Phi = Phi(before) - Phi(after)`` between two balls.

    For a *boundary* move this is the negative of the local conservation law
    (eq. 21): the move preserves ``Phi`` iff ``conservation_defect == 0``,
    i.e. iff ``m(F_old) = sum_G m(G_new)`` over the affected boundary patch.
    """
    return sp.expand(phi_tet(B_before) - phi_tet(B_after))


def preserves_phi(B_before: TetBall, B_after: TetBall) -> bool:
    """``True`` iff the move preserves the simplicial face polynomial."""
    return sp.simplify(conservation_defect(B_before, B_after)) == 0


# ----------------------------------------------------------------------
# Pachner connectivity (Pachner's theorem in the small)
# ----------------------------------------------------------------------

def pachner_sequence_record(seq: Sequence[TetBall]) -> list[dict]:
    """Invariant record along a Pachner sequence; flags any non-ball step
    and any step where the boundary (hence ``Phi``) changed unexpectedly."""
    recs: list[dict] = []
    prev = None
    for i, B in enumerate(seq):
        rec = ball_record(B)
        rec["step"] = i
        if prev is not None:
            rec["boundary_unchanged_from_prev"] = boundary_unchanged(prev, B)
            rec["phi_unchanged_from_prev"] = bool(
                sp.simplify(phi_tet(prev) - phi_tet(B)) == 0)
        recs.append(rec)
        prev = B
    return recs


# ----------------------------------------------------------------------
# State sums (§12 "major extension"): the pentagon = 2<->3 invariance
# ----------------------------------------------------------------------

def _tet_edge_labels(tet: frozenset, lam: dict[frozenset, object]):
    """The sorted 6-tuple of edge-labels of a tet, given an edge labelling."""
    return tuple(lam[e] for e in _edges_of(tet))


def state_sum(B: TetBall, weight: Callable[[tuple], sp.Expr],
              label_set: Sequence,
              boundary_edge_labels: dict[frozenset, object] | None = None,
              ) -> sp.Expr:
    """Edge-labelled state sum ``Z(B) = sum_lambda prod_T weight(lambda|_T)``.

    The boundary edges carry fixed labels (``boundary_edge_labels``); the
    *interior* edges are summed over the finite ``label_set``.  Each
    tetrahedron contributes ``weight`` applied to the sorted 6-tuple of its
    edge labels.  With ``weight`` the 6j-symbol of a spherical fusion
    category, this is the Turaev–Viro state sum (restricted to a ball with
    fixed boundary condition).
    """
    if boundary_edge_labels is None:
        boundary_edge_labels = {}
    # all edges
    all_edges: set[frozenset] = set()
    for t in B.tets:
        all_edges.update(_edges_of(t))
    interior = sorted((e for e in all_edges
                       if e not in boundary_edge_labels),
                      key=lambda fs: tuple(sorted(fs)))
    fixed = dict(boundary_edge_labels)
    total: sp.Expr = sp.Integer(0)
    for assign in itertools.product(label_set, repeat=len(interior)):
        lam = dict(fixed)
        for e, lab in zip(interior, assign):
            lam[e] = lab
        prod: sp.Expr = sp.Integer(1)
        for t in B.tets:
            prod = prod * weight(_tet_edge_labels(t, lam))
        total = total + prod
    return sp.expand(total)


def pentagon_pair(weight: Callable[[tuple], sp.Expr], label_set: Sequence):
    """The two sides of the 2<->3 move as state sums, on the bipyramid.

    Builds the two Pachner configurations of the triangular bipyramid
    (vertices a,b,c equatorial; p,q the apices), clamps the *boundary* edges
    to a fixed labelling ``lam_b`` and sums the single internal edge of the
    "3" config over ``label_set``:

        Z_2 = weight(T1) * weight(T2)                       (2 tets, no int. edge)
        Z_3 = sum_mu  weight(T1') weight(T2') weight(T3')   (3 tets, int. edge pq)

    Returns ``(Z_2, Z_3, diff)`` where ``diff = Z_2 - Z_3``; the move is
    invariant iff ``diff == 0`` for every boundary labelling — the
    **Biedenharn–Elliott (pentagon) identity**.
    """
    # vertices: 0,1,2 = a,b,c (equator); 3 = p; 4 = q  (all labelled 1 by default,
    # but the state sum reads EDGE labels, which we set freely below)
    B2 = bipyramid_2()
    B3 = bipyramid_3()
    a, b, c, p, q = 0, 1, 2, 3, 4
    # boundary edges of the bipyramid: the 9 edges NOT internal.
    # 2-config internal structure: no internal edge (abc is an internal *face*).
    # 3-config internal structure: edge pq is internal.
    def boundary_edges_of(B: TetBall, internal: set[frozenset]) -> list[frozenset]:
        edges: set[frozenset] = set()
        for t in B.tets:
            edges.update(_edges_of(t))
        return sorted((e for e in edges if e not in internal),
                      key=lambda fs: tuple(sorted(fs)))

    # we use symbolic edge labels so the identity is read off as a polynomial
    bedges = boundary_edges_of(B2, set())   # 9 boundary edges (shared geometry)
    syms = {e: sp.Symbol(f"x{tuple(sorted(e))}".replace(" ", "")) for e in bedges}
    Z2 = state_sum(B2, weight, label_set, boundary_edge_labels=syms)
    # for the 3-config, pq is internal -> summed; the same 9 boundary edges fixed
    Z3 = state_sum(B3, weight, label_set, boundary_edge_labels=syms)
    diff = sp.expand(Z2 - Z3)
    return Z2, Z3, diff


def biedenharn_elliott_holds(weight: Callable[[tuple], sp.Expr],
                             label_set: Sequence) -> bool:
    """``True`` iff the pentagon identity (2<->3 state-sum invariance) holds
    identically for ``weight`` over ``label_set``."""
    _, _, diff = pentagon_pair(weight, label_set)
    return sp.simplify(diff) == 0


# ----------------------------------------------------------------------
# Builders
# ----------------------------------------------------------------------

def tetrahedron(labels: Sequence[Label] = (1, 1, 1, 1),
                name: str = "tetrahedron") -> TetBall:
    """A single tetrahedron (the simplest PL 3-ball)."""
    B = TetBall(name=name)
    vs = [B.add_vertex(lbl) for lbl in labels]
    B.tets = [frozenset(vs)]
    return B


def bipyramid_2(labels: Sequence[Label] = (1, 1, 1, 1, 1),
                name: str = "bipyramid-2") -> TetBall:
    """The triangular bipyramid as two tetrahedra sharing the equatorial face
    (the "2" configuration of the 2<->3 move)."""
    B = TetBall(name=name)
    vs = [B.add_vertex(lbl) for lbl in labels]
    a, b, c, p, q = vs
    eq = frozenset({a, b, c})
    B.tets = [frozenset({p} | eq), frozenset({q} | eq)]
    return B


def bipyramid_3(labels: Sequence[Label] = (1, 1, 1, 1, 1),
                name: str = "bipyramid-3") -> TetBall:
    """The triangular bipyramid as three tetrahedra around the internal edge
    ``pq`` (the "3" configuration of the 2<->3 move)."""
    B = TetBall(name=name)
    vs = [B.add_vertex(lbl) for lbl in labels]
    a, b, c, p, q = vs
    B.tets = [frozenset({p, q, a, b}),
              frozenset({p, q, b, c}),
              frozenset({p, q, c, a})]
    return B


def subdivided_tetrahedron(labels: Sequence[Label] = (1, 1, 1, 1),
                           interior_label: Label = 0,
                           name: str = "tet-1to4") -> TetBall:
    """A tetrahedron after a 1->4 subdivision (four tetrahedra around a new
    interior vertex)."""
    B = TetBall(name=name)
    vs = [B.add_vertex(lbl) for lbl in labels]
    v = B.add_vertex(interior_label)
    outer = frozenset(vs)
    B.tets = [frozenset({v} | (outer - {u})) for u in vs]
    return B


# ----------------------------------------------------------------------
# Macroface weight transfer (§11.1 / §11.2)
# ----------------------------------------------------------------------

def transfer_macroface_weights(polygon_labels: Sequence[Label]
                               ) -> list[sp.Expr]:
    """§11.2 independent-weight transfer for a fan-triangulated polygon.

    A polygonal boundary face with cyclic vertex labels ``L = [l_0,...,l_{n-1}]``
    has coarse face value ``m(F) = prod_i l_i``.  Fan-triangulating from
    ``l_0`` gives ``n-2`` triangles ``(l_0,l_i,l_{i+1})``.  Their *vertex*
    products sum to ``sum_i l_0 l_i l_{i+1}``, which is generally **not**
    ``m(F)`` (the §10 subdivision effect).  The §11.2 remedy: assign the
    triangles *independent* weights ``mu_i`` with ``sum mu_i = m(F)``.

    This function returns one valid transfer: the *canonical carrier weight* —
    the full ``m(F)`` is placed on the triangle whose vertex labels best
    preserve the semantic monomial (here the one of maximal label-product), and
    the rest receive the compensating deficit so the sum is exactly ``m(F)``.
    Concretely it returns the list of ``mu_i`` with ``sum mu_i == prod L``.
    """
    n = len(polygon_labels)
    if n < 3:
        return [face_value(list(polygon_labels))]
    tris = [(polygon_labels[0], polygon_labels[i], polygon_labels[i + 1])
            for i in range(1, n - 1)]
    tri_prods = [face_value(list(t)) for t in tris]
    coarse = face_value(list(polygon_labels))
    s = sum(tri_prods)
    # transfer: put (coarse - (sum of other triangle products)) on tri 0,
    # and the vertex-product on the rest.  Then sum == coarse exactly.
    if len(tri_prods) == 1:
        return [coarse]
    mu0 = sp.expand(coarse - sum(tri_prods[1:]))
    return [mu0] + tri_prods[1:]
