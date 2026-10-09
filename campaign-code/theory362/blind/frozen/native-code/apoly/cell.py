"""Regular cell complexes with explicit 3-cells — the geometric carrier.

Implements the geometric layer that :mod:`apoly.core` deliberately omits.
Theory-1.md §1.1, §1.2, §3, §7.2; this module is the answer to audit-1.md §3
("there is no carrier model") and realizes audit-1.md §7 step (1) — the
"Stage II.5" carrier data structure.

The Stage-I :class:`apoly.core.ArithComplex` records only the *declared*
external boundary 2-faces: it has no 3-cells, no 2-face/3-cell incidence, and
therefore no genuine boundary operator.  Every "3-ball" / "S^2 boundary" /
"closed surface" statement in the work logs is then either an algebraic claim
in disguise or an illustration reconstructed from that flat face list.  This
module adds the missing layer:

* a :class:`CellComplex` carries explicit **3-cells** (each recorded as a cone
  over a polygonal base, so pyramids and tetrahedra are handled uniformly);
* the external boundary is **derived from incidence** — a 2-face is external
  iff it borders exactly one 3-cell, internal iff two — rather than declared;
* inexpensive homology/incidence **screens** are computed on the derived
  carrier.  They are necessary checks, not PL-ball or 3-sphere recognition:
  homology spheres and punctured homology spheres can pass them.

Design choice — orientation-free incidence.  2-faces are stored as cyclic
vertex tuples; face *identity* is the rotation/reversal-invariant cyclic
canonical key (so two 3-cells that share a geometric face share one face id).
Incidence counts how many 3-cells reference each 2-face: 1 = external,
2 = internal, >2 = non-manifold.  This is exactly the data the audit's
boundary derivation and ball/manifold validation need.  Oriented 2-faces
(needed for §12 Pachner state sums) are flagged below as the natural
extension; they do not change any verdict reported here.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from typing import Sequence

import sympy as sp

from .core import (
    ArithComplex,
    Label,
    _face_monomial_and_sign,
    is_constant_label,
    is_variable_label,
    phi as _phi,
)

__all__ = [
    "CellComplex",
    "ConeCell",
    "cyclic_canon",
    "face_incidence",
    "boundary_faces",
    "internal_faces",
    "nonmanifold_faces",
    "cell_boundary_faces",
    "is_pseudomanifold",
    "is_closed_surface",
    "has_boundary",
    "to_simplicial_full",
    "to_simplicial_boundary",
    "homology_full",
    "homology_boundary",
    "has_trivial_reduced_homology",
    "boundary_has_sphere_homology",
    "passes_homology_ball_screen",
    "passes_homology_3sphere_screen",
    # compatibility names retained for work 1--38 callers
    "is_contractible",
    "boundary_is_sphere",
    "is_pl_3ball",
    "is_closed_3sphere",
    "to_arith_complex",
    "derived_boundary_matches",
    # builders
    "monomial_pyramid_cell",
    "tetrahedron_cell",
    "sphere3_cell",
    "glue_cells",
    "disjoint_union_cells",
    "find_zero_port_cell",
    "zero_port_glue_cells",
    "glue_chain_cells",
    "realize_glued_cell",
]


# ---- face identity ------------------------------------------------------

def cyclic_canon(verts: Sequence[int]) -> tuple[int, ...]:
    """Canonical cyclic ordering of a polygon's vertex list.

    Rotation- and reversal-invariant: two cyclic orderings of the same
    vertex set (read either direction, from any start) canonicalize equally,
    so the result is a faithful *face identity* key.  (This is the clean
    counterpart of :func:`apoly.core.verts_cycle_canon`, which the audit
    flagged as carrying dead code.)
    """
    n = len(verts)
    if n == 0:
        return ()
    if n == 1:
        return (verts[0],)
    if n == 2:
        return tuple(sorted(verts))
    best = None
    start = min(range(n), key=lambda i: verts[i])
    for direction in (1, -1):
        cand = tuple(verts[(start + direction * i) % n] for i in range(n))
        if best is None or cand < best:
            best = cand
    return best  # type: ignore[return-value]


# ---- data model ---------------------------------------------------------

@dataclass(frozen=True)
class ConeCell:
    """A 3-cell recorded as a cone over a polygonal base face.

    Every 3-cell used in the Stage-I constructions is a cone: a monomial
    pyramid (apex over the base polygon) and a tetrahedron (apex over a
    triangular base) are both cones.  Recording 3-cells this way makes the
    boundary face set and the solid triangulation canonical and uniform.

    Attributes
    ----------
    apex : int
        Vertex id of the cone apex.
    base : int
        Face id of the (polygonal) base 2-face.
    laterals : tuple[int, ...]
        Face ids of the lateral 2-faces ``(apex, base[i], base[i+1])``.
    """
    apex: int
    base: int
    laterals: tuple[int, ...]


@dataclass
class CellComplex:
    """A regular cell complex with explicit 3-cells (the geometric carrier).

    Attributes
    ----------
    labels : dict[int, Label]
        Vertex id -> label (shared convention with :class:`ArithComplex`).
    faces : dict[int, tuple[int, ...]]
        Face id -> cyclic tuple of vertex ids (a polygonal 2-face).
    cells : dict[int, ConeCell]
        Cell id -> a 3-cell (cone over a base face).
    """
    labels: dict[int, Label] = field(default_factory=dict)
    faces: dict[int, tuple[int, ...]] = field(default_factory=dict)
    cells: dict[int, ConeCell] = field(default_factory=dict)
    name: str = ""
    _vctr: itertools.count = field(
        default_factory=lambda: itertools.count(0), repr=False, compare=False)
    _fctr: itertools.count = field(
        default_factory=lambda: itertools.count(0), repr=False, compare=False)
    _cctr: itertools.count = field(
        default_factory=lambda: itertools.count(0), repr=False, compare=False)
    _face_index: dict[tuple[int, ...], int] = field(
        default_factory=dict, repr=False, compare=False)

    def __post_init__(self) -> None:
        start_v = (max(self.labels) + 1) if self.labels else 0
        start_f = (max(self.faces) + 1) if self.faces else 0
        start_c = (max(self.cells) + 1) if self.cells else 0
        object.__setattr__(self, "_vctr", itertools.count(start_v))
        object.__setattr__(self, "_fctr", itertools.count(start_f))
        object.__setattr__(self, "_cctr", itertools.count(start_c))
        for fid, verts in self.faces.items():
            self._face_index.setdefault(cyclic_canon(verts), fid)

    # -- low-level mutation ------------------------------------------------
    def add_vertex(self, label: Label) -> int:
        vid = next(self._vctr)
        self.labels[vid] = label
        return vid

    def add_face(self, verts: Sequence[int]) -> int:
        """Register a polygonal 2-face; return its id (deduped by identity)."""
        key = cyclic_canon(verts)
        existing = self._face_index.get(key)
        if existing is not None:
            return existing
        fid = next(self._fctr)
        canonical = tuple(verts)
        self.faces[fid] = canonical
        self._face_index[key] = fid
        return fid

    def add_cell(self, apex: int, base_fid: int) -> int:
        """Register a cone 3-cell over ``base_fid`` with apex ``apex``.

        The lateral faces ``(apex, base[i], base[i+1])`` are materialised and
        deduped, so incidence counts are correct.
        """
        base = self.faces[base_fid]
        n = len(base)
        laterals: list[int] = []
        for i in range(n):
            tri = (apex, base[i], base[(i + 1) % n])
            laterals.append(self.add_face(tri))
        cid = next(self._cctr)
        self.cells[cid] = ConeCell(apex=apex, base=base_fid,
                                   laterals=tuple(laterals))
        return cid

    # -- introspection -----------------------------------------------------
    def face_labels(self, face: Sequence[int]) -> tuple[Label, ...]:
        return tuple(self.labels[v] for v in face)

    def num_vertices(self) -> int:
        return len(self.labels)

    def num_faces(self) -> int:
        return len(self.faces)

    def num_cells(self) -> int:
        return len(self.cells)


# ---- incidence and the derived boundary operator ------------------------

def cell_boundary_faces(C: CellComplex, cid: int) -> tuple[int, ...]:
    """The 2-faces in the boundary of one 3-cell (base + laterals)."""
    cell = C.cells[cid]
    return (cell.base,) + cell.laterals


def face_incidence(C: CellComplex) -> dict[int, list[int]]:
    """Map each 2-face id to the list of 3-cell ids whose boundary contains it.

    This is the incidence structure.  ``len == 1`` -> external (boundary)
    face; ``len == 2`` -> internal; ``len > 2`` -> non-manifold.
    """
    inc: dict[int, list[int]] = {fid: [] for fid in C.faces}
    for cid in C.cells:
        for fid in cell_boundary_faces(C, cid):
            inc[fid].append(cid)
    return inc


def boundary_faces(C: CellComplex) -> list[int]:
    """External 2-faces derived from incidence: those bordering one 3-cell."""
    inc = face_incidence(C)
    return [fid for fid, cells in inc.items() if len(cells) == 1]


def internal_faces(C: CellComplex) -> list[int]:
    """Internal 2-faces: those bordering exactly two 3-cells."""
    inc = face_incidence(C)
    return [fid for fid, cells in inc.items() if len(cells) == 2]


def nonmanifold_faces(C: CellComplex) -> list[int]:
    """Non-manifold 2-faces: those bordering three or more 3-cells."""
    inc = face_incidence(C)
    return [fid for fid, cells in inc.items() if len(cells) >= 3]


def has_boundary(C: CellComplex) -> bool:
    return len(boundary_faces(C)) > 0


def is_pseudomanifold(C: CellComplex) -> bool:
    """Every 2-face borders at most two 3-cells (no non-manifold points)."""
    return len(nonmanifold_faces(C)) == 0


def is_closed_surface(C: CellComplex) -> bool:
    """The derived boundary is a closed 2-manifold: every boundary edge is in
    exactly two boundary faces."""
    bf = boundary_faces(C)
    if not bf:
        return False  # a closed surface requires boundary faces to test
    # count, per undirected edge, how many boundary faces contain it
    edge_count: dict[tuple[int, int], int] = {}
    for fid in bf:
        verts = C.faces[fid]
        n = len(verts)
        for i in range(n):
            e = tuple(sorted((verts[i], verts[(i + 1) % n])))
            edge_count[e] = edge_count.get(e, 0) + 1
    return all(c == 2 for c in edge_count.values())


# ---- triangulation for Sage homology ------------------------------------

def _fan_triangulate(verts: Sequence[int]) -> list[tuple[int, int, int]]:
    """Fan-triangulate a polygon from its first vertex (a list of triangles)."""
    if len(verts) < 3:
        return []
    v0 = verts[0]
    return [(v0, verts[i], verts[i + 1]) for i in range(1, len(verts) - 1)]


def _simplicial_from_facets(tris: list[tuple[int, int, int]],
                            all_verts: set[int]):
    """Build a Sage SimplicialComplex from triangular facets, ensuring every
    vertex appears (so isolated vertices are not lost)."""
    from sage.all import SimplicialComplex
    maximal = [tuple(t) for t in tris]
    covered = set()
    for t in maximal:
        covered.update(t)
    for v in all_verts:
        if v not in covered:
            maximal.append((v,))
    return SimplicialComplex(maximal_faces=maximal)


def to_simplicial_full(C: CellComplex):
    """A Sage SimplicialComplex realising the *solid* carrier.

    Each cone 3-cell is triangulated into tetrahedra (the cone over the
    fan-triangulation of its base); the union over all 3-cells is the carrier.
    Vertex ids are used directly (they are already shared across glued cells).
    """
    tets: list[tuple[int, int, int, int]] = []
    for cid in C.cells:
        cell = C.cells[cid]
        base = C.faces[cell.base]
        apex = cell.apex
        for tri in _fan_triangulate(base):
            tets.append((apex, tri[0], tri[1], tri[2]))
    from sage.all import SimplicialComplex
    maximal = [tuple(t) for t in tets]
    covered = set()
    for t in maximal:
        covered.update(t)
    for v in C.labels:
        if v not in covered:
            maximal.append((v,))
    return SimplicialComplex(maximal_faces=maximal)


def to_simplicial_boundary(C: CellComplex):
    """A Sage SimplicialComplex realising the *derived boundary* 2-complex
    (external faces fan-triangulated)."""
    bf = boundary_faces(C)
    tris: list[tuple[int, int, int]] = []
    boundary_verts: set[int] = set()
    for fid in bf:
        verts = C.faces[fid]
        boundary_verts.update(verts)
        tris.extend(_fan_triangulate(verts))
    return _simplicial_from_facets(tris, boundary_verts)


def homology_full(C: CellComplex):
    """Reduced homology of the solid carrier |C|."""
    return to_simplicial_full(C).homology()


def homology_boundary(C: CellComplex):
    """Reduced homology of the derived boundary 2-complex."""
    return to_simplicial_boundary(C).homology()


def has_trivial_reduced_homology(C: CellComplex) -> bool:
    """Whether the solid carrier is acyclic over the computed coefficients.

    This does not imply contractibility: an acyclic complex may have
    nontrivial fundamental group or higher homotopy.
    """
    H = homology_full(C)
    return all(_group_is_zero(g) for g in H.values())


def boundary_has_sphere_homology(C: CellComplex) -> bool:
    """Whether the derived boundary has the reduced homology of ``S^2``."""
    if not has_boundary(C):
        return False
    H = homology_boundary(C)
    expected = {2: "Z"}
    return _homology_matches(H, expected)


def passes_homology_ball_screen(C: CellComplex) -> bool:
    """Necessary incidence/homology screen for a PL 3-ball.

    The screen checks pseudomanifold incidence, nonempty closed boundary,
    acyclicity, and sphere homology of the boundary.  It does not compute
    links, ``pi_1``, or a recognition certificate.  A punctured non-simply-
    connected homology sphere can therefore pass.

    For this module's cone-and-certified-disk-gluing constructors, the
    construction history separately proves ballhood; this function merely
    cross-checks that history.
    """
    return (is_pseudomanifold(C) and has_boundary(C)
            and is_closed_surface(C) and has_trivial_reduced_homology(C)
            and boundary_has_sphere_homology(C))


def passes_homology_3sphere_screen(C: CellComplex) -> bool:
    """Necessary pseudomanifold/homology screen for a closed ``S^3``.

    No link, fundamental-group, or 3-sphere recognition check is performed;
    a nontrivial integral homology sphere may pass.
    """
    if has_boundary(C):
        return False
    if not is_pseudomanifold(C):
        return False
    H = homology_full(C)
    return _homology_matches(H, {3: "Z"})


# Historical API aliases.  They intentionally remain callable so work 1--38
# and their reproducibility scripts do not break, but their names must not be
# used as theorem statements after audit 2.
def is_contractible(C: CellComplex) -> bool:
    """Compatibility alias for :func:`has_trivial_reduced_homology`."""
    return has_trivial_reduced_homology(C)


def boundary_is_sphere(C: CellComplex) -> bool:
    """Compatibility alias for :func:`boundary_has_sphere_homology`."""
    return boundary_has_sphere_homology(C)


def is_pl_3ball(C: CellComplex) -> bool:
    """Compatibility alias for :func:`passes_homology_ball_screen`."""
    return passes_homology_ball_screen(C)


def is_closed_3sphere(C: CellComplex) -> bool:
    """Compatibility alias for :func:`passes_homology_3sphere_screen`."""
    return passes_homology_3sphere_screen(C)


def _group_is_zero(g) -> bool:
    """A Sage ``HomologyGroup`` is trivial iff it has no invariants."""
    try:
        return tuple(g.invariants()) == ()
    except Exception:
        try:
            return g.order() == 1
        except Exception:
            return g == 0


def _homology_matches(H, expected: dict[int, str]) -> bool:
    """``H`` (Sage reduced homology dict) has exactly the listed nonzero groups."""
    realized = {deg: _group_label(g) for deg, g in H.items()
                if not _group_is_zero(g)}
    want = {deg: lbl for deg, lbl in expected.items() if lbl != "0"}
    return realized == want


def _group_label(g) -> str:
    """Canonical short label for a Sage homology group.

    Built from ``invariants()`` (Sage convention: ``0`` = one infinite cyclic
    factor, ``k`` = a ``Z/k`` torsion factor): ``Z``, ``Z^2``, ``Z/3``,
    ``Z^2 + Z/3``, ..., and ``0`` for the trivial group.
    """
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


# ---- bridge back to the algebraic layer ---------------------------------

def to_arith_complex(C: CellComplex, name: str = "") -> ArithComplex:
    """Project a cell carrier to its boundary-face :class:`ArithComplex`.

    The resulting complex's boundary is the *derived* external boundary
    (from incidence), and labels are the carrier's vertex labels.  This is
    the honest version of what :func:`apoly.construct.realize_glued` declares:
    here the boundary is *computed from the 3-cells*, not input by hand.
    """
    K = ArithComplex(name=name or C.name)
    # copy labels with fresh ids, preserving the C-id space (carrier ids are
    # already non-negative ints; we keep them directly so face vertex ids line up)
    for vid, lbl in C.labels.items():
        K.labels[vid] = lbl
    start = (max(K.labels) + 1) if K.labels else 0
    object.__setattr__(K, "_id_counter", itertools.count(start))
    for fid in boundary_faces(C):
        K.boundary.append(tuple(C.faces[fid]))
    return K


def _label_cycle_canon(C: CellComplex, fid: int) -> tuple:
    """Canonical cyclic key of a face's *label* sequence (for comparing a
    cell-derived boundary to an ArithComplex-declared boundary)."""
    verts = C.faces[fid]
    labs = tuple(C.labels[v] for v in verts)
    return _cyclic_label_canon(labs)


def _cyclic_label_canon(labs: Sequence) -> tuple:
    """Rotation/reversal-invariant canonical key for a cyclic label sequence."""
    n = len(labs)
    if n == 0:
        return ()
    key = lambda x: (0, x) if is_constant_label(x) else (1, x.name)
    start = min(range(n), key=lambda i: key(labs[i]))
    cands = []
    for direction in (1, -1):
        cands.append(tuple(_label_sort_token(labs[(start + direction * i) % n])
                           for i in range(n)))
    return min(cands)


def _label_sort_token(lbl):
    if is_constant_label(lbl):
        return (0, lbl, "")
    return (1, 0, lbl.name)


def derived_boundary_matches(C: CellComplex, K: ArithComplex) -> bool:
    """The carrier-derived boundary equals the ArithComplex-declared boundary,
    compared as multisets of canonical label-cycles.

    This is the audit's specific ask: re-derive the boundary of the standard
    constructions from the 3-cells and confirm it matches what the Stage-I
    code declares.
    """
    from collections import Counter
    derived = Counter(_label_cycle_canon(C, fid) for fid in boundary_faces(C))
    declared = Counter(
        _cyclic_label_canon(tuple(K.labels[v] for v in f)) for f in K.boundary)
    return derived == declared


# ---- builders -----------------------------------------------------------

def monomial_pyramid_cell(variables: Sequence[sp.Symbol], sign: int = 1,
                          name: str = "", ports: int = 2) -> CellComplex:
    """The carrier of :func:`apoly.construct.monomial_pyramid` as a cell complex.

    One cone 3-cell: apex labelled 0, base polygon with cyclic labels
    ``[sign, x_1, ..., x_d, 1, ..., 1]`` (``ports+1`` trailing 1-vertices).
    The derived boundary is the base polygon plus the lateral triangles —
    exactly the boundary list :func:`apoly.construct.monomial_pyramid`
    declares — and the carrier is a PL 3-ball (a cone over a disk).
    """
    assert sign in (-1, 1)
    assert ports >= 1
    C = CellComplex(name=name or f"pyr-cell({sign},{''.join(v.name for v in variables)})")
    apex = C.add_vertex(0)
    base_ids: list[int] = [C.add_vertex(sign)]
    for x in variables:
        base_ids.append(C.add_vertex(x))
    for _ in range(ports + 1):
        base_ids.append(C.add_vertex(1))
    base_fid = C.add_face(base_ids)
    C.add_cell(apex, base_fid)
    return C


def tetrahedron_cell(name: str = "tetrahedron") -> CellComplex:
    """A single tetrahedron as a cone 3-cell (a PL 3-ball)."""
    C = CellComplex(name=name)
    v = [C.add_vertex(1) for _ in range(4)]
    base_fid = C.add_face((v[1], v[2], v[3]))
    C.add_cell(v[0], base_fid)
    return C


def sphere3_cell(name: str = "S^3 (bdry of 4-simplex)") -> CellComplex:
    """The 3-sphere as a closed cell 3-manifold: the boundary of a 4-simplex.

    Five tetrahedral 3-cells (cones) on five vertices; every triangular
    2-face is internal (borders exactly two 3-cells), so the derived boundary
    is empty and the carrier is a closed 3-manifold with the homology of S^3.
    This is the *real* counterpart of the dead-code
    :func:`apoly.topology.closed_3sphere_boundary` (audit §4.2): here the
    S^3 topology is present in the data model.
    """
    C = CellComplex(name=name)
    vs = [C.add_vertex(1) for _ in range(5)]
    # the 5 tetrahedra are the 4-subsets; cone each over the triangle of its
    # three largest vertices, apex = the smallest (deterministic choice).
    for s in itertools.combinations(vs, 4):
        apex = min(s)
        base_verts = tuple(x for x in s if x != apex)
        base_fid = C.add_face(base_verts)
        C.add_cell(apex, base_fid)
    return C


def _label_alignment(faceA_labels: Sequence, faceB_labels: Sequence):
    """Return a cyclic shift (and optional reversal) aligning A onto B by
    labels, or None.  Maps A-index -> B-index."""
    n = len(faceA_labels)
    if len(faceB_labels) != n:
        return None
    key = lambda x: (0, x) if is_constant_label(x) else (1, x.name)
    for rev in (False, True):
        B = list(reversed(faceB_labels)) if rev else list(faceB_labels)
        for shift in range(n):
            if all(key(faceA_labels[i]) == key(B[(i + shift) % n])
                   for i in range(n)):
                return (rev, shift)
    return None


def glue_cells(C: CellComplex, faceC: int,
               D: CellComplex, faceD: int, name: str = "") -> CellComplex:
    """Glue two cell complexes along two label-isomorphic 2-faces.

    Mirrors :func:`apoly.construct.glue_faces` at the cell layer.  The two
    faces are identified (their vertices merged by a label-preserving cyclic
    alignment) and become a single internal face, referenced by 3-cells from
    both sides.  All other faces/cells are brought over with fresh ids.
    """
    faceC_verts = C.faces[faceC]
    faceD_verts = D.faces[faceD]
    labC = [C.labels[v] for v in faceC_verts]
    labD = [D.labels[v] for v in faceD_verts]
    align = _label_alignment(labC, labD)
    if align is None:
        raise ValueError("faces are not label-isomorphic; cannot glue")
    rev, shift = align
    D_order = list(reversed(faceD_verts)) if rev else list(faceD_verts)
    # vmap: D vertex id (in faceD, in D_order) -> C vertex id (faceC_verts[i])
    vmap_D_to_C: dict[int, int] = {}
    for i in range(len(faceC_verts)):
        vmap_D_to_C[D_order[(i + shift) % len(faceC_verts)]] = faceC_verts[i]

    M = CellComplex(name=name or f"{C.name}~{D.name}")
    M.labels = dict(C.labels)
    M.faces = {fid: tuple(v) for fid, v in C.faces.items()}
    M.cells = {cid: ConeCell(cell.apex, cell.base, cell.laterals)
               for cid, cell in C.cells.items()}
    M._face_index = {k: f for k, f in C._face_index.items()}
    sv = (max(M.labels) + 1) if M.labels else 0
    sf = (max(M.faces) + 1) if M.faces else 0
    sc = (max(M.cells) + 1) if M.cells else 0
    object.__setattr__(M, "_vctr", itertools.count(sv))
    object.__setattr__(M, "_fctr", itertools.count(sf))
    object.__setattr__(M, "_cctr", itertools.count(sc))

    # bring D's vertices, with faceD-vertices merged into C's via vmap
    renD: dict[int, int] = {}
    for vid, lbl in D.labels.items():
        if vid in vmap_D_to_C:
            renD[vid] = vmap_D_to_C[vid]
        else:
            nid = M.add_vertex(lbl)
            renD[vid] = nid

    # bring D's faces (deduped); faceD -> faceC
    fmap: dict[int, int] = {faceD: faceC}
    for fidD, vertsD in D.faces.items():
        if fidD == faceD:
            continue
        remapped = tuple(renD[v] for v in vertsD)
        fmap[fidD] = M.add_face(remapped)

    # bring D's cells (recompute laterals via add_cell, which dedups)
    for cidD, cellD in D.cells.items():
        new_apex = renD[cellD.apex]
        new_base = fmap[cellD.base]
        M.add_cell(new_apex, new_base)
    return M


def disjoint_union_cells(C: CellComplex, D: CellComplex,
                         name: str = "") -> CellComplex:
    """Disjoint union of two cell complexes (fresh ids for D)."""
    M = CellComplex(name=name or f"{C.name}+{D.name}")
    M.labels = dict(C.labels)
    M.faces = {fid: tuple(v) for fid, v in C.faces.items()}
    M.cells = {cid: ConeCell(cell.apex, cell.base, cell.laterals)
               for cid, cell in C.cells.items()}
    M._face_index = {k: f for k, f in C._face_index.items()}
    sv = (max(M.labels) + 1) if M.labels else 0
    sf = (max(M.faces) + 1) if M.faces else 0
    sc = (max(M.cells) + 1) if M.cells else 0
    object.__setattr__(M, "_vctr", itertools.count(sv))
    object.__setattr__(M, "_fctr", itertools.count(sf))
    object.__setattr__(M, "_cctr", itertools.count(sc))
    renD: dict[int, int] = {}
    for vid, lbl in D.labels.items():
        renD[vid] = M.add_vertex(lbl)
    fmap: dict[int, int] = {}
    for fidD, vertsD in D.faces.items():
        fmap[fidD] = M.add_face(tuple(renD[v] for v in vertsD))
    for cidD, cellD in D.cells.items():
        M.add_cell(renD[cellD.apex], fmap[cellD.base])
    return M


def find_zero_port_cell(C: CellComplex) -> int | None:
    """A boundary face whose labels are exactly {0, 1, 1}, or None."""
    key = lambda x: (0, x) if is_constant_label(x) else (1, x.name)
    target = sorted([0, 1, 1], key=key)
    for fid in boundary_faces(C):
        labs = sorted((C.labels[v] for v in C.faces[fid]), key=key)
        if labs == target:
            return fid
    return None


def zero_port_glue_cells(C: CellComplex, D: CellComplex,
                         name: str = "") -> CellComplex:
    """Glue two cell complexes through their (0,1,1) zero ports (§3.2, §7.1)."""
    pC = find_zero_port_cell(C)
    pD = find_zero_port_cell(D)
    if pC is None or pD is None:
        raise ValueError("both complexes need a (0,1,1) zero port")
    return glue_cells(C, pC, D, pD, name=name)


def glue_chain_cells(complexes: Sequence[CellComplex],
                     name: str = "") -> CellComplex:
    """Successively zero-port-glue a list of cell complexes left-to-right."""
    if not complexes:
        return CellComplex(name=name)
    acc = complexes[0]
    for K in complexes[1:]:
        acc = zero_port_glue_cells(acc, K)
    if name:
        acc.name = name
    return acc


def realize_glued_cell(p: sp.Expr, name: str = "") -> CellComplex:
    """The carrier of :func:`apoly.construct.realize_glued` as a cell complex.

    Chain-glues monomial-pyramid 3-cells through zero ports.  The result is a
    connected cell complex whose derived boundary realizes ``p``.  The
    construction retains its explicit zero-port gluing provenance and passes
    the necessary homology-ball screen; that screen alone is not a PL
    recognition certificate.  A PL-ball conclusion must use the construction
    history or the stronger certification machinery assigned to work 46.
    """
    from .construct import _expand_to_signed_monoms
    atoms = _expand_to_signed_monoms(p)
    if not atoms:
        return CellComplex(name=name or "empty")
    pyramids = [
        monomial_pyramid_cell([v for v, n in mono.exps for _ in range(n)], sign)
        for mono, sign in atoms
    ]
    acc = glue_chain_cells(pyramids)
    if name:
        acc.name = name
    return acc
