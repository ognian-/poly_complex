"""Cup-face evaluation ``Phi_M`` and the guarded bistellar-move defect
measurement (lineage 2, Work 2-3; charter ``work2-1.md`` path P6, first
open probe; ``work2-2.md`` §13 step 1).

This module defines the lineage's first geometric enrichment of the
arithmetic: vertices of a fully labelled polygonal carrier carry labels in a
presented cohomology ring ``H^*(M; F_2)``, faces evaluate by the cup product,

::

    m(F)     = smile_{v in vertices(F)} ell(v),
    Phi_M(K) = sum_F m(F)   in H^*(M; F_2),

and — on the grid-torus fixture — the Poincare-dual geometric reading

::

    Z(K) = PD(Phi_M(K)),   PD(x) = x cap [T^2],

realized by explicit cap products on chains with replayable certificates.

The charter's first open probe is then executed: the behaviour of ``Phi_M``
under guarded bistellar surface moves (stellar 1-3 with a label parameter,
its inverse 3-1, and the 2-2 edge flip) is *measured*, not assumed.  The
headline measurements (all computed, all replayable):

* over ``F_2`` the defect of *every* bistellar move in this module is the
  same universal cochain — the tetrahedral boundary sum

    ``Theta(w,x,y,z) = wxy + wxz + wyz + xyz``,

  which is exactly lineage-1's ``Phi(partial Delta^3)``: the 1-3 defect is
  ``Theta(u,a,b,c)`` and the 2-2 defect is ``Theta(a,b,c,d)`` (verified by
  term expansion in any commutative ``F_2``-algebra);
* ``Phi_M`` is therefore **not** move-invariant in general: the zero-defect
  configurations form a measured subset of the label space (exhaustive
  single-move classification on the presented rings), and whether a *fixed*
  abstract label pattern defects is decided by the ambient manifold's
  relation ideal (witness: pattern ``(g1, g2, 1 | new g1)`` has zero 1-3
  defect on ``T^2`` and ``S^2`` but defects by ``x^2`` on ``RP^2``);
* the classical Work-35/41 obstruction is the ``M = pt``,
  ``Z``-coefficient shadow of the same tetrahedron arithmetic (symbolic
  witness: over ``Z`` the stellar defect is ``u(ab+bc+ca) - abc``, nonzero
  for ``u = 0``; the all-ones configuration defects ``2`` over ``Z`` but
  ``0`` over ``F_2`` — a coefficient-ring effect, computed not assumed);
* an *untwisted* state sum over the label algebra carries no information:
  ``sum_{(a,b,c)} a*b*c = (sum a)(sum b)(sum c) = 0`` on the presented
  rings — Work 43's separating ``Z_epsilon`` lives in its sign twist.

Descent (charter §3): at ``M = pt`` over ``Z[X]`` the cup product is the
ordinary degree-0 product, and the generic evaluator here reproduces
``apoly.homology_labels.phi_point``, lineage-1 ``K.value()``, and the exp05
decorated cup value — the regression every ``Phi_M`` implementation must
keep passing (gate G5', fail-closed, negative control included).

Scope guards (Work-2-3 nonclaims, honored):

* no move-invariance is claimed anywhere — the measurements show the
  opposite in general; the classification is single-move, at presentation
  level, on the named finite rings;
* no correction complex, no mu-transfer, no macroface remedy is constructed
  (theory §10 remedies remain cited targets);
* ``F_2`` coefficients only for the geometric case; the ``Z``-coefficient
  ``A_cup`` of charter §2 (closed oriented carrier + ordered-face
  convention) stays deferred, so no ordering convention is needed here
  (repair D2 — over ``F_2`` every face value is order-free);
* no covers (P3), no ``K^vee`` (P9), no embeddings (P8); Poincare duality
  is realized as *fixture data* on the torus, not as a theorem about all
  carriers.

Move-family locality contract (frozen here; W88 guardrail — nothing is
imported from lineage-1 ``M_total``):

* 1-3 acts on one face and adds one fully labelled semantic vertex;
* 3-1 acts on the closed star of one degree-3 vertex and deletes it;
* 2-2 acts on the star of one interior edge;
* labels outside the support are untouched; every move produces its own
  replayable certificate (W30 harness discipline: guards + history replay);
* new-vertex labels are *parameters* of the move, never selected by the
  module (no target-dependent canonical selection, Work 79).

Anti-forgery discipline (Work 79, adopted verbatim): no certificate consults
``Phi`` or any polynomial-equality oracle; canonical witnesses are chosen by
lexicographic order over payload tuples alone; every tampered certificate,
illegal move, or forged duality table fails closed with
:class:`PhiMError`.  This module only *reads* lineage modules
(``apoly.homology_labels``, ``apoly.topology``) and never mutates them.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations, product
from typing import Iterable, Mapping, Optional, Sequence

from apoly import homology_labels as hl

__all__ = [
    "PhiMError",
    "LabelAlgebra",
    "PresentedRingF2",
    "ZXAlgebra",
    "torus_label_algebra",
    "rp2_label_algebra",
    "s2_label_algebra",
    "s2_boundary",
    "theta",
    "defect_stellar",
    "defect_flip",
    "theta_z_witness",
    "CupCarrier",
    "edges_from_faces",
    "canonical_face",
    "stellar_subdivide",
    "vertex_remove",
    "edge_flip",
    "MoveCertificate",
    "MoveHistory",
    "run_history",
    "cap_product_1",
    "cap_product_2",
    "TorusPoincareDuality",
    "certify_torus_duality",
    "GeometricCycleReading",
    "geometric_cycle_reading",
    "MovePattern",
    "pattern_table",
    "MoveDefectClassification",
    "classify_move_defects",
    "element_sum",
    "face_label_sum",
    "phi_pt_generic",
    "point_regression_gate",
    "point_regression_negative_control",
]


class PhiMError(ValueError):
    """Fail-closed error raised before any Phi_M fact is advertised."""


# ---------------------------------------------------------------------------
# Label algebras: the coefficient targets of Phi_M
# ---------------------------------------------------------------------------


class LabelAlgebra:
    """The minimal commutative-algebra interface Phi_M is polymorphic in.

    Two instantiations carry the work: presented finite ``F_2`` rings
    (``H^*(M; F_2)`` as
    :class:`~apoly.homology_labels.QuotientMonomialAlgebraF2`, the
    geometric case) and ``Z[X]`` in degree 0 (the ``M = pt`` descent case,
    via sympy).  Elements travel in certificates as *payloads* — primitive
    tuples (``F_2`` rings) or exact strings (``Z[X]``) — and every replay
    goes through :meth:`from_payload`.
    """

    name: str
    finite: bool

    def zero(self):
        raise NotImplementedError

    def unit(self):
        raise NotImplementedError

    def add(self, x, y):
        raise NotImplementedError

    def multiply(self, x, y):
        raise NotImplementedError

    def payload(self, x):
        raise NotImplementedError

    def from_payload(self, payload):
        raise NotImplementedError

    def all_elements(self) -> Iterable:
        raise NotImplementedError

    def describe(self, x) -> str:
        return repr(x)


class PresentedRingF2(LabelAlgebra):
    """Adapter for a presented finite F_2 quotient algebra (the A_cup case)."""

    finite = True

    def __init__(self, ring: hl.QuotientMonomialAlgebraF2) -> None:
        if type(ring) is not hl.QuotientMonomialAlgebraF2:
            raise PhiMError("a presented F_2 ring needs an exact QuotientMonomialAlgebraF2")
        self.ring = ring
        self.name = ring.name

    def zero(self):
        return self.ring.zero()

    def unit(self):
        return self.ring.unit()

    def add(self, x, y):
        return x + y

    def multiply(self, x, y):
        return self.ring.multiply(x, y)

    def payload(self, x):
        if type(x) is not self.ring.Element or x.algebra != self.ring:
            raise PhiMError("payload requested for a foreign element")
        return x.coefficients

    def from_payload(self, payload):
        if type(payload) is not tuple or any(c not in (0, 1) for c in payload):
            raise PhiMError(f"malformed F_2 payload {payload!r}")
        return self.ring.Element(self.ring, payload)

    def all_elements(self):
        return self.ring.all_elements()

    def describe(self, x) -> str:
        return repr(x)

    def generator(self, name: str):
        return self.ring.generator(name)


def torus_label_algebra() -> PresentedRingF2:
    """H^*(T^2; F_2) = F_2[alpha,beta]/(alpha^2, beta^2) as label algebra."""
    return PresentedRingF2(hl.torus_cohomology_f2())


def rp2_label_algebra() -> PresentedRingF2:
    """H^*(RP^2; F_2) = F_2[x]/(x^3) as label algebra."""
    return PresentedRingF2(hl.rp2_cohomology_f2())


def s2_label_algebra() -> PresentedRingF2:
    """H^*(S^2; F_2) = F_2[u]/(u^2), |u| = 2, as label algebra."""
    return PresentedRingF2(hl.QuotientMonomialAlgebraF2("H^*(S^2; F_2)", ("u",), (2,)))


class ZXAlgebra(LabelAlgebra):
    """``Z[X]`` in degree 0 — the ``M = pt`` descent target (charter §3).

    Cup product = ordinary product; payloads are exact sympy strings.
    Exhaustive classification is deliberately unavailable here (an infinite
    algebra must not be silently enumerated).
    """

    finite = False

    def __init__(self) -> None:
        import sympy as sp

        self._sp = sp
        self.name = "Z[X] (M = pt, degree 0)"

    def zero(self):
        return self._sp.Integer(0)

    def unit(self):
        return self._sp.Integer(1)

    def add(self, x, y):
        return self._sp.expand(x + y)

    def multiply(self, x, y):
        return self._sp.expand(x * y)

    def payload(self, x):
        return (self._sp.srepr(self._sp.sympify(x)),)

    def from_payload(self, payload):
        if type(payload) is not tuple or len(payload) != 1:
            raise PhiMError("Z[X] payloads are 1-tuples of exact sympy strings")
        return self._sp.sympify(payload[0])

    def all_elements(self):  # pragma: no cover - guard, never used
        raise PhiMError("Z[X] is infinite; exhaustive classification is unavailable")

    def describe(self, x) -> str:
        return str(x)


def s2_boundary() -> hl.SimplicialSurfaceFixture:
    """The tetrahedron boundary as a certified S^2 fixture (chi = 2)."""
    triangles = tuple(sorted(tuple(sorted(t)) for t in combinations(range(4), 3)))
    fixture = hl.SimplicialSurfaceFixture(
        name="tetrahedron boundary S^2",
        vertices=(0, 1, 2, 3),
        edges=tuple(sorted({tuple(sorted(e)) for t in triangles for e in combinations(t, 2)})),
        triangles=triangles,
    )
    if not (fixture.is_closed_surface() and fixture.all_links_circles()):
        raise PhiMError("the S^2 fixture failed its closed-surface screen")
    if fixture.euler_characteristic() != 2:
        raise PhiMError("the S^2 fixture must have Euler characteristic 2")
    if not fixture.orientable():
        raise PhiMError("the S^2 fixture must be orientable")
    return fixture


# ---------------------------------------------------------------------------
# The universal move-defect cochain Theta = Phi(partial Delta^3)
# ---------------------------------------------------------------------------


def _require_f2(algebra: LabelAlgebra) -> None:
    if type(algebra) is not PresentedRingF2:
        raise PhiMError("the F_2 defect identities are stated over F_2 rings only")


def theta(algebra: LabelAlgebra, w, x, y, z):
    """``Theta(w,x,y,z) = wxy + wxz + wyz + xyz`` — the tetrahedral boundary sum.

    This is lineage-1's ``Phi(partial Delta^3)`` with vertex labels ``w, x,
    y, z``.  Over ``F_2`` it is simultaneously the defect of the stellar
    1-3 move (labels ``(u,a,b,c)``) and of the 2-2 flip (labels
    ``(a,b,c,d)``) — see :func:`defect_stellar` / :func:`defect_flip`.
    """
    mul = algebra.multiply
    add = algebra.add
    return add(
        add(add(mul(mul(w, x), y), mul(mul(w, x), z)), mul(mul(w, y), z)),
        mul(mul(x, y), z),
    )


def defect_stellar(algebra: LabelAlgebra, a, b, c, u):
    """Defect of the 1-3 stellar subdivision of a triangle ``(a,b,c)`` by a
    new vertex labelled ``u``: ``Phi_after + Phi_before =
    u*(ab+bc+ca) + abc`` over ``F_2``.

    Checked against :func:`theta` by evaluation (the four terms are exactly
    the faces of the tetrahedron on ``{u,a,b,c}``); the move certificates
    never rely on any formula — they recompute both ``Phi`` values from raw
    carrier data.
    """
    _require_f2(algebra)
    mul = algebra.multiply
    add = algebra.add
    formula = add(mul(u, add(add(mul(a, b), mul(b, c)), mul(c, a))), mul(mul(a, b), c))
    if add(formula, theta(algebra, u, a, b, c)) != algebra.zero():
        raise PhiMError("the stellar-defect/Theta identity failed replay")
    return formula


def defect_flip(algebra: LabelAlgebra, a, b, c, d):
    """Defect of the 2-2 flip replacing faces ``abc, abd`` by ``acd, bcd``:
    ``(a+b)*cd + ab*(c+d)`` over ``F_2`` — again ``Theta(a,b,c,d)``."""
    _require_f2(algebra)
    mul = algebra.multiply
    add = algebra.add
    formula = add(mul(add(a, b), mul(c, d)), mul(mul(a, b), add(c, d)))
    if add(formula, theta(algebra, a, b, c, d)) != algebra.zero():
        raise PhiMError("the flip-defect/Theta identity failed replay")
    return formula


def theta_z_witness():
    """The Work-35/41 obstruction as the ``M = pt``, ``Z``-coefficient shadow.

    Over ``Z`` the stellar defect is ``u*(ab+bc+ca) - abc`` (minus, not
    plus); the symbolic witness exhibits the generic non-invariance
    (``u = 0`` gives ``-abc``) and the coefficient-ring effect: the
    all-ones configuration defects ``2`` over ``Z`` but ``0`` over ``F_2``.
    """
    import sympy as sp

    a, b, c, u = sp.symbols("a b c u")
    defect_z = sp.expand(u * (a * b + b * c + c * a) - a * b * c)
    u0 = sp.expand(defect_z.subs(u, 0))
    ones_z = sp.expand(defect_z.subs({a: 1, b: 1, c: 1, u: 1}))
    if u0 != -a * b * c:
        raise PhiMError("the Z-coefficient stellar defect drifted")
    if ones_z != 2:
        raise PhiMError("the all-ones Z defect must be 3 - 1 = 2")
    return {
        "defect_z": defect_z,
        "u=0 defect": u0,
        "all-ones defect over Z": ones_z,
        "all-ones defect mod 2": sp.Integer(ones_z % 2),
    }


# ---------------------------------------------------------------------------
# Fully labelled polygonal carriers
# ---------------------------------------------------------------------------


def canonical_face(face: Sequence[int]) -> tuple[int, ...]:
    """The canonical representative of a polygonal face.

    All cyclic rotations and the reversed orientation are identified (over
    ``F_2`` the cup product is commutative, so a face's value does not
    depend on the choice); the canonical form is the lexicographically
    smallest representative — a pure order convention, no content (Work 79).
    """
    if type(face) is not tuple or len(face) < 3 or len(set(face)) != len(face):
        raise PhiMError(f"malformed face {face!r}")
    candidates = []
    for oriented in (tuple(face), tuple(reversed(face))):
        for start in range(len(oriented)):
            candidates.append(oriented[start:] + oriented[:start])
    return min(candidates)


def edges_from_faces(faces: Iterable[Sequence[int]]) -> tuple[tuple[int, int], ...]:
    out: set[tuple[int, int]] = set()
    for face in faces:
        for i in range(len(face)):
            out.add(tuple(sorted((face[i], face[(i + 1) % len(face)]))))
    return tuple(sorted(out))


def _edge_cut_counts(faces: Sequence[Sequence[int]]) -> dict[tuple[int, int], int]:
    counts: dict[tuple[int, int], int] = {}
    for face in faces:
        for i in range(len(face)):
            edge = tuple(sorted((face[i], face[(i + 1) % len(face)])))
            counts[edge] = counts.get(edge, 0) + 1
    return counts


@dataclass(frozen=True)
class CupCarrier:
    """A fully labelled polygonal carrier: every vertex is semantic and
    carries an ``A_cup`` label; ``Phi_M`` is defined on exactly these.

    ``closed`` (when True) asserts the closed-surface screen: every edge in
    exactly two faces.  Moves must preserve a declared screen (guard).
    """

    algebra: LabelAlgebra
    name: str
    vertices: tuple[int, ...]
    faces: tuple[tuple[int, ...], ...]
    labels: tuple[tuple[int, object], ...]
    closed: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.algebra, LabelAlgebra):
            raise PhiMError("a carrier needs an exact LabelAlgebra")
        if type(self.name) is not str or not self.name:
            raise PhiMError("a carrier needs a name")
        if tuple(sorted(self.vertices)) != self.vertices or not self.vertices:
            raise PhiMError("vertices must be a nonempty sorted tuple")
        if len(dict(self.labels)) != len(self.labels):
            raise PhiMError("labels must be given once per vertex")
        table = dict(self.labels)
        if sorted(table) != list(self.vertices):
            raise PhiMError(
                "a Phi_M carrier is fully labelled: every vertex carries exactly one label"
            )
        canonical = tuple(sorted(canonical_face(f) for f in self.faces))
        if len(set(canonical)) != len(canonical):
            raise PhiMError("faces must be pairwise distinct (up to rotation/reversal)")
        for face in canonical:
            if any(v not in self.vertices for v in face):
                raise PhiMError("a face references an unknown vertex")
        for _, payload in self.labels:
            self.algebra.from_payload(payload)  # fail closed on malformed labels
        if self.closed:
            counts = _edge_cut_counts(canonical)
            if not counts or any(value != 2 for value in counts.values()):
                raise PhiMError("a carrier declared closed failed its screen")

    # -- payload plumbing ---------------------------------------------------
    @property
    def face_tuple(self) -> tuple[tuple[int, ...], ...]:
        return tuple(sorted(canonical_face(f) for f in self.faces))

    @property
    def label_table(self) -> dict[int, object]:
        return {vid: self.algebra.from_payload(payload) for vid, payload in self.labels}

    def edge_set(self) -> tuple[tuple[int, int], ...]:
        return edges_from_faces(self.face_tuple)

    # -- the evaluation -----------------------------------------------------
    def face_value(self, face: Sequence[int]):
        """``m(F) = smile_{v in F} ell(v)`` — order-free over F_2."""
        labels = self.label_table
        value = self.algebra.unit()
        for vid in face:
            value = self.algebra.multiply(value, labels[vid])
        return value

    def phi_m(self):
        """``Phi_M(K) = sum_F m(F)`` in the label algebra."""
        total = self.algebra.zero()
        for face in self.face_tuple:
            total = self.algebra.add(total, self.face_value(face))
        return total

    def describe(self) -> str:
        labels = {vid: self.algebra.describe(self.algebra.from_payload(p))
                  for vid, p in self.labels}
        return f"{self.name}: {len(self.vertices)} vertices, {len(self.faces)} faces, labels={labels}"


# ---------------------------------------------------------------------------
# Guarded bistellar moves (W30 harness discipline: guards + replayable certs)
# ---------------------------------------------------------------------------


def _faces_with_edge(faces: Sequence[tuple[int, ...]],
                     edge: tuple[int, int]) -> list[tuple[int, ...]]:
    key = tuple(sorted(edge))
    return [
        f for f in faces
        if any(tuple(sorted((f[i], f[(i + 1) % len(f)]))) == key for i in range(len(f)))
    ]


def _opposite_vertex(face: Sequence[int], a: int, b: int) -> int:
    others = tuple(v for v in face if v not in (a, b))
    if len(others) != 1:
        raise PhiMError(f"face {face} is not triangular on the edge ({a},{b})")
    return others[0]


def _jsonable(value):
    if isinstance(value, tuple):
        return tuple(_jsonable(v) for v in value)
    if isinstance(value, list):
        return [_jsonable(v) for v in value]
    return value


@dataclass(frozen=True)
class MoveCertificate:
    """Replayable record of one guarded move and its measured defect.

    Replay rebuilds both carriers from raw payloads, re-checks the local
    replacement rule for the move kind, recomputes both ``Phi_M`` values,
    and checks ``Phi_after = Phi_before + defect``.  No formula is trusted:
    the defect is recomputed from the carriers, never from Theta.
    """

    kind: str  # "1-3", "3-1", "2-2"
    name: str
    descriptor: tuple  # ("1-3", face, new_vid, label_payload) / ("3-1", vid) / ("2-2", edge)
    vertices_before: tuple[int, ...]
    faces_before: tuple[tuple[int, ...], ...]
    labels_before: tuple[tuple[int, object], ...]
    vertices_after: tuple[int, ...]
    faces_after: tuple[tuple[int, ...], ...]
    labels_after: tuple[tuple[int, object], ...]
    defect: object
    closed: bool
    digest: str

    def _digest_input(self) -> tuple:
        return (
            self.kind, self.name, _jsonable(self.descriptor),
            self.vertices_before, self.faces_before, _jsonable(self.labels_before),
            self.vertices_after, self.faces_after, _jsonable(self.labels_after),
            _jsonable(self.defect), self.closed,
        )

    def verifies(self, algebra: LabelAlgebra) -> bool:
        import json

        try:
            return self._verifies(algebra, json)
        except (PhiMError, KeyError, TypeError, ValueError):
            return False

    def _verifies(self, algebra: LabelAlgebra, json) -> bool:
        before = CupCarrier(algebra, self.name, self.vertices_before,
                            self.faces_before, self.labels_before, self.closed)
        after = CupCarrier(algebra, self.name + "'", self.vertices_after,
                           self.faces_after, self.labels_after, self.closed)
        if algebra.add(before.phi_m(), algebra.from_payload(self.defect)) != after.phi_m():
            return False
        fb = {canonical_face(f) for f in self.faces_before}
        fa = {canonical_face(f) for f in self.faces_after}
        labels_b = dict(self.labels_before)
        labels_a = dict(self.labels_after)
        kind = self.descriptor[0]
        if kind == "1-3":
            _, face, new_vid, label_payload = self.descriptor
            face = canonical_face(tuple(face))
            n = len(face)
            star = {canonical_face((face[i], face[(i + 1) % n], new_vid)) for i in range(n)}
            if (fb - {face}) | star != fa or len(fa) != len(fb) - 1 + n:
                return False
            if set(labels_a) - set(labels_b) != {new_vid}:
                return False
            if labels_a[new_vid] != label_payload:
                return False
            if {k: v for k, v in labels_a.items() if k != new_vid} != labels_b:
                return False
        elif kind == "3-1":
            _, vid = self.descriptor
            if set(labels_b) - set(labels_a) != {vid}:
                return False
            if {k: v for k, v in labels_b.items() if k != vid} != labels_a:
                return False
            star_faces = {f for f in fb if vid in f}
            if len(star_faces) != 3 or any(len(f) != 3 for f in star_faces):
                return False
            link = tuple(sorted({v for f in star_faces for v in f if v != vid}))
            if len(link) != 3:
                return False
            replacement = canonical_face(link)
            if (fb - star_faces) | {replacement} != fa or len(fa) != len(fb) - 2:
                return False
        elif kind == "2-2":
            _, edge = self.descriptor
            key = tuple(sorted(edge))
            incident = _faces_with_edge(sorted(fb), key)
            if len(incident) != 2 or labels_a != labels_b:
                return False
            if self.vertices_after != self.vertices_before:
                return False
            a, b = key
            c = _opposite_vertex(incident[0], a, b)
            d = _opposite_vertex(incident[1], a, b)
            expected = {canonical_face((a, c, d)), canonical_face((b, d, c))}
            if (fb - set(incident)) | expected != fa or len(fa) != len(fb):
                return False
        else:
            return False
        payload = json.dumps(self._digest_input()).encode("utf-8")
        return sha256(payload).hexdigest() == self.digest

def _finish(kind: str, name: str, descriptor, before: CupCarrier, after: CupCarrier,
            defect) -> MoveCertificate:
    certificate = MoveCertificate(
        kind=kind, name=name, descriptor=descriptor,
        vertices_before=before.vertices, faces_before=before.face_tuple,
        labels_before=before.labels,
        vertices_after=after.vertices, faces_after=after.face_tuple,
        labels_after=after.labels,
        defect=before.algebra.payload(defect), closed=before.closed,
        digest="pending",
    )
    import json

    object.__setattr__(
        certificate, "digest",
        sha256(json.dumps(certificate._digest_input()).encode("utf-8")).hexdigest(),
    )
    return certificate


def stellar_subdivide(carrier: CupCarrier, face: Sequence[int], new_label) -> MoveCertificate:
    """Guarded 1-3 (or 1-k) stellar subdivision: insert one fully labelled
    semantic vertex into one face.

    Locality contract: only this face changes; the new vertex id is
    ``max(vertices)+1``; the new label is a *parameter*.  Over ``F_2`` the
    defect is ``Theta(u, a, b, c)`` — recomputed from the carriers by the
    certificate, never trusted from the formula.
    """
    face_c = canonical_face(tuple(face))
    if face_c not in carrier.face_tuple:
        raise PhiMError(f"stellar subdivision needs an existing face, got {face}")
    new_vid = max(carrier.vertices) + 1
    faces_new = [f for f in carrier.face_tuple if f != face_c]
    n = len(face_c)
    for i in range(n):
        faces_new.append(canonical_face((face_c[i], face_c[(i + 1) % n], new_vid)))
    after = CupCarrier(
        carrier.algebra, carrier.name + "'",
        tuple(sorted(carrier.vertices + (new_vid,))),
        tuple(sorted(faces_new)),
        tuple(sorted(carrier.labels + ((new_vid, carrier.algebra.payload(new_label)),))),
        carrier.closed,
    )
    defect = carrier.algebra.add(after.phi_m(), carrier.phi_m())
    descriptor = ("1-3", face_c, new_vid, carrier.algebra.payload(new_label))
    certificate = _finish("1-3", carrier.name, descriptor, carrier, after, defect)
    if not certificate.verifies(carrier.algebra):
        raise PhiMError("the stellar-move certificate failed replay")
    return certificate


def vertex_remove(carrier: CupCarrier, vid: int) -> MoveCertificate:
    """Guarded 3-1: collapse the star of a degree-3 vertex.

    Guards (fail-closed): the vertex lies in exactly three triangular faces
    whose other vertices are three distinct link vertices; the replacement
    face is not already present; no edge incident to the vertex survives in
    a face outside the star.  The vertex and its label are deleted
    (recorded in the certificate).
    """
    if vid not in carrier.vertices:
        raise PhiMError("3-1 needs an existing vertex")
    faces = carrier.face_tuple
    star = [f for f in faces if vid in f]
    if len(star) != 3 or any(len(f) != 3 for f in star):
        raise PhiMError(f"3-1 guard: vertex {vid} must have exactly 3 triangular faces")
    link = tuple(sorted({v for f in star for v in f if v != vid}))
    if len(link) != 3:
        raise PhiMError("3-1 guard: the link of the vertex must be a 3-cycle")
    replacement = canonical_face(link)
    if replacement in faces:
        raise PhiMError("3-1 guard: the replacement face already exists")
    # No face outside the star can contain an edge incident to vid (such a
    # face would contain vid, hence lie in the star), so the only surviving
    # obligation is the surface screen — replayed fail-closed by the after
    # carrier's constructor when the carrier is declared closed.
    faces_new = [f for f in faces if f not in star] + [replacement]
    after = CupCarrier(
        carrier.algebra, carrier.name + "'",
        tuple(v for v in carrier.vertices if v != vid),
        tuple(sorted(faces_new)),
        tuple(sorted((v, p) for v, p in carrier.labels if v != vid)),
        carrier.closed,
    )
    defect = carrier.algebra.add(after.phi_m(), carrier.phi_m())
    certificate = _finish("3-1", carrier.name, ("3-1", vid), carrier, after, defect)
    if not certificate.verifies(carrier.algebra):
        raise PhiMError("the 3-1 certificate failed replay")
    return certificate


def edge_flip(carrier: CupCarrier, edge: tuple[int, int]) -> MoveCertificate:
    """Guarded 2-2 flip: replace the two faces on an interior edge by the
    two faces on the other diagonal of the surrounding quadrilateral.

    Guards (fail-closed): the edge lies in exactly two triangular faces
    with distinct opposite vertices; the new diagonal is not already an
    edge; the new faces are not already present; a declared closed-surface
    screen is preserved (by construction replay in the certificate).  Over
    ``F_2`` the defect is ``Theta(a,b,c,d)``.
    """
    key = tuple(sorted(edge))
    if key not in carrier.edge_set():
        raise PhiMError("2-2 needs an existing edge")
    faces = carrier.face_tuple
    incident = _faces_with_edge(faces, key)
    if len(incident) != 2 or any(len(f) != 3 for f in incident):
        raise PhiMError("2-2 guard: the edge must lie in exactly two triangular faces")
    a, b = key
    c = _opposite_vertex(incident[0], a, b)
    d = _opposite_vertex(incident[1], a, b)
    if c == d:
        raise PhiMError("2-2 guard: degenerate quadrilateral (equal opposite vertices)")
    if tuple(sorted((c, d))) in carrier.edge_set():
        raise PhiMError("2-2 guard: the new diagonal is already an edge")
    g1, g2 = canonical_face((a, c, d)), canonical_face((b, d, c))
    if g1 in faces or g2 in faces:
        raise PhiMError("2-2 guard: a flipped face already exists")
    faces_new = [f for f in faces if f not in incident] + [g1, g2]
    after = CupCarrier(
        carrier.algebra, carrier.name + "'",
        carrier.vertices, tuple(sorted(faces_new)), carrier.labels, carrier.closed,
    )
    defect = carrier.algebra.add(after.phi_m(), carrier.phi_m())
    certificate = _finish("2-2", carrier.name, ("2-2", key), carrier, after, defect)
    if not certificate.verifies(carrier.algebra):
        raise PhiMError("the 2-2 certificate failed replay")
    return certificate


@dataclass(frozen=True)
class MoveHistory:
    """A replayable sequence of moves with per-step and net defects."""

    name: str
    moves: tuple[MoveCertificate, ...]

    def verifies(self, algebra: LabelAlgebra) -> bool:
        if not self.moves:
            return False
        for move in self.moves:
            if not move.verifies(algebra):
                return False
        for first, second in zip(self.moves, self.moves[1:]):
            if (second.vertices_before, second.faces_before, second.labels_before) != (
                first.vertices_after, first.faces_after, first.labels_after
            ):
                return False
        # telescoping: Phi_last = Phi_first + sum of defects (recomputed)
        head = CupCarrier(algebra, self.moves[0].name, self.moves[0].vertices_before,
                          self.moves[0].faces_before, self.moves[0].labels_before,
                          self.moves[0].closed)
        tail = CupCarrier(algebra, self.moves[-1].name + "'",
                          self.moves[-1].vertices_after, self.moves[-1].faces_after,
                          self.moves[-1].labels_after, self.moves[-1].closed)
        total = head.phi_m()
        for move in self.moves:
            total = algebra.add(total, algebra.from_payload(move.defect))
        return total == tail.phi_m()


def run_history(name: str, carrier: CupCarrier,
                steps: Sequence[tuple]) -> MoveHistory:
    """Execute guarded moves step by step, collecting certificates.

    Each step is ``("1-3", face, label)`` / ``("3-1", vid)`` /
    ``("2-2", edge)``; every intermediate certificate must verify before
    the next move runs (fail-fast).  Returns the replayable history.
    """
    current = carrier
    moves: list[MoveCertificate] = []
    for step in steps:
        kind = step[0]
        if kind == "1-3":
            certificate = stellar_subdivide(current, step[1], step[2])
        elif kind == "3-1":
            certificate = vertex_remove(current, step[1])
        elif kind == "2-2":
            certificate = edge_flip(current, step[1])
        else:
            raise PhiMError(f"unknown move kind {kind!r}")
        moves.append(certificate)
        current = CupCarrier(
            current.algebra, current.name + "'",
            certificate.vertices_after, certificate.faces_after,
            certificate.labels_after, certificate.closed,
        )
    history = MoveHistory(name, tuple(moves))
    if not history.verifies(carrier.algebra):
        raise PhiMError("the move history failed replay")
    return history


# ---------------------------------------------------------------------------
# Poincare duality on the grid-torus fixture: Z(K) = PD(Phi_M(K)) as data
# ---------------------------------------------------------------------------


def cap_product_1(fixture: hl.SimplicialSurfaceFixture, cochain: Sequence[int],
                  chain2: Sequence[int]) -> tuple[int, ...]:
    """``alpha cap z`` for a 1-cochain and a 2-chain (Alexander-Whitney):

    ``alpha cap (v0 v1 v2) = alpha(v0 v1) * (v1 v2)`` — a 1-chain (edge
    vector).  The front/back convention matches ``homology_labels.cup_aw``.
    """
    edge_index = {e: i for i, e in enumerate(fixture.edges)}
    out = [0] * len(fixture.edges)
    for k, (v0, v1, v2) in enumerate(fixture.triangles):
        if chain2[k] and cochain[edge_index[(v0, v1)]]:
            out[edge_index[tuple(sorted((v1, v2)))]] ^= 1
    return tuple(out)


def cap_product_2(fixture: hl.SimplicialSurfaceFixture, cochain2: Sequence[int],
                  chain2: Sequence[int]) -> tuple[int, ...]:
    """``gamma cap z`` for a 2-cochain and a 2-chain: ``gamma cap (v0v1v2)
    = gamma(v0v1v2) * (v2)`` — a 0-chain (vertex vector)."""
    out = [0] * len(fixture.vertices)
    for k, (v0, v1, v2) in enumerate(fixture.triangles):
        if chain2[k] and cochain2[k]:
            out[v2] ^= 1
    return tuple(out)


@dataclass(frozen=True)
class TorusPoincareDuality:
    """The duality table ``x -> x cap [T^2]`` on the grid torus, as certified
    fixture data (charter eq. (9), ``Z(K) = PD(Phi_M(K))``).

    Certified content: the structural cocycles ``alpha, beta`` are closed
    and dual to the named cycle basis; the cap products are cycles (1-chains)
    and a point class (0-chain of odd cardinality); the homology classes of
    the 1-dimensional caps reduce to basis coordinates with explicit
    2-chain witnesses — ``PD(alpha) = z_b`` and ``PD(beta) = z_a``, the
    *crossed* duality; and the cap-associativity identities

        ``<y, x cap [M]> = <y smile x, [M]>``

    hold on the informative pairs (zeros included — they separate too).  No
    ill-typed pairing is ever formed; everything replays from raw payloads.
    """

    fixture_name: str
    d1_digest: str
    d2_digest: str
    n: int
    alpha: tuple[int, ...]
    beta: tuple[int, ...]
    fundamental: tuple[int, ...]
    pd_alpha: tuple[int, ...]   # 1-chain, class z_b = coordinates (0, 1)
    pd_beta: tuple[int, ...]    # 1-chain, class z_a = coordinates (1, 0)
    pd_top: tuple[int, ...]     # 0-chain, point class (odd cardinality)
    witness_alpha: tuple[tuple[int, ...], tuple[int, ...]]  # (coords, 2-chain)
    witness_beta: tuple[tuple[int, ...], tuple[int, ...]]

    def verifies(self, fixture: hl.SimplicialSurfaceFixture,
                 homology: hl.F2HomologyCertificate) -> bool:
        if fixture.name != self.fixture_name:
            return False
        if fixture.boundary1().digest != self.d1_digest:
            return False
        if fixture.boundary2().digest != self.d2_digest:
            return False
        if not homology.verifies(fixture):
            return False
        if any(hl.coboundary_1(fixture, self.alpha)) or any(hl.coboundary_1(fixture, self.beta)):
            return False
        z_a = homology.basis_cycles[0][1]
        z_b = homology.basis_cycles[1][1]
        if (hl.cochain_pairing(self.alpha, z_a), hl.cochain_pairing(self.alpha, z_b)) != (1, 0):
            return False
        if (hl.cochain_pairing(self.beta, z_a), hl.cochain_pairing(self.beta, z_b)) != (0, 1):
            return False
        cols1, cols2 = fixture.as_chain_lists_f2()
        if tuple(self.fundamental) != tuple(homology.fundamental_cycle):
            return False
        if any(hl._f2_matvec(cols2, self.fundamental)):
            return False
        # the cap products replay
        if cap_product_1(fixture, self.alpha, self.fundamental) != tuple(self.pd_alpha):
            return False
        if cap_product_1(fixture, self.beta, self.fundamental) != tuple(self.pd_beta):
            return False
        top_cochain = hl.cup_aw(fixture, self.alpha, self.beta)
        if cap_product_2(fixture, top_cochain, self.fundamental) != tuple(self.pd_top):
            return False
        # the caps are cycles (1-chains) and a point class (0-chain, odd)
        if any(hl._f2_matvec(cols1, self.pd_alpha)):
            return False
        if any(hl._f2_matvec(cols1, self.pd_beta)):
            return False
        if sum(self.pd_top) % 2 != 1:
            return False
        # class reductions replay: d2 W + sum c_i z_i = pd chain
        for pd_chain, witness in ((self.pd_alpha, self.witness_alpha),
                                  (self.pd_beta, self.witness_beta)):
            coordinates, bounding = witness
            reduced = list(pd_chain)
            for coefficient, (_, basis_vector) in zip(coordinates, homology.basis_cycles):
                if coefficient:
                    reduced = [p ^ q for p, q in zip(reduced, basis_vector)]
            for k, bit in enumerate(bounding):
                if bit:
                    reduced = [p ^ q for p, q in zip(reduced, cols2[k])]
            if any(reduced):
                return False
        if tuple(self.witness_alpha[0]) != (0, 1) or tuple(self.witness_beta[0]) != (1, 0):
            return False
        # cap-associativity: <y, x cap [M]> = <y smile x, [M]> (informative pairs)
        pairs = (
            (self.alpha, self.pd_alpha, hl.cup_aw(fixture, self.alpha, self.alpha)),
            (self.beta, self.pd_alpha, hl.cup_aw(fixture, self.beta, self.alpha)),
            (self.alpha, self.pd_beta, hl.cup_aw(fixture, self.alpha, self.beta)),
            (self.beta, self.pd_beta, hl.cup_aw(fixture, self.beta, self.beta)),
        )
        for y, chain, y_cup_x in pairs:
            if hl.cochain_pairing(y, chain) != hl.fundamental_evaluation(y_cup_x):
                return False
        if sum(self.pd_top) % 2 != hl.fundamental_evaluation(top_cochain):
            return False
        return True


def certify_torus_duality(fixture: hl.SimplicialSurfaceFixture, n: int,
                          homology: hl.F2HomologyCertificate) -> TorusPoincareDuality:
    """Compute and certify the duality table (fail-closed)."""
    alpha, beta = hl.torus_dual_cocycles(fixture, n)
    fundamental = tuple(homology.fundamental_cycle)
    pd_alpha = cap_product_1(fixture, alpha, fundamental)
    pd_beta = cap_product_1(fixture, beta, fundamental)
    top_cochain = hl.cup_aw(fixture, alpha, beta)
    pd_top = cap_product_2(fixture, top_cochain, fundamental)
    witness_a = hl.certify_cycle_class(fixture, fixture.edges_of_vector(pd_alpha), homology)
    witness_b = hl.certify_cycle_class(fixture, fixture.edges_of_vector(pd_beta), homology)
    if witness_a.coordinates != (0, 1) or witness_b.coordinates != (1, 0):
        raise PhiMError(
            "the cap products must realize PD(alpha) = z_b and PD(beta) = z_a; "
            f"got {witness_a.coordinates}, {witness_b.coordinates}"
        )
    certificate = TorusPoincareDuality(
        fixture_name=fixture.name,
        d1_digest=fixture.boundary1().digest,
        d2_digest=fixture.boundary2().digest,
        n=n,
        alpha=tuple(alpha),
        beta=tuple(beta),
        fundamental=fundamental,
        pd_alpha=pd_alpha,
        pd_beta=pd_beta,
        pd_top=pd_top,
        witness_alpha=(witness_a.coordinates, witness_a.bounding_chain),
        witness_beta=(witness_b.coordinates, witness_b.bounding_chain),
    )
    if not certificate.verifies(fixture, homology):
        raise PhiMError("the Poincare-duality table failed replay")
    return certificate


@dataclass(frozen=True)
class GeometricCycleReading:
    """``Z = PD(Phi_M)`` for one carrier evaluation, as replayable data.

    ``phi_payload`` is the certified ``Phi_M`` value; ``coefficients`` are
    over the monomial basis of the torus ring, which sorts as
    ``(1, beta, alpha, alpha*beta)`` — hence the geometric names below, via
    the crossed duality ``PD(beta) = z_a``, ``PD(alpha) = z_b``:
    ``Z = c0*[T^2] + c1*z_a + c2*z_b + c3*[pt]``.
    """

    carrier_name: str
    phi_payload: tuple
    coefficients: tuple[int, ...]

    def verifies(self, algebra: PresentedRingF2, carrier: CupCarrier,
                 duality: TorusPoincareDuality) -> bool:
        if carrier.name != self.carrier_name:
            return False
        if duality.witness_alpha[0] != (0, 1) or duality.witness_beta[0] != (1, 0):
            return False
        if algebra.payload(carrier.phi_m()) != tuple(self.phi_payload):
            return False
        element = algebra.from_payload(self.phi_payload)
        return tuple(element.coefficients) == tuple(self.coefficients)

    def describe(self) -> str:
        names = ("[T^2]", "z_a", "z_b", "[pt]")
        parts = [f"{c}*{name}" for c, name in zip(self.coefficients, names) if c]
        return f"Z({self.carrier_name}) = " + (" + ".join(parts) if parts else "0")


def geometric_cycle_reading(algebra: PresentedRingF2, carrier: CupCarrier,
                            duality: TorusPoincareDuality) -> GeometricCycleReading:
    element = carrier.phi_m()
    reading = GeometricCycleReading(
        carrier_name=carrier.name,
        phi_payload=algebra.payload(element),
        coefficients=tuple(element.coefficients),
    )
    if not reading.verifies(algebra, carrier, duality):
        raise PhiMError("the geometric cycle reading failed replay")
    return reading


# ---------------------------------------------------------------------------
# Relation ideals: the same abstract pattern in different manifolds
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class MovePattern:
    """An abstract label pattern: monomials over generators ``g1, g2``.

    ``face_monomials``: one exponent pair per vertex of a triangle;
    ``new_vertex_monomial``: the stellar 1-3 label.  Instantiation maps
    ``g1, g2`` into a concrete presented ring; the comparison across
    manifolds is the charter §1.7 slogan made executable — *the topology of
    the ambient manifold becomes the relation ideal of the arithmetic*.
    """

    name: str
    face_monomials: tuple[tuple[int, int], ...]
    new_vertex_monomial: tuple[int, int]

    def __post_init__(self) -> None:
        if len(self.face_monomials) != 3:
            raise PhiMError("patterns are triangular (one monomial per vertex)")
        for pair in tuple(self.face_monomials) + (self.new_vertex_monomial,):
            if pair == (-1, -1):
                continue  # sentinel: the ZERO label (a dead vertex / killed face)
            if (type(pair) is not tuple or len(pair) != 2
                    or any(e not in (0, 1, 2) for e in pair)):
                raise PhiMError(f"malformed pattern monomial {pair!r}")

    def instantiate(self, algebra: PresentedRingF2,
                    mapping: Mapping[str, str]) -> tuple:
        """Elements for the three face vertices and the new vertex.

        ``mapping`` sends ``g1``/``g2`` to generator names of the ring; a
        monomial ``(i, j)`` maps to ``mapping[g1]^i * mapping[g2]^j``; the
        sentinel ``(-1,-1)`` maps to the zero label.
        """
        g1 = algebra.generator(mapping["g1"])
        g2 = algebra.generator(mapping["g2"])
        out = []
        for pair in tuple(self.face_monomials) + (self.new_vertex_monomial,):
            if pair == (-1, -1):
                out.append(algebra.zero())
                continue
            value = algebra.unit()
            for exponent, generator in zip(pair, (g1, g2)):
                for _ in range(exponent):
                    value = algebra.multiply(value, generator)
            out.append(value)
        return tuple(out)


def pattern_table(patterns: Sequence[MovePattern]) -> dict:
    """Face values and 1-3 defects of each pattern in the three manifolds.

    Instantiation maps (data, frozen): T^2 sends ``g1 -> alpha, g2 ->
    beta``; S^2 and RP^2 have a single generator, so both ``g1, g2 -> u``
    resp. ``x``.  Values in different rings are never identified; the
    cross-manifold comparison is only ever the *zero flag*.
    """
    instances = (
        ("T^2", torus_label_algebra(), {"g1": "alpha", "g2": "beta"}),
        ("S^2", s2_label_algebra(), {"g1": "u", "g2": "u"}),
        ("RP^2", rp2_label_algebra(), {"g1": "x", "g2": "x"}),
    )
    table = {}
    for pattern in patterns:
        row = {}
        for manifold, algebra, mapping in instances:
            a, b, c, u = pattern.instantiate(algebra, mapping)
            face_value = algebra.multiply(algebra.multiply(a, b), c)
            defect = defect_stellar(algebra, a, b, c, u)
            row[manifold] = {
                "face value": algebra.payload(face_value),
                "face value zero": face_value == algebra.zero(),
                "1-3 defect": algebra.payload(defect),
                "1-3 defect zero": defect == algebra.zero(),
                "value repr": algebra.describe(face_value),
                "defect repr": algebra.describe(defect),
            }
        table[pattern.name] = row
    return table


# ---------------------------------------------------------------------------
# Exhaustive single-move defect classification on the finite rings
# ---------------------------------------------------------------------------


def _enumerate_defects(algebra: PresentedRingF2, move: str):
    """One deterministic pass over the 4-fold label space of one move."""
    elements = sorted(algebra.payload(x) for x in algebra.all_elements())
    total = zero = u0_total = u0_zero = u1_total = u1_zero = 0
    first_zero: Optional[tuple] = None
    first_nonzero: Optional[tuple] = None
    for w, x, y, z in product(elements, repeat=4):
        args = [algebra.from_payload(p) for p in (w, x, y, z)]
        if move == "1-3":
            # (w, x, y, z) = (new label u, a, b, c)
            defect = defect_stellar(algebra, args[1], args[2], args[3], args[0])
            if args[0] == algebra.zero():
                u0_total += 1
                u0_zero += defect == algebra.zero()
            if args[0] == algebra.unit():
                u1_total += 1
                u1_zero += defect == algebra.zero()
        else:
            defect = defect_flip(algebra, *args)
        total += 1
        if defect == algebra.zero():
            zero += 1
            if first_zero is None:
                first_zero = (w, x, y, z)
        elif first_nonzero is None:
            first_nonzero = (w, x, y, z)
    return {
        "total": total, "zero": zero,
        "u0_total": u0_total, "u0_zero": u0_zero,
        "u1_total": u1_total, "u1_zero": u1_zero,
        "first_zero": first_zero, "first_nonzero": first_nonzero,
    }


@dataclass(frozen=True)
class MoveDefectClassification:
    """Exhaustive zero-defect statistics of one move on one finite ring.

    ``u0``/``u1`` slices: the stellar move restricted to zero / unit new
    labels (the zero-label slice is the lineage-1 ``0``-kills-face shadow;
    the unit slice coincides with the inert-mesh reading — a new *mesh*
    vertex excluded from the cup gives the same defect as a unit label:
    ``ab + bc + ca + abc = Theta(1,a,b,c)``).  Witnesses are the
    lexicographically first payload tuples in each class (pure order
    convention, Work 79).
    """

    ring_name: str
    move: str  # "1-3" or "2-2"
    total: int
    zero_count: int
    u0_total: int
    u0_zero: int
    u1_total: int
    u1_zero: int
    lex_first_zero: tuple
    lex_first_nonzero: tuple

    @property
    def zero_fraction(self) -> str:
        return f"{self.zero_count}/{self.total}"

    def verifies(self, algebra: PresentedRingF2) -> bool:
        if type(algebra) is not PresentedRingF2 or algebra.name != self.ring_name:
            return False
        if self.move not in ("1-3", "2-2"):
            return False
        data = _enumerate_defects(algebra, self.move)
        return (
            (data["total"], data["zero"], data["u0_total"], data["u0_zero"],
             data["u1_total"], data["u1_zero"])
            == (self.total, self.zero_count, self.u0_total, self.u0_zero,
                self.u1_total, self.u1_zero)
            and data["first_zero"] == self.lex_first_zero
            and data["first_nonzero"] == self.lex_first_nonzero
        )


def classify_move_defects(algebra: PresentedRingF2, move: str) -> MoveDefectClassification:
    if move not in ("1-3", "2-2"):
        raise PhiMError("classification covers the 1-3 and 2-2 moves")
    data = _enumerate_defects(algebra, move)
    classification = MoveDefectClassification(
        ring_name=algebra.name, move=move,
        total=data["total"], zero_count=data["zero"],
        u0_total=data["u0_total"], u0_zero=data["u0_zero"],
        u1_total=data["u1_total"], u1_zero=data["u1_zero"],
        lex_first_zero=data["first_zero"], lex_first_nonzero=data["first_nonzero"],
    )
    if not classification.verifies(algebra):
        raise PhiMError("the exhaustive defect classification failed replay")
    return classification


# ---------------------------------------------------------------------------
# The untwisted label-sum remark (contrast with W43)
# ---------------------------------------------------------------------------


def element_sum(algebra: PresentedRingF2):
    """``sum_{x in ring} x`` for a finite presented ring."""
    total = algebra.zero()
    for x in algebra.all_elements():
        total = algebra.add(total, x)
    return total


def face_label_sum(algebra: PresentedRingF2):
    """``sum_{(a,b,c)} a*b*c`` over ALL label triples of one face.

    Computed two ways (direct enumeration; the multilinearity identity
    ``(sum a)(sum b)(sum c)``) and cross-checked — both give zero on the
    presented rings: each monomial appears an even number of times.  The
    remark: an *untwisted* state sum over the label algebra carries no
    information; Work 43's separating ``Z_epsilon`` lives in its
    ``(-1)^{epsilon<alpha^3, [M]>}`` twist, not in the raw sum (cited, not
    re-implemented).
    """
    total = algebra.zero()
    for a in algebra.all_elements():
        for b in algebra.all_elements():
            for c in algebra.all_elements():
                total = algebra.add(total, algebra.multiply(algebra.multiply(a, b), c))
    s = element_sum(algebra)
    if total != algebra.multiply(algebra.multiply(s, s), s):
        raise PhiMError("the label-sum multilinearity identity failed")
    return total


# ---------------------------------------------------------------------------
# The M = pt descent regression (charter §3; gate G5')
# ---------------------------------------------------------------------------


def phi_pt_generic(K):
    """``Phi_pt`` through the *generic* label-algebra evaluator.

    The carrier is a lineage-1 ``ArithComplex``; labels are ``Z[X]``
    elements in degree 0; the face value is the plain product of all vertex
    labels (``0``-labels kill the face, ``-1``-labels carry their sign) —
    the cup product at ``M = pt``.  Must agree with
    ``homology_labels.phi_point``, ``K.value()``, and the exp05 decorated
    cup value; see :func:`point_regression_gate`.
    """
    algebra = ZXAlgebra()
    total = algebra.zero()
    for face in K.boundary:
        value = algebra.unit()
        for vid in face:
            value = algebra.multiply(value, K.labels[vid])
        total = algebra.add(total, value)
    return total


def point_regression_gate(cases: Sequence) -> tuple[str, ...]:
    """Fail-closed descent regression: the generic evaluator must reproduce
    Work 2-2's ``phi_point``, lineage-1 ``K.value()``, and exp05's
    ``decorated_cup_value`` on every case (gate G5')."""
    from apoly.topology import decorated_cup_value

    names = []
    for name, K in cases:
        mine = phi_pt_generic(K)
        work22 = hl.phi_point(K)
        lineage = K.value()
        decorated = decorated_cup_value(K)
        if not (mine == work22 == lineage == decorated):
            raise PhiMError(
                f"M = pt regression failed for {name}: generic={mine}, "
                f"phi_point={work22}, K.value()={lineage}, "
                f"decorated={decorated} (gate G5')"
            )
        names.append(name)
    return tuple(names)


def point_regression_negative_control(cases: Sequence) -> bool:
    """Gate G5' non-vacuity: a sign-dropping generic evaluator is caught."""

    def wrong_generic(K):
        import sympy as sp

        total = sp.Integer(0)
        for face in K.boundary:
            mono = sp.Integer(1)
            for vid in face:
                label = K.labels[vid]
                if label == 0:
                    mono = sp.Integer(0)
                    break
                mono = mono * (label if label not in (-1, 1) else sp.Integer(1))
            total = total + sp.expand(mono)
        return sp.expand(total)

    for _, K in cases:
        if wrong_generic(K) != phi_pt_generic(K):
            return True
    return False
