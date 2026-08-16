"""Locally replayable three-ball certificates (Audit 4, Work 81).

The types in this module deliberately separate three notions which older
code could too easily conflate:

``CertifiedBall``
    carries finite data whose combinatorial part is replayed here;
``RecognizedBall``
    records Work 61's pinned, total, but opaque Regina decision; and
``RejectedCarrier``
    carries a replayable local obstruction.

There is no inheritance or conversion between those wrappers.  In
particular, neither an opaque Boolean nor a homology screen is accepted as a
positive proof.  The one non-combinatorial seam used by the
simply-connected-boundary route is named explicitly in
``POINCARE_MOISE_SCHOENFLIES_BALL_IMPLICATION``.

All certificate inputs are primitive immutable tuples.  Verifiers rebuild
the relevant complexes instead of retaining mutable carrier objects.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
import hashlib
import itertools
import json
from typing import Iterable, Mapping, Sequence

import sympy as sp

from .arithmetic_macroball import (
    AtomicLabel,
    BoundaryMeshVertex,
    CanonicalConeEvidence,
    ConeOrigin,
    InteriorVertex,
    LabelKind,
    Macroball,
    OrientedTetrahedron,
    SemanticBoundaryVertex,
    SemanticFace,
    SemanticSphere,
    SemanticVertex,
    TriangulatedCarrier,
    canonical_carrier,
    tau,
)
from .certification import certify_simplicial_3complex, certify_triangulated_surface
from .global_recognition import boundary_surface_components, recognize_b3_decision
from .recognition import AbstractSimplicial3, deserialize_simplicial3


POINCARE_MOISE_SCHOENFLIES_BALL_IMPLICATION = (
    "For a finite connected orientable combinatorial 3-manifold M with one "
    "combinatorial S2 boundary, trivial pi1 implies M is a PL 3-ball: cap "
    "the boundary by a PL cone, apply the proved 3-dimensional Poincare "
    "theorem to the simply connected closed cap, use Moise's equivalence of "
    "topological and PL structures in dimension three, and apply PL "
    "Schoenflies to the embedded cap sphere."
)

SIMPLICIAL_CONE_BALL_THEOREM = (
    "The simplicial cone on a finite combinatorial S2 is a combinatorial "
    "3-ball, with its base as the coherently oriented boundary."
)

PACHNER_SHELLING_BALL_PRESERVATION = (
    "Work-79 source adapter adapter.pachner-shellings / "
    "pachner-shellings-1991 (Udo Pachner, DOI "
    "10.1016/S0195-6698(13)80080-7): a tetrahedron is a PL 3-ball; gluing "
    "or deleting a tetrahedron along a "
    "nonempty proper combinatorial 2-disk in its boundary is an elementary "
    "shelling/inverse shelling and preserves the PL 3-ball type; guarded "
    "1<->4 and 2<->3 replacements are the dimension-three bistellar PL "
    "homeomorphisms relative to the unchanged boundary."
)

INTEGRAL_SMITH_DEPENDENCY = (
    "SageMath integer matrix.smith_form(): D = U*A*V with U,V unimodular; "
    "all identities, determinants, diagonal signs, and divisibility are "
    "replayed below."
)

EDGE_TREE_VAN_KAMPEN_PRESENTATION = (
    "Cellular van Kampen theorem after collapsing a maximal tree in the "
    "connected one-skeleton: non-tree oriented edges freely generate and "
    "the oriented attaching word of every 2-simplex is a relator; cells of "
    "dimension at least three do not change pi1."
)

CERTIFICATE_SEARCH_COVERAGE = (
    "bounded alternation over supplied positive/negative transcripts, the "
    "frozen tetrahedron and direct one-relator shortcut, and finite "
    "permutation assignments; conjugate-factor words and histories are not "
    "enumerated, and there is no extensional coverage theorem"
)
CERTIFICATE_SEARCH_TERMINATION = (
    "terminates for every exact finite SearchBudget"
)


def _strict_int(value: object, what: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{what} must be an exact integer")
    return value


def _canonical_tetrahedra(
    tetrahedra: Iterable[Sequence[int]],
) -> tuple[tuple[int, int, int, int], ...]:
    return AbstractSimplicial3.from_tetrahedra(tetrahedra).tetrahedra


def _sha256_payload(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _same_exact(left: object, right: object) -> bool:
    """Structural comparison which never identifies ``True`` with ``1``."""

    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _same_exact(getattr(left, item.name), getattr(right, item.name))
            for item in fields(left)
        )
    if isinstance(left, Mapping):
        if len(left) != len(right):
            return False
        unmatched = list(right.items())
        for key, value in left.items():
            for index, (other_key, other_value) in enumerate(unmatched):
                if _same_exact(key, other_key):
                    if not _same_exact(value, other_value):
                        return False
                    unmatched.pop(index)
                    break
            else:
                return False
        return not unmatched
    if isinstance(left, (tuple, list)):
        return len(left) == len(right) and all(
            _same_exact(a, b) for a, b in zip(left, right)
        )
    return bool(left == right)


@dataclass(frozen=True)
class CarrierSnapshot:
    """Canonical primitive snapshot of an abstract tetrahedral complex."""

    tetrahedra: tuple[tuple[int, int, int, int], ...]

    def __post_init__(self) -> None:
        if type(self.tetrahedra) is not tuple or any(
            type(tetrahedron) is not tuple
            or len(tetrahedron) != 4
            or any(type(vertex) is not int for vertex in tetrahedron)
            for tetrahedron in self.tetrahedra
        ):
            raise TypeError("carrier snapshot needs exact immutable integer tuples")
        canonical = _canonical_tetrahedra(self.tetrahedra)
        if canonical != self.tetrahedra:
            raise ValueError("carrier snapshot tetrahedra must be canonical and unique")

    @classmethod
    def from_tetrahedra(
        cls, tetrahedra: Iterable[Sequence[int]]
    ) -> "CarrierSnapshot":
        return cls(_canonical_tetrahedra(tetrahedra))

    @classmethod
    def from_complex(cls, complex_: AbstractSimplicial3) -> "CarrierSnapshot":
        if type(complex_) is not AbstractSimplicial3:
            raise TypeError("an exact AbstractSimplicial3 is required")
        return cls(complex_.tetrahedra)

    def rebuild(self) -> AbstractSimplicial3:
        rebuilt = AbstractSimplicial3.from_tetrahedra(self.tetrahedra)
        if rebuilt.tetrahedra != self.tetrahedra:
            raise AssertionError("carrier snapshot did not round-trip literally")
        return rebuilt

    @property
    def digest(self) -> str:
        return _sha256_payload(("abstract-simplicial-3-v1", self.tetrahedra))


VertexToken = tuple[str, int]


def _vertex_token(vertex: object) -> VertexToken:
    if type(vertex) is SemanticBoundaryVertex:
        return ("semantic", vertex.semantic_identifier)
    if type(vertex) is BoundaryMeshVertex:
        return ("mesh", vertex.owner_face)
    if type(vertex) is InteriorVertex:
        return ("interior", vertex.identifier)
    raise TypeError("unknown Work-80 carrier vertex sort")


def _vertex_from_token(token: VertexToken):
    if (
        type(token) is not tuple
        or len(token) != 2
        or type(token[0]) is not str
        or type(token[1]) is not int
    ):
        raise TypeError("carrier vertex token must be one exact (sort,id) tuple")
    sort, identifier = token
    if sort == "semantic":
        return SemanticBoundaryVertex(identifier)
    if sort == "mesh":
        return BoundaryMeshVertex(identifier)
    if sort == "interior":
        return InteriorVertex(identifier)
    raise ValueError("unknown carrier vertex sort tag")


@dataclass(frozen=True)
class MacroballSnapshot:
    """Full primitive snapshot from which an exact Work-80 object is rebuilt."""

    semantic_vertices: tuple[tuple[int, str, int | None], ...]
    semantic_faces: tuple[tuple[int, tuple[int, ...]], ...]
    semantic_name: str
    boundary_vertices: tuple[VertexToken, ...]
    interior_vertices: tuple[VertexToken, ...]
    oriented_tetrahedra: tuple[tuple[VertexToken, ...], ...]
    evidence_digest: str
    evidence_origin: str
    evidence_algorithm: str

    def __post_init__(self) -> None:
        if type(self.semantic_vertices) is not tuple or type(self.semantic_faces) is not tuple:
            raise TypeError("semantic snapshot data must be immutable tuples")
        if type(self.semantic_name) is not str:
            raise TypeError("semantic name must be exact text")
        if any(
            type(record) is not tuple
            or len(record) != 3
            or type(record[0]) is not int
            or type(record[1]) is not str
            or (record[2] is not None and type(record[2]) is not int)
            for record in self.semantic_vertices
        ):
            raise TypeError("malformed semantic vertex snapshot")
        if any(
            type(record) is not tuple
            or len(record) != 2
            or type(record[0]) is not int
            or type(record[1]) is not tuple
            or any(type(vertex) is not int for vertex in record[1])
            for record in self.semantic_faces
        ):
            raise TypeError("malformed semantic face snapshot")
        for sequence in (
            self.boundary_vertices,
            self.interior_vertices,
            self.oriented_tetrahedra,
        ):
            if type(sequence) is not tuple:
                raise TypeError("carrier snapshot sequences must be immutable tuples")
        if any(type(token) is not tuple for token in self.boundary_vertices):
            raise TypeError("boundary vertex tokens must be tuples")
        if any(type(token) is not tuple for token in self.interior_vertices):
            raise TypeError("interior vertex tokens must be tuples")
        if any(
            type(tetrahedron) is not tuple
            or len(tetrahedron) != 4
            or any(type(token) is not tuple for token in tetrahedron)
            for tetrahedron in self.oriented_tetrahedra
        ):
            raise TypeError("oriented tetrahedra must be immutable token quadruples")
        if any(type(value) is not str for value in (
            self.evidence_digest, self.evidence_origin, self.evidence_algorithm
        )):
            raise TypeError("evidence snapshot fields must be exact text")

    @classmethod
    def from_macroball(cls, macroball: Macroball) -> "MacroballSnapshot":
        if type(macroball) is not Macroball:
            raise TypeError("an exact Work-80 Macroball is required")
        return cls(
            tuple(
                (vertex.identifier, vertex.label.kind.value, vertex.label.atom_code)
                for vertex in macroball.semantic.vertices
            ),
            tuple((face.identifier, face.cycle) for face in macroball.semantic.faces),
            macroball.semantic.name,
            tuple(_vertex_token(vertex) for vertex in macroball.carrier.boundary_vertices),
            tuple(_vertex_token(vertex) for vertex in macroball.carrier.interior_vertices),
            tuple(
                tuple(_vertex_token(vertex) for vertex in tetrahedron.vertices)
                for tetrahedron in macroball.carrier.tetrahedra
            ),
            macroball.evidence.semantic_digest,
            macroball.evidence.origin.value,
            macroball.evidence.algorithm,
        )

    def rebuild(self) -> Macroball:
        vertices = []
        for identifier, kind_text, atom_code in self.semantic_vertices:
            kind = LabelKind(kind_text)
            label = AtomicLabel(kind, atom_code)
            vertices.append(SemanticVertex(identifier, label))
        sphere = SemanticSphere(
            tuple(vertices),
            tuple(SemanticFace(identifier, cycle) for identifier, cycle in self.semantic_faces),
            self.semantic_name,
        )
        boundary = tuple(_vertex_from_token(token) for token in self.boundary_vertices)
        interior = tuple(_vertex_from_token(token) for token in self.interior_vertices)
        if any(type(vertex) is InteriorVertex for vertex in boundary):
            raise ValueError("boundary snapshot contains an interior sort")
        if any(type(vertex) is not InteriorVertex for vertex in interior):
            raise ValueError("interior snapshot contains a boundary sort")
        tetrahedra = tuple(
            OrientedTetrahedron(tuple(_vertex_from_token(token) for token in tetrahedron))
            for tetrahedron in self.oriented_tetrahedra
        )
        carrier = TriangulatedCarrier(boundary, interior, tetrahedra)
        evidence = CanonicalConeEvidence(
            self.evidence_digest,
            ConeOrigin(self.evidence_origin),
            self.evidence_algorithm,
        )
        rebuilt = Macroball(sphere, carrier, evidence)
        if MacroballSnapshot.from_macroball(rebuilt) != self:
            raise ValueError("macroball primitive snapshot is not a literal round trip")
        return rebuilt

    @property
    def digest(self) -> str:
        return _sha256_payload((
            "work80-macroball-snapshot-v1",
            self.semantic_vertices,
            self.semantic_faces,
            self.semantic_name,
            self.boundary_vertices,
            self.interior_vertices,
            self.oriented_tetrahedra,
            self.evidence_digest,
            self.evidence_origin,
            self.evidence_algorithm,
        ))


@dataclass(frozen=True, order=True)
class VertexCode:
    sort: str
    source_identifier: int
    code: int

    def __post_init__(self) -> None:
        if self.sort not in {"semantic", "mesh", "interior"}:
            raise ValueError("unknown carrier sort in vertex code")
        _strict_int(self.source_identifier, "source identifier")
        if _strict_int(self.code, "integer vertex code") < 0:
            raise ValueError("integer vertex code must be nonnegative")


def _permutation_sign(values: Sequence[int]) -> int:
    inversions = sum(
        values[left] > values[right]
        for left in range(len(values))
        for right in range(left + 1, len(values))
    )
    return -1 if inversions % 2 else 1


def _signed_support(simplex: tuple[int, ...]) -> tuple[tuple[int, ...], int]:
    support = tuple(sorted(simplex))
    positions = {vertex: index for index, vertex in enumerate(support)}
    return support, _permutation_sign(tuple(positions[vertex] for vertex in simplex))


def _oriented_tet_boundary(
    tetrahedra: Sequence[Sequence[int]],
) -> tuple[tuple[tuple[int, int, int], int], ...]:
    chain: Counter[tuple[int, int, int]] = Counter()
    for raw in tetrahedra:
        tetrahedron = tuple(raw)
        for index in range(4):
            face = tetrahedron[:index] + tetrahedron[index + 1 :]
            support, sign = _signed_support(face)
            chain[support] += (1 if index % 2 == 0 else -1) * sign
    return tuple(sorted((support, coefficient) for support, coefficient in chain.items() if coefficient))


@dataclass(frozen=True)
class MacroballConeCertificate:
    """Signed, sort-aware binding of any exact Work-80 canonical macroball."""

    macroball: MacroballSnapshot
    vertex_codes: tuple[VertexCode, ...]
    oriented_integer_tetrahedra: tuple[tuple[int, int, int, int], ...]
    oriented_integer_boundary: tuple[tuple[tuple[int, int, int], int], ...]
    abstract_carrier: CarrierSnapshot
    abstract_digest: str
    construction_theorem: str = SIMPLICIAL_CONE_BALL_THEOREM

    def verifies(self) -> bool:
        if (
            type(self.macroball) is not MacroballSnapshot
            or type(self.vertex_codes) is not tuple
            or any(type(record) is not VertexCode for record in self.vertex_codes)
            or type(self.oriented_integer_tetrahedra) is not tuple
            or any(
                type(tetrahedron) is not tuple
                or len(tetrahedron) != 4
                or any(type(vertex) is not int for vertex in tetrahedron)
                for tetrahedron in self.oriented_integer_tetrahedra
            )
            or type(self.oriented_integer_boundary) is not tuple
            or type(self.abstract_carrier) is not CarrierSnapshot
            or type(self.abstract_digest) is not str
            or self.construction_theorem != SIMPLICIAL_CONE_BALL_THEOREM
        ):
            return False
        try:
            macroball = self.macroball.rebuild()
        except (TypeError, ValueError):
            return False
        all_tokens = self.macroball.interior_vertices + self.macroball.boundary_vertices
        if len(all_tokens) != len(set(all_tokens)):
            return False
        expected_order = tuple(sorted(
            all_tokens,
            key=lambda token: (
                {"interior": 0, "semantic": 1, "mesh": 2}.get(token[0], 99),
                token[1],
            ),
        ))
        expected_codes = tuple(
            VertexCode(token[0], token[1], code)
            for code, token in enumerate(expected_order)
        )
        if self.vertex_codes != expected_codes:
            return False
        code_map = {(record.sort, record.source_identifier): record.code for record in self.vertex_codes}
        expected_oriented_tets = tuple(
            tuple(code_map[token] for token in tetrahedron)
            for tetrahedron in self.macroball.oriented_tetrahedra
        )
        if self.oriented_integer_tetrahedra != expected_oriented_tets:
            return False
        expected_abstract = CarrierSnapshot.from_tetrahedra(expected_oriented_tets)
        if self.abstract_carrier != expected_abstract or self.abstract_digest != expected_abstract.digest:
            return False
        expected_boundary = _oriented_tet_boundary(expected_oriented_tets)
        if self.oriented_integer_boundary != expected_boundary:
            return False
        boundary = tau(macroball.semantic)
        tau_chain: Counter[tuple[int, int, int]] = Counter()
        for triangle in boundary.triangles:
            encoded = tuple(code_map[_vertex_token(vertex)] for vertex in triangle.vertices)
            support, sign = _signed_support(encoded)
            tau_chain[support] += sign
        exact_tau = tuple(sorted((support, coefficient) for support, coefficient in tau_chain.items() if coefficient))
        if expected_boundary != exact_tau:
            return False
        # Literal cone, not merely isomorphic support data.
        if macroball.carrier != canonical_carrier(macroball.semantic):
            return False
        apex_codes = tuple(
            record.code for record in self.vertex_codes if record.sort == "interior"
        )
        try:
            abstract = self.abstract_carrier.rebuild()
            local = abstract.advertised_input_certificate()
            components = boundary_surface_components(abstract)
        except (TypeError, ValueError):
            return False
        return (
            len(apex_codes) == 1
            and all(apex_codes[0] in tetrahedron for tetrahedron in expected_oriented_tets)
            and local.kind == "3_manifold_with_boundary"
            and len(components) == 1
            and components[0].certificate.kind == "S2"
        )


def certify_canonical_cone(macroball: Macroball) -> MacroballConeCertificate:
    snapshot = MacroballSnapshot.from_macroball(macroball)
    tokens = snapshot.interior_vertices + snapshot.boundary_vertices
    ordered = tuple(sorted(tokens, key=lambda token: (
        {"interior": 0, "semantic": 1, "mesh": 2}[token[0]], token[1]
    )))
    codes = tuple(VertexCode(token[0], token[1], index) for index, token in enumerate(ordered))
    code_map = {(record.sort, record.source_identifier): record.code for record in codes}
    oriented = tuple(
        tuple(code_map[token] for token in tetrahedron)
        for tetrahedron in snapshot.oriented_tetrahedra
    )
    carrier = CarrierSnapshot.from_tetrahedra(oriented)
    certificate = MacroballConeCertificate(
        snapshot,
        codes,
        oriented,
        _oriented_tet_boundary(oriented),
        carrier,
        carrier.digest,
    )
    if not certificate.verifies():
        raise AssertionError("internal canonical-cone certificate failed replay")
    return certificate


macroball_cone_certificate = certify_canonical_cone


# ---------------------------------------------------------------------------
# Fully guarded construction histories
# ---------------------------------------------------------------------------


_STANDARD_TETRAHEDRON = CarrierSnapshot.from_tetrahedra(((0, 1, 2, 3),))


def _all_faces(carrier: CarrierSnapshot, size: int) -> set[tuple[int, ...]]:
    return {
        tuple(face)
        for tetrahedron in carrier.tetrahedra
        for face in itertools.combinations(tetrahedron, size)
    }


def _boundary_triangles(carrier: CarrierSnapshot) -> tuple[tuple[int, int, int], ...]:
    counts: Counter[tuple[int, int, int]] = Counter(
        triangle
        for tetrahedron in carrier.tetrahedra
        for triangle in itertools.combinations(tetrahedron, 3)
    )
    return tuple(sorted(triangle for triangle, count in counts.items() if count == 1))


def _carrier_from_set(tetrahedra: Iterable[Sequence[int]]) -> CarrierSnapshot:
    return CarrierSnapshot.from_tetrahedra(tuple(tetrahedra))


def _shell_add(
    before: CarrierSnapshot, tetrahedron: tuple[int, int, int, int]
) -> CarrierSnapshot:
    if (
        type(tetrahedron) is not tuple
        or len(tetrahedron) != 4
        or any(type(vertex) is not int for vertex in tetrahedron)
        or tuple(sorted(tetrahedron)) != tetrahedron
        or len(set(tetrahedron)) != 4
    ):
        raise ValueError("a shell-add site is one sorted exact tetrahedron")
    if tetrahedron in before.tetrahedra:
        raise ValueError("shell-add tetrahedron is already present")
    old_triangles = _all_faces(before, 3)
    old_edges = _all_faces(before, 2)
    old_vertices = _all_faces(before, 1)
    tet_triangles = set(itertools.combinations(tetrahedron, 3))
    attachment = tuple(sorted(tet_triangles & old_triangles))
    if not 1 <= len(attachment) <= 3:
        raise ValueError("shell attachment must contain one, two, or three faces")
    if any(triangle not in set(_boundary_triangles(before)) for triangle in attachment):
        raise ValueError("every shell attachment triangle must lie on the boundary")
    surface = certify_triangulated_surface(attachment)
    if surface.kind != "D2":
        raise ValueError("shell attachment triangles must form one combinatorial disk")
    attachment_edges = {
        edge for triangle in attachment for edge in itertools.combinations(triangle, 2)
    }
    attachment_vertices = {(vertex,) for triangle in attachment for vertex in triangle}
    shared_edges = set(itertools.combinations(tetrahedron, 2)) & old_edges
    shared_vertices = {(vertex,) for vertex in tetrahedron} & old_vertices
    if shared_edges != attachment_edges or shared_vertices != attachment_vertices:
        raise ValueError("shell intersection has stray lower-dimensional simplices")
    return _carrier_from_set((*before.tetrahedra, tetrahedron))


def _shell_remove(
    before: CarrierSnapshot, tetrahedron: tuple[int, int, int, int]
) -> CarrierSnapshot:
    if tetrahedron not in before.tetrahedra:
        raise ValueError("shell-remove tetrahedron is absent")
    remainder = tuple(item for item in before.tetrahedra if item != tetrahedron)
    if not remainder:
        raise ValueError("a history cannot remove its last tetrahedron")
    after = _carrier_from_set(remainder)
    if _shell_add(after, tetrahedron) != before:
        raise ValueError("shell-remove is not the literal inverse of a guarded add")
    return after


def _bistellar_apply(
    before: CarrierSnapshot,
    kind: str,
    site: tuple[int, ...],
    inverse_site: tuple[int, ...],
) -> CarrierSnapshot:
    tets = set(before.tetrahedra)
    if kind == "1-4":
        if len(site) != 4 or tuple(sorted(site)) not in tets:
            raise ValueError("1-4 site must be a present tetrahedron")
        if len(inverse_site) != 1:
            raise ValueError("1-4 inverse site names its fresh vertex")
        tetrahedron = tuple(sorted(site))
        fresh = inverse_site[0]
        if fresh in {vertex for tet in tets for vertex in tet}:
            raise ValueError("1-4 inverse vertex must be genuinely fresh")
        additions = {
            tuple(sorted((fresh, *face)))
            for face in itertools.combinations(tetrahedron, 3)
        }
        tets.remove(tetrahedron)
        tets.update(additions)
    elif kind == "4-1":
        if len(site) != 1 or len(inverse_site) != 4:
            raise ValueError("4-1 needs a vertex and inverse outer tetrahedron")
        vertex = site[0]
        outer = tuple(sorted(inverse_site))
        around = {tet for tet in tets if vertex in tet}
        expected = {
            tuple(sorted((vertex, *face)))
            for face in itertools.combinations(outer, 3)
        }
        if around != expected or outer in tets:
            raise ValueError("4-1 site is not an exact subdivided tetrahedron")
        if any(vertex in tet for tet in tets - around):
            raise ValueError("4-1 vertex occurs outside its four-tetrahedron star")
        tets.difference_update(around)
        tets.add(outer)
    elif kind == "2-3":
        if len(site) != 3 or len(inverse_site) != 2:
            raise ValueError("2-3 needs an internal face and inverse apex edge")
        face = tuple(sorted(site))
        owners = {tet for tet in tets if set(face) <= set(tet)}
        if len(owners) != 2:
            raise ValueError("2-3 face must have exactly two owners")
        apices = tuple(sorted(next(iter(set(tet) - set(face))) for tet in owners))
        if apices != tuple(sorted(inverse_site)):
            raise ValueError("2-3 inverse site is not the exact apex edge")
        if tuple(sorted(apices)) in _all_faces(before, 2):
            raise ValueError("2-3 apex edge already exists")
        additions = {
            tuple(sorted((*apices, *edge)))
            for edge in itertools.combinations(face, 2)
        }
        tets.difference_update(owners)
        tets.update(additions)
    elif kind == "3-2":
        if len(site) != 2 or len(inverse_site) != 3:
            raise ValueError("3-2 needs an edge and inverse equatorial face")
        edge = tuple(sorted(site))
        around = {tet for tet in tets if set(edge) <= set(tet)}
        equator = tuple(sorted(inverse_site))
        expected = {
            tuple(sorted((*edge, *pair)))
            for pair in itertools.combinations(equator, 2)
        }
        if around != expected:
            raise ValueError("3-2 edge has the wrong three-tetrahedron link")
        if equator in _all_faces(before, 3):
            raise ValueError("3-2 equatorial face already exists")
        additions = {
            tuple(sorted((apex, *equator))) for apex in edge
        }
        tets.difference_update(around)
        tets.update(additions)
    else:
        raise ValueError(f"unknown bistellar step {kind!r}")
    return _carrier_from_set(tets)


@dataclass(frozen=True)
class ConstructionStep:
    """One shell/bistellar instruction with its literal inverse site."""

    kind: str
    site: tuple[int, ...]
    inverse_site: tuple[int, ...]
    before_digest: str = ""
    after_digest: str = ""

    def __post_init__(self) -> None:
        if type(self.kind) is not str or self.kind not in {
            "shell-add", "shell-remove", "1-4", "4-1", "2-3", "3-2"
        }:
            raise ValueError("unknown construction-step kind")
        if type(self.site) is not tuple or type(self.inverse_site) is not tuple:
            raise TypeError("construction sites must be immutable tuples")
        if any(type(vertex) is not int for vertex in self.site + self.inverse_site):
            raise TypeError("construction sites use exact integers")
        if tuple(sorted(self.site)) != self.site or tuple(sorted(self.inverse_site)) != self.inverse_site:
            raise ValueError("construction sites use canonical increasing order")
        if len(set(self.site)) != len(self.site) or len(set(self.inverse_site)) != len(self.inverse_site):
            raise ValueError("construction sites cannot repeat a vertex")
        if type(self.before_digest) is not str or type(self.after_digest) is not str:
            raise TypeError("state digests must be exact text")

    @property
    def inverse_kind(self) -> str:
        return {
            "shell-add": "shell-remove",
            "shell-remove": "shell-add",
            "1-4": "4-1",
            "4-1": "1-4",
            "2-3": "3-2",
            "3-2": "2-3",
        }[self.kind]


def _apply_construction_step(
    before: CarrierSnapshot, step: ConstructionStep, *, check_digests: bool
) -> CarrierSnapshot:
    if check_digests and step.before_digest != before.digest:
        raise ValueError("construction step is spliced onto the wrong before-state")
    if step.kind in {"shell-add", "shell-remove"}:
        if len(step.site) != 4 or tuple(sorted(step.site)) != step.site:
            raise ValueError("shell site must be one sorted tetrahedron")
        if step.inverse_site != step.site:
            raise ValueError("a shell step's inverse site is the same tetrahedron")
        after = _shell_add(before, step.site) if step.kind == "shell-add" else _shell_remove(before, step.site)
    else:
        after = _bistellar_apply(before, step.kind, step.site, step.inverse_site)
    if check_digests and step.after_digest != after.digest:
        raise ValueError("construction step records the wrong after-state")
    return after


@dataclass(frozen=True)
class ConstructionState:
    """Stored per-state link and connected-boundary audit."""

    serialization: str
    local_kind: str
    vertex_link_kinds: tuple[tuple[int, str], ...]
    edge_link_kinds: tuple[tuple[tuple[int, int], str], ...]
    boundary_triangles: tuple[tuple[int, int, int], ...]
    boundary_kind: str

    @classmethod
    def from_carrier(cls, carrier: CarrierSnapshot) -> "ConstructionState":
        complex_ = carrier.rebuild()
        local = complex_.advertised_input_certificate()
        components = boundary_surface_components(complex_)
        if (
            local.kind != "3_manifold_with_boundary"
            or len(components) != 1
            or components[0].certificate.kind != "S2"
        ):
            raise ValueError("every construction state needs one connected S2 boundary")
        return cls(
            complex_.serialize(),
            local.kind,
            tuple((vertex, link.kind) for vertex, link in sorted(local.vertex_links.items())),
            tuple((edge, link.kind) for edge, link in sorted(local.edge_links.items())),
            local.boundary_triangles,
            components[0].certificate.kind,
        )

    def rebuild_carrier(self) -> CarrierSnapshot:
        if type(self.serialization) is not str:
            raise TypeError("state serialization must be exact text")
        return CarrierSnapshot.from_complex(deserialize_simplicial3(self.serialization))

    def verifies(self) -> bool:
        try:
            rebuilt = ConstructionState.from_carrier(self.rebuild_carrier())
        except (TypeError, ValueError):
            return False
        return _same_exact(self, rebuilt)


@dataclass(frozen=True)
class ConstructionHistoryCertificate:
    """A replay from one tetrahedron, including literal inverse checks."""

    steps: tuple[ConstructionStep, ...]
    states: tuple[ConstructionState, ...]
    endpoint: CarrierSnapshot
    endpoint_vertex_map: tuple[tuple[int, int], ...]
    preservation_theorem: str = PACHNER_SHELLING_BALL_PRESERVATION

    def verifies(self) -> bool:
        if (
            type(self.steps) is not tuple
            or any(type(step) is not ConstructionStep for step in self.steps)
            or type(self.states) is not tuple
            or any(type(state) is not ConstructionState for state in self.states)
            or len(self.states) != len(self.steps) + 1
            or type(self.endpoint) is not CarrierSnapshot
            or type(self.endpoint_vertex_map) is not tuple
            or self.preservation_theorem != PACHNER_SHELLING_BALL_PRESERVATION
            or any(
                type(pair) is not tuple
                or len(pair) != 2
                or any(type(vertex) is not int for vertex in pair)
                for pair in self.endpoint_vertex_map
            )
        ):
            return False
        if not self.states or not self.states[0].verifies():
            return False
        try:
            current = self.states[0].rebuild_carrier()
        except (TypeError, ValueError):
            return False
        if current != _STANDARD_TETRAHEDRON:
            return False
        for index, step in enumerate(self.steps):
            if not self.states[index].verifies():
                return False
            try:
                after = _apply_construction_step(current, step, check_digests=True)
                inverse = ConstructionStep(
                    step.inverse_kind,
                    step.inverse_site,
                    step.site,
                    step.after_digest,
                    step.before_digest,
                )
                recovered = _apply_construction_step(after, inverse, check_digests=True)
                expected_state = ConstructionState.from_carrier(after)
            except (TypeError, ValueError):
                return False
            if recovered != current or not _same_exact(expected_state, self.states[index + 1]):
                return False
            if step.kind in {"1-4", "4-1", "2-3", "3-2"} and (
                _boundary_triangles(current) != _boundary_triangles(after)
            ):
                return False
            current = after
        if not self.states[-1].verifies():
            return False
        mapping = dict(self.endpoint_vertex_map)
        source_vertices = {vertex for tet in current.tetrahedra for vertex in tet}
        target_vertices = {vertex for tet in self.endpoint.tetrahedra for vertex in tet}
        if (
            len(mapping) != len(self.endpoint_vertex_map)
            or set(mapping) != source_vertices
            or set(mapping.values()) != target_vertices
            or len(source_vertices) != len(target_vertices)
            or len(set(mapping.values())) != len(mapping)
        ):
            return False
        mapped = CarrierSnapshot.from_tetrahedra(
            tuple(tuple(mapping[vertex] for vertex in tet) for tet in current.tetrahedra)
        )
        return mapped == self.endpoint


def certify_history(
    steps: Sequence[ConstructionStep],
    endpoint: CarrierSnapshot | AbstractSimplicial3 | None = None,
    endpoint_vertex_map: Sequence[Sequence[int]] | None = None,
) -> ConstructionHistoryCertificate:
    if isinstance(steps, (str, bytes)):
        raise TypeError("history steps must be one finite sequence")
    raw_steps = tuple(steps)
    if any(type(step) is not ConstructionStep for step in raw_steps):
        raise TypeError("history uses exact ConstructionStep values")
    current = _STANDARD_TETRAHEDRON
    states = [ConstructionState.from_carrier(current)]
    sealed_steps = []
    for raw_step in raw_steps:
        unsealed = replace(raw_step, before_digest="", after_digest="")
        after = _apply_construction_step(current, unsealed, check_digests=False)
        sealed = replace(unsealed, before_digest=current.digest, after_digest=after.digest)
        # This performs the same literal inverse replay used by the final verifier.
        inverse = ConstructionStep(
            sealed.inverse_kind,
            sealed.inverse_site,
            sealed.site,
            sealed.after_digest,
            sealed.before_digest,
        )
        if _apply_construction_step(after, inverse, check_digests=True) != current:
            raise ValueError("construction instruction has no literal guarded inverse")
        states.append(ConstructionState.from_carrier(after))
        sealed_steps.append(sealed)
        current = after
    if endpoint is None:
        target = current
    elif type(endpoint) is CarrierSnapshot:
        target = endpoint
    elif type(endpoint) is AbstractSimplicial3:
        target = CarrierSnapshot.from_complex(endpoint)
    else:
        raise TypeError("endpoint must be an exact carrier snapshot or complex")
    if endpoint_vertex_map is None:
        source_vertices = tuple(sorted({vertex for tet in current.tetrahedra for vertex in tet}))
        target_vertices = tuple(sorted({vertex for tet in target.tetrahedra for vertex in tet}))
        if source_vertices != target_vertices:
            raise ValueError("a nonliteral endpoint needs an explicit vertex isomorphism")
        vertex_map = tuple((vertex, vertex) for vertex in source_vertices)
    else:
        vertex_map = tuple(tuple(pair) for pair in endpoint_vertex_map)
    certificate = ConstructionHistoryCertificate(
        tuple(sealed_steps), tuple(states), target, vertex_map
    )
    if not certificate.verifies():
        raise ValueError("construction history or endpoint isomorphism failed replay")
    return certificate


replay_construction_history = certify_history


# ---------------------------------------------------------------------------
# Exact integral chain and Smith certificates
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class IntegerMatrixSnapshot:
    rows: int
    columns: int
    entries: tuple[tuple[int, ...], ...]

    def __post_init__(self) -> None:
        if type(self.rows) is not int or type(self.columns) is not int:
            raise TypeError("matrix dimensions must be exact integers")
        if self.rows < 0 or self.columns < 0:
            raise ValueError("matrix dimensions must be nonnegative")
        if type(self.entries) is not tuple or len(self.entries) != self.rows:
            raise TypeError("matrix entries need one immutable row tuple per row")
        if any(
            type(row) is not tuple
            or len(row) != self.columns
            or any(type(entry) is not int for entry in row)
            for row in self.entries
        ):
            raise TypeError("matrix entries must be exact integer row tuples")

    @classmethod
    def from_sage(cls, matrix_) -> "IntegerMatrixSnapshot":
        from sage.all import ZZ

        if any(
            matrix_[row, column] not in ZZ
            for row in range(matrix_.nrows())
            for column in range(matrix_.ncols())
        ):
            raise ValueError("cannot snapshot a nonintegral matrix as integer data")
        return cls(
            int(matrix_.nrows()),
            int(matrix_.ncols()),
            tuple(
                tuple(int(matrix_[row, column]) for column in range(matrix_.ncols()))
                for row in range(matrix_.nrows())
            ),
        )

    def sage_matrix(self):
        from sage.all import ZZ, matrix

        flat = [entry for row in self.entries for entry in row]
        return matrix(ZZ, self.rows, self.columns, flat)


@dataclass(frozen=True)
class SmithWitness:
    """Full integer Smith equality, including both unimodular transforms."""

    matrix: IntegerMatrixSnapshot
    diagonal: IntegerMatrixSnapshot
    left: IntegerMatrixSnapshot
    right: IntegerMatrixSnapshot
    dependency: str = INTEGRAL_SMITH_DEPENDENCY

    @property
    def rank(self) -> int:
        limit = min(self.diagonal.rows, self.diagonal.columns)
        return sum(self.diagonal.entries[index][index] != 0 for index in range(limit))

    @property
    def nonzero_diagonal(self) -> tuple[int, ...]:
        limit = min(self.diagonal.rows, self.diagonal.columns)
        return tuple(
            self.diagonal.entries[index][index]
            for index in range(limit)
            if self.diagonal.entries[index][index] != 0
        )

    def verifies(self) -> bool:
        if any(
            type(value) is not IntegerMatrixSnapshot
            for value in (self.matrix, self.diagonal, self.left, self.right)
        ) or self.dependency != INTEGRAL_SMITH_DEPENDENCY:
            return False
        if (
            self.diagonal.rows != self.matrix.rows
            or self.diagonal.columns != self.matrix.columns
            or (self.left.rows, self.left.columns) != (self.matrix.rows, self.matrix.rows)
            or (self.right.rows, self.right.columns) != (self.matrix.columns, self.matrix.columns)
        ):
            return False
        try:
            source = self.matrix.sage_matrix()
            diagonal = self.diagonal.sage_matrix()
            left = self.left.sage_matrix()
            right = self.right.sage_matrix()
        except (ImportError, TypeError, ValueError):
            return False
        if left * source * right != diagonal:
            return False
        if (self.matrix.rows and abs(int(left.det())) != 1) or (
            self.matrix.columns and abs(int(right.det())) != 1
        ):
            return False
        values = []
        for row in range(self.diagonal.rows):
            for column in range(self.diagonal.columns):
                entry = self.diagonal.entries[row][column]
                if row != column and entry != 0:
                    return False
                if row == column:
                    if entry < 0:
                        return False
                    values.append(entry)
        nonzero = tuple(value for value in values if value)
        if values[: len(nonzero)] != list(nonzero) and tuple(values[: len(nonzero)]) != nonzero:
            return False
        return all(right_value % left_value == 0 for left_value, right_value in zip(nonzero, nonzero[1:]))


def _smith_witness(matrix_) -> SmithWitness:
    from sage.all import ZZ, matrix

    diagonal, left, right = matrix_.smith_form()
    # Sage may choose negative associates.  Normalize them while preserving
    # the exact equality D = U*A*V.
    left = matrix(ZZ, left)
    diagonal = matrix(ZZ, diagonal)
    for index in range(min(diagonal.nrows(), diagonal.ncols())):
        if diagonal[index, index] < 0:
            diagonal.rescale_row(index, -1)
            left.rescale_row(index, -1)
    witness = SmithWitness(
        IntegerMatrixSnapshot.from_sage(matrix_),
        IntegerMatrixSnapshot.from_sage(diagonal),
        IntegerMatrixSnapshot.from_sage(left),
        IntegerMatrixSnapshot.from_sage(right),
    )
    if not witness.verifies():
        raise AssertionError("Sage Smith output failed independent integer replay")
    return witness


@dataclass(frozen=True)
class IntegralChainSnapshot:
    simplices: tuple[tuple[tuple[int, ...], ...], ...]
    boundaries: tuple[IntegerMatrixSnapshot, ...]

    @classmethod
    def from_carrier(cls, carrier: CarrierSnapshot) -> "IntegralChainSnapshot":
        simplices = tuple(
            tuple(sorted({
                tuple(face)
                for tetrahedron in carrier.tetrahedra
                for face in itertools.combinations(tetrahedron, degree + 1)
            }))
            for degree in range(4)
        )
        from sage.all import ZZ, matrix

        boundaries = []
        for degree in range(4):
            rows = len(simplices[degree - 1]) if degree > 0 else 0
            columns = len(simplices[degree])
            value = matrix(ZZ, rows, columns, 0)
            if degree > 0:
                row_index = {simplex: index for index, simplex in enumerate(simplices[degree - 1])}
                for column, simplex in enumerate(simplices[degree]):
                    for omitted in range(degree + 1):
                        face = simplex[:omitted] + simplex[omitted + 1 :]
                        value[row_index[face], column] = 1 if omitted % 2 == 0 else -1
            boundaries.append(IntegerMatrixSnapshot.from_sage(value))
        return cls(simplices, tuple(boundaries))

    def __post_init__(self) -> None:
        if type(self.simplices) is not tuple or len(self.simplices) != 4:
            raise TypeError("chain snapshot needs dimensions zero through three")
        if type(self.boundaries) is not tuple or len(self.boundaries) != 4:
            raise TypeError("chain snapshot needs four boundary matrices")
        if any(type(matrix) is not IntegerMatrixSnapshot for matrix in self.boundaries):
            raise TypeError("chain boundaries must be exact matrix snapshots")

    def verifies_for(self, carrier: CarrierSnapshot) -> bool:
        try:
            rebuilt = IntegralChainSnapshot.from_carrier(carrier)
        except (ImportError, TypeError, ValueError):
            return False
        if not _same_exact(self, rebuilt):
            return False
        for degree in range(1, 4):
            if (
                self.boundaries[degree - 1].sage_matrix()
                * self.boundaries[degree].sage_matrix()
            ) != 0:
                return False
        return True


@dataclass(frozen=True)
class DegreeHomologyWitness:
    degree: int
    boundary_smith: SmithWitness
    next_boundary_in_smith_domain: IntegerMatrixSnapshot
    kernel_quotient_smith: SmithWitness
    free_rank: int
    torsion_invariants: tuple[int, ...]

    def verifies(self, chain: IntegralChainSnapshot) -> bool:
        if (
            type(self.degree) is not int
            or self.degree not in range(4)
            or type(self.boundary_smith) is not SmithWitness
            or type(self.next_boundary_in_smith_domain) is not IntegerMatrixSnapshot
            or type(self.kernel_quotient_smith) is not SmithWitness
            or type(self.free_rank) is not int
            or self.free_rank < 0
            or type(self.torsion_invariants) is not tuple
            or any(type(value) is not int or value <= 1 for value in self.torsion_invariants)
        ):
            return False
        boundary = chain.boundaries[self.degree]
        if self.boundary_smith.matrix != boundary or not self.boundary_smith.verifies():
            return False
        from sage.all import ZZ, matrix

        next_boundary = (
            chain.boundaries[self.degree + 1].sage_matrix()
            if self.degree < 3
            else matrix(ZZ, len(chain.simplices[self.degree]), 0, [])
        )
        try:
            right_inverse = self.boundary_smith.right.sage_matrix().inverse()
        except (ArithmeticError, ValueError):
            return False
        try:
            coordinates = matrix(ZZ, right_inverse * next_boundary)
        except (TypeError, ValueError) as exc:
            return False
        if self.next_boundary_in_smith_domain != IntegerMatrixSnapshot.from_sage(coordinates):
            return False
        rank = self.boundary_smith.rank
        if any(coordinates[row, column] != 0 for row in range(rank) for column in range(coordinates.ncols())):
            return False
        quotient_matrix = coordinates.matrix_from_rows(range(rank, coordinates.nrows()))
        if (
            self.kernel_quotient_smith.matrix != IntegerMatrixSnapshot.from_sage(quotient_matrix)
            or not self.kernel_quotient_smith.verifies()
        ):
            return False
        expected_free = coordinates.nrows() - rank - self.kernel_quotient_smith.rank
        expected_torsion = tuple(
            value for value in self.kernel_quotient_smith.nonzero_diagonal if value > 1
        )
        return self.free_rank == expected_free and self.torsion_invariants == expected_torsion


@dataclass(frozen=True)
class IntegralHomologyCertificate:
    carrier: CarrierSnapshot
    chain: IntegralChainSnapshot
    degrees: tuple[DegreeHomologyWitness, ...]
    dependency: str = INTEGRAL_SMITH_DEPENDENCY

    @property
    def signature(self) -> tuple[tuple[int, int, tuple[int, ...]], ...]:
        return tuple(
            (witness.degree, witness.free_rank, witness.torsion_invariants)
            for witness in self.degrees
        )

    @property
    def is_integral_homology_ball(self) -> bool:
        return self.signature == (
            (0, 1, ()),
            (1, 0, ()),
            (2, 0, ()),
            (3, 0, ()),
        )

    def verifies(self) -> bool:
        return (
            type(self.carrier) is CarrierSnapshot
            and type(self.chain) is IntegralChainSnapshot
            and type(self.degrees) is tuple
            and len(self.degrees) == 4
            and tuple(witness.degree for witness in self.degrees) == tuple(range(4))
            and self.dependency == INTEGRAL_SMITH_DEPENDENCY
            and self.chain.verifies_for(self.carrier)
            and all(
                type(witness) is DegreeHomologyWitness and witness.verifies(self.chain)
                for witness in self.degrees
            )
        )


def integral_homology_certificate(
    carrier: CarrierSnapshot | AbstractSimplicial3,
) -> IntegralHomologyCertificate:
    snapshot = (
        carrier if type(carrier) is CarrierSnapshot
        else CarrierSnapshot.from_complex(carrier)
        if type(carrier) is AbstractSimplicial3
        else None
    )
    if snapshot is None:
        raise TypeError("integral homology needs an exact carrier snapshot or complex")
    chain = IntegralChainSnapshot.from_carrier(snapshot)
    from sage.all import ZZ, matrix

    degree_witnesses = []
    for degree in range(4):
        boundary = chain.boundaries[degree].sage_matrix()
        smith = _smith_witness(boundary)
        next_boundary = (
            chain.boundaries[degree + 1].sage_matrix()
            if degree < 3
            else matrix(ZZ, len(chain.simplices[degree]), 0, [])
        )
        coordinates = matrix(ZZ, smith.right.sage_matrix().inverse() * next_boundary)
        rank = smith.rank
        if any(coordinates[row, column] != 0 for row in range(rank) for column in range(coordinates.ncols())):
            raise AssertionError("chain condition failed in Smith coordinates")
        quotient = coordinates.matrix_from_rows(range(rank, coordinates.nrows()))
        quotient_smith = _smith_witness(quotient)
        degree_witnesses.append(DegreeHomologyWitness(
            degree,
            smith,
            IntegerMatrixSnapshot.from_sage(coordinates),
            quotient_smith,
            coordinates.nrows() - rank - quotient_smith.rank,
            tuple(value for value in quotient_smith.nonzero_diagonal if value > 1),
        ))
    certificate = IntegralHomologyCertificate(snapshot, chain, tuple(degree_witnesses))
    if not certificate.verifies():
        raise AssertionError("integral homology certificate failed replay")
    return certificate


# ---------------------------------------------------------------------------
# Deterministic raw edge-tree pi_1 and normal-closure witnesses
# ---------------------------------------------------------------------------


def free_reduce(word: Sequence[int]) -> tuple[int, ...]:
    """Freely reduce a signed, one-based generator word."""

    if isinstance(word, (str, bytes)):
        raise TypeError("a group word must be a finite integer sequence")
    stack: list[int] = []
    for letter in word:
        if type(letter) is not int or letter == 0:
            raise ValueError("group letters are nonzero exact integers")
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inverse_word(word: Sequence[int]) -> tuple[int, ...]:
    return tuple(-letter for letter in reversed(free_reduce(word)))


def _lex_frontier_tree(
    vertices: tuple[int, ...], edges: tuple[tuple[int, int], ...]
) -> tuple[tuple[int, int], ...]:
    """The frozen lexicographically-minimal-frontier spanning-tree rule."""

    if not vertices:
        raise ValueError("a presentation needs a nonempty one-skeleton")
    adjacency = {vertex: set() for vertex in vertices}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    reached = {vertices[0]}
    tree = []
    while len(reached) < len(vertices):
        choices = sorted(
            tuple(sorted((left, right)))
            for left in reached
            for right in adjacency[left]
            if right not in reached
        )
        if not choices:
            raise ValueError("the one-skeleton is disconnected")
        edge = choices[0]
        new_vertex = edge[1] if edge[0] in reached else edge[0]
        tree.append(edge)
        reached.add(new_vertex)
    return tuple(tree)


@dataclass(frozen=True)
class Pi1Presentation:
    """Raw fundamental-group presentation of the exact simplicial 2-skeleton."""

    carrier: CarrierSnapshot
    root: int
    tree_edges: tuple[tuple[int, int], ...]
    generator_edges: tuple[tuple[int, int], ...]
    relator_triangles: tuple[tuple[int, int, int], ...]
    relator_words: tuple[tuple[int, ...], ...]
    digest: str
    presentation_theorem: str = EDGE_TREE_VAN_KAMPEN_PRESENTATION
    convention: str = (
        "lex-frontier tree; non-tree edges sorted and one-based; sorted edge "
        "orientation positive; triangle word (a,b)(b,c)(c,a); free reduction"
    )

    @property
    def generator_count(self) -> int:
        return len(self.generator_edges)

    def verifies(self) -> bool:
        if (
            type(self.carrier) is not CarrierSnapshot
            or type(self.root) is not int
            or type(self.tree_edges) is not tuple
            or type(self.generator_edges) is not tuple
            or type(self.relator_triangles) is not tuple
            or type(self.relator_words) is not tuple
            or type(self.digest) is not str
            or self.presentation_theorem != EDGE_TREE_VAN_KAMPEN_PRESENTATION
            or type(self.convention) is not str
        ):
            return False
        try:
            rebuilt = deterministic_presentation(self.carrier, _verify=False)
        except (TypeError, ValueError):
            return False
        return _same_exact(self, rebuilt)


def deterministic_presentation(
    carrier: CarrierSnapshot | AbstractSimplicial3,
    *,
    _verify: bool = True,
) -> Pi1Presentation:
    snapshot = (
        carrier if type(carrier) is CarrierSnapshot
        else CarrierSnapshot.from_complex(carrier)
        if type(carrier) is AbstractSimplicial3
        else None
    )
    if snapshot is None:
        raise TypeError("pi1 presentation needs an exact carrier snapshot or complex")
    vertices = tuple(sorted({vertex for tet in snapshot.tetrahedra for vertex in tet}))
    edges = tuple(sorted(_all_faces(snapshot, 2)))
    triangles = tuple(sorted(_all_faces(snapshot, 3)))
    tree = _lex_frontier_tree(vertices, edges)
    tree_set = set(tree)
    generators = tuple(edge for edge in edges if edge not in tree_set)
    generator_index = {edge: index + 1 for index, edge in enumerate(generators)}

    def edge_word(left: int, right: int) -> tuple[int, ...]:
        edge = tuple(sorted((left, right)))
        if edge in tree_set:
            return ()
        letter = generator_index[edge]
        return (letter if left < right else -letter,)

    relators = tuple(
        free_reduce(
            edge_word(triangle[0], triangle[1])
            + edge_word(triangle[1], triangle[2])
            + edge_word(triangle[2], triangle[0])
        )
        for triangle in triangles
    )
    digest = _sha256_payload((
        "raw-edge-tree-pi1-v1",
        snapshot.digest,
        vertices[0],
        tree,
        generators,
        triangles,
        relators,
    ))
    result = Pi1Presentation(
        snapshot, vertices[0], tree, generators, triangles, relators, digest
    )
    if _verify and not result.verifies():
        raise AssertionError("deterministic pi1 presentation failed replay")
    return result


deterministic_pi1_presentation = deterministic_presentation


@dataclass(frozen=True)
class ConjugateFactor:
    conjugator: tuple[int, ...]
    relator_index: int
    exponent: int

    def __post_init__(self) -> None:
        if type(self.conjugator) is not tuple:
            raise TypeError("conjugator must be an immutable word")
        free_reduce(self.conjugator)
        if type(self.relator_index) is not int or self.relator_index < 0:
            raise ValueError("relator index must be an exact nonnegative integer")
        if type(self.exponent) is not int or self.exponent not in {-1, 1}:
            raise ValueError("a conjugate factor exponent is exactly +/-1")


@dataclass(frozen=True)
class GeneratorDerivation:
    generator: int
    factors: tuple[ConjugateFactor, ...]

    def __post_init__(self) -> None:
        if type(self.generator) is not int or self.generator <= 0:
            raise ValueError("derivation generator is positive and one-based")
        if type(self.factors) is not tuple or any(
            type(factor) is not ConjugateFactor for factor in self.factors
        ):
            raise TypeError("derivation factors must be exact immutable records")


def _factor_word(
    presentation: Pi1Presentation, factor: ConjugateFactor
) -> tuple[int, ...]:
    if factor.relator_index >= len(presentation.relator_words):
        raise ValueError("normal-closure factor names an absent relator")
    conjugator = free_reduce(factor.conjugator)
    if any(abs(letter) > presentation.generator_count for letter in conjugator):
        raise ValueError("conjugator names an absent raw generator")
    relator = presentation.relator_words[factor.relator_index]
    if factor.exponent == -1:
        relator = inverse_word(relator)
    return free_reduce(conjugator + relator + inverse_word(conjugator))


@dataclass(frozen=True)
class TrivialPi1Certificate:
    """Every raw generator displayed in the relators' normal closure."""

    presentation: Pi1Presentation
    derivations: tuple[GeneratorDerivation, ...]

    def verifies(self) -> bool:
        if (
            type(self.presentation) is not Pi1Presentation
            or not self.presentation.verifies()
            or type(self.derivations) is not tuple
            or any(type(item) is not GeneratorDerivation for item in self.derivations)
        ):
            return False
        if tuple(item.generator for item in self.derivations) != tuple(
            range(1, self.presentation.generator_count + 1)
        ):
            return False
        for derivation in self.derivations:
            try:
                product = free_reduce(tuple(
                    letter
                    for factor in derivation.factors
                    for letter in _factor_word(self.presentation, factor)
                ))
            except (TypeError, ValueError):
                return False
            if product != (derivation.generator,):
                return False
        return True


def trivial_pi1_certificate(
    presentation: Pi1Presentation,
    derivations: Sequence[GeneratorDerivation] | None = None,
) -> TrivialPi1Certificate:
    if type(presentation) is not Pi1Presentation or not presentation.verifies():
        raise ValueError("triviality needs the exact deterministic raw presentation")
    if derivations is None:
        generated = []
        for generator in range(1, presentation.generator_count + 1):
            candidates = []
            for index, relator in enumerate(presentation.relator_words):
                if relator == (generator,):
                    candidates.append(ConjugateFactor((), index, 1))
                elif relator == (-generator,):
                    candidates.append(ConjugateFactor((), index, -1))
            if not candidates:
                raise ValueError(
                    "no direct one-relator derivation found; supply checked normal-closure factors"
                )
            generated.append(GeneratorDerivation(generator, (candidates[0],)))
        exact_derivations = tuple(generated)
    else:
        exact_derivations = tuple(derivations)
    certificate = TrivialPi1Certificate(presentation, exact_derivations)
    if not certificate.verifies():
        raise ValueError("generator normal-closure derivations failed free-word replay")
    return certificate


PERMUTATION_CONVENTION = (
    "a permutation p is the tuple p[i]; a word is evaluated left-to-right, "
    "so multiply(p,q)[i] = q[p[i]]; negative letters use the exact inverse"
)


def _validate_permutation(permutation: tuple[int, ...], degree: int) -> None:
    if type(permutation) is not tuple or len(permutation) != degree:
        raise ValueError("permutation has the wrong exact tuple degree")
    if any(type(value) is not int for value in permutation):
        raise TypeError("permutation images must be exact integers, not booleans")
    if tuple(sorted(permutation)) != tuple(range(degree)):
        raise ValueError("permutation tuple is not a bijection")


def _perm_multiply(left: tuple[int, ...], right: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(right[left[index]] for index in range(len(left)))


def _perm_inverse(permutation: tuple[int, ...]) -> tuple[int, ...]:
    inverse = [0] * len(permutation)
    for source, target in enumerate(permutation):
        inverse[target] = source
    return tuple(inverse)


def evaluate_permutation_word(
    word: Sequence[int], generator_images: tuple[tuple[int, ...], ...], degree: int
) -> tuple[int, ...]:
    identity = tuple(range(degree))
    value = identity
    for letter in free_reduce(word):
        if abs(letter) > len(generator_images):
            raise ValueError("word names an absent permutation generator")
        image = generator_images[abs(letter) - 1]
        if letter < 0:
            image = _perm_inverse(image)
        value = _perm_multiply(value, image)
    return value


@dataclass(frozen=True)
class PermutationRepresentationCertificate:
    """A raw-presentation finite quotient separating one required generator."""

    presentation: Pi1Presentation
    degree: int
    generator_images: tuple[tuple[int, ...], ...]
    separated_generator: int
    composition_convention: str = PERMUTATION_CONVENTION

    @property
    def convention(self) -> str:
        """Backward-readable alias; the sealed field is composition_convention."""

        return self.composition_convention

    def verifies(self) -> bool:
        if (
            type(self.presentation) is not Pi1Presentation
            or not self.presentation.verifies()
            or type(self.degree) is not int
            or self.degree < 1
            or type(self.generator_images) is not tuple
            or len(self.generator_images) != self.presentation.generator_count
            or type(self.separated_generator) is not int
            or not 1 <= self.separated_generator <= self.presentation.generator_count
            or self.composition_convention != PERMUTATION_CONVENTION
        ):
            return False
        try:
            for permutation in self.generator_images:
                _validate_permutation(permutation, self.degree)
            identity = tuple(range(self.degree))
            if any(
                evaluate_permutation_word(relator, self.generator_images, self.degree) != identity
                for relator in self.presentation.relator_words
            ):
                return False
            return self.generator_images[self.separated_generator - 1] != identity
        except (TypeError, ValueError):
            return False


def finite_quotient_certificate(
    presentation: Pi1Presentation,
    degree: int,
    generator_images: Sequence[Sequence[int]],
    separated_generator: int | None = None,
) -> PermutationRepresentationCertificate:
    images = tuple(tuple(permutation) for permutation in generator_images)
    if separated_generator is None:
        identity = tuple(range(degree))
        separated_generator = next(
            (index + 1 for index, image in enumerate(images) if image != identity),
            0,
        )
    certificate = PermutationRepresentationCertificate(
        presentation, degree, images, separated_generator
    )
    if not certificate.verifies():
        raise ValueError("finite permutation representation failed raw-relator replay")
    return certificate


NontrivialPi1Certificate = PermutationRepresentationCertificate


# ---------------------------------------------------------------------------
# Oriented capping and the explicitly imported 3-manifold implication
# ---------------------------------------------------------------------------


def _signed_boundary_from_sorted_tets(
    tetrahedra: tuple[tuple[int, int, int, int], ...],
    signs: tuple[int, ...],
) -> tuple[tuple[tuple[int, int, int], int], ...]:
    if len(tetrahedra) != len(signs) or any(type(sign) is not int or sign not in {-1, 1} for sign in signs):
        raise ValueError("one exact orientation sign is required per tetrahedron")
    chain: Counter[tuple[int, int, int]] = Counter()
    for tetrahedron, sign in zip(tetrahedra, signs):
        for omitted in range(4):
            triangle = tetrahedron[:omitted] + tetrahedron[omitted + 1 :]
            chain[triangle] += sign * (1 if omitted % 2 == 0 else -1)
    return tuple(sorted((triangle, coefficient) for triangle, coefficient in chain.items() if coefficient))


def _canonical_orientation_signs(carrier: CarrierSnapshot) -> tuple[int, ...]:
    incidence: dict[tuple[int, int, int], list[tuple[int, int]]] = {}
    for index, tetrahedron in enumerate(carrier.tetrahedra):
        for omitted in range(4):
            triangle = tetrahedron[:omitted] + tetrahedron[omitted + 1 :]
            incidence.setdefault(triangle, []).append(
                (index, 1 if omitted % 2 == 0 else -1)
            )
    signs: dict[int, int] = {0: 1}
    queue = deque([0])
    adjacency: dict[int, list[tuple[int, int, int]]] = {
        index: [] for index in range(len(carrier.tetrahedra))
    }
    for owners in incidence.values():
        if len(owners) == 2:
            (left, left_coeff), (right, right_coeff) = owners
            adjacency[left].append((right, left_coeff, right_coeff))
            adjacency[right].append((left, right_coeff, left_coeff))
    while queue:
        current = queue.popleft()
        for other, current_coeff, other_coeff in sorted(adjacency[current]):
            required = -signs[current] * current_coeff * other_coeff
            if other in signs and signs[other] != required:
                raise ValueError("tetrahedral carrier is not coherently orientable")
            if other not in signs:
                signs[other] = required
                queue.append(other)
    if len(signs) != len(carrier.tetrahedra):
        raise ValueError("tetrahedron dual graph is disconnected")
    return tuple(signs[index] for index in range(len(carrier.tetrahedra)))


@dataclass(frozen=True)
class OrientedCappingCertificate:
    carrier: CarrierSnapshot
    tetrahedron_signs: tuple[int, ...]
    oriented_boundary: tuple[tuple[tuple[int, int, int], int], ...]
    cone_vertex: int
    cone_tetrahedra: tuple[tuple[int, int, int, int], ...]
    cone_signs: tuple[int, ...]
    capped_carrier: CarrierSnapshot

    def verifies(self) -> bool:
        if (
            type(self.carrier) is not CarrierSnapshot
            or type(self.tetrahedron_signs) is not tuple
            or type(self.oriented_boundary) is not tuple
            or type(self.cone_vertex) is not int
            or type(self.cone_tetrahedra) is not tuple
            or type(self.cone_signs) is not tuple
            or type(self.capped_carrier) is not CarrierSnapshot
        ):
            return False
        try:
            local = self.carrier.rebuild().advertised_input_certificate()
            components = boundary_surface_components(self.carrier.rebuild())
            expected_signs = _canonical_orientation_signs(self.carrier)
            expected_boundary = _signed_boundary_from_sorted_tets(
                self.carrier.tetrahedra, expected_signs
            )
        except (TypeError, ValueError):
            return False
        if (
            local.kind != "3_manifold_with_boundary"
            or len(components) != 1
            or components[0].certificate.kind != "S2"
            or self.tetrahedron_signs != expected_signs
            or self.oriented_boundary != expected_boundary
            or any(abs(coefficient) != 1 for _, coefficient in expected_boundary)
            or {triangle for triangle, _ in expected_boundary}
            != set(local.boundary_triangles)
            or self.cone_vertex != max(self.carrier.rebuild().vertices) + 1
        ):
            return False
        expected_cone = tuple(sorted(
            tuple(sorted((*triangle, self.cone_vertex)))
            for triangle in local.boundary_triangles
        ))
        if self.cone_tetrahedra != expected_cone:
            return False
        boundary_coefficients = dict(expected_boundary)
        expected_cone_signs = []
        for tetrahedron in expected_cone:
            omitted = tetrahedron.index(self.cone_vertex)
            base = tetrahedron[:omitted] + tetrahedron[omitted + 1 :]
            expected_cone_signs.append(
                -boundary_coefficients[base] * (1 if omitted % 2 == 0 else -1)
            )
        if self.cone_signs != tuple(expected_cone_signs):
            return False
        expected_capped = CarrierSnapshot.from_tetrahedra(
            (*self.carrier.tetrahedra, *expected_cone)
        )
        if self.capped_carrier != expected_capped:
            return False
        combined_boundary = _signed_boundary_from_sorted_tets(
            self.carrier.tetrahedra + expected_cone,
            self.tetrahedron_signs + self.cone_signs,
        )
        try:
            capped_local = expected_capped.rebuild().advertised_input_certificate()
        except (TypeError, ValueError):
            return False
        return (
            not combined_boundary
            and capped_local.kind == "closed_3_manifold"
            and not capped_local.boundary_triangles
        )


def oriented_capping_certificate(
    carrier: CarrierSnapshot | AbstractSimplicial3,
) -> OrientedCappingCertificate:
    snapshot = (
        carrier if type(carrier) is CarrierSnapshot
        else CarrierSnapshot.from_complex(carrier)
        if type(carrier) is AbstractSimplicial3
        else None
    )
    if snapshot is None:
        raise TypeError("oriented capping needs an exact carrier snapshot or complex")
    complex_ = snapshot.rebuild()
    local = complex_.advertised_input_certificate()
    components = boundary_surface_components(complex_)
    if len(components) != 1 or components[0].certificate.kind != "S2":
        raise ValueError("oriented capping needs exactly one connected S2 boundary")
    signs = _canonical_orientation_signs(snapshot)
    boundary = _signed_boundary_from_sorted_tets(snapshot.tetrahedra, signs)
    boundary_coefficients = dict(boundary)
    cone_vertex = max(complex_.vertices) + 1
    cone_tetrahedra = tuple(sorted(
        tuple(sorted((*triangle, cone_vertex))) for triangle in local.boundary_triangles
    ))
    cone_signs = []
    for tetrahedron in cone_tetrahedra:
        omitted = tetrahedron.index(cone_vertex)
        base = tetrahedron[:omitted] + tetrahedron[omitted + 1 :]
        cone_signs.append(
            -boundary_coefficients[base] * (1 if omitted % 2 == 0 else -1)
        )
    certificate = OrientedCappingCertificate(
        snapshot,
        signs,
        boundary,
        cone_vertex,
        cone_tetrahedra,
        tuple(cone_signs),
        CarrierSnapshot.from_tetrahedra((*snapshot.tetrahedra, *cone_tetrahedra)),
    )
    if not certificate.verifies():
        raise AssertionError("oriented cap certificate failed replay")
    return certificate


@dataclass(frozen=True)
class SimplyConnectedBoundaryCertificate:
    """Replayable premises plus one visibly external topology implication."""

    carrier: CarrierSnapshot
    capping: OrientedCappingCertificate
    homology: IntegralHomologyCertificate
    presentation: Pi1Presentation
    triviality: TrivialPi1Certificate
    imported_implication: str = POINCARE_MOISE_SCHOENFLIES_BALL_IMPLICATION

    def verifies(self) -> bool:
        if (
            type(self.carrier) is not CarrierSnapshot
            or type(self.capping) is not OrientedCappingCertificate
            or type(self.homology) is not IntegralHomologyCertificate
            or type(self.presentation) is not Pi1Presentation
            or type(self.triviality) is not TrivialPi1Certificate
            or self.imported_implication != POINCARE_MOISE_SCHOENFLIES_BALL_IMPLICATION
        ):
            return False
        return (
            self.capping.carrier == self.carrier
            and self.capping.verifies()
            and self.homology.carrier == self.carrier
            and self.homology.verifies()
            and self.homology.is_integral_homology_ball
            and self.presentation.carrier == self.carrier
            and self.presentation.verifies()
            and self.triviality.presentation == self.presentation
            and self.triviality.verifies()
        )


def simply_connected_boundary_certificate(
    carrier: CarrierSnapshot | AbstractSimplicial3,
    triviality: TrivialPi1Certificate | None = None,
) -> SimplyConnectedBoundaryCertificate:
    snapshot = (
        carrier if type(carrier) is CarrierSnapshot
        else CarrierSnapshot.from_complex(carrier)
        if type(carrier) is AbstractSimplicial3
        else None
    )
    if snapshot is None:
        raise TypeError("ball implication needs an exact carrier snapshot or complex")
    presentation = deterministic_presentation(snapshot)
    if triviality is None:
        triviality = trivial_pi1_certificate(presentation)
    if type(triviality) is not TrivialPi1Certificate or triviality.presentation != presentation:
        raise ValueError("triviality certificate names a different raw presentation")
    certificate = SimplyConnectedBoundaryCertificate(
        snapshot,
        oriented_capping_certificate(snapshot),
        integral_homology_certificate(snapshot),
        presentation,
        triviality,
    )
    if not certificate.verifies():
        raise ValueError("simply-connected boundary premises failed replay")
    return certificate


# ---------------------------------------------------------------------------
# Pairwise-disjoint outcome wrappers
# ---------------------------------------------------------------------------


BallProof = MacroballConeCertificate | ConstructionHistoryCertificate | SimplyConnectedBoundaryCertificate


def _proof_carrier(proof: BallProof) -> CarrierSnapshot:
    if type(proof) is MacroballConeCertificate:
        return proof.abstract_carrier
    if type(proof) is ConstructionHistoryCertificate:
        return proof.endpoint
    if type(proof) is SimplyConnectedBoundaryCertificate:
        return proof.carrier
    raise TypeError("unsupported certified-ball proof type")


@dataclass(frozen=True)
class CertifiedBall:
    """A sealed positive subtype; never constructed from an opaque Boolean."""

    carrier: CarrierSnapshot
    proof: BallProof
    proof_kind: str
    locally_replayable: bool = True

    @property
    def named_topological_implication(self) -> str:
        if type(self.proof) is MacroballConeCertificate:
            return self.proof.construction_theorem
        if type(self.proof) is ConstructionHistoryCertificate:
            return self.proof.preservation_theorem
        if type(self.proof) is SimplyConnectedBoundaryCertificate:
            return self.proof.imported_implication
        raise TypeError("unsupported certified-ball proof type")

    def __post_init__(self) -> None:
        if not self.verifies():
            raise ValueError("CertifiedBall requires a matching replayable proof object")

    def verifies(self) -> bool:
        expected_kind = {
            MacroballConeCertificate: "literal-simplicial-cone",
            ConstructionHistoryCertificate: "guarded-construction-history",
            SimplyConnectedBoundaryCertificate: "pi1-boundary-imported-implication",
        }.get(type(self.proof))
        return not (
            type(self.carrier) is not CarrierSnapshot
            or expected_kind is None
            or type(self.proof_kind) is not str
            or self.proof_kind != expected_kind
            or type(self.locally_replayable) is not bool
            or self.locally_replayable is not True
            or _proof_carrier(self.proof) != self.carrier
            or not self.proof.verifies()
        )


def certify_ball(proof: BallProof) -> CertifiedBall:
    kind = {
        MacroballConeCertificate: "literal-simplicial-cone",
        ConstructionHistoryCertificate: "guarded-construction-history",
        SimplyConnectedBoundaryCertificate: "pi1-boundary-imported-implication",
    }.get(type(proof))
    if kind is None:
        raise TypeError("certify_ball accepts only an exact Work-81 proof record")
    return CertifiedBall(_proof_carrier(proof), proof, kind)


def certify_macroball(macroball: Macroball) -> CertifiedBall:
    """Constructively cover every exact Work-80 canonical ``Macroball``."""

    return certify_ball(certify_canonical_cone(macroball))


@dataclass(frozen=True)
class RecognizedBall:
    """A positive Work-61 trusted decision, disjoint from ``CertifiedBall``."""

    carrier: CarrierSnapshot
    backend_distribution: str
    backend_distribution_version: str
    backend_engine_version: str
    backend_iso_sig: str
    trust_kind: str = "trusted-work61-opaque-regina-boolean"
    locally_replayable: bool = False

    def __post_init__(self) -> None:
        if (
            type(self.carrier) is not CarrierSnapshot
            or any(type(value) is not str or not value for value in (
                self.backend_distribution,
                self.backend_distribution_version,
                self.backend_engine_version,
                self.backend_iso_sig,
            ))
            or self.trust_kind != "trusted-work61-opaque-regina-boolean"
            or type(self.locally_replayable) is not bool
            or self.locally_replayable is not False
        ):
            raise ValueError("malformed trusted recognized-ball wrapper")
        if not self.verifies_trusted_adapter():
            raise ValueError("trusted wrapper does not replay the Work-61 adapter")

    def verifies_trusted_adapter(self) -> bool:
        try:
            decision = recognize_b3_decision(self.carrier.rebuild())
        except (ImportError, TypeError, ValueError):
            return False
        backend = decision.backend_decision
        return (
            decision.result is True
            and decision.reduction_verifies()
            and backend is not None
            and backend.result is True
            and backend.locally_replayable_trace is False
            and backend.trace is None
            and self.backend_distribution == backend.backend.distribution
            and self.backend_distribution_version == backend.backend.distribution_version
            and self.backend_engine_version == backend.backend.engine_version
            and self.backend_iso_sig == backend.iso_sig
        )


def recognize_trusted(
    carrier: CarrierSnapshot | AbstractSimplicial3,
) -> RecognizedBall:
    snapshot = (
        carrier if type(carrier) is CarrierSnapshot
        else CarrierSnapshot.from_complex(carrier)
        if type(carrier) is AbstractSimplicial3
        else None
    )
    if snapshot is None:
        raise TypeError("trusted adapter needs an exact carrier snapshot or complex")
    decision = recognize_b3_decision(snapshot.rebuild())
    if decision.result is not True or decision.backend_decision is None:
        raise ValueError("Work-61 trusted recognizer did not recognize this carrier as B3")
    backend = decision.backend_decision
    result = RecognizedBall(
        snapshot,
        backend.backend.distribution,
        backend.backend.distribution_version,
        backend.backend.engine_version,
        backend.iso_sig,
    )
    if not result.verifies_trusted_adapter():
        raise AssertionError("trusted Work-61 adapter failed exact replay")
    return result


recognized_ball_from_work61 = recognize_trusted


class RejectionReason(str, Enum):
    INVALID_LOCAL_MANIFOLD = "invalid-local-manifold"
    NOT_ONE_S2_BOUNDARY = "not-one-connected-S2-boundary"
    NONTRIVIAL_FUNDAMENTAL_GROUP = "finite-quotient-separates-pi1-generator"


@dataclass(frozen=True)
class RejectedCarrier:
    """A local/exact obstruction; bounded search exhaustion is never one."""

    carrier: CarrierSnapshot
    reason: RejectionReason
    detail: str
    finite_quotient: PermutationRepresentationCertificate | None = None

    def __post_init__(self) -> None:
        if not self.verifies():
            raise ValueError("RejectedCarrier needs one replayable exact obstruction")

    def verifies(self) -> bool:
        if (
            type(self.carrier) is not CarrierSnapshot
            or type(self.reason) is not RejectionReason
            or type(self.detail) is not str
            or not self.detail
            or (
                self.finite_quotient is not None
                and type(self.finite_quotient) is not PermutationRepresentationCertificate
            )
        ):
            return False
        local = self.carrier.rebuild().local_certificate()
        if self.reason is RejectionReason.INVALID_LOCAL_MANIFOLD:
            return self.finite_quotient is None and not local.valid
        if self.reason is RejectionReason.NOT_ONE_S2_BOUNDARY:
            if self.finite_quotient is not None or not local.valid:
                return False
            try:
                components = boundary_surface_components(self.carrier.rebuild())
            except (TypeError, ValueError):
                return False
            return (
                local.kind != "3_manifold_with_boundary"
                or len(components) != 1
                or components[0].certificate.kind != "S2"
            )
        if self.finite_quotient is None or not self.finite_quotient.verifies():
            return False
        return self.finite_quotient.presentation.carrier == self.carrier


def reject_carrier(
    carrier: CarrierSnapshot | AbstractSimplicial3,
    finite_quotient: PermutationRepresentationCertificate | None = None,
) -> RejectedCarrier:
    snapshot = (
        carrier if type(carrier) is CarrierSnapshot
        else CarrierSnapshot.from_complex(carrier)
        if type(carrier) is AbstractSimplicial3
        else None
    )
    if snapshot is None:
        raise TypeError("rejection needs an exact carrier snapshot or complex")
    local = snapshot.rebuild().local_certificate()
    if finite_quotient is not None:
        return RejectedCarrier(
            snapshot,
            RejectionReason.NONTRIVIAL_FUNDAMENTAL_GROUP,
            "the displayed finite permutation representation satisfies every raw relator and separates a generator",
            finite_quotient,
        )
    if not local.valid:
        return RejectedCarrier(
            snapshot,
            RejectionReason.INVALID_LOCAL_MANIFOLD,
            "; ".join(local.issues) or "the exact local manifold gate failed",
        )
    components = boundary_surface_components(snapshot.rebuild())
    if (
        local.kind != "3_manifold_with_boundary"
        or len(components) != 1
        or components[0].certificate.kind != "S2"
    ):
        return RejectedCarrier(
            snapshot,
            RejectionReason.NOT_ONE_S2_BOUNDARY,
            "the exact boundary is not one connected combinatorial S2",
        )
    raise ValueError("no replayable local rejection reason was supplied or found")


# ---------------------------------------------------------------------------
# Bounded dovetailed certificate search (explicitly incomplete)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CertificateSearchCoverage:
    exact_finite_budget_termination: bool
    positive_coverage_proved: bool
    negative_coverage_proved: bool
    declaration: str


CERTIFICATE_SEARCH_SCOPE = CertificateSearchCoverage(
    True,
    False,
    False,
    CERTIFICATE_SEARCH_COVERAGE,
)


@dataclass(frozen=True)
class SearchBudget:
    max_history_steps: int = 8
    max_positive_candidates: int = 16
    max_negative_candidates: int = 16
    max_permutation_degree: int = 3
    max_permutation_assignments: int = 10_000
    attempt_simply_connected_route: bool = True

    def __post_init__(self) -> None:
        for name in (
            "max_history_steps",
            "max_positive_candidates",
            "max_negative_candidates",
            "max_permutation_assignments",
        ):
            value = getattr(self, name)
            if type(value) is not int or value < 0:
                raise ValueError(f"{name} must be an exact nonnegative integer")
        if type(self.max_permutation_degree) is not int or self.max_permutation_degree < 1:
            raise ValueError("max_permutation_degree must be an exact positive integer")
        if type(self.attempt_simply_connected_route) is not bool:
            raise TypeError("attempt_simply_connected_route must be a literal Boolean")


class SearchDecision(str, Enum):
    YES = "yes"
    NO = "no"
    UNKNOWN = "unknown"


@dataclass(frozen=True)
class UnknownCertificateSearch:
    """One bounded run; the name stresses that exhaustion stays unknown."""

    carrier: CarrierSnapshot
    budget: SearchBudget
    decision: SearchDecision
    certified: CertifiedBall | None
    rejected: RejectedCarrier | None
    positive_candidates: tuple[CertifiedBall, ...]
    negative_candidates: tuple[PermutationRepresentationCertificate, ...]
    candidates_replayed: int
    permutation_assignments_replayed: int
    reason: str
    coverage: CertificateSearchCoverage = CERTIFICATE_SEARCH_SCOPE

    @property
    def evidence(self) -> CertifiedBall | RejectedCarrier | None:
        return self.certified if self.certified is not None else self.rejected

    def verifies(self) -> bool:
        if (
            type(self.carrier) is not CarrierSnapshot
            or type(self.budget) is not SearchBudget
            or type(self.decision) is not SearchDecision
            or (self.certified is not None and type(self.certified) is not CertifiedBall)
            or (self.rejected is not None and type(self.rejected) is not RejectedCarrier)
            or type(self.positive_candidates) is not tuple
            or any(
                type(item) is not CertifiedBall or not item.verifies()
                for item in self.positive_candidates
            )
            or type(self.negative_candidates) is not tuple
            or any(
                type(item) is not PermutationRepresentationCertificate
                or not item.verifies()
                for item in self.negative_candidates
            )
            or type(self.candidates_replayed) is not int
            or type(self.permutation_assignments_replayed) is not int
            or type(self.reason) is not str
            or self.coverage != CERTIFICATE_SEARCH_SCOPE
            or self.coverage.positive_coverage_proved
            or self.coverage.negative_coverage_proved
        ):
            return False
        if self.decision is SearchDecision.YES:
            if self.certified is None or self.rejected is not None or self.certified.carrier != self.carrier:
                return False
        elif self.decision is SearchDecision.NO:
            if self.rejected is None or self.certified is not None or self.rejected.carrier != self.carrier:
                return False
        elif self.certified is not None or self.rejected is not None:
            return False
        try:
            replayed = _bounded_search(
                self.carrier,
                self.budget,
                self.positive_candidates,
                self.negative_candidates,
                seal=False,
            )
        except (ImportError, TypeError, ValueError):
            return False
        return _same_exact(self, replayed)


def _candidate_within_budget(candidate: CertifiedBall, budget: SearchBudget) -> bool:
    if not candidate.verifies():
        return False
    if type(candidate.proof) is ConstructionHistoryCertificate:
        return len(candidate.proof.steps) <= budget.max_history_steps
    return True


def _enumerate_negative_permutations(
    presentation: Pi1Presentation, budget: SearchBudget
) -> tuple[PermutationRepresentationCertificate | None, int]:
    assignments = 0
    generator_count = presentation.generator_count
    if generator_count == 0 or budget.max_permutation_assignments == 0:
        return None, assignments
    for degree in range(2, budget.max_permutation_degree + 1):
        # Never materialize ``degree!`` merely because the degree bound is
        # large: no run can inspect more permutations than its assignment
        # budget.  The prefix preserves itertools.product's lexicographic
        # first ``max_permutation_assignments`` assignments.
        permutations = tuple(itertools.islice(
            itertools.permutations(range(degree)),
            budget.max_permutation_assignments,
        ))
        for images in itertools.product(permutations, repeat=generator_count):
            if assignments >= budget.max_permutation_assignments:
                return None, assignments
            assignments += 1
            identity = tuple(range(degree))
            separated = next(
                (index + 1 for index, image in enumerate(images) if image != identity),
                0,
            )
            if separated == 0:
                continue
            candidate = PermutationRepresentationCertificate(
                presentation, degree, tuple(images), separated
            )
            if candidate.verifies():
                return candidate, assignments
    return None, assignments


def _bounded_search(
    carrier: CarrierSnapshot,
    budget: SearchBudget,
    positive_candidates: tuple[CertifiedBall, ...],
    negative_candidates: tuple[PermutationRepresentationCertificate, ...],
    *,
    seal: bool,
) -> UnknownCertificateSearch:
    local = carrier.rebuild().local_certificate()
    candidates_replayed = 0
    permutation_assignments = 0
    if not local.valid:
        rejection = reject_carrier(carrier)
        result = UnknownCertificateSearch(
            carrier, budget, SearchDecision.NO, None, rejection,
            positive_candidates, negative_candidates, 0, 0,
            "exact local-manifold obstruction",
        )
    else:
        try:
            components = boundary_surface_components(carrier.rebuild())
        except ValueError:
            components = ()
        if (
            local.kind != "3_manifold_with_boundary"
            or len(components) != 1
            or components[0].certificate.kind != "S2"
        ):
            rejection = reject_carrier(carrier)
            result = UnknownCertificateSearch(
                carrier, budget, SearchDecision.NO, None, rejection,
                positive_candidates, negative_candidates, 0, 0,
                "exact boundary obstruction",
            )
        else:
            result = None
            # Alternate supplied positive and negative transcripts.  These are
            # finite inputs, not assumed complete enumerations.
            positive = positive_candidates[: budget.max_positive_candidates]
            negative = negative_candidates[: budget.max_negative_candidates]
            for index in range(max(len(positive), len(negative))):
                if index < len(positive):
                    candidates_replayed += 1
                    candidate = positive[index]
                    if _candidate_within_budget(candidate, budget) and candidate.carrier == carrier:
                        result = UnknownCertificateSearch(
                            carrier, budget, SearchDecision.YES, candidate, None,
                            positive_candidates, negative_candidates,
                            candidates_replayed, 0,
                            "a supplied locally replayable positive certificate passed",
                        )
                        break
                if index < len(negative):
                    candidates_replayed += 1
                    quotient = negative[index]
                    if quotient.verifies() and quotient.presentation.carrier == carrier:
                        rejection = reject_carrier(carrier, quotient)
                        result = UnknownCertificateSearch(
                            carrier, budget, SearchDecision.NO, None, rejection,
                            positive_candidates, negative_candidates,
                            candidates_replayed, 0,
                            "a supplied finite quotient separated a raw generator",
                        )
                        break
            if result is None and carrier == _STANDARD_TETRAHEDRON:
                history = certify_history(())
                certified = certify_ball(history)
                result = UnknownCertificateSearch(
                    carrier, budget, SearchDecision.YES, certified, None,
                    positive_candidates, negative_candidates,
                    candidates_replayed, 0,
                    "the frozen one-tetrahedron construction history passed",
                )
            if result is None and budget.attempt_simply_connected_route:
                try:
                    presentation = deterministic_presentation(carrier)
                    triviality = trivial_pi1_certificate(presentation)
                    implication = simply_connected_boundary_certificate(carrier, triviality)
                    certified = certify_ball(implication)
                except (ImportError, TypeError, ValueError):
                    certified = None
                if certified is not None:
                    result = UnknownCertificateSearch(
                        carrier, budget, SearchDecision.YES, certified, None,
                        positive_candidates, negative_candidates,
                        candidates_replayed, 0,
                        "direct raw-relator normal-closure and boundary premises passed",
                    )
            if result is None:
                presentation = deterministic_presentation(carrier)
                quotient, permutation_assignments = _enumerate_negative_permutations(
                    presentation, budget
                )
                if quotient is not None:
                    rejection = reject_carrier(carrier, quotient)
                    result = UnknownCertificateSearch(
                        carrier, budget, SearchDecision.NO, None, rejection,
                        positive_candidates, negative_candidates,
                        candidates_replayed, permutation_assignments,
                        "bounded finite-permutation enumeration separated a raw generator",
                    )
            if result is None:
                result = UnknownCertificateSearch(
                    carrier, budget, SearchDecision.UNKNOWN, None, None,
                    positive_candidates, negative_candidates,
                    candidates_replayed, permutation_assignments,
                    "finite budget exhausted; no coverage or negative theorem follows",
                )
    if seal and not result.verifies():
        raise AssertionError("bounded certificate-search transcript failed replay")
    return result


def bounded_search(
    carrier: CarrierSnapshot | AbstractSimplicial3,
    budget: SearchBudget,
    *,
    positive_candidates: Sequence[CertifiedBall] = (),
    negative_candidates: Sequence[PermutationRepresentationCertificate] = (),
) -> UnknownCertificateSearch:
    snapshot = (
        carrier if type(carrier) is CarrierSnapshot
        else CarrierSnapshot.from_complex(carrier)
        if type(carrier) is AbstractSimplicial3
        else None
    )
    if snapshot is None:
        raise TypeError("bounded search needs an exact carrier snapshot or complex")
    if type(budget) is not SearchBudget:
        raise TypeError("bounded search needs one exact SearchBudget")
    positives = tuple(positive_candidates)
    negatives = tuple(negative_candidates)
    if any(type(item) is not CertifiedBall or not item.verifies() for item in positives):
        raise TypeError("positive candidates must be replayable exact CertifiedBall values")
    if any(
        type(item) is not PermutationRepresentationCertificate or not item.verifies()
        for item in negatives
    ):
        raise TypeError("negative candidates must be replayable exact permutation certificates")
    return _bounded_search(snapshot, budget, positives, negatives, seal=True)


dovetailed_certificate_search = bounded_search


__all__ = [
    "POINCARE_MOISE_SCHOENFLIES_BALL_IMPLICATION",
    "SIMPLICIAL_CONE_BALL_THEOREM",
    "PACHNER_SHELLING_BALL_PRESERVATION",
    "INTEGRAL_SMITH_DEPENDENCY",
    "EDGE_TREE_VAN_KAMPEN_PRESENTATION",
    "CERTIFICATE_SEARCH_COVERAGE",
    "CERTIFICATE_SEARCH_TERMINATION",
    "CERTIFICATE_SEARCH_SCOPE",
    "CarrierSnapshot",
    "MacroballSnapshot",
    "VertexCode",
    "MacroballConeCertificate",
    "certify_canonical_cone",
    "macroball_cone_certificate",
    "ConstructionStep",
    "ConstructionState",
    "ConstructionHistoryCertificate",
    "certify_history",
    "replay_construction_history",
    "IntegerMatrixSnapshot",
    "SmithWitness",
    "IntegralChainSnapshot",
    "DegreeHomologyWitness",
    "IntegralHomologyCertificate",
    "integral_homology_certificate",
    "Pi1Presentation",
    "deterministic_presentation",
    "deterministic_pi1_presentation",
    "free_reduce",
    "inverse_word",
    "ConjugateFactor",
    "GeneratorDerivation",
    "TrivialPi1Certificate",
    "trivial_pi1_certificate",
    "PERMUTATION_CONVENTION",
    "evaluate_permutation_word",
    "PermutationRepresentationCertificate",
    "NontrivialPi1Certificate",
    "finite_quotient_certificate",
    "OrientedCappingCertificate",
    "oriented_capping_certificate",
    "SimplyConnectedBoundaryCertificate",
    "simply_connected_boundary_certificate",
    "CertifiedBall",
    "certify_ball",
    "certify_macroball",
    "RecognizedBall",
    "recognize_trusted",
    "recognized_ball_from_work61",
    "RejectionReason",
    "RejectedCarrier",
    "reject_carrier",
    "CertificateSearchCoverage",
    "SearchBudget",
    "SearchDecision",
    "UnknownCertificateSearch",
    "bounded_search",
    "dovetailed_certificate_search",
]
