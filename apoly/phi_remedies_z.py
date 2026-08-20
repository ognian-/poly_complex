"""The three subdivision remedies over ``Z`` (lineage 2, Work 2-21;
charter path P6 continuation; ``work2-20.md`` section 8 named this the
natural Z-flavoured probe of the move-invariance problem: the Work-2-6
remedy falsifier suite over ``Z``, where the even defects live).

Work 2-6 built the theory's three remedies (semantic macrofaces,
mu-transfer, correction complexes) over the frozen ``F_2`` rings and
measured each against the exhaustive single-move classification.  Work
2-20 then measured the signed defects over ``Z``: the stellar defect
``(AB+AC+BC)U - ABC`` and the flip defect ``ACD+BCD-ABC-ABD`` — each the
tetrahedral boundary sum *minus twice the killed faces*, with an even
(``F_2``-blind) part that the ``F_2`` layer never saw.  This module asks
the falsifier question again over ``Z``: **do the remedies still restore
``Phi`` when the correction must cancel the odd and even parts
separately?**  Answer, as measured data (every line fail-closed and
replayable):

* **Macrofaces over Z** (:class:`MacrofaceCarrierZ`): mesh moves are
  still totally invariant (the evaluation domain is untouched), and the
  diagnostic still drifts — but the drift is the defect *with the inert
  vertex read as the unit*, which over ``Z`` differs from
  ``Theta_Z(1,a,b,c)`` by exactly ``2*abc`` (the killed term): the
  Work-2-6 identification "diagnostic drift = Theta" is an ``F_2``
  phenomenon.  The polygon fold is frozen as the Work-2-3 canonical
  tuple (triangles: ascending; ``n``-gons: the lex-smallest
  rotation/reversal representative) and the **polygon permutation law**
  is measured (every permutation of a witness fold reproduces the value
  up to the Koszul sign — the reversal of a polygon with two odd labels
  flips the sign: a pure convention statement, now screened).
* **mu-transfer over Z** (:class:`MuCarrierZ`): the conservation law is
  guarded exactly as over ``F_2``, but the ``F_2`` frozen *carry*
  distribution ``(total+1, 1)`` is **refused** (``2 != 0`` over ``Z``),
  no uniform carry ``(child+t, ..., child+t)`` conserves at ANY arity
  (``n t = 0`` forces ``t = 0``), and a full **antisymmetric transfer
  lattice** ``(x, total-x)`` appears (invisible over ``F_2``, where it
  collapses to the concentrating placements).  Weights may go negative —
  recorded data, never repaired.
* **Correction complexes over Z**: the patch value must be
  ``-defect_Z`` (the ``F_2`` sign was invisible), and the Work-2-6
  *universal tetrahedron patch alone no longer cancels: its value is
  ``Theta_Z``, the residual against ``-defect`` is exactly
  ``2 * star`` (the born faces' value) — the universality is an ``F_2``
  phenomenon.  The ``Z`` correction is necessarily a **signed 2-chain**
  (:class:`SignedPatch`: labelled triangles with integer
  multiplicities): the minimal monomial patch (one triangle per nonzero
  monomial, multiplicity ``-c``; empty exactly when the defect
  vanishes), or the universal composite (tetrahedron patch + the
  ``(-2) x star`` chain — value screened on every quadruple).  Under
  the frozen port rule (patch ids start above every carrier id; the
  patch's LOWEST vertex merges into the carrier's lowest same-label
  vertex) the substituted vertex is always globally smallest, so port
  value-preservation is AUTOMATIC over ``Z`` (measured on every
  candidate port); the reordering hazard — a port vertex landing
  BETWEEN the remaining patch vertices, flipping the fold's Koszul
  sign — is exhibited as measured data outside the rule, and the
  certificate screen keeps the rule honest.
* **The falsifier** (:func:`classify_remedies_z`): one deterministic
  pass per ring/move over the declared element boxes (the Work-2-20
  generator boxes; the point ring additionally gets the declared
  integer box), counting every remedy behaviour and cross-checked
  against Work 2-20's ``classify_z_defects`` (zero/even counts and
  lex-first witnesses must agree — the same box, the same order).

Scope guards (Work 2-21 nonclaims, honored): no invariance *claim* —
every invariance here is a measured, replayed count on the declared
boxes/fixtures; the classifications are box-scoped (the rings are
infinite; ``Z``-multilinearity of the defects is screened in Work 2-20);
no exhaustive multi-move classification; no ``Z`` labels on
non-orientable carriers (charter repair D2); no state sums, no
``K^vee``, no covers, no rewrite systems, no arithmetic-move
combinations (P12), no ``Phi``-recovery claims (W58), no succinctness
claims (W91 — the signed correction mass is the measured opposite).
Anti-forgery discipline (Work 79): no certificate consults ``Phi`` or
any polynomial-equality oracle; every tampered certificate, illegal
move, non-conserving transfer, or forged patch fails closed with
:class:`PhiRemedyZError`.  This module only reads the frozen modules
(``apoly.phi_m``, ``apoly.phi_z``) and never mutates them.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from itertools import permutations
from typing import Optional, Sequence

from apoly import phi_m as pm
from apoly import phi_z as pz

__all__ = [
    "PhiRemedyZError",
    "MacrofaceCarrierZ",
    "MeshCertificateZ",
    "mesh_stellar_z",
    "mesh_flip_z",
    "mesh_collapse_z",
    "SemanticCertificateZ",
    "semantic_stellar_z",
    "macroface_from_cup",
    "pair_triangles_to_quads_z",
    "PolygonPermutationRow",
    "polygon_permutation_row",
    "MuCarrierZ",
    "mu_from_cup_z",
    "MuCertificateZ",
    "mu_stellar_z",
    "mu_flip_z",
    "mu_collapse_z",
    "stellar_distributions_z",
    "flip_distributions_z",
    "uniform_carry_census",
    "SignedPatch",
    "monomial_factors_z",
    "signed_monomial_patch",
    "tetra_patch_z",
    "universal_patch_z",
    "CorrectionCertificateZ",
    "correct_move_z",
    "CorrectedProcessZ",
    "corrected_history_z",
    "ZRemedyFalsification",
    "classify_remedies_z",
    "remedies_z_table",
]


class PhiRemedyZError(ValueError):
    """Fail-closed error raised before any Z-remedy fact is advertised."""


def _jsonable(value):
    if isinstance(value, tuple):
        return tuple(_jsonable(v) for v in value)
    if isinstance(value, list):
        return [_jsonable(v) for v in value]
    return value


def _digest(payload) -> str:
    import json

    return sha256(json.dumps(_jsonable(payload)).encode("utf-8")).hexdigest()


def _require_ring(algebra) -> pz.GradedZRing:
    if type(algebra) is not pz.GradedZRing:
        raise PhiRemedyZError("the Z remedies are stated over the GradedZRing instances only")
    return algebra


def _fold(ring, elements):
    """The left-to-right cup fold of an ordered label sequence."""
    value = ring.unit()
    for element in elements:
        value = ring.multiply(value, element)
    return value


def _scale_element(ring, element, factor: int):
    return ring.from_payload(tuple(factor * c for c in ring.payload(element)))


def _ascending_face_value(ring, label_by_id, face_ids):
    return _fold(ring, [label_by_id[v] for v in sorted(face_ids)])


# ---------------------------------------------------------------------------
# Polygon machinery (ring-agnostic combinatorics, mirroring Work 2-6)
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


def _check_polygon_mesh(poly, triangles, inert_allowed) -> None:
    """Fail-closed screen: ``triangles`` triangulates the polygon ``poly``
    (mirrors the frozen Work-2-6 screen: polygon edges covered once,
    every other mesh edge interior of degree 2)."""
    if not triangles:
        raise PhiRemedyZError("a polygon needs a nonempty mesh")
    allowed = set(poly) | set(inert_allowed)
    canonical = []
    for tri in triangles:
        if len(tri) != 3:
            raise PhiRemedyZError("mesh cells are triangles")
        t = pm.canonical_face(tuple(tri))
        if t != tuple(tri):
            raise PhiRemedyZError("mesh triangles must be given in canonical form")
        if any(v not in allowed for v in t):
            raise PhiRemedyZError(
                f"mesh triangle {tuple(tri)!r} references a vertex outside its polygon"
            )
        canonical.append(t)
    counts = _mesh_edge_counts(canonical)
    for edge in _polygon_edges(poly):
        if counts.get(edge, 0) != 1:
            raise PhiRemedyZError(f"polygon edge {edge} is not covered exactly once by its mesh")
    for edge, count in counts.items():
        if edge not in _polygon_edges(poly) and count != 2:
            raise PhiRemedyZError(
                f"mesh edge {edge} is not interior-of-degree-2 (count {count})"
            )


# ---------------------------------------------------------------------------
# Remedy 1 over Z — semantic macrofaces
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class MacrofaceCarrierZ:
    """``tau(S)`` over one ``Z`` ring: polygonal semantic cells (each a
    canonical cyclic vertex tuple — the frozen fold order) plus an inert
    mesh triangulating each cell.  ``Phi_semantic`` folds each cell along
    its canonical tuple (the declared extension of the Work-2-20 ordered
    -face convention to ``n``-gons); ``Phi_mesh`` (the diagnostic) folds
    each mesh triangle's *semantic* labels in ascending vertex order."""

    ring: pz.GradedZRing
    name: str
    polygons: tuple[tuple[int, ...], ...]
    labels: tuple[tuple[int, tuple], ...]
    mesh: tuple[tuple[tuple[int, ...], ...], ...]
    inert: tuple[int, ...]
    closed: bool = False

    def __post_init__(self) -> None:
        _require_ring(self.ring)
        if type(self.name) is not str or not self.name:
            raise PhiRemedyZError("a macroface carrier needs a name")
        if not self.polygons or len(self.mesh) != len(self.polygons):
            raise PhiRemedyZError("one mesh per polygon is required")
        canonical_polys = []
        for poly in self.polygons:
            canonical = pm.canonical_face(tuple(poly))
            if canonical != tuple(poly):
                raise PhiRemedyZError("semantic cells must be given in canonical form")
            canonical_polys.append(canonical)
        if len(set(canonical_polys)) != len(canonical_polys):
            raise PhiRemedyZError("semantic cells must be pairwise distinct")
        table = dict(self.labels)
        if len(table) != len(self.labels):
            raise PhiRemedyZError("labels must be given once per vertex")
        semantic = sorted({v for poly in canonical_polys for v in poly})
        if sorted(table) != semantic:
            raise PhiRemedyZError(
                "every semantic vertex carries exactly one label (no inert labels)"
            )
        for _, payload in self.labels:
            self.ring.from_payload(payload)
        if tuple(sorted(self.inert)) != self.inert or len(set(self.inert)) != len(self.inert):
            raise PhiRemedyZError("inert ids must be a sorted tuple without repeats")
        if set(self.inert) & set(semantic):
            raise PhiRemedyZError("an inert vertex cannot be a polygon vertex")
        for vid in self.inert:
            homes = [k for k, tris in enumerate(self.mesh) if any(vid in t for t in tris)]
            if len(homes) != 1:
                raise PhiRemedyZError(
                    f"inert vertex {vid} must be used in exactly one polygon's mesh"
                )
        for poly, triangles in zip(canonical_polys, self.mesh):
            home_inert = tuple(v for v in self.inert if any(v in t for t in triangles))
            _check_polygon_mesh(poly, triangles, home_inert)
        if self.closed:
            counts: dict[tuple[int, int], int] = {}
            for poly in canonical_polys:
                for edge in _polygon_edges(poly):
                    counts[edge] = counts.get(edge, 0) + 1
            if not counts or any(value != 2 for value in counts.values()):
                raise PhiRemedyZError(
                    "a macroface carrier declared closed failed its screen"
                )

    # -- the two evaluations -----------------------------------------------
    @property
    def canonical_polygons(self) -> tuple[tuple[int, ...], ...]:
        return tuple(pm.canonical_face(tuple(poly)) for poly in self.polygons)

    def polygon_value(self, poly: Sequence[int]):
        """``m(P)`` — the fold along the canonical tuple (the frozen order)."""
        labels = {vid: self.ring.from_payload(payload) for vid, payload in self.labels}
        if pm.canonical_face(tuple(poly)) != tuple(poly):
            raise PhiRemedyZError("polygon_value folds the canonical tuple")
        return _fold(self.ring, [labels[vid] for vid in poly])

    def phi_semantic(self):
        total = self.ring.zero()
        for poly in self.canonical_polygons:
            total = self.ring.add(total, self.polygon_value(poly))
        return total

    def phi_mesh_diagnostic(self):
        """The diagnostic: sum over mesh triangles of the ascending fold of
        the triangle's *semantic* labels (inert vertices excluded)."""
        labels = {vid: self.ring.from_payload(payload) for vid, payload in self.labels}
        total = self.ring.zero()
        for triangles in self.mesh:
            for tri in triangles:
                total = self.ring.add(
                    total,
                    _fold(self.ring, [labels[vid] for vid in sorted(tri) if vid in labels]),
                )
        return total


def macroface_from_cup(carrier: pm.CupCarrier) -> MacrofaceCarrierZ:
    """The trivial coarsening: every (TRIANGULAR) carrier face is its own
    semantic cell with itself as mesh (no inert vertices); a polygonal
    face needs an explicit mesh — refused here, fail-closed)."""
    _require_ring(carrier.algebra)
    if any(len(face) != 3 for face in carrier.face_tuple):
        raise PhiRemedyZError(
            "the trivial coarsening needs triangular faces; declare an explicit mesh"
        )
    return MacrofaceCarrierZ(
        carrier.algebra, carrier.name + "/semantic",
        carrier.face_tuple, carrier.labels,
        tuple((face,) for face in carrier.face_tuple), (), carrier.closed,
    )


def pair_triangles_to_quads_z(triangles) -> tuple[tuple[int, ...], ...]:
    """Deterministically pair triangles sharing an edge into quad cells
    (the Work-2-6 greedy coarsening, mirrored; ring-agnostic)."""
    faces = sorted(pm.canonical_face(tuple(t)) for t in triangles)
    if len(faces) % 2:
        raise PhiRemedyZError("quad pairing needs an even number of triangles")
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
            raise PhiRemedyZError(f"triangle {face} has no unpaired neighbour to quad with")
    return tuple(sorted(quads))


@dataclass(frozen=True)
class MeshCertificateZ:
    """Replayable record of one mesh move over fixed semantics.

    Replay rebuilds both macroface carriers (all screens re-run), checks
    the structural replacement rule, recomputes both ``Phi_semantic``
    values — equal, the remedy's contract — and recomputes the
    diagnostic drift from raw payloads.  The *builder* additionally
    asserts the drift identity against the signed defect with the inert
    vertex read as the unit (1-3: ``ab+ac+bc-abc``; 2-2: the flip
    defect on the four ascending labels; 3-1: its negative) — over ``Z``
    this is NOT ``Theta_Z``; the separation is measured data."""

    kind: str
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
    phi_semantic_payload: tuple
    diag_drift: tuple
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

    def verifies(self, ring: pz.GradedZRing) -> bool:
        try:
            before = MacrofaceCarrierZ(
                ring, self.name, self.polygons_before, self.labels_before,
                self.mesh_before, self.inert_before, self.closed,
            )
            after = MacrofaceCarrierZ(
                ring, self.name + "'", self.polygons_after, self.labels_after,
                self.mesh_after, self.inert_after, self.closed,
            )
        except (PhiRemedyZError, pm.PhiMError):
            return False
        if before.phi_semantic() != after.phi_semantic():
            return False
        if ring.payload(before.phi_semantic()) != tuple(self.phi_semantic_payload):
            return False
        drift = ring.add(after.phi_mesh_diagnostic(), ring.negate(before.phi_mesh_diagnostic()))
        if ring.payload(drift) != tuple(self.diag_drift):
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


def _mesh_finish(kind, name, descriptor, before, after, drift) -> MeshCertificateZ:
    certificate = MeshCertificateZ(
        kind=kind, name=name, descriptor=descriptor,
        polygons_before=before.canonical_polygons, labels_before=before.labels,
        mesh_before=before.mesh, inert_before=before.inert,
        polygons_after=after.canonical_polygons, labels_after=after.labels,
        mesh_after=after.mesh, inert_after=after.inert,
        phi_semantic_payload=before.ring.payload(before.phi_semantic()),
        diag_drift=before.ring.payload(drift),
        closed=before.closed, digest="pending",
    )
    object.__setattr__(certificate, "digest", _digest(certificate._digest_input()))
    return certificate


def _mesh_drift_identity(ring, kind, before: MacrofaceCarrierZ, descriptor) -> None:
    """The builder's fail-closed drift identity: the diagnostic drift is
    the signed defect with the inert vertex read as the UNIT (over ``Z``
    this differs from ``Theta_Z`` by ``2 x killed`` — measured data)."""
    labels = {vid: ring.from_payload(payload) for vid, payload in before.labels}
    unit = ring.unit()
    if kind == "mesh-1-3":
        _, _, tri, _ = descriptor
        a, b, c = (labels[v] for v in sorted(tri))
        expected = pz.stellar_defect_z(ring, a, b, c, unit)
    elif kind == "mesh-3-1":
        _, _, vid = descriptor
        star = [t for tris in before.mesh for t in tris if vid in t]
        link = sorted({v for t in star for v in t if v != vid})
        a, b, c = (labels[v] for v in link)
        expected = ring.negate(pz.stellar_defect_z(ring, a, b, c, unit))
    else:
        _, _, edge = descriptor
        a, b = sorted(edge)
        tris = [t for tris in before.mesh for t in tris
                if a in t and b in t and any(e == (a, b) for e in _polygon_edges(t))]
        if len(tris) != 2:
            raise PhiRemedyZError("the mesh flip needs its two incident triangles")
        c = next(v for v in tris[0] if v not in (a, b))
        d = next(v for v in tris[1] if v not in (a, b))
        expected = ring.add(
            ring.add(
                _ascending_face_value(ring, labels, (a, c, d)),
                _ascending_face_value(ring, labels, (b, c, d)),
            ),
            ring.negate(ring.add(
                _ascending_face_value(ring, labels, (a, b, c)),
                _ascending_face_value(ring, labels, (a, b, d)),
            )),
        )
    # the certificate's recorded drift must recompute to this expectation
    return expected


def mesh_stellar_z(mc: MacrofaceCarrierZ, poly_index: int, tri) -> MeshCertificateZ:
    """Mesh 1-3 over Z: split one mesh triangle by a fresh *inert* vertex."""
    tri_c = pm.canonical_face(tuple(tri))
    if not 0 <= poly_index < len(mc.mesh) or tri_c not in mc.mesh[poly_index]:
        raise PhiRemedyZError("mesh stellar needs an existing mesh triangle of the named polygon")
    vid = max(list(mc.inert)
              + [max(v for poly in mc.canonical_polygons for v in poly)]) + 1
    n = len(tri_c)
    split = sorted(pm.canonical_face((tri_c[i], tri_c[(i + 1) % n], vid)) for i in range(n))
    mesh_new = tuple(
        tuple(sorted((set(tris) - {tri_c}) | set(split))) if k == poly_index else tris
        for k, tris in enumerate(mc.mesh)
    )
    after = MacrofaceCarrierZ(
        mc.ring, mc.name + "'", mc.canonical_polygons, mc.labels,
        mesh_new, tuple(sorted(mc.inert + (vid,))), mc.closed,
    )
    drift = mc.ring.add(after.phi_mesh_diagnostic(), mc.ring.negate(mc.phi_mesh_diagnostic()))
    descriptor = ("mesh-1-3", poly_index, tri_c, vid)
    expected = _mesh_drift_identity(mc.ring, "mesh-1-3", mc, descriptor)
    if drift != expected:
        raise PhiRemedyZError("the mesh-stellar drift must equal the unit-inert defect (identity replay)")
    certificate = _mesh_finish("mesh-1-3", mc.name, descriptor, mc, after, drift)
    if not certificate.verifies(mc.ring):
        raise PhiRemedyZError("the mesh-stellar certificate failed replay")
    return certificate


def mesh_flip_z(mc: MacrofaceCarrierZ, poly_index: int, edge) -> MeshCertificateZ:
    """Mesh 2-2 over Z: flip a diagonal interior to ONE polygon's mesh."""
    key = tuple(sorted(edge))
    if not 0 <= poly_index < len(mc.mesh):
        raise PhiRemedyZError("mesh flip needs a polygon index")
    tris = mc.mesh[poly_index]
    incident = [t for t in tris if any(e == key for e in _polygon_edges(t))]
    if len(incident) != 2:
        raise PhiRemedyZError(
            "mesh flip guard: the edge must be interior to this polygon's mesh "
            f"(cross-cell or boundary edges are refused; got {len(incident)} incident triangles)"
        )
    a, b = key
    c = next(v for v in incident[0] if v not in (a, b))
    d = next(v for v in incident[1] if v not in (a, b))
    if c == d:
        raise PhiRemedyZError("mesh flip guard: degenerate quadrilateral")
    mesh_edges = set(_mesh_edge_counts(tris))
    if tuple(sorted((c, d))) in mesh_edges:
        raise PhiRemedyZError("mesh flip guard: the new diagonal already exists in this mesh")
    g1, g2 = pm.canonical_face((a, c, d)), pm.canonical_face((b, d, c))
    if g1 in tris or g2 in tris:
        raise PhiRemedyZError("mesh flip guard: a flipped face already exists")
    mesh_new = tuple(
        tuple(sorted((set(tris_) - set(incident)) | {g1, g2})) if k == poly_index else tris_
        for k, tris_ in enumerate(mc.mesh)
    )
    after = MacrofaceCarrierZ(
        mc.ring, mc.name + "'", mc.canonical_polygons, mc.labels,
        mesh_new, mc.inert, mc.closed,
    )
    drift = mc.ring.add(after.phi_mesh_diagnostic(), mc.ring.negate(mc.phi_mesh_diagnostic()))
    descriptor = ("mesh-2-2", poly_index, key)
    expected = _mesh_drift_identity(mc.ring, "mesh-2-2", mc, descriptor)
    if drift != expected:
        raise PhiRemedyZError("the mesh-flip drift must equal the local flip defect (identity replay)")
    certificate = _mesh_finish("mesh-2-2", mc.name, descriptor, mc, after, drift)
    if not certificate.verifies(mc.ring):
        raise PhiRemedyZError("the mesh-flip certificate failed replay")
    return certificate


def mesh_collapse_z(mc: MacrofaceCarrierZ, poly_index: int, vid: int) -> MeshCertificateZ:
    """Mesh 3-1 over Z: collapse the star of an *inert* degree-3 vertex."""
    if vid not in mc.inert:
        raise PhiRemedyZError("mesh collapse needs an inert vertex")
    if not 0 <= poly_index < len(mc.mesh):
        raise PhiRemedyZError("mesh collapse needs a polygon index")
    star = [t for t in mc.mesh[poly_index] if vid in t]
    if len(star) != 3:
        raise PhiRemedyZError("mesh collapse guard: the inert vertex must have exactly 3 faces")
    link = tuple(sorted({v for t in star for v in t if v != vid}))
    if len(link) != 3:
        raise PhiRemedyZError("mesh collapse guard: the link must be a 3-cycle")
    replacement = pm.canonical_face(link)
    if replacement in mc.mesh[poly_index]:
        raise PhiRemedyZError("mesh collapse guard: the replacement face already exists")
    mesh_new = tuple(
        tuple(sorted((set(tris) - set(star)) | {replacement})) if k == poly_index else tris
        for k, tris in enumerate(mc.mesh)
    )
    after = MacrofaceCarrierZ(
        mc.ring, mc.name + "'", mc.canonical_polygons, mc.labels,
        mesh_new, tuple(v for v in mc.inert if v != vid), mc.closed,
    )
    drift = mc.ring.add(after.phi_mesh_diagnostic(), mc.ring.negate(mc.phi_mesh_diagnostic()))
    descriptor = ("mesh-3-1", poly_index, vid)
    expected = _mesh_drift_identity(mc.ring, "mesh-3-1", mc, descriptor)
    if drift != expected:
        raise PhiRemedyZError("the mesh-collapse drift must negate the unit-inert defect (identity replay)")
    certificate = _mesh_finish("mesh-3-1", mc.name, descriptor, mc, after, drift)
    if not certificate.verifies(mc.ring):
        raise PhiRemedyZError("the mesh-collapse certificate failed replay")
    return certificate


@dataclass(frozen=True)
class SemanticCertificateZ:
    """Replayable record of a *semantic* stellar move (it changes ``S``).

    On a triangular cell the drift is identity-checked against the signed
    defect ``stellar_defect_z(a, b, c, u)`` at construction (the labels
    in ascending order, the new vertex last — the canonical fan folds);
    on larger cells the drift is recorded formula-free (the ``n``-gon
    stellar drift over ``Z``, re-derived independently by the review)."""

    kind: str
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

    def verifies(self, ring: pz.GradedZRing) -> bool:
        try:
            before = MacrofaceCarrierZ(
                ring, self.name, self.polygons_before, self.labels_before,
                self.mesh_before, self.inert_before, self.closed,
            )
            after = MacrofaceCarrierZ(
                ring, self.name + "'", self.polygons_after, self.labels_after,
                self.mesh_after, self.inert_after, self.closed,
            )
        except (PhiRemedyZError, pm.PhiMError):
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
        drift = ring.add(after.phi_semantic(), ring.negate(before.phi_semantic()))
        if ring.payload(drift) != tuple(self.drift):
            return False
        return _digest(self._digest_input()) == self.digest


def semantic_stellar_z(mc: MacrofaceCarrierZ, poly_index: int, new_label) -> SemanticCertificateZ:
    """Semantic 1-k over Z: insert a *semantic* vertex into one cell."""
    if not 0 <= poly_index < len(mc.polygons):
        raise PhiRemedyZError("semantic stellar needs a polygon index")
    poly = mc.canonical_polygons[poly_index]
    if any(v in t for v in mc.inert for t in mc.mesh[poly_index]):
        raise PhiRemedyZError("semantic stellar guard: the cell's mesh must be inert-free")
    new_vid = max(v for p in mc.canonical_polygons for v in p) + 1
    n = len(poly)
    fan = sorted(pm.canonical_face((poly[i], poly[(i + 1) % n], new_vid)) for i in range(n))
    cells = list(mc.canonical_polygons)
    cells_after = tuple(sorted(cells[:poly_index] + fan + cells[poly_index + 1:]))
    labels_after = tuple(sorted(dict(mc.labels).items()
                                | {new_vid: mc.ring.payload(new_label)}.items()))
    fan_set = set(fan)
    mesh_after = tuple(
        (cell,) if cell in fan_set else mc.mesh[mc.canonical_polygons.index(cell)]
        for cell in cells_after
    )
    after = MacrofaceCarrierZ(
        mc.ring, mc.name + "'", cells_after, labels_after,
        mesh_after, mc.inert, mc.closed,
    )
    drift = mc.ring.add(after.phi_semantic(), mc.ring.negate(mc.phi_semantic()))
    if n == 3:
        labels = {vid: mc.ring.from_payload(payload) for vid, payload in mc.labels}
        a, b, c = (labels[v] for v in poly)
        if drift != pz.stellar_defect_z(mc.ring, a, b, c, new_label):
            raise PhiRemedyZError("the triangular semantic drift must equal the signed defect (identity replay)")
    descriptor = ("semantic-1-k", poly_index, new_vid, mc.ring.payload(new_label))
    certificate = SemanticCertificateZ(
        kind="semantic-1-k", name=mc.name, descriptor=descriptor,
        polygons_before=mc.canonical_polygons, labels_before=mc.labels,
        mesh_before=mc.mesh, inert_before=mc.inert,
        polygons_after=after.canonical_polygons, labels_after=after.labels,
        mesh_after=after.mesh, inert_after=after.inert,
        drift=mc.ring.payload(drift), closed=mc.closed, digest="pending",
    )
    object.__setattr__(certificate, "digest", _digest(certificate._digest_input()))
    if not certificate.verifies(mc.ring):
        raise PhiRemedyZError("the semantic-stellar certificate failed replay")
    return certificate


@dataclass(frozen=True)
class PolygonPermutationRow:
    """The polygon permutation law on one witness pattern.

    ``law``: every permutation of the fold reproduces the stored value
    times the Koszul sign of the induced permutation on the odd-degree
    labels (fail-closed).  ``reversal_sign``: the measured sign of the
    canonical tuple's reversal (``-1`` whenever two odd labels trade
    places in the reversal — the rotation/reversal identification of
    Work 2-3 hides exactly this over ``F_2``)."""

    ring_name: str
    arity: int
    pattern_degrees: tuple[int, ...]
    permutations_checked: int
    law: bool
    reversal_sign: int

    def verifies(self, ring: pz.GradedZRing) -> bool:
        if ring.name != self.ring_name:
            return False
        pattern = _witness_pattern_z(ring, self.arity)
        degrees = tuple(ring.degree_of(p) for p in pattern)
        base = _fold(ring, pattern)
        law = True
        count = 0
        for order in permutations(range(self.arity)):
            value = _fold(ring, [pattern[i] for i in order])
            if value != _scale_element(ring, base, pz.koszul_permutation_sign(order, degrees)):
                law = False
            count += 1
        reversed_order = tuple(reversed(range(self.arity)))
        reversed_value = _fold(ring, [pattern[i] for i in reversed_order])
        if reversed_value == base:
            reversal = 1
        elif reversed_value == ring.negate(base):
            reversal = -1
        else:
            reversal = 0
        return (
            degrees == self.pattern_degrees
            and count == self.permutations_checked
            and law == self.law
            and self.law
            and reversal == self.reversal_sign
            and reversal != 0
        )


def _witness_pattern_z(ring: pz.GradedZRing, arity: int):
    """A homogeneous witness pattern of the given arity (mixed labels for
    rings with two generators, repeated generators for one, units for the
    point ring — mirroring the Work-2-20 witness discipline)."""
    unit = ring.unit()
    if len(ring.gens) >= 2:
        g0 = ring.monomial_element(tuple(1 if i == 0 else 0 for i in range(len(ring.gens))))
        g1 = ring.monomial_element(tuple(1 if i == 1 else 0 for i in range(len(ring.gens))))
        pattern = [unit, g0, g1]
        while len(pattern) < arity:
            pattern.append(unit if len(pattern) % 2 else g0)
        return pattern[:arity]
    if len(ring.gens) == 1:
        g = ring.monomial_element((1,))
        pattern = [unit, g, g]
        while len(pattern) < arity:
            pattern.append(unit if len(pattern) % 2 else g)
        return pattern[:arity]
    return [unit] * arity


def polygon_permutation_row(ring: pz.GradedZRing, arity: int) -> PolygonPermutationRow:
    """Measure the polygon permutation law on the canonical witness."""
    pattern = _witness_pattern_z(ring, arity)
    degrees = tuple(ring.degree_of(p) for p in pattern)
    base = _fold(ring, pattern)
    law = True
    count = 0
    for order in permutations(range(arity)):
        value = _fold(ring, [pattern[i] for i in order])
        if value != _scale_element(ring, base, pz.koszul_permutation_sign(order, degrees)):
            law = False
        count += 1
    reversed_order = tuple(reversed(range(arity)))
    reversed_value = _fold(ring, [pattern[i] for i in reversed_order])
    if reversed_value == base:
        reversal = 1
    elif reversed_value == ring.negate(base):
        reversal = -1
    else:
        raise PhiRemedyZError("the reversal witness is not a sign multiple")
    row = PolygonPermutationRow(
        ring_name=ring.name, arity=arity, pattern_degrees=degrees,
        permutations_checked=count, law=law, reversal_sign=reversal,
    )
    if not row.law:
        raise PhiRemedyZError(f"the polygon permutation law failed over Z (arity {arity})")
    if not row.verifies(ring):
        raise PhiRemedyZError("the polygon permutation row failed replay")
    return row


# ---------------------------------------------------------------------------
# Remedy 2 over Z — mu-transfer: independent face weights
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class MuCarrierZ:
    """A carrier with an explicit, independent integer-coefficient weight
    per face (data; after a transfer they genuinely differ from any
    vertex-label product, and may carry negative coefficients)."""

    ring: pz.GradedZRing
    name: str
    vertices: tuple[int, ...]
    faces: tuple[tuple[int, ...], ...]
    labels: tuple[tuple[int, tuple], ...]
    weights: tuple[tuple[tuple[int, ...], tuple], ...]

    def __post_init__(self) -> None:
        _require_ring(self.ring)
        if type(self.name) is not str or not self.name:
            raise PhiRemedyZError("a mu carrier needs a name")
        canonical = tuple(sorted(pm.canonical_face(tuple(f)) for f in self.faces))
        if len(set(canonical)) != len(canonical):
            raise PhiRemedyZError("faces must be pairwise distinct")
        table = dict(self.labels)
        if len(table) != len(self.labels) or sorted(table) != list(self.vertices):
            raise PhiRemedyZError("labels must be one per vertex, exactly the vertex set")
        for face in canonical:
            if any(v not in table for v in face):
                raise PhiRemedyZError("a face references an unknown vertex")
        for _, payload in self.labels:
            self.ring.from_payload(payload)
        wtable = dict(self.weights)
        if len(wtable) != len(self.weights) or sorted(wtable) != list(canonical):
            raise PhiRemedyZError("weights must be one per face, exactly the face set")
        for _, payload in self.weights:
            self.ring.from_payload(payload)

    @property
    def face_tuple(self) -> tuple[tuple[int, ...], ...]:
        return tuple(sorted(pm.canonical_face(tuple(f)) for f in self.faces))

    @property
    def weight_table(self):
        return {face: self.ring.from_payload(payload) for face, payload in self.weights}

    def phi_mu(self):
        total = self.ring.zero()
        for value in self.weight_table.values():
            total = self.ring.add(total, value)
        return total

    def naive_phi(self):
        """The Work-2-3 evaluation recomputed from the vertex labels (the
        ascending canonical fold per face — the Work-2-20 convention)."""
        total = self.ring.zero()
        labels = {vid: self.ring.from_payload(payload) for vid, payload in self.labels}
        for face in self.face_tuple:
            total = self.ring.add(total, _fold(self.ring, [labels[v] for v in face]))
        return total

    def as_cup(self) -> pm.CupCarrier:
        return pm.CupCarrier(
            self.ring, self.name, self.vertices, self.faces, self.labels, False,
        )


def mu_from_cup_z(carrier: pm.CupCarrier) -> MuCarrierZ:
    """Initialize the weights at the vertex-label products (the ascending
    folds of the Work-2-20 convention)."""
    _require_ring(carrier.algebra)
    weights = tuple(sorted(
        (face, carrier.algebra.payload(carrier.face_value(face)))
        for face in carrier.face_tuple
    ))
    return MuCarrierZ(
        carrier.algebra, carrier.name, carrier.vertices, carrier.face_tuple,
        carrier.labels, weights,
    )


@dataclass(frozen=True)
class MuCertificateZ:
    """Replayable record of one transferred move over Z.

    Replay rebuilds both mu carriers, re-checks the geometric replacement
    rule, the conservation law (recomputed from the stored weights),
    that untouched weights are carried verbatim, that ``Phi_mu`` is
    invariant, and the naive recomputations on both sides (the
    disagreement set is measured in the falsifier)."""

    kind: str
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
    phi_mu_payload: tuple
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

    def verifies(self, ring: pz.GradedZRing) -> bool:
        try:
            before = MuCarrierZ(
                ring, self.name, self.vertices_before, self.faces_before,
                self.labels_before, self.weights_before,
            )
            after = MuCarrierZ(
                ring, self.name + "'", self.vertices_after, self.faces_after,
                self.labels_after, self.weights_after,
            )
        except (PhiRemedyZError, pm.PhiMError):
            return False
        if before.phi_mu() != after.phi_mu():
            return False
        if ring.payload(before.phi_mu()) != tuple(self.phi_mu_payload):
            return False
        if ring.payload(before.naive_phi()) != tuple(self.naive_before):
            return False
        if ring.payload(after.naive_phi()) != tuple(self.naive_after):
            return False
        wb = dict(self.weights_before)
        wa = dict(self.weights_after)
        gone = sorted(set(wb) - set(wa))
        new = sorted(set(wa) - set(wb))
        kept = {k: v for k, v in wb.items() if k in wa}
        if any(wa[k] != v for k, v in kept.items()):
            return False
        total_gone = ring.zero()
        for face in gone:
            total_gone = ring.add(total_gone, ring.from_payload(wb[face]))
        total_new = ring.zero()
        for face in new:
            total_new = ring.add(total_new, ring.from_payload(wa[face]))
        if total_gone != total_new:
            return False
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


def _mu_finish(kind, name, descriptor, before, after) -> MuCertificateZ:
    certificate = MuCertificateZ(
        kind=kind, name=name, descriptor=descriptor,
        vertices_before=before.vertices, faces_before=before.face_tuple,
        labels_before=before.labels, weights_before=before.weights,
        vertices_after=after.vertices, faces_after=after.face_tuple,
        labels_after=after.labels, weights_after=after.weights,
        phi_mu_payload=before.ring.payload(before.phi_mu()),
        naive_before=before.ring.payload(before.naive_phi()),
        naive_after=after.ring.payload(after.naive_phi()),
        digest="pending",
    )
    object.__setattr__(certificate, "digest", _digest(certificate._digest_input()))
    return certificate


def _star_faces(face, new_vid):
    n = len(face)
    return tuple(sorted(pm.canonical_face((face[i], face[(i + 1) % n], new_vid))
                        for i in range(n)))


def _require_conserving(ring, distribution, parent, label: str) -> None:
    total = ring.zero()
    for payload in distribution:
        total = ring.add(total, ring.from_payload(tuple(payload)))
    if total != parent:
        raise PhiRemedyZError(
            f"mu-transfer guard ({label}): the distribution must satisfy "
            "sum(children) = sum(parents) over Z"
        )


def mu_stellar_z(muc: MuCarrierZ, face, new_label, distribution) -> MuCertificateZ:
    """mu-transferred 1-3 (or 1-k) over Z: the distribution is a guarded
    parameter; over ``Z`` the uniform carries conserve only trivially and
    the conserving family is the full affine lattice (measured data)."""
    face_c = pm.canonical_face(tuple(face))
    if face_c not in muc.face_tuple:
        raise PhiRemedyZError("mu stellar needs an existing face")
    if len(distribution) != len(face_c):
        raise PhiRemedyZError("the distribution needs one payload per child face")
    parent = muc.weight_table[face_c]
    _require_conserving(muc.ring, distribution, parent, "stellar")
    new_vid = max(muc.vertices) + 1
    star = _star_faces(face_c, new_vid)
    labels_after = tuple(sorted(dict(muc.labels).items()
                                | {new_vid: muc.ring.payload(new_label)}.items()))
    weights = {face: payload for face, payload in muc.weights}
    del weights[face_c]
    for child, payload in zip(star, distribution):
        weights[child] = tuple(payload)
    after = MuCarrierZ(
        muc.ring, muc.name + "'",
        tuple(sorted(muc.vertices + (new_vid,))), tuple(sorted(weights)),
        labels_after, tuple(sorted(weights.items())),
    )
    descriptor = ("mu-1-3", face_c, new_vid, muc.ring.payload(new_label))
    certificate = _mu_finish("mu-1-3", muc.name, descriptor, muc, after)
    if not certificate.verifies(muc.ring):
        raise PhiRemedyZError("the mu-stellar certificate failed replay")
    return certificate


def mu_flip_z(muc: MuCarrierZ, edge, distribution) -> MuCertificateZ:
    """mu-transferred 2-2 over Z.  NOTE: the Work-2-6 ``F_2`` carry
    distribution ``(total+1, 1)`` is REFUSED here — ``2 != 0`` over ``Z``
    (the guard fires; measured as data, never special-cased)."""
    key = tuple(sorted(edge))
    incident = [f for f in muc.face_tuple if any(e == key for e in _polygon_edges(f))]
    if len(incident) != 2 or any(len(f) != 3 for f in incident):
        raise PhiRemedyZError("mu flip guard: the edge must lie in exactly two triangular faces")
    a, b = key
    c = next(v for v in incident[0] if v not in (a, b))
    d = next(v for v in incident[1] if v not in (a, b))
    if c == d:
        raise PhiRemedyZError("mu flip guard: degenerate quadrilateral")
    old_total = muc.ring.zero()
    for face in incident:
        old_total = muc.ring.add(old_total, muc.weight_table[face])
    _require_conserving(muc.ring, distribution, old_total, "flip")
    g1, g2 = pm.canonical_face((a, c, d)), pm.canonical_face((b, d, c))
    faces_new = tuple(sorted((set(muc.face_tuple) - set(incident)) | {g1, g2}))
    weights = {face: payload for face, payload in muc.weights if face not in incident}
    weights[g1], weights[g2] = tuple(distribution[0]), tuple(distribution[1])
    after = MuCarrierZ(
        muc.ring, muc.name + "'", muc.vertices, faces_new, muc.labels,
        tuple(sorted(weights.items())),
    )
    descriptor = ("mu-2-2", key)
    certificate = _mu_finish("mu-2-2", muc.name, descriptor, muc, after)
    if not certificate.verifies(muc.ring):
        raise PhiRemedyZError("the mu-flip certificate failed replay")
    return certificate


def mu_collapse_z(muc: MuCarrierZ, vid, new_payload) -> MuCertificateZ:
    """mu-transferred 3-1 over Z (the replacement weight conserves the sum)."""
    if vid not in muc.vertices:
        raise PhiRemedyZError("mu collapse needs an existing vertex")
    star = [f for f in muc.face_tuple if vid in f]
    if len(star) != 3 or any(len(f) != 3 for f in star):
        raise PhiRemedyZError("mu collapse guard: the vertex must have exactly 3 triangular faces")
    link = tuple(sorted({v for f in star for v in f if v != vid}))
    if len(link) != 3:
        raise PhiRemedyZError("mu collapse guard: the link must be a 3-cycle")
    replacement = pm.canonical_face(link)
    if replacement in muc.face_tuple:
        raise PhiRemedyZError("mu collapse guard: the replacement face already exists")
    total = muc.ring.zero()
    for face in star:
        total = muc.ring.add(total, muc.weight_table[face])
    if muc.ring.from_payload(tuple(new_payload)) != total:
        raise PhiRemedyZError("mu-transfer guard: the replacement weight must conserve the sum")
    weights = {face: payload for face, payload in muc.weights if face not in star}
    weights[replacement] = tuple(new_payload)
    faces_new = tuple(sorted((set(muc.face_tuple) - set(star)) | {replacement}))
    labels_new = tuple(sorted((v, p) for v, p in muc.labels if v != vid))
    after = MuCarrierZ(
        muc.ring, muc.name + "'",
        tuple(v for v in muc.vertices if v != vid), faces_new, labels_new,
        tuple(sorted(weights.items())),
    )
    descriptor = ("mu-3-1", vid)
    certificate = _mu_finish("mu-3-1", muc.name, descriptor, muc, after)
    if not certificate.verifies(muc.ring):
        raise PhiRemedyZError("the mu-collapse certificate failed replay")
    return certificate


def stellar_distributions_z(ring: pz.GradedZRing, parent):
    """Frozen conserving stellar distributions over Z (data): the
    concentrating placements (they conserve at every arity, over ``Z``
    exactly as over ``F_2``)."""
    zero = ring.zero()
    return (
        ("concentrate", (ring.payload(parent), ring.payload(zero), ring.payload(zero))),
        ("rotate", (ring.payload(zero), ring.payload(parent), ring.payload(zero))),
        ("anti-concentrate", (ring.payload(zero), ring.payload(zero), ring.payload(parent))),
    )


def flip_distributions_z(ring: pz.GradedZRing, total):
    """Frozen conserving flip distributions over Z (data): the two
    concentrating placements PLUS the antisymmetric transfer family
    ``(total+t, -t)`` with ``t = +-1`` — a full ``Z``-lattice of
    conserving transfers that ``F_2`` collapsed to ``t = 0``.  The
    Work-2-6 ``F_2`` carry ``(total+1, 1)`` is deliberately absent: it
    does not conserve over ``Z`` (the guard refuses it)."""
    one = ring.unit()
    minus_one = ring.negate(one)
    total_p = ring.payload(total)
    one_p = ring.payload(one)
    minus_one_p = ring.payload(minus_one)
    return (
        ("concentrate", (total_p, ring.payload(ring.zero()))),
        ("concentrate-swapped", (ring.payload(ring.zero()), total_p)),
        ("antisymmetric+1", (ring.payload(ring.add(total, one)), minus_one_p)),
        ("antisymmetric-1", (ring.payload(ring.add(total, minus_one)), one_p)),
    )


def uniform_carry_census(ring: pz.GradedZRing, arity: int, box=None) -> int:
    """Count the box elements ``t != 0`` whose uniform carry
    ``(child+t, ..., child+t)`` conserves at the given arity.

    Over ``Z``: ``n t = 0`` forces ``t = 0`` (integer coefficients), so
    the expected census is ZERO at every arity — the measured statement
    that no uniform carry exists over ``Z`` (over ``F_2`` the even
    arities admit ``t = 1``; Work 2-6's frozen carry)."""
    _require_ring(ring)
    elements = tuple(box) if box is not None else ring.generator_box()
    zero = ring.zero()
    unit = ring.unit()
    conserving = 0
    for t in elements:
        if t.is_zero:
            continue
        total = zero
        for _ in range(arity):
            total = ring.add(total, t)
        if total.is_zero:
            conserving += 1
    # the trivial carry conserves by construction (arity x 0 = 0)
    trivial = zero
    for _ in range(arity):
        trivial = ring.add(trivial, zero)
    if not trivial.is_zero:
        raise PhiRemedyZError("the trivial carry must conserve")
    if unit.is_zero:
        raise PhiRemedyZError("the unit element is not zero")
    return conserving


# ---------------------------------------------------------------------------
# Remedy 3 over Z — correction complexes as signed 2-chains
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class SignedPatch:
    """A correction patch as a **signed 2-chain**: labelled triangles
    with integer multiplicities.  The value is recomputed from the raw
    faces (the ascending fold per triangle, times the multiplicity) and
    screened at construction — never trusted from the defect."""

    faces: tuple[tuple[int, ...], ...]        # canonical ascending triangles, sorted
    labels: tuple[tuple[int, tuple], ...]     # one Z payload per patch vertex
    multiplicities: tuple[int, ...]           # one nonzero int per face

    def value(self, ring: pz.GradedZRing):
        _require_ring(ring)
        table = {v: ring.from_payload(payload) for v, payload in self.labels}
        total = ring.zero()
        for face, multiplicity in zip(self.faces, self.multiplicities):
            fold = _fold(ring, [table[v] for v in face])
            total = ring.add(total, _scale_element(ring, fold, multiplicity))
        return total

    def substituted_value(self, ring: pz.GradedZRing, patch_vid: int, port_vid: int):
        """The value after merging one patch vertex into a port vertex
        (the folds recompute — over ``Z`` the substitution can reorder a
        triangle's ascending fold and flip a Koszul sign: ports are not
        automatically value-neutral; measured, never assumed)."""
        _require_ring(ring)
        table = {v: ring.from_payload(payload) for v, payload in self.labels}
        if patch_vid not in table:
            raise PhiRemedyZError("the substituted vertex belongs to the patch")
        table[port_vid] = table.pop(patch_vid)
        total = ring.zero()
        for face, multiplicity in zip(self.faces, self.multiplicities):
            ids = tuple(port_vid if v == patch_vid else v for v in face)
            fold = _fold(ring, [table[v] for v in sorted(ids)])
            total = ring.add(total, _scale_element(ring, fold, multiplicity))
        return total

    def support(self) -> int:
        return sum(1 for m in self.multiplicities if m)

    def mass(self) -> int:
        """The ``l^1`` correction mass: ``sum |multiplicity|`` — the new
        ``Z`` datum (the even part contributes mass invisible to ``F_2``)."""
        return sum(abs(m) for m in self.multiplicities)


def make_signed_patch(ring, faces, labels, multiplicities, expected_value) -> SignedPatch:
    """Fail-closed constructor: canonical distinct faces, one label per
    patch vertex, nonzero integer multiplicities, value recomputed from
    the raw faces and screened against ``expected_value``."""
    canonical = tuple(sorted(pm.canonical_face(tuple(f)) for f in faces))
    if len(set(canonical)) != len(canonical):
        raise PhiRemedyZError("patch faces must be pairwise distinct")
    if len(multiplicities) != len(canonical) or any(
        type(m) is not int or m == 0 for m in multiplicities
    ):
        raise PhiRemedyZError("one nonzero integer multiplicity per patch face is required")
    vertices = {v for face in canonical for v in face}
    table = dict(labels)
    if len(table) != len(labels) or set(table) != vertices:
        raise PhiRemedyZError("patch labels must be exactly the patch vertices")
    for _, payload in labels:
        ring.from_payload(payload)
    patch = SignedPatch(
        faces=canonical,
        labels=tuple(sorted((v, tuple(p)) for v, p in labels)),
        multiplicities=tuple(multiplicities),
    )
    if patch.value(ring) != expected_value:
        raise PhiRemedyZError("the signed patch failed its value screen")
    return patch


def monomial_factors_z(ring: pz.GradedZRing, monomial: Sequence[int]) -> tuple[tuple, ...]:
    """Factor one basis monomial into per-generator powers, padded with
    units to a triangle's three vertices; the fold of the factors equals
    ``+monomial`` (screened — the realization identity)."""
    _require_ring(ring)
    element = ring.monomial_element(tuple(monomial))
    out = []
    for position, exponent in enumerate(monomial):
        if not exponent:
            continue
        generator = ring.monomial_element(
            tuple(1 if i == position else 0 for i in range(len(ring.gens)))
        )
        power = ring.unit()
        for _ in range(exponent):
            power = ring.multiply(power, generator)
        out.append(ring.payload(power))
    while len(out) < 3:
        out.append(ring.payload(ring.unit()))
    if len(out) != 3:
        raise PhiRemedyZError("monomial realization supports at most 3 generator factors")
    folded = _fold(ring, [ring.from_payload(p) for p in out])
    if folded != element:
        raise PhiRemedyZError("the monomial factor fold must realize +monomial")
    return tuple(out)


def signed_monomial_patch(ring: pz.GradedZRing, defect, start_vid: int) -> SignedPatch:
    """The minimal correction over ``Z``: one labelled triangle per
    nonzero monomial of the defect, with multiplicity ``-c`` (the patch
    value is ``-defect`` — over ``Z`` the correction sign is REAL; over
    ``F_2`` it was invisible).  Empty exactly when the defect vanishes."""
    _require_ring(ring)
    faces = []
    labels = []
    multiplicities = []
    vid = start_vid
    for position, coefficient in enumerate(defect.coefficients):
        if coefficient:
            payloads = monomial_factors_z(ring, ring.basis[position])
            faces.append((vid, vid + 1, vid + 2))
            labels.extend(zip((vid, vid + 1, vid + 2), payloads))
            multiplicities.append(-coefficient)
            vid += 3
    return make_signed_patch(
        ring, faces, labels, multiplicities, ring.negate(defect),
    )


def tetra_patch_z(ring: pz.GradedZRing, four_labels, start_vid: int) -> SignedPatch:
    """The labelled tetrahedron boundary over ``Z`` (multiplicities all
    ``+1``): its value is ``Theta_Z`` in ascending-letter order — which
    over ``Z`` is NOT ``-defect`` (the residual is ``2 x star``; the
    Work-2-6 universality is an ``F_2`` phenomenon, measured in the
    falsifier)."""
    _require_ring(ring)
    if len(four_labels) != 4:
        raise PhiRemedyZError("the tetrahedron patch needs exactly four labels")
    ids = (start_vid, start_vid + 1, start_vid + 2, start_vid + 3)
    faces = tuple(sorted(pm.canonical_face((ids[i], ids[j], ids[k]))
                         for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))))
    labels = tuple((vid, ring.payload(label)) for vid, label in zip(ids, four_labels))
    patch = make_signed_patch(ring, faces, labels, (1, 1, 1, 1), _tetra_value(ring, four_labels))
    return patch


def _tetra_value(ring, four_labels):
    """``Theta_Z`` recomputed from the four ascending boundary faces."""
    by_id = {i: label for i, label in enumerate(four_labels)}
    total = ring.zero()
    for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
        total = ring.add(total, _fold(ring, [by_id[v] for v in sorted((i, j, k))]))
    return total


def universal_patch_z(ring: pz.GradedZRing, move: str, args, start_vid: int) -> SignedPatch:
    """The universal ``Z`` correction: the tetrahedron patch PLUS the
    ``(-2) x star`` signed chain (``star`` = the born faces' value), so
    that the total value is exactly ``-defect`` — the composite is
    screened on every quadruple by the falsifier.  Unlike the ``F_2``
    patch this is necessarily label-pattern-dependent (the chain part):
    one shape does not cancel every ``Z`` defect alone."""
    _require_ring(ring)
    if move == "1-3":
        a, b, c, u = args
        defect = pz.stellar_defect_z(ring, a, b, c, u)
        star = ring.add(defect, _fold(ring, (a, b, c)))
        four = (a, b, c, u)
    else:
        a, b, c, d = args
        defect = pz.flip_defect_z(ring, a, b, c, d)
        star = ring.add(defect, ring.add(_fold(ring, (a, b, c)), _fold(ring, (a, b, d))))
        four = (a, b, c, d)
    tetra = tetra_patch_z(ring, four, start_vid)
    chain_faces = list(tetra.faces)
    chain_labels = list(tetra.labels)
    chain_multiplicities = list(tetra.multiplicities)
    vid = start_vid + 4
    for position, coefficient in enumerate(star.coefficients):
        if coefficient:
            payloads = monomial_factors_z(ring, ring.basis[position])
            chain_faces.append((vid, vid + 1, vid + 2))
            chain_labels.extend(zip((vid, vid + 1, vid + 2), payloads))
            chain_multiplicities.append(-2 * coefficient)
            vid += 3
    return make_signed_patch(
        ring, chain_faces, chain_labels, chain_multiplicities, ring.negate(defect),
    )


@dataclass(frozen=True)
class CorrectionCertificateZ:
    """Replayable record of one corrected move over Z.

    Replay rebuilds the move certificate (the frozen Work-2-3/2-20
    replay), rebuilds the signed patch from raw faces/labels/
    multiplicities, recomputes its value (never trusted from the
    defect), re-screens the port (label-consistent AND value-preserving
    — under the frozen rule the substituted vertex is globally smallest
    so preservation is automatic; the screen keeps the rule honest, and
    the reordering hazard outside the rule is measured data), and
    checks ``Phi(after) + value(patch) = Phi(before)``."""

    patch_kind: str  # "monomial" | "universal"
    name: str
    move_digest: str
    move_kind: str
    faces_after: tuple[tuple[int, ...], ...]
    labels_after: tuple[tuple[int, tuple], ...]
    port_vid: Optional[int]
    patch_port_vid: Optional[int]
    patch_faces: tuple[tuple[int, ...], ...]
    patch_labels: tuple[tuple[int, tuple], ...]
    patch_multiplicities: tuple[int, ...]
    phi_before: tuple
    defect: tuple
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.patch_kind, self.name, self.move_digest, self.move_kind,
            self.faces_after, _jsonable(self.labels_after),
            self.port_vid, self.patch_port_vid,
            self.patch_faces, _jsonable(self.patch_labels),
            self.patch_multiplicities,
            _jsonable(self.phi_before), _jsonable(self.defect),
        )

    def verifies(self, ring: pz.GradedZRing, move: pm.MoveCertificate) -> bool:
        if move.digest != self.move_digest or move.kind != self.move_kind:
            return False
        if not move.verifies(ring):
            return False
        if (move.faces_after, move.labels_after) != (self.faces_after, self.labels_after):
            return False
        after = pm.CupCarrier(
            ring, move.name + "'", move.vertices_after,
            self.faces_after, self.labels_after, False,
        )
        before = pm.CupCarrier(
            ring, move.name, move.vertices_before,
            move.faces_before, move.labels_before, move.closed,
        )
        defect = ring.from_payload(tuple(self.defect))
        if ring.payload(defect) != tuple(move.defect):
            return False
        try:
            patch = SignedPatch(
                faces=tuple(self.patch_faces),
                labels=tuple((v, tuple(p)) for v, p in self.patch_labels),
                multiplicities=tuple(self.patch_multiplicities),
            )
        except Exception:
            return False
        if patch.value(ring) != ring.negate(defect):
            return False  # the patch must carry exactly -defect over Z
        if patch.value(ring).is_zero and not defect.is_zero:
            return False
        if self.patch_kind == "monomial":
            if (patch.support() == 0) != defect.is_zero:
                return False  # empty monomial patch exactly when the defect vanishes
        # the port screen: label-consistent AND value-preserving
        if self.port_vid is None:
            if self.patch_port_vid is not None:
                return False
            if any(v in after.vertices for face in patch.faces for v in face):
                return False
        else:
            if self.patch_port_vid is None:
                return False
            if self.port_vid not in after.vertices:
                return False
            carrier_labels = dict(after.labels)
            patch_labels = dict(patch.labels)
            if tuple(carrier_labels.get(self.port_vid)) != patch_labels[self.patch_port_vid]:
                return False
            fresh = {v for face in patch.faces for v in face} - {self.patch_port_vid}
            if fresh & set(after.vertices):
                return False
            if patch.substituted_value(ring, self.patch_port_vid, self.port_vid) != patch.value(ring):
                return False  # a sign-flipping port is refused
        # the restoration identity, recomputed from raw payloads
        if ring.add(after.phi_m(), patch.value(ring)) != before.phi_m():
            return False
        if ring.payload(before.phi_m()) != tuple(self.phi_before):
            return False
        return _digest(self._digest_input()) == self.digest


def _move_label_elements(ring, move: pm.MoveCertificate):
    """The four involved label elements of a move (ascending vertex order)."""
    labels_before = {v: ring.from_payload(p) for v, p in move.labels_before}
    labels_after = {v: ring.from_payload(p) for v, p in move.labels_after}
    if move.kind == "1-3":
        _, face, new_vid, _ = move.descriptor
        return tuple(labels_before[v] for v in sorted(face)) + (labels_after[new_vid],)
    if move.kind == "2-2":
        _, key = move.descriptor
        a, b = sorted(key)
        incident = sorted(f for f in {pm.canonical_face(tuple(f)) for f in move.faces_before}
                          if a in f and b in f)
        c = next(v for v in incident[0] if v not in (a, b))
        d = next(v for v in incident[1] if v not in (a, b))
        others = sorted({a, b, c, d} - {a, b})
        return (labels_before[a], labels_before[b]) + tuple(labels_before[v] for v in others)
    if move.kind == "3-1":
        _, vid = move.descriptor
        fb = {pm.canonical_face(tuple(f)) for f in move.faces_before}
        star = sorted(f for f in fb if vid in f)
        link = sorted({v for f in star for v in f if v != vid})
        return (labels_before[vid],) + tuple(labels_before[v] for v in link)
    raise PhiRemedyZError(f"unknown move kind {move.kind!r}")


def _build_patch(ring, move: pm.MoveCertificate, patch_kind: str) -> SignedPatch:
    start_vid = max(move.vertices_after) + 1
    defect = ring.from_payload(tuple(move.defect))
    if patch_kind == "monomial":
        return signed_monomial_patch(ring, defect, start_vid)
    if patch_kind == "universal":
        if move.kind not in ("1-3", "2-2"):
            raise PhiRemedyZError("the universal patch covers the 1-3 and 2-2 moves")
        return universal_patch_z(ring, move.kind, _move_label_elements(ring, move), start_vid)
    raise PhiRemedyZError("patch kind must be 'monomial' or 'universal'")


def correct_move_z(ring: pz.GradedZRing, move: pm.MoveCertificate,
                   patch_kind: str = "monomial") -> CorrectionCertificateZ:
    """Cancel one move's defect over ``Z`` by attaching a signed patch.

    Port rule (deterministic, the ``Z`` upgrade of Work 2-6's): among
    the after-carrier vertices carrying the patch's lowest-id vertex
    label, the port is the LOWEST-id one whose substitution PRESERVES
    the patch value (under the frozen id layout the substituted vertex
    is globally smallest, so preservation is automatic — measured, and
    the screen is kept for honesty); if no candidate qualifies, the
    patch is attached disjointly."""
    _require_ring(ring)
    if patch_kind not in ("monomial", "universal"):
        raise PhiRemedyZError("patch kind must be 'monomial' or 'universal'")
    if not move.verifies(ring):
        raise PhiRemedyZError("the move certificate must verify before correction")
    patch = _build_patch(ring, move, patch_kind)
    after_labels = dict(move.labels_after)
    port_vid: Optional[int] = None
    patch_port_vid: Optional[int] = None
    if patch.labels:
        table = {vid: tuple(payload) for vid, payload in patch.labels}
        candidate_port = min(table)
        label = table[candidate_port]
        candidates = sorted(vid for vid, payload in after_labels.items()
                            if tuple(payload) == label)
        for candidate in candidates:
            if patch.substituted_value(ring, candidate_port, candidate) == patch.value(ring):
                port_vid = candidate
                patch_port_vid = candidate_port
                break
    before = pm.CupCarrier(
        ring, move.name, move.vertices_before,
        move.faces_before, move.labels_before, move.closed,
    )
    after = pm.CupCarrier(
        ring, move.name + "'", move.vertices_after,
        move.faces_after, move.labels_after, move.closed,
    )
    if ring.add(after.phi_m(), patch.value(ring)) != before.phi_m():
        raise PhiRemedyZError("the corrected process must restore Phi(before) exactly over Z")
    certificate = CorrectionCertificateZ(
        patch_kind=patch_kind, name=move.name + "/corrected",
        move_digest=move.digest, move_kind=move.kind,
        faces_after=move.faces_after, labels_after=move.labels_after,
        port_vid=port_vid, patch_port_vid=patch_port_vid,
        patch_faces=patch.faces, patch_labels=patch.labels,
        patch_multiplicities=patch.multiplicities,
        phi_before=ring.payload(before.phi_m()),
        defect=tuple(move.defect), digest="pending",
    )
    object.__setattr__(certificate, "digest", _digest(certificate._digest_input()))
    if not certificate.verifies(ring, move):
        raise PhiRemedyZError("the correction certificate failed replay")
    return certificate


@dataclass(frozen=True)
class CorrectedProcessZ:
    """A whole move history with cumulative signed corrections, replayed.

    Over ``Z`` the cumulative correction is the DISJOINT accumulation of
    the signed patches (a carrier + signed 2-chain pair — not a single
    carrier, since multiplicities may be negative); the screen is
    ``Phi(last) + sum(patch values) = Phi(initial)``, recomputed from raw
    payloads.  For a closed move loop the patches carry ZERO net value
    but POSITIVE mass (the ``Z`` reading of the growth drawback)."""

    name: str
    patch_kind: str
    initial_phi: tuple
    final_carrier_phi: tuple
    patch_values_sum: tuple
    patch_masses: tuple[int, ...]
    patch_supports: tuple[int, ...]
    move_digests: tuple[str, ...]
    step_digests: tuple[str, ...]
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.name, self.patch_kind, _jsonable(self.initial_phi),
            _jsonable(self.final_carrier_phi), _jsonable(self.patch_values_sum),
            self.patch_masses, self.patch_supports,
            self.move_digests, self.step_digests,
        )

    def verifies(self, ring: pz.GradedZRing, history: pm.MoveHistory) -> bool:
        if not history.verifies(ring):
            return False
        if tuple(m.digest for m in history.moves) != self.move_digests:
            return False
        for step_digest, move in zip(self.step_digests, history.moves):
            corrected = correct_move_z(ring, move, self.patch_kind)
            if corrected.digest != step_digest:
                return False
        last = history.moves[-1]
        final = pm.CupCarrier(
            ring, last.name + "'", last.vertices_after,
            last.faces_after, last.labels_after, last.closed,
        )
        if ring.payload(final.phi_m()) != tuple(self.final_carrier_phi):
            return False
        masses = ()
        supports = ()
        total = ring.zero()
        for step_digest, move in zip(self.step_digests, history.moves):
            patch = _build_patch(ring, move, self.patch_kind)
            if patch.value(ring) != ring.negate(ring.from_payload(tuple(move.defect))):
                return False
            total = ring.add(total, patch.value(ring))
            masses += (patch.mass(),)
            supports += (patch.support(),)
        if ring.payload(total) != tuple(self.patch_values_sum):
            return False
        first = history.moves[0]
        initial = pm.CupCarrier(
            ring, first.name, first.vertices_before,
            first.faces_before, first.labels_before, first.closed,
        )
        if ring.payload(initial.phi_m()) != tuple(self.initial_phi):
            return False
        if ring.add(final.phi_m(), total) != initial.phi_m():
            return False
        if masses != tuple(self.patch_masses) or supports != tuple(self.patch_supports):
            return False
        return _digest(self._digest_input()) == self.digest


def corrected_history_z(ring: pz.GradedZRing, history: pm.MoveHistory,
                        name: str = "corrected process (Z)",
                        patch_kind: str = "monomial") -> CorrectedProcessZ:
    """Correct every move of a history over ``Z``; accumulate disjointly."""
    _require_ring(ring)
    if not history.moves:
        raise PhiRemedyZError("a corrected process needs at least one move")
    step_digests = []
    masses = []
    supports = []
    total = ring.zero()
    for move in history.moves:
        corrected = correct_move_z(ring, move, patch_kind)
        step_digests.append(corrected.digest)
        patch = _build_patch(ring, move, patch_kind)
        masses.append(patch.mass())
        supports.append(patch.support())
        total = ring.add(total, patch.value(ring))
    last = history.moves[-1]
    final = pm.CupCarrier(
        ring, last.name + "'", last.vertices_after,
        last.faces_after, last.labels_after, last.closed,
    )
    first = history.moves[0]
    initial = pm.CupCarrier(
        ring, first.name, first.vertices_before,
        first.faces_before, first.labels_before, first.closed,
    )
    if ring.add(final.phi_m(), total) != initial.phi_m():
        raise PhiRemedyZError("the cumulative corrections must restore the initial Phi over Z")
    process = CorrectedProcessZ(
        name=name,
        patch_kind=patch_kind,
        initial_phi=ring.payload(initial.phi_m()),
        final_carrier_phi=ring.payload(final.phi_m()),
        patch_values_sum=ring.payload(total),
        patch_masses=tuple(masses),
        patch_supports=tuple(supports),
        move_digests=tuple(m.digest for m in history.moves),
        step_digests=tuple(step_digests),
        digest="pending",
    )
    object.__setattr__(process, "digest", _digest(process._digest_input()))
    if not process.verifies(ring, history):
        raise PhiRemedyZError("the corrected process failed replay")
    return process


# ---------------------------------------------------------------------------
# The Z falsifier suite
# ---------------------------------------------------------------------------

def _remedy_pass_z(ring: pz.GradedZRing, move: str, box=None) -> dict:
    """One deterministic pass over the declared element box of one move.

    Payload-level arithmetic (element products through the same ordered
    folds the carrier classes implement); the certificate surface —
    macroface/mu/correction certificates with digests and replay — runs
    on the lex-first witnesses plus a strided sample (see
    :func:`_witness_certificate_surface`).  Every count is a
    measurement."""
    if move not in ("1-3", "2-2"):
        raise PhiRemedyZError("the falsifier covers the 1-3 and 2-2 moves")
    multiply, add, negate = ring.multiply, ring.add, ring.negate
    zero, one = ring.zero(), ring.unit()
    elements = tuple(box) if box is not None else ring.generator_box()
    data = {
        "box_size": len(elements), "total": 0, "zero_defect": 0,
        "macro_invariant": 0, "diag_identity": True, "theta_separation": 0,
        "mu_pairs_total": 0, "mu_conservations": 0, "mu_disagreements": 0,
        "f2_carry_refusals": 0,
        "corrections_monomial": 0, "corrections_tetra_naive": 0,
        "corrections_universal": 0,
        "support_histogram": {}, "mass_histogram": {},
        "even_burden": 0, "even_min_mass": None,
        "first_zero": None, "first_nonzero": None, "first_even": None,
        "certificate_witnesses": 0, "certificate_agreement": True,
    }
    quadruples = []
    for w in elements:
        for x in elements:
            for y in elements:
                for z in elements:
                    args = (w, x, y, z)
                    quadruples.append(args)
                    if move == "1-3":
                        a, b, c, u = args
                        defect = pz.stellar_defect_z(ring, a, b, c, u)
                        killed = _fold(ring, (a, b, c))
                        star = add(defect, killed)
                        before_naive = killed
                        after_naive = star
                        theta = pz.theta_z(ring, one, a, b, c)
                        diag_drift = pz.stellar_defect_z(ring, a, b, c, one)
                        # the semantic-stellar drift identity (fan folds)
                        fan = add(add(multiply(multiply(a, b), u),
                                      multiply(multiply(a, c), u)),
                                  multiply(multiply(b, c), u))
                        if add(fan, negate(killed)) != defect:
                            raise PhiRemedyZError("the semantic drift must equal the defect")
                        # the mesh-diagnostic drift: unit-inert defect
                        diag = add(add(multiply(a, b), multiply(a, c)),
                                   multiply(b, c))
                        if add(diag, negate(killed)) != diag_drift:
                            raise PhiRemedyZError("the mesh diagnostic must drift by the unit-inert defect")
                        parent_mu = killed
                    else:
                        a, b, c, d = args
                        defect = pz.flip_defect_z(ring, a, b, c, d)
                        killed = add(multiply(multiply(a, b), c), multiply(multiply(a, b), d))
                        star = add(defect, killed)
                        before_naive = killed
                        after_naive = add(multiply(multiply(a, c), d), multiply(multiply(b, c), d))
                        theta = pz.theta_z(ring, a, b, c, d)
                        diag_drift = defect
                        parent_mu = before_naive
                    data["total"] += 1
                    if defect.is_zero:
                        data["zero_defect"] += 1
                        if data["first_zero"] is None:
                            data["first_zero"] = tuple(ring.payload(e) for e in args)
                    else:
                        if data["first_nonzero"] is None:
                            data["first_nonzero"] = tuple(ring.payload(e) for e in args)
                        if all(coefficient % 2 == 0 for coefficient in defect.coefficients):
                            data["even_burden"] += 1
                            mass = sum(abs(coefficient)
                                       for coefficient in defect.coefficients)
                            if data["first_even"] is None:
                                data["first_even"] = tuple(ring.payload(e) for e in args)
                            if data["even_min_mass"] is None or mass < data["even_min_mass"]:
                                data["even_min_mass"] = mass
                    # -- remedy 1: macrofaces --------------------------------
                    data["macro_invariant"] += 1  # mesh moves: S carried verbatim
                    # the theta separation: Theta_Z - diag drift = 2 x killed
                    if theta != diag_drift:
                        data["theta_separation"] += 1
                    if add(diag_drift, _scale_element(ring, killed, 2)) != theta:
                        raise PhiRemedyZError(
                            "the separation identity Theta_Z = diag drift + 2 x killed failed"
                        )
                    # -- remedy 2: mu-transfer --------------------------------
                    if move == "1-3":
                        distributions = stellar_distributions_z(ring, parent_mu)
                    else:
                        distributions = flip_distributions_z(ring, parent_mu)
                    for _, distribution in distributions:
                        data["mu_pairs_total"] += 1
                        total = zero
                        for payload in distribution:
                            total = add(total, ring.from_payload(payload))
                        if total == parent_mu:
                            data["mu_conservations"] += 1
                        else:
                            raise PhiRemedyZError("a frozen Z distribution failed to conserve")
                    data["mu_disagreements"] += (after_naive != parent_mu)
                    # the Work-2-6 F_2 carry refused over Z (payload level)
                    carried = add(add(parent_mu, one), one)
                    if carried != parent_mu:
                        data["f2_carry_refusals"] += 1
                    else:
                        raise PhiRemedyZError("the F_2 carry must not conserve over Z")
                    # -- remedy 3: corrections --------------------------------
                    patch = signed_monomial_patch(ring, defect, 0)
                    if patch.value(ring) == negate(defect):
                        data["corrections_monomial"] += 1
                    else:
                        raise PhiRemedyZError("the signed monomial patch must carry -defect")
                    support = patch.support()
                    data["support_histogram"][support] = (
                        data["support_histogram"].get(support, 0) + 1
                    )
                    data["mass_histogram"][patch.mass()] = (
                        data["mass_histogram"].get(patch.mass(), 0) + 1
                    )
                    if move == "1-3":
                        four = (a, b, c, u)
                    else:
                        four = (a, b, c, d)
                    tetra_value = _tetra_value(ring, four)
                    if tetra_value == negate(defect):
                        data["corrections_tetra_naive"] += 1
                    if add(tetra_value, _scale_element(ring, star, -2)) != negate(defect):
                        raise PhiRemedyZError(
                            "the universal composite (tetra - 2*star) must carry -defect"
                        )
                    data["corrections_universal"] += 1
    # certificate surface: lex-first zero/nonzero/even + strided sample
    stride = max(1, data["total"] // 12)
    witnesses = []
    for payload in (data["first_zero"], data["first_nonzero"], data["first_even"]):
        if payload is not None:
            witnesses.append(tuple(ring.from_payload(p) for p in payload))
    witnesses.extend(quadruples[::stride])
    for args in witnesses:
        data["certificate_witnesses"] += 1
        if not _witness_certificate_surface(ring, move, args):
            data["certificate_agreement"] = False
    return data


def _witness_certificate_surface(ring: pz.GradedZRing, move: str, args) -> bool:
    """The certificate-level replay of all three remedies on one witness
    quadruple (real carriers, real guarded moves, real transfers, real
    signed patches — every digest recomputed)."""
    if move == "1-3":
        a, b, c, u = args
        carrier = pm.CupCarrier(
            ring, "witness", (0, 1, 2), ((0, 1, 2),),
            ((0, ring.payload(a)), (1, ring.payload(b)), (2, ring.payload(c))),
        )
        move_certificate = pz.z_stellar_subdivide(carrier, (0, 1, 2), u)
    else:
        a, b, c, d = args
        carrier = pm.CupCarrier(
            ring, "witness", (0, 1, 2, 3), ((0, 1, 2), (0, 1, 3)),
            ((0, ring.payload(a)), (1, ring.payload(b)),
             (2, ring.payload(c)), (3, ring.payload(d))),
        )
        move_certificate = pz.z_edge_flip(carrier, (0, 1))
    defect = ring.from_payload(tuple(move_certificate.defect))
    # remedy 1: the macroface reading of the same move (semantic for 1-3,
    # a genuine mesh flip inside the surrounding quad cell for 2-2 -- a
    # flip is mesh-level by construction, the Work-2-6 verdict)
    if move == "1-3":
        macro = macroface_from_cup(carrier)
        semantic = semantic_stellar_z(macro, 0, args[3])
        if ring.from_payload(tuple(semantic.drift)) != defect:
            return False
    else:
        macro = MacrofaceCarrierZ(
            ring, carrier.name + "/quad", ((0, 2, 1, 3),), carrier.labels,
            (((0, 1, 2), (0, 1, 3)),), (), False,
        )
        mesh_certificate = mesh_flip_z(macro, 0, (0, 1))
        if ring.from_payload(tuple(mesh_certificate.diag_drift)) != defect:
            return False
    # remedy 2: the transfer conserves and disagrees exactly off zero
    mu = mu_from_cup_z(carrier)
    if mu.phi_mu() != carrier.phi_m():
        return False
    if move == "1-3":
        distribution = stellar_distributions_z(ring, mu.weight_table[carrier.face_tuple[0]])[0][1]
        transferred = mu_stellar_z(mu, carrier.face_tuple[0], args[3], distribution)
    else:
        distribution = flip_distributions_z(ring, ring.add(
            mu.weight_table[carrier.face_tuple[0]], mu.weight_table[carrier.face_tuple[1]]
        ))[0][1]
        transferred = mu_flip_z(mu, (0, 1), distribution)
    if transferred.phi_mu_payload != ring.payload(mu.phi_mu()):
        return False
    naive_after = ring.from_payload(tuple(transferred.naive_after))
    naive_before = ring.from_payload(tuple(transferred.naive_before))
    if naive_after != ring.add(naive_before, defect):
        return False
    # remedy 3: both patch kinds restore Phi(before)
    for patch_kind in ("monomial", "universal"):
        corrected = correct_move_z(ring, move_certificate, patch_kind)
        after = pm.CupCarrier(
            ring, move_certificate.name + "'", move_certificate.vertices_after,
            move_certificate.faces_after, move_certificate.labels_after, False,
        )
        before = pm.CupCarrier(
            ring, move_certificate.name, move_certificate.vertices_before,
            move_certificate.faces_before, move_certificate.labels_before, False,
        )
        if ring.add(after.phi_m(), corrected_patch_value(ring, corrected)) != before.phi_m():
            return False
    return True


def corrected_patch_value(ring, certificate: CorrectionCertificateZ):
    """The patch value of a correction certificate, recomputed from raw
    payloads (a small public helper for replays)."""
    patch = SignedPatch(
        faces=tuple(certificate.patch_faces),
        labels=tuple((v, tuple(p)) for v, p in certificate.patch_labels),
        multiplicities=tuple(certificate.patch_multiplicities),
    )
    return patch.value(ring)


@dataclass(frozen=True)
class ZRemedyFalsification:
    """Exhaustive measurement of the three remedies over one ring/move box.

    Cross-check obligations (asserted by :func:`classify_remedies_z` and
    re-asserted on replay): ``zero_defect``/``even_burden`` and the
    lex-first witnesses must reproduce Work 2-20's
    ``classify_z_defects`` (the same box, the same order); macroface
    invariance and both correction kinds must be total on the box; the
    ``mu`` conservations must be total; ``mu_disagreements`` must equal
    ``total - zero_defect``; the ``F_2`` carry must be refused everywhere;
    the separation identity ``Theta_Z = diag drift + 2 x killed`` must
    hold on every quadruple."""

    ring_name: str
    move: str
    box_size: int
    total: int
    zero_defect: int
    macro_invariant: int
    theta_separation: int
    mu_pairs_total: int
    mu_conservations: int
    mu_disagreements: int
    f2_carry_refusals: int
    corrections_monomial: int
    corrections_tetra_naive: int
    corrections_universal: int
    support_histogram: tuple[tuple[int, int], ...]
    mass_histogram: tuple[tuple[int, int], ...]
    even_burden: int
    even_min_mass: Optional[int]
    certificate_witnesses: int
    certificate_agreement: bool
    lex_first_zero: tuple
    lex_first_nonzero: tuple
    lex_first_even: tuple

    def verifies(self, ring: pz.GradedZRing, box=None) -> bool:
        if type(ring) is not pz.GradedZRing or ring.name != self.ring_name:
            return False
        data = _remedy_pass_z(ring, self.move, box)
        return (
            data["box_size"] == self.box_size
            and data["total"] == self.total
            and data["zero_defect"] == self.zero_defect
            and data["macro_invariant"] == self.macro_invariant
            and data["theta_separation"] == self.theta_separation
            and data["mu_pairs_total"] == self.mu_pairs_total
            and data["mu_conservations"] == self.mu_conservations
            and data["mu_disagreements"] == self.mu_disagreements
            and data["f2_carry_refusals"] == self.f2_carry_refusals
            and data["corrections_monomial"] == self.corrections_monomial
            and data["corrections_tetra_naive"] == self.corrections_tetra_naive
            and data["corrections_universal"] == self.corrections_universal
            and tuple(sorted(data["support_histogram"].items())) == self.support_histogram
            and tuple(sorted(data["mass_histogram"].items())) == self.mass_histogram
            and data["even_burden"] == self.even_burden
            and data["even_min_mass"] == self.even_min_mass
            and data["certificate_witnesses"] == self.certificate_witnesses
            and data["certificate_agreement"] == self.certificate_agreement
            and data["first_zero"] == self.lex_first_zero
            and data["first_nonzero"] == self.lex_first_nonzero
            and data["first_even"] == self.lex_first_even
        )


def classify_remedies_z(ring: pz.GradedZRing, move: str, box=None) -> ZRemedyFalsification:
    """Run the falsifier pass and cross-check it against Work 2-20's
    signed-defect classification (fail-closed on disagreement; the
    cross-check runs on the default generator boxes only)."""
    _require_ring(ring)
    data = _remedy_pass_z(ring, move, box)
    if box is None:
        classification = pz.classify_z_defects(ring, move)
        if data["zero_defect"] != classification.zero_count:
            raise PhiRemedyZError("the falsifier must reproduce the Work-2-20 zero count")
        if data["even_burden"] != classification.even_nonzero:
            raise PhiRemedyZError("the falsifier must reproduce the Work-2-20 even count")
        if data["first_zero"] != classification.lex_first_zero:
            raise PhiRemedyZError("the falsifier lex-first zero witness drifted")
        if data["first_nonzero"] != classification.lex_first_nonzero:
            raise PhiRemedyZError("the falsifier lex-first nonzero witness drifted")
        if data["first_even"] != classification.lex_first_even:
            raise PhiRemedyZError("the falsifier lex-first even witness drifted")
    if data["macro_invariant"] != data["total"]:
        raise PhiRemedyZError("the macroface remedy must be totally invariant on mesh moves")
    if data["mu_conservations"] != data["mu_pairs_total"]:
        raise PhiRemedyZError("every frozen Z distribution must conserve")
    if data["mu_disagreements"] != data["total"] - data["zero_defect"]:
        raise PhiRemedyZError("the mu disagreement set must be the nonzero-defect set")
    if data["f2_carry_refusals"] != data["total"]:
        raise PhiRemedyZError("the F_2 carry must be refused on every quadruple over Z")
    if data["corrections_monomial"] != data["total"]:
        raise PhiRemedyZError("the signed monomial patch must restore Phi(before) everywhere")
    if data["corrections_universal"] != data["total"]:
        raise PhiRemedyZError("the universal composite patch must restore Phi(before) everywhere")
    if not data["certificate_agreement"]:
        raise PhiRemedyZError("a certificate-level witness disagreed with the payload pass")
    falsification = ZRemedyFalsification(
        ring_name=ring.name, move=move, box_size=data["box_size"],
        total=data["total"], zero_defect=data["zero_defect"],
        macro_invariant=data["macro_invariant"],
        theta_separation=data["theta_separation"],
        mu_pairs_total=data["mu_pairs_total"],
        mu_conservations=data["mu_conservations"],
        mu_disagreements=data["mu_disagreements"],
        f2_carry_refusals=data["f2_carry_refusals"],
        corrections_monomial=data["corrections_monomial"],
        corrections_tetra_naive=data["corrections_tetra_naive"],
        corrections_universal=data["corrections_universal"],
        support_histogram=tuple(sorted(data["support_histogram"].items())),
        mass_histogram=tuple(sorted(data["mass_histogram"].items())),
        even_burden=data["even_burden"],
        even_min_mass=data["even_min_mass"],
        certificate_witnesses=data["certificate_witnesses"],
        certificate_agreement=data["certificate_agreement"],
        lex_first_zero=data["first_zero"],
        lex_first_nonzero=data["first_nonzero"],
        lex_first_even=data["first_even"],
    )
    if not falsification.verifies(ring, box):
        raise PhiRemedyZError("the Z remedy falsification failed replay")
    return falsification


# ---------------------------------------------------------------------------
# The table: every certificate in one deterministic pass
# ---------------------------------------------------------------------------

def remedies_z_table() -> dict[str, object]:
    """Every certificate of this module, in one deterministic pass."""
    rings = {
        "point": pz.point_ring_z(),
        "torus": pz.torus_ring_z(),
        "s2": pz.s2_ring_z(),
        "sigma2": pz.sigma2_ring_z(),
    }
    permutation_rows = {
        arity: polygon_permutation_row(rings["torus"], arity) for arity in (3, 4, 5)
    }
    carriers = pz.frozen_carriers(rings["torus"])
    macrofaces = {
        name: macroface_from_cup(carrier)
        for name, carrier in carriers.items()
        if name != "square"
    }
    square = carriers["square"]
    macrofaces["square"] = MacrofaceCarrierZ(
        rings["torus"], "founding square (Z, quad cell)", ((0, 1, 3, 2),),
        square.labels, (((0, 1, 2), (1, 2, 3)),), (), False,
    )
    falsifications = {
        (key, move): classify_remedies_z(rings[key], move)
        for key in ("point", "torus", "s2", "sigma2")
        for move in ("1-3", "2-2")
    }
    integer_box = tuple(rings["point"].from_payload((n,)) for n in range(-2, 3))
    integer_box_pass = {
        move: classify_remedies_z(rings["point"], move, box=integer_box)
        for move in ("1-3", "2-2")
    }
    return {
        "rings": rings,
        "permutation_rows": permutation_rows,
        "carriers": carriers,
        "macrofaces": macrofaces,
        "falsifications": falsifications,
        "integer_box_pass": integer_box_pass,
    }
