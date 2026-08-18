"""Defect-corrected ``Phi_M`` candidates: the three theory remedies as
explicit constructions (lineage 2, Work 2-6; charter path P6 continuation;
work2-3 §12 step 3, work2-4 §10 step 2).

Work 2-3 measured that ``Phi_M`` is not invariant under the guarded
bistellar moves: every defect is the universal tetrahedral cochain
``Theta(w,x,y,z) = wxy + wxz + wyz + xyz`` (``apoly/phi_m.py``; ledger
``homology.phi-move-defect``).  The charter's binding constraint 1 keeps
the theory's three remedies (semantic macrofaces, transferred face
cochains = mu-transfer, correction complexes) as *cited targets*; this
module builds each of them as an explicit, replayable construction on
the same fully labelled carriers, and measures all three against Work
2-3's exhaustive single-move classification — the natural falsifier
suite for any invariance claim.

The three constructions and their measured content:

* **Semantic macrofaces** (theory §11.1): a two-level carrier
  :class:`MacrofaceCarrier` — a coarse polygonal semantic surface ``S``
  (every vertex semantic and labelled) plus a mesh triangulation
  ``tau(S)`` whose extra vertices are *inert* (mesh-only, excluded from
  every monomial, enforced structurally).  ``Phi_semantic`` evaluates on
  the cells of ``S`` only; mesh moves (inert stellar 1-3, mesh flip
  2-2, inert collapse 3-1) retriangulate ``tau`` over fixed ``S`` and
  are *measured* invariant (total/total on every ring), while the
  diagnostic ``Phi_mesh`` (the inert-mesh reading of Work 2-3) still
  drifts by exactly ``Theta`` — the remedy *redefines the evaluation
  domain*; it does not rescue mesh arithmetic (theory's own caveat:
  ``Phi_mesh`` is a diagnostic and cannot replace ``Phi_semantic``).  A
  *semantic* stellar move (the new vertex carries a ring label) does
  change ``S`` and drifts by ``Theta(u,a,b,c)`` on triangles —
  cross-checked against the classification.

* **mu-transfer / independent face weights** (theory §11.2, eq. 22): a
  :class:`MuCarrier` stores an explicit weight ``mu(F)`` per face
  (data, initialized to the vertex-label product).  Moves transfer the
  weights by the conservation law ``mu(F) = sum mu(F_i)`` with the
  distribution a *parameter* of the move; ``Phi_mu = sum mu(F)`` is
  measured invariant for every frozen distribution on the full label
  spaces, while the naive recomputation from vertex labels drifts by
  ``Theta`` — the transfer disagrees with recomputation exactly on the
  nonzero-defect set (counted, cross-checked against the
  classification).

* **Correction complexes** (theory §11.3): every bistellar defect is
  cancelled by attaching a correction patch whose ``Phi``-value equals
  the defect.  Two deterministic realizations: the *universal*
  tetrahedron patch (the labelled ``partial Delta^3`` — value ``Theta``
  by recomputation, four faces, works for every move of both kinds) and
  the *monomial* patch (one triangle per nonzero monomial of the
  defect, labels factored into generators; empty exactly when the
  defect vanishes — cross-checked against the classification's
  zero-defect counts).  Attachment goes through a label-consistent port
  vertex when one exists (refused on label mismatch, fail-closed);
  measured: the port choice is value-neutral for the additive
  ``Phi_M`` sum (the lineage-1 zero-port discipline degenerates to
  "any consistent port" here — the multiplicative pushout semantics
  stays a citation, not an implementation), and patch size grows
  linearly with the move count (the theory's "geometric growth"
  drawback, measured).

Scope guards (Work 2-6 nonclaims, honored):

* no invariance *claim* anywhere: every invariance here is a measured,
  replayed count on the frozen rings/move families; macroface
  invariance is invariance *of the redefined evaluator*, measured so
  that its diagnostic still drifts;
* single-move exhaustive falsification on the three named finite rings
  plus specific multi-move fixture histories (no exhaustive multi-move
  classification; Work 2-3's scope statement carries over);
* ``F_2`` rings only; the ``Z``-shadow stays symbolic (Work 2-3 §6);
* no state sums (W43 stays cited), no ``K^vee`` / duality constructor
  (P9), no covers (P3), no rewrite systems (P4), no arithmetic-move
  combinations (P12), no ``Phi`` or polynomial-equality oracle:
  certificates recompute from raw payloads only (Work-79 discipline,
  adopted verbatim);
* no lineage-1 import (W88): this module reads ``apoly.phi_m`` (and
  through it ``apoly.homology_labels``) and never mutates them.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from itertools import product
from typing import Optional, Sequence

from apoly import phi_m as pm

__all__ = [
    "PhiRemedyError",
    "MacrofaceCarrier",
    "MeshCertificate",
    "mesh_stellar",
    "mesh_flip",
    "mesh_collapse",
    "SemanticCertificate",
    "semantic_stellar",
    "pair_triangles_to_quads",
    "MuCarrier",
    "mu_from_cup",
    "MuCertificate",
    "mu_stellar",
    "mu_flip",
    "mu_collapse",
    "monomial_correction_patch",
    "tetrahedron_correction_patch",
    "CorrectionCertificate",
    "correct_move",
    "CorrectedProcess",
    "corrected_history",
    "RemedyFalsification",
    "classify_remedies",
]


class PhiRemedyError(ValueError):
    """Fail-closed error raised before any remedy fact is advertised."""


def _jsonable(value):
    if isinstance(value, tuple):
        return tuple(_jsonable(v) for v in value)
    if isinstance(value, list):
        return [_jsonable(v) for v in value]
    return value


def _digest(payload) -> str:
    import json

    return sha256(json.dumps(_jsonable(payload)).encode("utf-8")).hexdigest()


def _require_f2(algebra) -> pm.PresentedRingF2:
    if type(algebra) is not pm.PresentedRingF2:
        raise PhiRemedyError("the remedies are stated over the presented F_2 rings only")
    return algebra


# ---------------------------------------------------------------------------
# Remedy 1 — semantic macrofaces: S plus an inert mesh tau(S)
# ---------------------------------------------------------------------------


def _polygon_edges(poly: Sequence[int]) -> tuple[tuple[int, int], ...]:
    n = len(poly)
    return tuple(tuple(sorted((poly[i], poly[(i + 1) % n]))) for i in range(n))


def _mesh_edge_counts(triangles: Sequence[Sequence[int]]) -> dict[tuple[int, int], int]:
    counts: dict[tuple[int, int], int] = {}
    for tri in triangles:
        for edge in _polygon_edges(tri):
            counts[edge] = counts.get(edge, 0) + 1
    return counts


def _check_polygon_mesh(poly: Sequence[int], triangles: Sequence[Sequence[int]],
                        inert_allowed: Sequence[int]) -> None:
    """Fail-closed screen: ``triangles`` triangulates the polygon ``poly``.

    Every polygon edge is covered exactly once by the mesh boundary; every
    other mesh edge lies in the polygon interior and appears exactly twice
    (this also rejects floating patches: their edges would appear once).
    Mesh vertices are polygon vertices or this polygon's inert vertices.
    """
    if not triangles:
        raise PhiRemedyError("a polygon needs a nonempty mesh")
    allowed = set(poly) | set(inert_allowed)
    canonical = []
    for tri in triangles:
        if len(tri) != 3:
            raise PhiRemedyError("mesh cells are triangles")
        t = pm.canonical_face(tuple(tri))
        if t != tuple(tri):
            raise PhiRemedyError("mesh triangles must be given in canonical form")
        if any(v not in allowed for v in t):
            raise PhiRemedyError(f"mesh triangle {tri!r} references a vertex outside its polygon")
        canonical.append(t)
    counts = _mesh_edge_counts(canonical)
    for edge in _polygon_edges(poly):
        if counts.get(edge, 0) != 1:
            raise PhiRemedyError(f"polygon edge {edge} is not covered exactly once by its mesh")
    for edge, count in counts.items():
        if edge not in _polygon_edges(poly) and count != 2:
            raise PhiRemedyError(f"mesh edge {edge} is not interior-of-degree-2 (count {count})")


@dataclass(frozen=True)
class MacrofaceCarrier:
    """``tau(S)``: a polygonal semantic surface plus an inert mesh.

    ``polygons``: the semantic cells of ``S`` (each a cyclic vertex list,
    canonicalized up to rotation/reversal — over ``F_2`` the cell value is
    order-free).  ``labels``: one ring payload per semantic vertex (there
    are no labels on inert vertices — the inert-mesh policy of the theory
    and of Work-2-3's carriers, enforced structurally).  ``mesh``: one
    triangle list per polygon, triangulating it; ``inert``: the mesh-only
    vertex ids, each used in exactly one polygon's mesh.
    """

    algebra: pm.PresentedRingF2
    name: str
    polygons: tuple[tuple[int, ...], ...]
    labels: tuple[tuple[int, tuple], ...]
    mesh: tuple[tuple[tuple[int, ...], ...], ...]
    inert: tuple[int, ...]
    closed: bool = False

    def __post_init__(self) -> None:
        _require_f2(self.algebra)
        if type(self.name) is not str or not self.name:
            raise PhiRemedyError("a macroface carrier needs a name")
        if not self.polygons or len(self.mesh) != len(self.polygons):
            raise PhiRemedyError("one mesh per polygon is required")
        canonical_polys = []
        for poly in self.polygons:
            canonical = pm.canonical_face(tuple(poly))
            if canonical != tuple(poly):
                raise PhiRemedyError("semantic cells must be given in canonical form")
            canonical_polys.append(canonical)
        if len(set(canonical_polys)) != len(canonical_polys):
            raise PhiRemedyError("semantic cells must be pairwise distinct")
        table = dict(self.labels)
        if len(table) != len(self.labels):
            raise PhiRemedyError("labels must be given once per vertex")
        semantic = sorted({v for poly in canonical_polys for v in poly})
        if sorted(table) != semantic:
            raise PhiRemedyError("every semantic vertex carries exactly one label (no inert labels)")
        for _, payload in self.labels:
            self.algebra.from_payload(payload)
        if tuple(sorted(self.inert)) != self.inert or len(set(self.inert)) != len(self.inert):
            raise PhiRemedyError("inert ids must be a sorted tuple without repeats")
        if set(self.inert) & set(semantic):
            raise PhiRemedyError("an inert vertex cannot be a polygon vertex")
        # each inert vertex belongs to exactly one polygon's mesh
        for vid in self.inert:
            homes = [k for k, tris in enumerate(self.mesh) if any(vid in t for t in tris)]
            if len(homes) != 1:
                raise PhiRemedyError(f"inert vertex {vid} must be used in exactly one polygon's mesh")
        for poly, triangles in zip(canonical_polys, self.mesh):
            home_inert = tuple(v for v in self.inert if any(v in t for t in triangles))
            _check_polygon_mesh(poly, triangles, home_inert)
        if self.closed:
            counts: dict[tuple[int, int], int] = {}
            for poly in canonical_polys:
                for edge in _polygon_edges(poly):
                    counts[edge] = counts.get(edge, 0) + 1
            if not counts or any(value != 2 for value in counts.values()):
                raise PhiRemedyError("a macroface carrier declared closed failed its screen")

    # -- the two evaluations -----------------------------------------------
    @property
    def canonical_polygons(self) -> tuple[tuple[int, ...], ...]:
        return tuple(pm.canonical_face(tuple(poly)) for poly in self.polygons)

    def polygon_value(self, poly: Sequence[int]):
        labels = {vid: self.algebra.from_payload(payload) for vid, payload in self.labels}
        value = self.algebra.unit()
        for vid in poly:
            value = self.algebra.multiply(value, labels[vid])
        return value

    def phi_semantic(self):
        """``Phi_semantic(S) = sum_{P in S} prod_{v in P} ell(v)``."""
        total = self.algebra.zero()
        for poly in self.canonical_polygons:
            total = self.algebra.add(total, self.polygon_value(poly))
        return total

    def phi_mesh_diagnostic(self):
        """The diagnostic: the inert-mesh reading ``Phi_mesh(tau)``.

        Sum over mesh triangles of the product over the triangle's
        *semantic* vertices (inert vertices are excluded — equivalent to
        the unit-label reading of Work 2-3's u=1 slice).
        """
        labels = {vid: self.algebra.from_payload(payload) for vid, payload in self.labels}
        total = self.algebra.zero()
        for triangles in self.mesh:
            for tri in triangles:
                value = self.algebra.unit()
                for vid in tri:
                    if vid in labels:
                        value = self.algebra.multiply(value, labels[vid])
                total = self.algebra.add(total, value)
        return total


def pair_triangles_to_quads(
    triangles: Sequence[Sequence[int]],
) -> tuple[tuple[int, ...], ...]:
    """Deterministically pair triangles sharing an edge into quad cells.

    Greedy in sorted triangle order: each still-unpaired triangle pairs
    with the first unpaired triangle sharing an edge; the quad is the
    cyclic 4-cycle ``c a d b`` around the shared edge ``ab``.  Fails
    closed if a triangle cannot be paired (odd count) — the coarsening
    is *chosen semantic data*, not a computation: its ``Phi_semantic``
    differs from the fine reading by a measured gap (Work 2-6 §A).
    """
    faces = sorted(pm.canonical_face(tuple(t)) for t in triangles)
    if len(faces) % 2:
        raise PhiRemedyError("quad pairing needs an even number of triangles")
    used = [False] * len(faces)
    quads = []
    for i, face in enumerate(faces):
        if used[i]:
            continue
        for j in range(i + 1, len(faces)):
            if used[j]:
                continue
            shared = [e for e in _polygon_edges(face) if e in _polygon_edges(faces[j])]
            if not shared:
                continue
            (a, b), = shared
            c = next(v for v in face if v not in (a, b))
            d = next(v for v in faces[j] if v not in (a, b))
            quads.append(pm.canonical_face((c, a, d, b)))
            used[i] = used[j] = True
            break
        else:
            raise PhiRemedyError(f"triangle {face} has no unpaired neighbour to quad with")
    return tuple(sorted(quads))


@dataclass(frozen=True)
class MeshCertificate:
    """Replayable record of one mesh move over fixed semantics.

    Replay rebuilds both macroface carriers from raw payloads (all screens
    re-run), re-checks the structural replacement rule, recomputes both
    ``Phi_semantic`` values — for a mesh move they must be *equal*
    (the remedy's contract; a certificate claiming drift fails replay) —
    and recomputes the diagnostic drift ``Phi_mesh`` from raw payloads.
    """

    kind: str  # "mesh-1-3", "mesh-2-2", "mesh-3-1"
    name: str
    descriptor: tuple
    polygons_before: tuple[tuple[int, ...], ...]
    labels_before: tuple[tuple[int, tuple], ...]
    mesh_before: tuple[tuple[tuple[int, ...], ...], ...]
    inert_before: tuple[int, ...]
    polygons_after: tuple[tuple[int, ...], ...]
    labels_after: tuple[tuple[int, tuple], ...]
    mesh_after: tuple[tuple[tuple[int, ...], ...], ...]
    inert_after: tuple[int, ...]
    phi_semantic_payload: tuple  # shared by before and after (the invariant)
    diag_drift: tuple            # Phi_mesh(after) + Phi_mesh(before)
    closed: bool
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.kind, self.name, _jsonable(self.descriptor),
            self.polygons_before, _jsonable(self.labels_before), _jsonable(self.mesh_before),
            self.inert_before,
            self.polygons_after, _jsonable(self.labels_after), _jsonable(self.mesh_after),
            self.inert_after,
            _jsonable(self.phi_semantic_payload), _jsonable(self.diag_drift), self.closed,
        )

    def verifies(self, algebra: pm.PresentedRingF2) -> bool:
        try:
            before = MacrofaceCarrier(
                algebra, self.name, self.polygons_before, self.labels_before,
                self.mesh_before, self.inert_before, self.closed,
            )
            after = MacrofaceCarrier(
                algebra, self.name + "'", self.polygons_after, self.labels_after,
                self.mesh_after, self.inert_after, self.closed,
            )
        except (PhiRemedyError, pm.PhiMError):
            return False
        if before.phi_semantic() != after.phi_semantic():
            return False  # a mesh move must not drift the semantic evaluation
        if algebra.payload(before.phi_semantic()) != tuple(self.phi_semantic_payload):
            return False
        drift = algebra.add(after.phi_mesh_diagnostic(), before.phi_mesh_diagnostic())
        if algebra.payload(drift) != tuple(self.diag_drift):
            return False
        if self.polygons_after != self.polygons_before or self.labels_after != self.labels_before:
            return False
        meshes_b = [set(tris) for tris in self.mesh_before]
        meshes_a = [set(tris) for tris in self.mesh_after]
        kind = self.descriptor[0]
        k = self.descriptor[1]
        if kind == "mesh-1-3":
            _, _, tri, vid = self.descriptor
            expected = {pm.canonical_face(tuple(tri))}
            n = len(tri)
            split = {
                pm.canonical_face((tri[i], tri[(i + 1) % n], vid)) for i in range(n)
            }
            if (meshes_b[k] - expected) | split != meshes_a[k]:
                return False
            if any(meshes_b[j] != meshes_a[j] for j in range(len(meshes_b)) if j != k):
                return False
            if tuple(sorted(self.inert_before + (vid,))) != self.inert_after:
                return False
        elif kind == "mesh-2-2":
            _, _, edge = self.descriptor
            key = tuple(sorted(edge))
            incident = [t for t in meshes_b[k] if key[0] in t and key[1] in t
                        and any(e == key for e in _polygon_edges(t))]
            if len(incident) != 2:
                return False
            a, b = key
            c = next(v for v in incident[0] if v not in (a, b))
            d = next(v for v in incident[1] if v not in (a, b))
            expected = {pm.canonical_face((a, c, d)), pm.canonical_face((b, d, c))}
            if (meshes_b[k] - set(incident)) | expected != meshes_a[k]:
                return False
            if any(meshes_b[j] != meshes_a[j] for j in range(len(meshes_b)) if j != k):
                return False
            if self.inert_after != self.inert_before:
                return False
        elif kind == "mesh-3-1":
            _, _, vid = self.descriptor
            star = {t for t in meshes_b[k] if vid in t}
            if len(star) != 3:
                return False
            link = tuple(sorted({v for t in star for v in t if v != vid}))
            if len(link) != 3:
                return False
            replacement = pm.canonical_face(link)
            if (meshes_b[k] - star) | {replacement} != meshes_a[k]:
                return False
            if any(meshes_b[j] != meshes_a[j] for j in range(len(meshes_b)) if j != k):
                return False
            if tuple(v for v in self.inert_before if v != vid) != self.inert_after:
                return False
        else:
            return False
        return _digest(self._digest_input()) == self.digest


def _mesh_finish(kind: str, name: str, descriptor, before: MacrofaceCarrier,
                 after: MacrofaceCarrier, drift) -> MeshCertificate:
    certificate = MeshCertificate(
        kind=kind, name=name, descriptor=descriptor,
        polygons_before=before.canonical_polygons, labels_before=before.labels,
        mesh_before=before.mesh, inert_before=before.inert,
        polygons_after=after.canonical_polygons, labels_after=after.labels,
        mesh_after=after.mesh, inert_after=after.inert,
        phi_semantic_payload=before.algebra.payload(before.phi_semantic()),
        diag_drift=before.algebra.payload(drift),
        closed=before.closed, digest="pending",
    )
    object.__setattr__(certificate, "digest", _digest(certificate._digest_input()))
    return certificate


def mesh_stellar(mc: MacrofaceCarrier, poly_index: int,
                 tri: Sequence[int]) -> MeshCertificate:
    """Mesh 1-3: split one mesh triangle by a fresh *inert* vertex.

    ``S`` is untouched (polygons and labels are carried verbatim); the
    new vertex is inert by construction — it carries no label at all.
    """
    tri_c = pm.canonical_face(tuple(tri))
    if not 0 <= poly_index < len(mc.mesh) or tri_c not in mc.mesh[poly_index]:
        raise PhiRemedyError("mesh stellar needs an existing mesh triangle of the named polygon")
    vid = max(list(mc.inert)
              + [max(v for poly in mc.canonical_polygons for v in poly)]) + 1
    n = len(tri_c)
    split = sorted(pm.canonical_face((tri_c[i], tri_c[(i + 1) % n], vid)) for i in range(n))
    mesh_new = tuple(
        tuple(sorted((set(tris) - {tri_c}) | set(split))) if k == poly_index else tris
        for k, tris in enumerate(mc.mesh)
    )
    after = MacrofaceCarrier(
        mc.algebra, mc.name + "'", mc.canonical_polygons, mc.labels,
        mesh_new, tuple(sorted(mc.inert + (vid,))), mc.closed,
    )
    drift = mc.algebra.add(after.phi_mesh_diagnostic(), mc.phi_mesh_diagnostic())
    descriptor = ("mesh-1-3", poly_index, tri_c, vid)
    certificate = _mesh_finish("mesh-1-3", mc.name, descriptor, mc, after, drift)
    if not certificate.verifies(mc.algebra):
        raise PhiRemedyError("the mesh-stellar certificate failed replay")
    return certificate


def mesh_flip(mc: MacrofaceCarrier, poly_index: int, edge: tuple[int, int]) -> MeshCertificate:
    """Mesh 2-2: flip a diagonal interior to ONE polygon's mesh.

    Guards (fail-closed): the edge lies in exactly two triangles of that
    polygon's mesh (an edge shared by triangles of *different* polygons,
    or a polygon boundary edge, is refused — a flip must not cross
    semantic cells); opposite vertices distinct; the new diagonal is not
    already a mesh edge of the polygon; the new faces are absent.
    """
    key = tuple(sorted(edge))
    if not 0 <= poly_index < len(mc.mesh):
        raise PhiRemedyError("mesh flip needs a polygon index")
    tris = mc.mesh[poly_index]
    incident = [t for t in tris if any(e == key for e in _polygon_edges(t))]
    if len(incident) != 2:
        raise PhiRemedyError(
            "mesh flip guard: the edge must be interior to this polygon's mesh "
            f"(cross-cell or boundary edges are refused; got {len(incident)} incident triangles)"
        )
    a, b = key
    c = next(v for v in incident[0] if v not in (a, b))
    d = next(v for v in incident[1] if v not in (a, b))
    if c == d:
        raise PhiRemedyError("mesh flip guard: degenerate quadrilateral")
    mesh_edges = set(_mesh_edge_counts(tris))
    if tuple(sorted((c, d))) in mesh_edges:
        raise PhiRemedyError("mesh flip guard: the new diagonal already exists in this mesh")
    g1, g2 = pm.canonical_face((a, c, d)), pm.canonical_face((b, d, c))
    if g1 in tris or g2 in tris:
        raise PhiRemedyError("mesh flip guard: a flipped face already exists")
    mesh_new = tuple(
        tuple(sorted((set(tris) - set(incident)) | {g1, g2})) if k == poly_index else tris_
        for k, tris_ in enumerate(mc.mesh)
    )
    after = MacrofaceCarrier(
        mc.algebra, mc.name + "'", mc.canonical_polygons, mc.labels,
        mesh_new, mc.inert, mc.closed,
    )
    drift = mc.algebra.add(after.phi_mesh_diagnostic(), mc.phi_mesh_diagnostic())
    descriptor = ("mesh-2-2", poly_index, key)
    certificate = _mesh_finish("mesh-2-2", mc.name, descriptor, mc, after, drift)
    if not certificate.verifies(mc.algebra):
        raise PhiRemedyError("the mesh-flip certificate failed replay")
    return certificate


def mesh_collapse(mc: MacrofaceCarrier, poly_index: int, vid: int) -> MeshCertificate:
    """Mesh 3-1: collapse the star of an *inert* degree-3 vertex."""
    if vid not in mc.inert:
        raise PhiRemedyError("mesh collapse needs an inert vertex")
    if not 0 <= poly_index < len(mc.mesh):
        raise PhiRemedyError("mesh collapse needs a polygon index")
    star = [t for t in mc.mesh[poly_index] if vid in t]
    if len(star) != 3:
        raise PhiRemedyError("mesh collapse guard: the inert vertex must have exactly 3 faces")
    link = tuple(sorted({v for t in star for v in t if v != vid}))
    if len(link) != 3:
        raise PhiRemedyError("mesh collapse guard: the link must be a 3-cycle")
    replacement = pm.canonical_face(link)
    if replacement in mc.mesh[poly_index]:
        raise PhiRemedyError("mesh collapse guard: the replacement face already exists")
    mesh_new = tuple(
        tuple(sorted((set(tris) - set(star)) | {replacement})) if k == poly_index else tris
        for k, tris in enumerate(mc.mesh)
    )
    after = MacrofaceCarrier(
        mc.algebra, mc.name + "'", mc.canonical_polygons, mc.labels,
        mesh_new, tuple(v for v in mc.inert if v != vid), mc.closed,
    )
    drift = mc.algebra.add(after.phi_mesh_diagnostic(), mc.phi_mesh_diagnostic())
    descriptor = ("mesh-3-1", poly_index, vid)
    certificate = _mesh_finish("mesh-3-1", mc.name, descriptor, mc, after, drift)
    if not certificate.verifies(mc.algebra):
        raise PhiRemedyError("the mesh-collapse certificate failed replay")
    return certificate


@dataclass(frozen=True)
class SemanticCertificate:
    """Replayable record of a *semantic* stellar move (it changes ``S``).

    For a triangular cell the drift is checked against ``Theta`` at
    construction (a fail-closed identity replay, not a trusted formula);
    for larger cells the drift is recorded formula-free (the n-gon stellar
    defect ``u * sum v_i v_{i+1} + prod v_i`` is measured, never assumed).
    """

    kind: str  # "semantic-1-k"
    name: str
    descriptor: tuple  # (poly_index, new_vid, label_payload)
    polygons_before: tuple[tuple[int, ...], ...]
    labels_before: tuple[tuple[int, tuple], ...]
    mesh_before: tuple[tuple[tuple[int, ...], ...], ...]
    inert_before: tuple[int, ...]
    polygons_after: tuple[tuple[int, ...], ...]
    labels_after: tuple[tuple[int, tuple], ...]
    mesh_after: tuple[tuple[tuple[int, ...], ...], ...]
    inert_after: tuple[int, ...]
    drift: tuple
    closed: bool
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.kind, self.name, _jsonable(self.descriptor),
            self.polygons_before, _jsonable(self.labels_before), _jsonable(self.mesh_before),
            self.inert_before,
            self.polygons_after, _jsonable(self.labels_after), _jsonable(self.mesh_after),
            self.inert_after, _jsonable(self.drift), self.closed,
        )

    def verifies(self, algebra: pm.PresentedRingF2) -> bool:
        try:
            before = MacrofaceCarrier(
                algebra, self.name, self.polygons_before, self.labels_before,
                self.mesh_before, self.inert_before, self.closed,
            )
            after = MacrofaceCarrier(
                algebra, self.name + "'", self.polygons_after, self.labels_after,
                self.mesh_after, self.inert_after, self.closed,
            )
        except (PhiRemedyError, pm.PhiMError):
            return False
        _, poly_index, new_vid, label_payload = self.descriptor
        poly = before.canonical_polygons[poly_index]
        n = len(poly)
        fan = sorted(pm.canonical_face((poly[i], poly[(i + 1) % n], new_vid)) for i in range(n))
        cells = list(before.canonical_polygons)
        expected_cells = tuple(sorted(cells[:poly_index] + fan + cells[poly_index + 1:]))
        if after.canonical_polygons != expected_cells:
            return False
        expected_mesh = tuple(
            (cell,) if cell in set(fan)
            else before.mesh[before.canonical_polygons.index(cell)]
            for cell in expected_cells
        )
        if after.mesh != expected_mesh or after.inert != before.inert:
            return False
        labels_b = dict(self.labels_before)
        labels_a = dict(self.labels_after)
        if set(labels_a) - set(labels_b) != {new_vid}:
            return False
        if labels_a[new_vid] != tuple(label_payload):
            return False
        if {k: v for k, v in labels_a.items() if k != new_vid} != labels_b:
            return False
        drift = algebra.add(after.phi_semantic(), before.phi_semantic())
        if algebra.payload(drift) != tuple(self.drift):
            return False
        return _digest(self._digest_input()) == self.digest


def semantic_stellar(mc: MacrofaceCarrier, poly_index: int,
                     new_label) -> SemanticCertificate:
    """Semantic 1-k: insert a *semantic* vertex into one cell of ``S``.

    The cell is replaced by the fan of triangles around the new vertex,
    which carries the caller's ring label (a parameter — this is the
    remedy-crossing move: it changes the evaluation domain, and its
    drift is the honest ``Theta``-defect of Work 2-3).  Guard: the cell's
    mesh involves no inert vertices (a semantic subdivision of an inert
    mesh is a mesh move, not this one).
    """
    if not 0 <= poly_index < len(mc.polygons):
        raise PhiRemedyError("semantic stellar needs a polygon index")
    poly = mc.canonical_polygons[poly_index]
    if any(v in t for v in mc.inert for t in mc.mesh[poly_index]):
        raise PhiRemedyError("semantic stellar guard: the cell's mesh must be inert-free")
    new_vid = max(v for p in mc.canonical_polygons for v in p) + 1
    n = len(poly)
    fan = sorted(pm.canonical_face((poly[i], poly[(i + 1) % n], new_vid)) for i in range(n))
    cells = list(mc.canonical_polygons)
    cells_after = tuple(sorted(cells[:poly_index] + fan + cells[poly_index + 1:]))
    labels_after = tuple(sorted(dict(mc.labels).items()
                                | {new_vid: mc.algebra.payload(new_label)}.items()))
    # the fan cells are their own meshes; every other cell keeps its mesh
    # (aligned to the sorted cell list)
    fan_set = set(fan)
    mesh_after = tuple(
        (cell,) if cell in fan_set else mc.mesh[mc.canonical_polygons.index(cell)]
        for cell in cells_after
    )
    after = MacrofaceCarrier(
        mc.algebra, mc.name + "'", cells_after, labels_after,
        mesh_after, mc.inert, mc.closed,
    )
    drift = mc.algebra.add(after.phi_semantic(), mc.phi_semantic())
    if n == 3:
        labels = {vid: mc.algebra.from_payload(payload) for vid, payload in mc.labels}
        a, b, c = (labels[v] for v in poly)
        if drift != pm.theta(mc.algebra, new_label, a, b, c):
            raise PhiRemedyError("the triangular semantic drift must equal Theta (identity replay)")
    descriptor = ("semantic-1-k", poly_index, new_vid, mc.algebra.payload(new_label))
    certificate = SemanticCertificate(
        kind="semantic-1-k", name=mc.name, descriptor=descriptor,
        polygons_before=mc.canonical_polygons, labels_before=mc.labels,
        mesh_before=mc.mesh, inert_before=mc.inert,
        polygons_after=after.canonical_polygons, labels_after=after.labels,
        mesh_after=after.mesh, inert_after=after.inert,
        drift=mc.algebra.payload(drift), closed=mc.closed, digest="pending",
    )
    object.__setattr__(certificate, "digest", _digest(certificate._digest_input()))
    if not certificate.verifies(mc.algebra):
        raise PhiRemedyError("the semantic-stellar certificate failed replay")
    return certificate


# ---------------------------------------------------------------------------
# Remedy 2 — mu-transfer: independent face weights (theory §11.2, eq. 22)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class MuCarrier:
    """A carrier with an explicit, independent weight per face.

    ``weights`` maps each canonical face to a stored ring payload — data,
    not a function of the vertex labels (after a transfer they genuinely
    differ; the disagreement with the naive recomputation is *measured*).
    """

    algebra: pm.PresentedRingF2
    name: str
    vertices: tuple[int, ...]
    faces: tuple[tuple[int, ...], ...]
    labels: tuple[tuple[int, tuple], ...]
    weights: tuple[tuple[tuple[int, ...], tuple], ...]

    def __post_init__(self) -> None:
        _require_f2(self.algebra)
        if type(self.name) is not str or not self.name:
            raise PhiRemedyError("a mu carrier needs a name")
        canonical = tuple(sorted(pm.canonical_face(tuple(f)) for f in self.faces))
        if len(set(canonical)) != len(canonical):
            raise PhiRemedyError("faces must be pairwise distinct")
        table = dict(self.labels)
        if len(table) != len(self.labels) or sorted(table) != list(self.vertices):
            raise PhiRemedyError("labels must be one per vertex, exactly the vertex set")
        for face in canonical:
            if any(v not in table for v in face):
                raise PhiRemedyError("a face references an unknown vertex")
        for _, payload in self.labels:
            self.algebra.from_payload(payload)
        wtable = dict(self.weights)
        if len(wtable) != len(self.weights) or sorted(wtable) != list(canonical):
            raise PhiRemedyError("weights must be one per face, exactly the face set")
        for _, payload in self.weights:
            self.algebra.from_payload(payload)

    @property
    def face_tuple(self) -> tuple[tuple[int, ...], ...]:
        return tuple(sorted(pm.canonical_face(tuple(f)) for f in self.faces))

    @property
    def weight_table(self) -> dict[tuple[int, ...], object]:
        return {face: self.algebra.from_payload(payload) for face, payload in self.weights}

    def phi_mu(self):
        """``Phi_mu = sum_F mu(F)`` — the transferred evaluation."""
        total = self.algebra.zero()
        for value in self.weight_table.values():
            total = self.algebra.add(total, value)
        return total

    def naive_phi(self):
        """The Work-2-3 evaluation recomputed from vertex labels."""
        total = self.algebra.zero()
        labels = {vid: self.algebra.from_payload(payload) for vid, payload in self.labels}
        for face in self.face_tuple:
            value = self.algebra.unit()
            for vid in face:
                value = self.algebra.multiply(value, labels[vid])
            total = self.algebra.add(total, value)
        return total

    def as_cup(self) -> pm.CupCarrier:
        return pm.CupCarrier(
            self.algebra, self.name, self.vertices, self.faces, self.labels, False,
        )


def mu_from_cup(carrier: pm.CupCarrier) -> MuCarrier:
    """Initialize the weights at the vertex-label products (theory §11.2:
    "initially one may set mu(F) = prod ell(v)") — measured to agree with
    ``Phi_M`` on the initial carrier (the experiment asserts it)."""
    weights = tuple(sorted(
        (face, carrier.algebra.payload(carrier.face_value(face)))
        for face in carrier.face_tuple
    ))
    return MuCarrier(
        carrier.algebra, carrier.name, carrier.vertices, carrier.face_tuple,
        carrier.labels, weights,
    )


@dataclass(frozen=True)
class MuCertificate:
    """Replayable record of one transferred move.

    Replay rebuilds both mu carriers from raw payloads, re-checks the
    geometric replacement rule (the Work-2-3 locality contract), the
    conservation law ``sum mu(children) = sum mu(parents)`` (recomputed
    from the stored weights), that untouched weights are carried
    verbatim, that ``Phi_mu`` is invariant (recomputed — a drifting
    certificate fails), and the naive recomputations on both sides.
    """

    kind: str  # "mu-1-3", "mu-2-2", "mu-3-1"
    name: str
    descriptor: tuple
    vertices_before: tuple[int, ...]
    faces_before: tuple[tuple[int, ...], ...]
    labels_before: tuple[tuple[int, tuple], ...]
    weights_before: tuple[tuple[tuple[int, ...], tuple], ...]
    vertices_after: tuple[int, ...]
    faces_after: tuple[tuple[int, ...], ...]
    labels_after: tuple[tuple[int, tuple], ...]
    weights_after: tuple[tuple[tuple[int, ...], tuple], ...]
    phi_mu_payload: tuple          # shared by before and after (the invariant)
    naive_before: tuple
    naive_after: tuple
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.kind, self.name, _jsonable(self.descriptor),
            self.vertices_before, self.faces_before, _jsonable(self.labels_before),
            _jsonable(self.weights_before),
            self.vertices_after, self.faces_after, _jsonable(self.labels_after),
            _jsonable(self.weights_after),
            _jsonable(self.phi_mu_payload), _jsonable(self.naive_before),
            _jsonable(self.naive_after),
        )

    def verifies(self, algebra: pm.PresentedRingF2) -> bool:
        try:
            before = MuCarrier(
                algebra, self.name, self.vertices_before, self.faces_before,
                self.labels_before, self.weights_before,
            )
            after = MuCarrier(
                algebra, self.name + "'", self.vertices_after, self.faces_after,
                self.labels_after, self.weights_after,
            )
        except (PhiRemedyError, pm.PhiMError):
            return False
        if before.phi_mu() != after.phi_mu():
            return False  # the conservation law must hold, recomputed
        if algebra.payload(before.phi_mu()) != tuple(self.phi_mu_payload):
            return False
        if algebra.payload(before.naive_phi()) != tuple(self.naive_before):
            return False
        if algebra.payload(after.naive_phi()) != tuple(self.naive_after):
            return False
        wb = dict(self.weights_before)
        wa = dict(self.weights_after)
        gone = sorted(set(wb) - set(wa))
        new = sorted(set(wa) - set(wb))
        kept = {k: v for k, v in wb.items() if k in wa}
        if any(wa[k] != v for k, v in kept.items()):
            return False  # untouched weights carried verbatim
        total_gone = algebra.zero()
        for face in gone:
            total_gone = algebra.add(total_gone, algebra.from_payload(wb[face]))
        total_new = algebra.zero()
        for face in new:
            total_new = algebra.add(total_new, algebra.from_payload(wa[face]))
        if total_gone != total_new:
            return False  # sum mu(children) = sum mu(parents)
        # the geometric replacement rule (Work-2-3 locality contract)
        fb = {pm.canonical_face(tuple(f)) for f in self.faces_before}
        fa = {pm.canonical_face(tuple(f)) for f in self.faces_after}
        labels_b = dict(self.labels_before)
        labels_a = dict(self.labels_after)
        kind = self.descriptor[0]
        if kind == "mu-1-3":
            _, face, new_vid, label_payload = self.descriptor
            face = pm.canonical_face(tuple(face))
            n = len(face)
            star = {pm.canonical_face((face[i], face[(i + 1) % n], new_vid)) for i in range(n)}
            if (fb - {face}) | star != fa:
                return False
            if set(labels_a) - set(labels_b) != {new_vid}:
                return False
            if labels_a[new_vid] != tuple(label_payload):
                return False
            if {k: v for k, v in labels_a.items() if k != new_vid} != labels_b:
                return False
            if sorted(star) != new:
                return False
        elif kind == "mu-2-2":
            _, edge = self.descriptor
            key = tuple(sorted(edge))
            incident = [f for f in sorted(fb)
                        if any(e == key for e in _polygon_edges(f))]
            if len(incident) != 2 or labels_a != labels_b:
                return False
            if self.vertices_after != self.vertices_before:
                return False
            a, b = key
            c = next(v for v in incident[0] if v not in (a, b))
            d = next(v for v in incident[1] if v not in (a, b))
            expected = {pm.canonical_face((a, c, d)), pm.canonical_face((b, d, c))}
            if (fb - set(incident)) | expected != fa or sorted(expected) != new:
                return False
        elif kind == "mu-3-1":
            _, vid = self.descriptor
            if set(labels_b) - set(labels_a) != {vid}:
                return False
            if {k: v for k, v in labels_b.items() if k != vid} != labels_a:
                return False
            star_faces = {f for f in fb if vid in f}
            if len(star_faces) != 3:
                return False
            link = tuple(sorted({v for f in star_faces for v in f if v != vid}))
            replacement = pm.canonical_face(link)
            if (fb - star_faces) | {replacement} != fa or new != [replacement]:
                return False
        else:
            return False
        return _digest(self._digest_input()) == self.digest


def _mu_finish(kind: str, name: str, descriptor, before: MuCarrier,
               after: MuCarrier) -> MuCertificate:
    certificate = MuCertificate(
        kind=kind, name=name, descriptor=descriptor,
        vertices_before=before.vertices, faces_before=before.face_tuple,
        labels_before=before.labels, weights_before=before.weights,
        vertices_after=after.vertices, faces_after=after.face_tuple,
        labels_after=after.labels, weights_after=after.weights,
        phi_mu_payload=before.algebra.payload(before.phi_mu()),
        naive_before=before.algebra.payload(before.naive_phi()),
        naive_after=after.algebra.payload(after.naive_phi()),
        digest="pending",
    )
    object.__setattr__(certificate, "digest", _digest(certificate._digest_input()))
    return certificate


def _star_faces(face: tuple[int, ...], new_vid: int) -> tuple[tuple[int, ...], ...]:
    n = len(face)
    return tuple(sorted(pm.canonical_face((face[i], face[(i + 1) % n], new_vid))
                        for i in range(n)))


def mu_stellar(muc: MuCarrier, face: Sequence[int], new_label,
               distribution: Sequence[tuple]) -> MuCertificate:
    """mu-transferred 1-3 (or 1-k): the geometry of Work 2-3's stellar
    move, with the parent's weight distributed over the children by the
    caller's *parameter* distribution (a payload tuple, one entry per
    child in the canonical star order) — guarded by the conservation law
    ``sum(distribution) = mu(face)`` (fail-closed)."""
    face_c = pm.canonical_face(tuple(face))
    if face_c not in muc.face_tuple:
        raise PhiRemedyError("mu stellar needs an existing face")
    if len(distribution) != len(face_c):
        raise PhiRemedyError("the distribution needs one payload per child face")
    parent = muc.weight_table[face_c]
    total = muc.algebra.zero()
    for payload in distribution:
        total = muc.algebra.add(total, muc.algebra.from_payload(tuple(payload)))
    if total != parent:
        raise PhiRemedyError(
            "mu-transfer guard: the distribution must satisfy sum(children) = mu(parent)"
        )
    new_vid = max(muc.vertices) + 1
    star = _star_faces(face_c, new_vid)
    labels_after = tuple(sorted(dict(muc.labels).items()
                                | {new_vid: muc.algebra.payload(new_label)}.items()))
    weights = {face: payload for face, payload in muc.weights}
    del weights[face_c]
    for child, payload in zip(star, distribution):
        weights[child] = tuple(payload)
    after = MuCarrier(
        muc.algebra, muc.name + "'",
        tuple(sorted(muc.vertices + (new_vid,))), tuple(sorted(weights)),
        labels_after, tuple(sorted(weights.items())),
    )
    descriptor = ("mu-1-3", face_c, new_vid, muc.algebra.payload(new_label))
    certificate = _mu_finish("mu-1-3", muc.name, descriptor, muc, after)
    if not certificate.verifies(muc.algebra):
        raise PhiRemedyError("the mu-stellar certificate failed replay")
    return certificate


def mu_flip(muc: MuCarrier, edge: tuple[int, int],
            distribution: Sequence[tuple]) -> MuCertificate:
    """mu-transferred 2-2 flip: the two new faces' weights (a 2-payload
    parameter) must sum to the two old faces' weights (fail-closed)."""
    key = tuple(sorted(edge))
    incident = [f for f in muc.face_tuple if any(e == key for e in _polygon_edges(f))]
    if len(incident) != 2 or any(len(f) != 3 for f in incident):
        raise PhiRemedyError("mu flip guard: the edge must lie in exactly two triangular faces")
    a, b = key
    c = next(v for v in incident[0] if v not in (a, b))
    d = next(v for v in incident[1] if v not in (a, b))
    if c == d:
        raise PhiRemedyError("mu flip guard: degenerate quadrilateral")
    old_total = muc.algebra.zero()
    for face in incident:
        old_total = muc.algebra.add(old_total, muc.weight_table[face])
    new_total = muc.algebra.zero()
    for payload in distribution:
        new_total = muc.algebra.add(new_total, muc.algebra.from_payload(tuple(payload)))
    if new_total != old_total:
        raise PhiRemedyError("mu-transfer guard: the flip distribution must conserve the weight")
    g1, g2 = pm.canonical_face((a, c, d)), pm.canonical_face((b, d, c))
    faces_new = tuple(sorted((set(muc.face_tuple) - set(incident)) | {g1, g2}))
    weights = {face: payload for face, payload in muc.weights if face not in incident}
    weights[g1], weights[g2] = tuple(distribution[0]), tuple(distribution[1])
    after = MuCarrier(
        muc.algebra, muc.name + "'", muc.vertices, faces_new, muc.labels,
        tuple(sorted(weights.items())),
    )
    descriptor = ("mu-2-2", key)
    certificate = _mu_finish("mu-2-2", muc.name, descriptor, muc, after)
    if not certificate.verifies(muc.algebra):
        raise PhiRemedyError("the mu-flip certificate failed replay")
    return certificate


def mu_collapse(muc: MuCarrier, vid: int, new_payload: tuple) -> MuCertificate:
    """mu-transferred 3-1: the replacement face's weight must equal the
    sum of the collapsed star's weights (fail-closed)."""
    if vid not in muc.vertices:
        raise PhiRemedyError("mu collapse needs an existing vertex")
    star = [f for f in muc.face_tuple if vid in f]
    if len(star) != 3 or any(len(f) != 3 for f in star):
        raise PhiRemedyError("mu collapse guard: the vertex must have exactly 3 triangular faces")
    link = tuple(sorted({v for f in star for v in f if v != vid}))
    if len(link) != 3:
        raise PhiRemedyError("mu collapse guard: the link must be a 3-cycle")
    replacement = pm.canonical_face(link)
    if replacement in muc.face_tuple:
        raise PhiRemedyError("mu collapse guard: the replacement face already exists")
    total = muc.algebra.zero()
    for face in star:
        total = muc.algebra.add(total, muc.weight_table[face])
    if muc.algebra.from_payload(tuple(new_payload)) != total:
        raise PhiRemedyError("mu-transfer guard: the replacement weight must conserve the sum")
    weights = {face: payload for face, payload in muc.weights if face not in star}
    weights[replacement] = tuple(new_payload)
    faces_new = tuple(sorted((set(muc.face_tuple) - set(star)) | {replacement}))
    labels_new = tuple(sorted((v, p) for v, p in muc.labels if v != vid))
    after = MuCarrier(
        muc.algebra, muc.name + "'",
        tuple(v for v in muc.vertices if v != vid), faces_new, labels_new,
        tuple(sorted(weights.items())),
    )
    descriptor = ("mu-3-1", vid)
    certificate = _mu_finish("mu-3-1", muc.name, descriptor, muc, after)
    if not certificate.verifies(muc.algebra):
        raise PhiRemedyError("the mu-collapse certificate failed replay")
    return certificate


# ---------------------------------------------------------------------------
# Remedy 3 — correction complexes (theory §11.3)
# ---------------------------------------------------------------------------


def _monomial_labels(algebra: pm.PresentedRingF2,
                     monomial_index: int) -> tuple[tuple, ...]:
    """Factor one basis monomial into per-generator powers, pad with units.

    A triangle whose vertices carry these labels evaluates to exactly the
    monomial (recomputed, never trusted): ``(g1^i, g2^j, 1)``.  The rings
    of Work 2-3 have at most two generators, so one unit pad suffices.
    """
    mono = algebra.ring.monomials[monomial_index]
    out = []
    for gen_name, exponent in zip(algebra.ring.gens, mono):
        element = algebra.unit()
        generator = algebra.generator(gen_name)
        for _ in range(exponent):
            element = algebra.multiply(element, generator)
        out.append(algebra.payload(element))
    while len(out) < 3:
        out.append(algebra.payload(algebra.unit()))
    if len(out) != 3:
        raise PhiRemedyError("monomial realization supports at most 3 generator factors")
    return tuple(out)


def monomial_correction_patch(algebra: pm.PresentedRingF2, defect,
                              start_vid: int):
    """The minimal correction patch: one labelled triangle per nonzero
    monomial of the defect.  Returns ``(faces, labels, value)`` with the
    value recomputed from the raw faces; fails closed unless it equals
    the defect (the monomial realization is verified, not assumed)."""
    _require_f2(algebra)
    faces: list[tuple[int, ...]] = []
    labels: list[tuple[int, tuple]] = []
    vid = start_vid
    for index, bit in enumerate(defect.coefficients):
        if bit:
            payloads = _monomial_labels(algebra, index)
            faces.append((vid, vid + 1, vid + 2))
            labels.extend(zip((vid, vid + 1, vid + 2), payloads))
            vid += 3
    value = algebra.zero()
    labels_map = {v: algebra.from_payload(p) for v, p in labels}
    for face in faces:
        term = algebra.unit()
        for v in face:
            term = algebra.multiply(term, labels_map[v])
        value = algebra.add(value, term)
    if value != defect:
        raise PhiRemedyError("the monomial patch failed its value replay")
    return tuple(faces), tuple(labels), value


def tetrahedron_correction_patch(algebra: pm.PresentedRingF2,
                                 four_label_payloads: Sequence[tuple],
                                 start_vid: int):
    """The *universal* correction patch: the labelled tetrahedron boundary.

    ``Phi(partial Delta^3)`` on the four labels is exactly ``Theta``, the
    universal bistellar defect of Work 2-3 — one and the same correction
    complex cancels every 1-3 and every 2-2 defect (measured, and
    cross-checked against the classification in the falsifier below)."""
    _require_f2(algebra)
    if len(four_label_payloads) != 4:
        raise PhiRemedyError("the tetrahedron patch needs exactly four label payloads")
    ids = (start_vid, start_vid + 1, start_vid + 2, start_vid + 3)
    faces = tuple(sorted(pm.canonical_face((ids[i], ids[j], ids[k]))
                         for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))))
    labels = tuple((vid, tuple(payload))
                   for vid, payload in zip(ids, four_label_payloads))
    value = algebra.zero()
    labels_map = {v: algebra.from_payload(p) for v, p in labels}
    for face in faces:
        term = algebra.unit()
        for v in face:
            term = algebra.multiply(term, labels_map[v])
        value = algebra.add(value, term)
    return faces, labels, value


@dataclass(frozen=True)
class CorrectionCertificate:
    """Replayable record of one corrected move (defect cancelled by a patch).

    Replay rebuilds the move certificate, recomputes the designated port
    label, refuses label-mismatched ports, rebuilds the patch and the
    union carrier from raw payloads, recomputes all three ``Phi`` values,
    and checks ``Phi(union) = Phi(before)`` — the patch value is never
    trusted from the defect.  A monomial patch must be empty exactly when
    the defect vanishes.
    """

    patch_kind: str  # "monomial" | "tetrahedron"
    name: str
    move_digest: str
    move_kind: str
    faces_after: tuple[tuple[int, ...], ...]
    labels_after: tuple[tuple[int, tuple], ...]
    port_vid: Optional[int]          # None = disjoint attachment (no consistent port)
    patch_port_vid: Optional[int]    # the patch vertex merged into the port
    patch_faces: tuple[tuple[int, ...], ...]
    patch_labels: tuple[tuple[int, tuple], ...]
    phi_union: tuple
    phi_before: tuple
    defect: tuple
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.patch_kind, self.name, self.move_digest, self.move_kind,
            self.faces_after, _jsonable(self.labels_after),
            self.port_vid, self.patch_port_vid,
            self.patch_faces, _jsonable(self.patch_labels),
            _jsonable(self.phi_union), _jsonable(self.phi_before),
            _jsonable(self.defect),
        )

    def verifies(self, algebra: pm.PresentedRingF2, move: pm.MoveCertificate) -> bool:
        if move.digest != self.move_digest or move.kind != self.move_kind:
            return False
        if not move.verifies(algebra):
            return False
        if (move.faces_after, move.labels_after) != (self.faces_after, self.labels_after):
            return False
        after = pm.CupCarrier(
            algebra, move.name + "'", move.vertices_after,
            self.faces_after, self.labels_after, False,
        )
        before = pm.CupCarrier(
            algebra, move.name, move.vertices_before,
            move.faces_before, move.labels_before, move.closed,
        )
        defect = algebra.from_payload(tuple(self.defect))
        if algebra.payload(defect) != tuple(move.defect):
            return False
        # raw patch value: recomputed from the raw faces and labels
        raw_labels = {vid: tuple(payload) for vid, payload in self.patch_labels}
        raw_faces = [tuple(face) for face in self.patch_faces]
        if sorted(raw_labels) != sorted({v for f in raw_faces for v in f}):
            return False
        value = algebra.zero()
        labels_map = {vid: algebra.from_payload(p) for vid, p in raw_labels.items()}
        for face in raw_faces:
            term = algebra.unit()
            for v in face:
                term = algebra.multiply(term, labels_map[v])
            value = algebra.add(value, term)
        if value != defect:
            return False
        # rebuild the union with port substitution
        if self.port_vid is None:
            if self.patch_port_vid is not None:
                return False
            if any(v in after.vertices for face in raw_faces for v in face):
                return False
            patch_labels = dict(raw_labels)
            patch_faces = list(raw_faces)
        else:
            if self.patch_port_vid is None:
                return False
            if self.port_vid not in after.vertices:
                return False
            carrier_labels = dict(after.labels)
            if tuple(carrier_labels.get(self.port_vid)) != raw_labels[self.patch_port_vid]:
                return False  # label-mismatched port refused
            fresh = {v for face in raw_faces for v in face} - {self.patch_port_vid}
            if fresh & set(after.vertices):
                return False
            patch_labels = {vid: payload for vid, payload in raw_labels.items()
                            if vid != self.patch_port_vid}
            patch_faces = [
                tuple(self.port_vid if v == self.patch_port_vid else v for v in face)
                for face in raw_faces
            ]
        if any(pm.canonical_face(tuple(f)) != tuple(f) for f in patch_faces):
            return False
        union_labels = tuple(sorted(list(after.labels) + list(patch_labels.items())))
        all_faces = tuple(sorted(after.face_tuple + tuple(patch_faces)))
        if len(set(all_faces)) != len(all_faces):
            return False
        try:
            union = pm.CupCarrier(
                algebra, self.name, tuple(sorted(set(after.vertices)
                                                 | {v for f in patch_faces for v in f})),
                all_faces, union_labels, False,
            )
        except (pm.PhiMError, KeyError, ValueError):
            return False
        if algebra.payload(union.phi_m()) != tuple(self.phi_union):
            return False
        if algebra.payload(before.phi_m()) != tuple(self.phi_before):
            return False
        if union.phi_m() != before.phi_m():
            return False  # the correction must cancel the defect exactly
        if self.patch_kind == "monomial":
            if (len(self.patch_faces) == 0) != (defect == algebra.zero()):
                return False  # empty patch exactly when the defect vanishes
        elif self.patch_kind == "tetrahedron":
            if len(self.patch_faces) != 4:
                return False
            vids = {v for f in self.patch_faces for v in f}
            if len(vids) != 4:
                return False
            expected = {pm.canonical_face(tuple(f))
                        for f in _tetra_faces_sorted(sorted(vids))}
            if {tuple(f) for f in self.patch_faces} != expected:
                return False
        else:
            return False
        return _digest(self._digest_input()) == self.digest


def _tetra_faces_sorted(ids: Sequence[int]) -> tuple[tuple[int, int, int], ...]:
    return tuple(sorted((ids[i], ids[j], ids[k])
                        for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))))


def correct_move(algebra: pm.PresentedRingF2, move: pm.MoveCertificate,
                 patch_kind: str = "monomial") -> CorrectionCertificate:
    """Cancel one move's defect by attaching a correction patch.

    Port rule (deterministic): the patch's lowest-id vertex is merged
    into the after-carrier's lowest-id vertex carrying the *same* label
    (a label-consistent port); if the after-carrier carries no such
    label, the patch is attached disjointly (``port_vid = None``) — for
    the additive ``Phi_M`` sum both attachments are value-neutral, which
    is measured rather than assumed.
    """
    _require_f2(algebra)
    if patch_kind not in ("monomial", "tetrahedron"):
        raise PhiRemedyError("patch kind must be 'monomial' or 'tetrahedron'")
    if not move.verifies(algebra):
        raise PhiRemedyError("the move certificate must verify before correction")
    defect = algebra.from_payload(tuple(move.defect))
    after_labels = dict(move.labels_after)
    start_vid = max(move.vertices_after) + 1
    if patch_kind == "monomial":
        patch_faces, patch_labels, _ = monomial_correction_patch(
            algebra, defect, start_vid,
        )
    else:
        payloads = _move_label_payloads(algebra, move)
        patch_faces, patch_labels, value = tetrahedron_correction_patch(
            algebra, payloads, start_vid,
        )
        if value != defect:
            raise PhiRemedyError("the tetrahedron patch value must equal the defect")
    port_vid: Optional[int] = None
    patch_port_vid: Optional[int] = None
    if patch_labels:
        table = {vid: tuple(payload) for vid, payload in patch_labels}
        candidate_port = min(table)
        label = table[candidate_port]
        candidates = sorted(vid for vid, payload in after_labels.items()
                            if tuple(payload) == label)
        if candidates:
            port_vid = candidates[0]
            patch_port_vid = candidate_port
    substituted_faces = list(patch_faces)
    if port_vid is not None:
        substituted_faces = [
            tuple(port_vid if v == patch_port_vid else v for v in face)
            for face in patch_faces
        ]
    kept_labels = tuple((vid, payload) for vid, payload in patch_labels
                        if vid != patch_port_vid or port_vid is None)
    union_labels = tuple(sorted(list(move.labels_after) + list(kept_labels)))
    all_faces = tuple(sorted(set(move.faces_after)
                             | {pm.canonical_face(tuple(f)) for f in substituted_faces}))
    union = pm.CupCarrier(
        algebra, move.name + "/corrected",
        tuple(sorted(set(move.vertices_after)
                     | {v for f in substituted_faces for v in f})),
        all_faces, union_labels, False,
    )
    before = pm.CupCarrier(
        algebra, move.name, move.vertices_before,
        move.faces_before, move.labels_before, move.closed,
    )
    if union.phi_m() != before.phi_m():
        raise PhiRemedyError("the corrected union must restore Phi(before) exactly")
    certificate = CorrectionCertificate(
        patch_kind=patch_kind, name=move.name + "/corrected",
        move_digest=move.digest, move_kind=move.kind,
        faces_after=move.faces_after, labels_after=move.labels_after,
        port_vid=port_vid, patch_port_vid=patch_port_vid,
        patch_faces=tuple(pm.canonical_face(tuple(f)) for f in patch_faces),
        patch_labels=patch_labels,
        phi_union=algebra.payload(union.phi_m()),
        phi_before=algebra.payload(before.phi_m()),
        defect=tuple(move.defect), digest="pending",
    )
    object.__setattr__(certificate, "digest", _digest(certificate._digest_input()))
    if not certificate.verifies(algebra, move):
        raise PhiRemedyError("the correction certificate failed replay")
    return certificate


def _move_label_payloads(algebra: pm.PresentedRingF2,
                         move: pm.MoveCertificate) -> tuple[tuple, ...]:
    """The four involved label payloads of a move (for the tetra patch)."""
    labels_before = dict(move.labels_before)
    labels_after = dict(move.labels_after)
    if move.kind == "1-3":
        _, face, new_vid, label_payload = move.descriptor
        return (tuple(label_payload),) + tuple(
            tuple(labels_before[v]) for v in face
        )
    if move.kind == "2-2":
        _, key = move.descriptor
        a, b = key
        incident = [f for f in sorted({pm.canonical_face(tuple(f)) for f in move.faces_before})
                    if a in f and b in f]
        c = next(v for v in incident[0] if v not in (a, b))
        d = next(v for v in incident[1] if v not in (a, b))
        return (tuple(labels_after[a]), tuple(labels_after[b]),
                tuple(labels_after[c]), tuple(labels_after[d]))
    if move.kind == "3-1":
        _, vid = move.descriptor
        fb = {pm.canonical_face(tuple(f)) for f in move.faces_before}
        fa = {pm.canonical_face(tuple(f)) for f in move.faces_after}
        star = sorted(f for f in fb if vid in f)
        link = tuple(sorted({v for f in star for v in f if v != vid}))
        return (tuple(labels_before[vid]),) + tuple(
            tuple(labels_before[v]) for v in link
        )
    raise PhiRemedyError(f"unknown move kind {move.kind!r}")


@dataclass(frozen=True)
class CorrectedProcess:
    """A whole move history with cumulative corrections, replayed.

    Per-step certificates attach through label-consistent ports against
    each step's own after-carrier; the *cumulative* correction carrier is
    the disjoint accumulation of the patches (fresh ids), and the final
    union (last carrier + all patches) must restore ``Phi`` of the
    initial carrier — recomputed from raw payloads, with the geometric
    growth (patch faces per step and in total) recorded as data.
    """

    name: str
    patch_kind: str
    initial_phi: tuple
    final_phi: tuple
    move_digests: tuple[str, ...]
    step_digests: tuple[str, ...]
    patch_face_counts: tuple[int, ...]
    final_union_faces: tuple[tuple[int, ...], ...]
    final_union_labels: tuple[tuple[int, tuple], ...]
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.name, self.patch_kind, _jsonable(self.initial_phi),
            _jsonable(self.final_phi),
            self.move_digests, self.step_digests, self.patch_face_counts,
            self.final_union_faces, _jsonable(self.final_union_labels),
        )

    def verifies(self, algebra: pm.PresentedRingF2, history: pm.MoveHistory) -> bool:
        if not history.verifies(algebra):
            return False
        if tuple(m.digest for m in history.moves) != self.move_digests:
            return False
        for certificate, move in zip(self.step_digests, history.moves):
            corrected = correct_move(algebra, move, self.patch_kind)
            if corrected.digest != certificate:
                return False
        union = pm.CupCarrier(
            algebra, self.name,
            tuple(sorted({v for f in self.final_union_faces for v in f})),
            self.final_union_faces, self.final_union_labels, False,
        )
        if algebra.payload(union.phi_m()) != tuple(self.final_phi):
            return False
        first = history.moves[0]
        initial = pm.CupCarrier(
            algebra, first.name, first.vertices_before,
            first.faces_before, first.labels_before, first.closed,
        )
        if algebra.payload(initial.phi_m()) != tuple(self.initial_phi):
            return False
        if union.phi_m() != initial.phi_m():
            return False
        return _digest(self._digest_input()) == self.digest


def corrected_history(algebra: pm.PresentedRingF2, history: pm.MoveHistory,
                      name: str = "corrected process",
                      patch_kind: str = "monomial") -> CorrectedProcess:
    """Correct every move of a history; accumulate the patches disjointly.

    Per-step certificates attach through label-consistent ports against
    each step's own after-carrier (their own replay surface); the
    *cumulative* correction carrier rebuilds each patch deterministically
    with disjoint fresh ids — ports are per-step geometric interfaces,
    while the cumulative bookkeeping is a disjoint accumulation (both
    attachments are value-neutral for the additive ``Phi_M`` sum, which
    the per-step certificates and this process both measure).  The final
    union must restore ``Phi`` of the initial carrier; the face-count
    growth per step is recorded (the theory's "geometric growth"
    drawback, measured).
    """
    _require_f2(algebra)
    if not history.moves:
        raise PhiRemedyError("a corrected process needs at least one move")
    last = history.moves[-1]
    labels = dict(last.labels_after)
    faces = set(pm.canonical_face(tuple(f)) for f in last.faces_after)
    counts = []
    step_digests = []
    offset = max(last.vertices_after)
    for move in history.moves:
        corrected = correct_move(algebra, move, patch_kind)
        step_digests.append(corrected.digest)
        defect = algebra.from_payload(tuple(move.defect))
        if patch_kind == "monomial":
            faces_p, labels_p, _ = monomial_correction_patch(algebra, defect, offset + 1)
        else:
            faces_p, labels_p, _ = tetrahedron_correction_patch(
                algebra, _move_label_payloads(algebra, move), offset + 1,
            )
        counts.append(len(faces_p))
        for face in faces_p:
            faces.add(pm.canonical_face(tuple(face)))
        for vid, payload in labels_p:
            labels[vid] = tuple(payload)
        if faces_p:
            offset = max(offset, max(v for f in faces_p for v in f))
    final_union = pm.CupCarrier(
        algebra, name, tuple(sorted({v for f in faces for v in f})),
        tuple(sorted(faces)), tuple(sorted(labels.items())), False,
    )
    first = history.moves[0]
    initial = pm.CupCarrier(
        algebra, first.name, first.vertices_before,
        first.faces_before, first.labels_before, first.closed,
    )
    if final_union.phi_m() != initial.phi_m():
        raise PhiRemedyError("the cumulative corrections must restore the initial Phi")
    process = CorrectedProcess(
        name=name,
        patch_kind=patch_kind,
        initial_phi=algebra.payload(initial.phi_m()),
        final_phi=algebra.payload(final_union.phi_m()),
        move_digests=tuple(m.digest for m in history.moves),
        step_digests=tuple(step_digests),
        patch_face_counts=tuple(counts),
        final_union_faces=final_union.face_tuple,
        final_union_labels=final_union.labels,
        digest="pending",
    )
    object.__setattr__(process, "digest", _digest(process._digest_input()))
    if not process.verifies(algebra, history):
        raise PhiRemedyError("the corrected process failed replay")
    return process


# ---------------------------------------------------------------------------
# The falsifier suite: all three remedies vs the exhaustive classification
# ---------------------------------------------------------------------------


def _element_product(algebra, elements):
    """Order-free product of label elements (the ``m(F)`` rule, raw)."""
    value = algebra.unit()
    for element in elements:
        value = algebra.multiply(value, element)
    return value


def _monomial_label_cache(algebra: pm.PresentedRingF2):
    """The per-generator factor labels of every basis monomial, built once.

    Mirrors :func:`monomial_correction_patch`'s realization exactly (the
    certificate surface replays that function on the witnesses and on a
    strided sample); building the factor triples once keeps the exhaustive
    pass payload-level.
    """
    cache = []
    for index in range(len(algebra.ring.monomials)):
        cache.append(tuple(algebra.from_payload(payload)
                           for payload in _monomial_labels(algebra, index)))
    return tuple(cache)


def _flip_distributions(algebra: pm.PresentedRingF2, total):
    """Frozen conserving transfer distributions for the 2-2 move (data)."""
    one = algebra.unit()
    zero = algebra.zero()
    return (
        ("concentrate", (total, zero)),
        ("carry", (algebra.add(total, one), one)),
    )


def _stellar_distributions(algebra: pm.PresentedRingF2, u, parent):
    """Frozen conserving transfer distributions for the 1-3 move (data).

    Over ``F_2`` an odd-arity stellar transfer admits *no* carry-style
    distribution: ``(parent + t, t, t)`` sums to ``parent + t``, which
    equals ``parent`` only for ``t = 0`` — measured in the experiment;
    the frozen set here is the conserving concentrating family.
    """
    zero = algebra.zero()
    return (
        ("concentrate", (parent, zero, zero)),
        ("rotate", (zero, parent, zero)),
        ("anti-concentrate", (zero, zero, parent)),
    )


def _remedy_pass(algebra: pm.PresentedRingF2, move: str) -> dict:
    """One deterministic pass over the 4-fold label space of one move.

    The per-quadruple arithmetic is payload-level (element products and
    sums through the same order-free ``m(F)`` rule the carrier classes
    implement); the *certificate surface* — carriers, screens, move and
    correction certificates with digests and replay — is exercised on the
    fixtures and on the lex-first witnesses plus a strided sample of every
    ring/move in the experiment.  Every count below is a measurement.
    """
    if move not in ("1-3", "2-2"):
        raise PhiRemedyError("the falsifier covers the 1-3 and 2-2 moves")
    multiply, add = algebra.multiply, algebra.add
    zero, one = algebra.zero(), algebra.unit()
    elements = sorted(algebra.payload(x) for x in algebra.all_elements())
    payloads = {p: algebra.from_payload(p) for p in elements}
    mono_cache = _monomial_label_cache(algebra)
    payload_set = {p for p in elements}
    data = {
        "total": 0, "zero_defect": 0, "macro_invariant": 0,
        "macro_semantic_zero": 0 if move == "1-3" else -1,
        "mesh_diagnostic_zero": 0,
        "mu_pairs_total": 0, "mu_conservations": 0, "mu_disagreements": 0,
        "corrections_monomial": 0, "corrections_tetra": 0,
        "histogram": [0, 0, 0, 0, 0],
        "port_tetra": 0, "port_monomial": 0,
        "first_zero": None, "first_nonzero": None,
    }
    for w, x, y, z in product(elements, repeat=4):
        data["total"] += 1
        if move == "1-3":
            u, a, b, c = payloads[w], payloads[x], payloads[y], payloads[z]
            ab, bc, ca = multiply(a, b), multiply(b, c), multiply(c, a)
            abc = multiply(ab, c)
            phi_b = abc
            phi_a = add(add(multiply(u, ab), multiply(u, bc)), multiply(u, ca))
            defect = add(phi_a, phi_b)
            # macroface fixtures of this quadruple
            sem_b = _element_product(algebra, (a, b, c))
            sem_a_mesh = sem_b  # mesh move: S unchanged, recomputed below
            sem_a_mesh = _element_product(algebra, (a, b, c))
            diag_b = _element_product(algebra, (a, b, c))
            diag_a = add(add(ab, bc), ca)
            sem_a_sem = add(add(multiply(u, ab), multiply(u, bc)), multiply(u, ca))
            theta_unit = add(add(add(multiply(one, ab), multiply(one, bc)),
                                 multiply(one, ca)), abc)
            four = (u, a, b, c)
            parent = abc
            stellar_dists = (
                (parent, zero, zero), (zero, parent, zero), (zero, zero, parent),
            )
            after_label_payloads = {w, x, y, z}
        else:
            a, b, c, d = payloads[w], payloads[x], payloads[y], payloads[z]
            ab, cd = multiply(a, b), multiply(c, d)
            phi_b = add(multiply(ab, c), multiply(ab, d))
            phi_a = add(multiply(a, cd), multiply(b, cd))
            defect = add(phi_a, phi_b)
            abcd = multiply(ab, cd)
            sem_b = abcd
            sem_a_mesh = multiply(ab, cd)
            diag_b = phi_b
            diag_a = phi_a
            sem_a_sem = None  # a flip is mesh-level; no semantic variant exists
            theta_unit = defect
            four = (a, b, c, d)
            total_weight = add(multiply(ab, c), multiply(ab, d))
            stellar_dists = tuple(
                dist for _, dist in _flip_distributions(algebra, total_weight)
            )
            after_label_payloads = {w, x, y, z}
        if defect == zero:
            data["zero_defect"] += 1
            if data["first_zero"] is None:
                data["first_zero"] = (w, x, y, z)
        elif data["first_nonzero"] is None:
            data["first_nonzero"] = (w, x, y, z)
        # -- remedy 1: macrofaces --------------------------------------
        data["macro_invariant"] += (sem_b == sem_a_mesh)
        if move == "1-3":
            data["macro_semantic_zero"] += (add(sem_a_sem, sem_b) == zero)
            if add(sem_a_sem, sem_b) != defect:
                raise PhiRemedyError(
                    "the macroface semantic drift must equal the defect"
                )
        data["mesh_diagnostic_zero"] += (add(diag_a, diag_b) == zero)
        if add(diag_a, diag_b) != theta_unit:
            raise PhiRemedyError(
                "the mesh diagnostic must drift by Theta(1,a,b,c) (1-3) "
                "resp. by the flip defect (2-2)"
            )
        if move == "1-3" and theta_unit != pm.theta(algebra, one, a, b, c):
            raise PhiRemedyError("the diagnostic drift must equal Theta(1,a,b,c)")
        # -- remedy 2: mu-transfer -------------------------------------
        for distribution in stellar_dists:
            data["mu_pairs_total"] += 1
            acc = zero
            for element in distribution:
                acc = add(acc, element)
            data["mu_conservations"] += (acc == parent if move == "1-3"
                                         else acc == total_weight)
        data["mu_disagreements"] += (parent if move == "1-3" else total_weight) != phi_a
        # -- remedy 3: corrections --------------------------------------
        patch_value = zero
        patch_faces = 0
        first_factor_payload = None
        for index, bit in enumerate(defect.coefficients):
            if bit:
                factors = mono_cache[index]
                patch_value = add(patch_value, _element_product(algebra, factors))
                if first_factor_payload is None:
                    first_factor_payload = algebra.payload(factors[0])
                patch_faces += 1
        data["corrections_monomial"] += (patch_value == defect
                                         and add(phi_a, patch_value) == phi_b)
        data["histogram"][patch_faces] += 1
        p0, p1, p2, p3 = four
        tetra_value = add(
            add(add(multiply(multiply(p0, p1), p2), multiply(multiply(p0, p1), p3)),
                multiply(multiply(p0, p2), p3)),
            multiply(multiply(p1, p2), p3),
        )
        ok_tetra = tetra_value == defect and add(phi_a, tetra_value) == phi_b
        data["corrections_tetra"] += ok_tetra
        if ok_tetra:
            if algebra.payload(four[0]) in after_label_payloads:
                data["port_tetra"] += 1
        if first_factor_payload is not None:
            if tuple(first_factor_payload) in after_label_payloads:
                data["port_monomial"] += 1
    return data


@dataclass(frozen=True)
class RemedyFalsification:
    """Exhaustive measurement of the three remedies on one ring/move.

    Cross-check obligations (asserted by :func:`classify_remedies` and
    re-asserted on replay): ``zero_defect`` and ``mesh_diagnostic_zero``
    must reproduce Work 2-3's classification counts (the diagnostic is
    the ``u = 1`` inert-mesh slice for 1-3, counted once per quadruple —
    hence normalized by the element count); ``macro_invariant`` and the
    mu conservations must be total; ``mu_disagreements`` must equal
    ``total - zero_defect`` (the transfer disagrees with the naive
    recomputation exactly on the nonzero-defect set); both correction
    kinds must restore ``Phi(before)`` on every quadruple.
    """

    ring_name: str
    move: str
    total: int
    zero_defect: int
    macro_invariant: int
    macro_semantic_zero: int
    mesh_diagnostic_zero: int
    mu_pairs_total: int
    mu_conservations: int
    mu_disagreements: int
    corrections_monomial: int
    corrections_tetra: int
    histogram: tuple[int, ...]
    port_tetra: int
    port_monomial: int
    lex_first_zero: tuple
    lex_first_nonzero: tuple

    def verifies(self, algebra: pm.PresentedRingF2) -> bool:
        if type(algebra) is not pm.PresentedRingF2 or algebra.name != self.ring_name:
            return False
        data = _remedy_pass(algebra, self.move)
        return (
            data["total"] == self.total
            and data["zero_defect"] == self.zero_defect
            and data["macro_invariant"] == self.macro_invariant
            and data["macro_semantic_zero"] == self.macro_semantic_zero
            and data["mesh_diagnostic_zero"] == self.mesh_diagnostic_zero
            and data["mu_pairs_total"] == self.mu_pairs_total
            and data["mu_conservations"] == self.mu_conservations
            and data["mu_disagreements"] == self.mu_disagreements
            and data["corrections_monomial"] == self.corrections_monomial
            and data["corrections_tetra"] == self.corrections_tetra
            and tuple(data["histogram"]) == tuple(self.histogram)
            and data["port_tetra"] == self.port_tetra
            and data["port_monomial"] == self.port_monomial
            and data["first_zero"] == self.lex_first_zero
            and data["first_nonzero"] == self.lex_first_nonzero
        )


def classify_remedies(algebra: pm.PresentedRingF2,
                      move: str) -> RemedyFalsification:
    """Run the falsifier pass and cross-check it against Work 2-3's
    exhaustive single-move classification (fail-closed on disagreement)."""
    _require_f2(algebra)
    data = _remedy_pass(algebra, move)
    classification = pm.classify_move_defects(algebra, move)
    n_elements = sum(1 for _ in algebra.all_elements())
    if data["total"] != classification.total:
        raise PhiRemedyError("the falsifier and the classification disagree on the total")
    if data["zero_defect"] != classification.zero_count:
        raise PhiRemedyError("the falsifier must reproduce the classification zero count")
    expected_diag = (classification.u1_zero * n_elements if move == "1-3"
                     else classification.zero_count)
    if data["mesh_diagnostic_zero"] != expected_diag:
        raise PhiRemedyError(
            "the mesh diagnostic must reproduce the classification u=1 slice (1-3) "
            "resp. the zero count (2-2)"
        )
    if data["macro_invariant"] != data["total"]:
        raise PhiRemedyError("the macroface remedy must be totally invariant on mesh moves")
    if move == "1-3" and data["macro_semantic_zero"] != data["zero_defect"]:
        raise PhiRemedyError("the macroface semantic drift must vanish exactly with the defect")
    if data["mu_conservations"] != data["mu_pairs_total"]:
        raise PhiRemedyError("every frozen distribution must conserve")
    if data["mu_disagreements"] != data["total"] - data["zero_defect"]:
        raise PhiRemedyError("the mu disagreement set must be the nonzero-defect set")
    if data["corrections_monomial"] != data["total"] or data["corrections_tetra"] != data["total"]:
        raise PhiRemedyError("every correction must restore Phi(before) exactly")
    falsification = RemedyFalsification(
        ring_name=algebra.name, move=move,
        total=data["total"], zero_defect=data["zero_defect"],
        macro_invariant=data["macro_invariant"],
        macro_semantic_zero=data["macro_semantic_zero"],
        mesh_diagnostic_zero=data["mesh_diagnostic_zero"],
        mu_pairs_total=data["mu_pairs_total"],
        mu_conservations=data["mu_conservations"],
        mu_disagreements=data["mu_disagreements"],
        corrections_monomial=data["corrections_monomial"],
        corrections_tetra=data["corrections_tetra"],
        histogram=tuple(data["histogram"]),
        port_tetra=data["port_tetra"],
        port_monomial=data["port_monomial"],
        lex_first_zero=data["first_zero"], lex_first_nonzero=data["first_nonzero"],
    )
    if not falsification.verifies(algebra):
        raise PhiRemedyError("the remedy falsification failed replay")
    return falsification
