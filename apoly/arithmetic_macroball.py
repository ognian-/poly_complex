"""Immutable arithmetic macroballs for Audit 4 (Work 80).

This module implements the two-level object frozen in :mod:`audit4_contracts`:
an oriented polygonal semantic sphere ``S`` and its deterministic face-centre
triangulation ``tau(S)``.  Arithmetic is evaluated only on the original
semantic vertices and macrofaces.  Boundary-mesh and interior vertices are
separate inert sorts; the fine-triangle sum is exposed only as the explicitly
named :func:`phi_mesh` diagnostic.

The accepted Work-80 carrier class is deliberately construction-scoped.  A
``Macroball`` must carry the literal canonical cone over ``tau(S)`` together
with matching construction evidence.  No homology screen or recognition
Boolean is promoted to a PL-ball proof here.  Work 81 is responsible for the
larger proof-producing carrier subtype.

There are no independent face weights or visibility switches in this module.
Activity, sign, and monomial degree are all derived from the original atomic
vertex-product semantics.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from enum import Enum
import hashlib
import itertools
import json
from typing import Mapping, Sequence

import sympy as sp


__all__ = [
    "LabelKind",
    "AtomicLabel",
    "SemanticVertex",
    "SemanticFace",
    "SemanticSphere",
    "SemanticBoundaryVertex",
    "BoundaryMeshVertex",
    "InteriorVertex",
    "InertPolicy",
    "MeshPhiDiagnostic",
    "OrientedTriangle",
    "BoundaryTriangulation",
    "OrientedTetrahedron",
    "TriangulatedCarrier",
    "ConeOrigin",
    "CanonicalConeEvidence",
    "Macroball",
    "SignedOccurrence",
    "OccurrenceBag",
    "OrientedCellularIsomorphism",
    "ScratchPair",
    "ReconeDisclosure",
    "ReconeResult",
    "DegreeNShape",
    "Section1AdmissionEvidence",
    "AdmissibleSection1Ball",
    "ARITH_COMPLEX_PACKING_SCOPE",
    "ArithComplexPackingWitness",
    "PackEraseCoverage",
    "PACK_ERASE_COVERAGE",
    "rooted_dart_key",
    "canonical_serialization",
    "canonical_digest",
    "oriented_isomorphic",
    "reverse_orientation",
    "face_star",
    "tau",
    "transport_tau",
    "canonical_carrier",
    "canonical_macroball",
    "semantic_face_product",
    "face_is_active",
    "phi_semantic",
    "phi_mesh",
    "u_occurrences",
    "raw_occurrence_bag",
    "collect_occurrences",
    "U",
    "collect",
    "reindex_semantic_sphere",
    "freshen_disjoint",
    "zero_ports",
    "semantic_zero_port_sum",
    "zero_port_sum",
    "monomial_semantic_sphere",
    "monomial_macroball",
    "canonical_zero_macroball",
    "degree_n_shape",
    "degree_n_macroball",
    "G",
    "admissible_section1_ball",
    "phi_section1",
    "pack",
    "erase",
    "admit_arith_complex",
    "pack_arith_complex",
    "erase_to_arith_complex",
]


# ---------------------------------------------------------------------------
# Exact atomic labels and semantic polygonal spheres
# ---------------------------------------------------------------------------


class LabelKind(str, Enum):
    ZERO = "zero"
    ONE = "one"
    NEG_ONE = "neg-one"
    ATOM = "atom"


@dataclass(frozen=True, order=True)
class AtomicLabel:
    """One frozen semantic label in ``{-1,0,1} union {x_i}``.

    Atom codes are zero based internally and display as ``x_(code+1)``.  A
    label is deliberately not a general SymPy expression: every variable
    occurrence must occupy its own semantic vertex.
    """

    kind: LabelKind
    atom_code: int | None = None

    def __post_init__(self) -> None:
        if type(self.kind) is not LabelKind:
            raise TypeError("label kind must be an exact LabelKind")
        if self.kind is LabelKind.ATOM:
            if type(self.atom_code) is not int or self.atom_code < 0:
                raise ValueError("an atom label needs one exact nonnegative code")
        elif self.atom_code is not None:
            raise ValueError("constant labels cannot carry an atom code")

    @classmethod
    def zero(cls) -> "AtomicLabel":
        return cls(LabelKind.ZERO)

    @classmethod
    def one(cls) -> "AtomicLabel":
        return cls(LabelKind.ONE)

    @classmethod
    def neg_one(cls) -> "AtomicLabel":
        return cls(LabelKind.NEG_ONE)

    @classmethod
    def atom(cls, code: int) -> "AtomicLabel":
        return cls(LabelKind.ATOM, code)

    def token(self) -> tuple[int, int]:
        rank = {
            LabelKind.ZERO: 0,
            LabelKind.ONE: 1,
            LabelKind.NEG_ONE: 2,
            LabelKind.ATOM: 3,
        }[self.kind]
        return (rank, -1 if self.atom_code is None else self.atom_code)

    def polynomial(self) -> sp.Expr:
        if self.kind is LabelKind.ZERO:
            return sp.Integer(0)
        if self.kind is LabelKind.ONE:
            return sp.Integer(1)
        if self.kind is LabelKind.NEG_ONE:
            return sp.Integer(-1)
        if self.atom_code is None:  # closed by the exact constructor invariant
            raise ValueError("an atom label lost its required code")
        return sp.Symbol(f"x_{self.atom_code + 1}", integer=True)


@dataclass(frozen=True, order=True)
class SemanticVertex:
    identifier: int
    label: AtomicLabel

    def __post_init__(self) -> None:
        if type(self.identifier) is not int or self.identifier < 0:
            raise ValueError("semantic vertex identifiers must be exact nonnegative integers")
        if type(self.label) is not AtomicLabel:
            raise TypeError("semantic vertices need exact AtomicLabel decorations")


def _minimal_rotation(values: tuple, key=lambda item: item) -> tuple:
    if not values:
        return ()
    rotations = tuple(
        values[index:] + values[:index] for index in range(len(values))
    )
    return min(rotations, key=lambda cycle: tuple(key(item) for item in cycle))


def _rotation_equal(left: Sequence, right: Sequence) -> bool:
    if len(left) != len(right):
        return False
    if not left:
        return True
    target = tuple(right)
    source = tuple(left)
    return any(
        source[index:] + source[:index] == target
        for index in range(len(source))
    )


@dataclass(frozen=True, order=True)
class SemanticFace:
    """An oriented regular polygon attachment, modulo cyclic rotation only."""

    identifier: int
    cycle: tuple[int, ...]

    def __post_init__(self) -> None:
        if type(self.identifier) is not int or self.identifier < 0:
            raise ValueError("semantic face identifiers must be exact nonnegative integers")
        if type(self.cycle) is not tuple:
            raise TypeError("a semantic attaching cycle must be an immutable tuple")
        if any(type(vertex) is not int or vertex < 0 for vertex in self.cycle):
            raise TypeError("semantic attaching cycles use exact nonnegative integers")
        if len(self.cycle) < 3:
            raise ValueError("a semantic polygon needs at least three vertices")
        if len(set(self.cycle)) != len(self.cycle):
            raise ValueError("a regular polygon attachment cannot repeat a vertex")
        object.__setattr__(self, "cycle", _minimal_rotation(self.cycle))

    @property
    def directed_edges(self) -> tuple[tuple[int, int], ...]:
        return tuple(
            (self.cycle[index], self.cycle[(index + 1) % len(self.cycle)])
            for index in range(len(self.cycle))
        )

    @property
    def undirected_edges(self) -> frozenset[frozenset[int]]:
        return frozenset(frozenset(edge) for edge in self.directed_edges)


def _connected(nodes: set, adjacency: Mapping) -> bool:
    if not nodes:
        return False
    start = next(iter(nodes))
    seen = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in adjacency.get(node, ()):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return seen == nodes


@dataclass(frozen=True)
class SemanticSphere:
    """A finite oriented regular polygonal decomposition of ``S^2``.

    The constructor performs the complete combinatorial checks used by Work
    80: regular attachments, the polyhedral intersection axiom, closed
    oppositely-oriented edge incidence, circular vertex links, connectedness,
    and Euler characteristic two.
    """

    vertices: tuple[SemanticVertex, ...]
    faces: tuple[SemanticFace, ...]
    name: str = ""

    def __post_init__(self) -> None:
        if type(self.vertices) is not tuple or any(
            type(vertex) is not SemanticVertex for vertex in self.vertices
        ):
            raise TypeError("semantic vertices must be a tuple of exact SemanticVertex values")
        if type(self.faces) is not tuple or any(
            type(face) is not SemanticFace for face in self.faces
        ):
            raise TypeError("semantic faces must be a tuple of exact SemanticFace values")
        if type(self.name) is not str:
            raise TypeError("a semantic sphere name must be an immutable string")
        if not self.vertices or not self.faces:
            raise ValueError("a semantic sphere cannot be empty")

        vertices = tuple(sorted(self.vertices, key=lambda item: item.identifier))
        faces = tuple(sorted(self.faces, key=lambda item: item.identifier))
        object.__setattr__(self, "vertices", vertices)
        object.__setattr__(self, "faces", faces)

        vertex_ids = tuple(vertex.identifier for vertex in vertices)
        face_ids = tuple(face.identifier for face in faces)
        if len(vertex_ids) != len(set(vertex_ids)):
            raise ValueError("semantic vertex identifiers must be unique")
        if len(face_ids) != len(set(face_ids)):
            raise ValueError("semantic face identifiers must be unique")
        vertex_set = set(vertex_ids)
        used_vertices = {vertex for face in faces for vertex in face.cycle}
        if used_vertices != vertex_set:
            raise ValueError("every and only declared semantic vertex must occur in a face")

        # Full polygonal-complex intersection check: distinct closed faces
        # meet in the empty set, one vertex, or one complete common edge.
        for index, left in enumerate(faces):
            left_vertices = set(left.cycle)
            for right in faces[index + 1:]:
                common_vertices = left_vertices & set(right.cycle)
                common_edges = left.undirected_edges & right.undirected_edges
                if common_edges:
                    if len(common_edges) != 1:
                        raise ValueError("two semantic faces cannot share multiple edges")
                    endpoints = set(next(iter(common_edges)))
                    if common_vertices != endpoints:
                        raise ValueError(
                            "face closures may not share an edge and an extra vertex"
                        )
                elif len(common_vertices) > 1:
                    raise ValueError(
                        "face closures may not meet in multiple non-edge vertices"
                    )

        directed = Counter(edge for face in faces for edge in face.directed_edges)
        unoriented = Counter(
            frozenset(edge) for face in faces for edge in face.directed_edges
        )
        if any(len(edge) != 2 for edge in unoriented):
            raise ValueError("semantic edges cannot be loops")
        for edge, multiplicity in unoriented.items():
            u, v = tuple(edge)
            if (
                multiplicity != 2
                or directed[(u, v)] != 1
                or directed[(v, u)] != 1
            ):
                raise ValueError(
                    "every semantic edge must occur once in each orientation"
                )

        # Connected dual graph.
        face_for_edge: dict[frozenset[int], list[int]] = defaultdict(list)
        for face in faces:
            for edge in face.undirected_edges:
                face_for_edge[edge].append(face.identifier)
        face_adjacency: dict[int, set[int]] = defaultdict(set)
        for incident_faces in face_for_edge.values():
            if len(incident_faces) != 2:
                raise ValueError("a closed surface edge must have exactly two incident faces")
            left, right = incident_faces
            face_adjacency[left].add(right)
            face_adjacency[right].add(left)
        if not _connected(set(face_ids), face_adjacency):
            raise ValueError("the semantic surface must be connected")

        # Every vertex link is a single combinatorial circle.  Multiplicity is
        # counted explicitly rather than collapsed to a set.
        for vertex in vertex_ids:
            link_edges: list[tuple[int, int]] = []
            for face in faces:
                if vertex not in face.cycle:
                    continue
                position = face.cycle.index(vertex)
                previous = face.cycle[position - 1]
                following = face.cycle[(position + 1) % len(face.cycle)]
                if previous == following:
                    raise ValueError("a regular vertex link cannot contain a loop")
                link_edges.append((previous, following))
            link_nodes = {item for edge in link_edges for item in edge}
            degrees: Counter[int] = Counter()
            adjacency: dict[int, set[int]] = defaultdict(set)
            for left, right in link_edges:
                degrees[left] += 1
                degrees[right] += 1
                adjacency[left].add(right)
                adjacency[right].add(left)
            if (
                not link_nodes
                or any(degrees[node] != 2 for node in link_nodes)
                or not _connected(link_nodes, adjacency)
            ):
                raise ValueError("every semantic vertex link must be one circle")

        edge_count = len(unoriented)
        if len(vertices) - edge_count + len(faces) != 2:
            raise ValueError("a connected oriented semantic surface must have Euler value two")

    @property
    def label_map(self) -> dict[int, AtomicLabel]:
        return {vertex.identifier: vertex.label for vertex in self.vertices}

    @property
    def face_map(self) -> dict[int, SemanticFace]:
        return {face.identifier: face for face in self.faces}

    @property
    def edge_count(self) -> int:
        return len({edge for face in self.faces for edge in face.undirected_edges})

    def canonical_key(self) -> tuple:
        return rooted_dart_key(self)

    def canonical_serialization(self) -> str:
        return canonical_serialization(self)

    def canonical_digest(self) -> str:
        return canonical_digest(self)


# ---------------------------------------------------------------------------
# Exact rooted-dart oriented canonical form
# ---------------------------------------------------------------------------


def _dart_system(sphere: SemanticSphere):
    faces = sphere.faces
    darts = tuple(
        (face_index, position)
        for face_index, face in enumerate(faces)
        for position in range(len(face.cycle))
    )
    next_dart = {
        (face_index, position):
        (face_index, (position + 1) % len(faces[face_index].cycle))
        for face_index, position in darts
    }
    directed = {
        (
            faces[face_index].cycle[position],
            faces[face_index].cycle[(position + 1) % len(faces[face_index].cycle)],
        ): (face_index, position)
        for face_index, position in darts
    }
    twin = {}
    for face_index, position in darts:
        face = faces[face_index]
        u = face.cycle[position]
        v = face.cycle[(position + 1) % len(face.cycle)]
        twin[(face_index, position)] = directed[(v, u)]
    return darts, next_dart, twin


def rooted_dart_key(sphere: SemanticSphere) -> tuple:
    """Complete oriented cellular-isomorphism key for a semantic sphere.

    A root dart determines a canonical breadth-first numbering using the two
    structure maps ``next-around-face`` and ``opposite-across-edge``.  We
    serialize those maps and the label at every dart tail, then minimize over
    all roots.  This is exact for connected oriented maps and never quotients
    by reversal.
    """

    if type(sphere) is not SemanticSphere:
        raise TypeError("rooted_dart_key requires an exact SemanticSphere")
    darts, next_dart, twin = _dart_system(sphere)
    labels = sphere.label_map
    best = None
    for root in darts:
        order = [root]
        number = {root: 0}
        cursor = 0
        while cursor < len(order):
            dart = order[cursor]
            cursor += 1
            for neighbor in (next_dart[dart], twin[dart]):
                if neighbor not in number:
                    number[neighbor] = len(order)
                    order.append(neighbor)
        if len(order) != len(darts):
            raise AssertionError("connected semantic map had an unreachable dart")
        records = []
        for dart in order:
            face_index, position = dart
            tail = sphere.faces[face_index].cycle[position]
            records.append(
                (labels[tail].token(), number[next_dart[dart]], number[twin[dart]])
            )
        candidate = tuple(records)
        if best is None or candidate < best:
            best = candidate
    if best is None:
        raise AssertionError("a nonempty semantic sphere had no rooted dart")
    return ("oriented-map-v1", best)


def canonical_serialization(value: SemanticSphere | "Macroball") -> str:
    if type(value) is SemanticSphere:
        key = value.canonical_key()
    elif type(value) is Macroball:
        key = value.canonical_key()
    else:
        raise TypeError("canonical serialization requires a SemanticSphere or Macroball")
    return json.dumps(key, separators=(",", ":"), ensure_ascii=True)


def canonical_digest(value: SemanticSphere | "Macroball") -> str:
    return hashlib.sha256(canonical_serialization(value).encode("ascii")).hexdigest()


def oriented_isomorphic(
    left: SemanticSphere | "Macroball",
    right: SemanticSphere | "Macroball",
) -> bool:
    if type(left) is SemanticSphere and type(right) is SemanticSphere:
        return left.canonical_key() == right.canonical_key()
    if type(left) is Macroball and type(right) is Macroball:
        return left.canonical_key() == right.canonical_key()
    raise TypeError("oriented isomorphism compares two values of the same exact sort")


@dataclass(frozen=True)
class OrientedCellularIsomorphism:
    """An explicit label-preserving, orientation-preserving semantic map."""

    vertex_map: tuple[tuple[int, int], ...]
    face_map: tuple[tuple[int, int], ...]

    def __post_init__(self) -> None:
        for name, mapping in (("vertex", self.vertex_map), ("face", self.face_map)):
            if type(mapping) is not tuple or any(
                type(pair) is not tuple
                or len(pair) != 2
                or type(pair[0]) is not int
                or type(pair[1]) is not int
                or pair[0] < 0
                or pair[1] < 0
                for pair in mapping
            ):
                raise TypeError(f"{name} map must be an immutable tuple of exact id pairs")
            if len({pair[0] for pair in mapping}) != len(mapping):
                raise ValueError(f"{name} map source identifiers must be unique")
            if len({pair[1] for pair in mapping}) != len(mapping):
                raise ValueError(f"{name} map target identifiers must be unique")

    def verifies(self, source: SemanticSphere, target: SemanticSphere) -> bool:
        if type(source) is not SemanticSphere or type(target) is not SemanticSphere:
            return False
        vertices = dict(self.vertex_map)
        faces = dict(self.face_map)
        source_vertices = source.label_map
        target_vertices = target.label_map
        source_faces = source.face_map
        target_faces = target.face_map
        if (
            set(vertices) != set(source_vertices)
            or set(vertices.values()) != set(target_vertices)
            or set(faces) != set(source_faces)
            or set(faces.values()) != set(target_faces)
        ):
            return False
        if any(
            source_vertices[old] != target_vertices[new]
            for old, new in vertices.items()
        ):
            return False
        for old_face, new_face in faces.items():
            mapped_cycle = tuple(vertices[item] for item in source_faces[old_face].cycle)
            if not _rotation_equal(mapped_cycle, target_faces[new_face].cycle):
                return False
        return True


def reverse_orientation(sphere: SemanticSphere, name: str | None = None) -> SemanticSphere:
    if type(sphere) is not SemanticSphere:
        raise TypeError("orientation reversal requires an exact SemanticSphere")
    if name is not None and type(name) is not str:
        raise TypeError("an optional reversed name must be a string")
    return SemanticSphere(
        sphere.vertices,
        tuple(
            SemanticFace(face.identifier, tuple(reversed(face.cycle)))
            for face in sphere.faces
        ),
        sphere.name if name is None else name,
    )


# ---------------------------------------------------------------------------
# Tagged mesh sorts, tau(S), and the construction-scoped carrier
# ---------------------------------------------------------------------------


class InertPolicy(str, Enum):
    INERT_ONE = "inert-one-diagnostic-only"


@dataclass(frozen=True)
class MeshPhiDiagnostic:
    """Typed codomain of the fine-triangle diagnostic.

    It intentionally implements no arithmetic coercions.  A caller must
    explicitly project ``.value`` to inspect the diagnostic polynomial, so it
    cannot be passed accidentally where semantic ``Phi`` is expected.
    """

    value: sp.Expr
    policy: InertPolicy = InertPolicy.INERT_ONE

    def __post_init__(self) -> None:
        if not isinstance(self.value, sp.Expr):
            raise TypeError("a mesh diagnostic value must be an exact SymPy expression")
        if type(self.policy) is not InertPolicy or self.policy is not InertPolicy.INERT_ONE:
            raise ValueError("mesh diagnostics use only the declared inert-one policy")
        object.__setattr__(self, "value", sp.expand(self.value))


@dataclass(frozen=True, order=True)
class SemanticBoundaryVertex:
    semantic_identifier: int

    def __post_init__(self) -> None:
        if type(self.semantic_identifier) is not int or self.semantic_identifier < 0:
            raise ValueError("semantic boundary references need exact nonnegative ids")


@dataclass(frozen=True, order=True)
class BoundaryMeshVertex:
    owner_face: int
    policy: InertPolicy = InertPolicy.INERT_ONE

    def __post_init__(self) -> None:
        if type(self.owner_face) is not int or self.owner_face < 0:
            raise ValueError("a boundary mesh centre needs one exact owner face")
        if type(self.policy) is not InertPolicy or self.policy is not InertPolicy.INERT_ONE:
            raise ValueError("boundary mesh vertices use the sole declared inert policy")


@dataclass(frozen=True, order=True)
class InteriorVertex:
    identifier: int
    policy: InertPolicy = InertPolicy.INERT_ONE

    def __post_init__(self) -> None:
        if type(self.identifier) is not int or self.identifier < 0:
            raise ValueError("interior vertex identifiers must be exact nonnegative integers")
        if type(self.policy) is not InertPolicy or self.policy is not InertPolicy.INERT_ONE:
            raise ValueError("interior vertices use the sole declared inert policy")


BoundaryVertex = SemanticBoundaryVertex | BoundaryMeshVertex
CarrierVertex = SemanticBoundaryVertex | BoundaryMeshVertex | InteriorVertex


def _boundary_vertex_key(vertex: BoundaryVertex) -> tuple[int, int]:
    if type(vertex) is SemanticBoundaryVertex:
        return (0, vertex.semantic_identifier)
    if type(vertex) is BoundaryMeshVertex:
        return (1, vertex.owner_face)
    raise TypeError("not a boundary vertex")


def _carrier_vertex_key(vertex: CarrierVertex) -> tuple[int, int]:
    if type(vertex) is SemanticBoundaryVertex:
        return (0, vertex.semantic_identifier)
    if type(vertex) is BoundaryMeshVertex:
        return (1, vertex.owner_face)
    if type(vertex) is InteriorVertex:
        return (2, vertex.identifier)
    raise TypeError("not a carrier vertex")


@dataclass(frozen=True, order=True)
class OrientedTriangle:
    vertices: tuple[BoundaryVertex, BoundaryVertex, BoundaryVertex]

    def __post_init__(self) -> None:
        if type(self.vertices) is not tuple or len(self.vertices) != 3:
            raise TypeError("an oriented triangle needs one immutable vertex triple")
        if any(
            type(vertex) not in (SemanticBoundaryVertex, BoundaryMeshVertex)
            for vertex in self.vertices
        ):
            raise TypeError("boundary triangles use only tagged boundary vertex sorts")
        if len(set(self.vertices)) != 3:
            raise ValueError("an oriented triangle needs three distinct vertices")
        object.__setattr__(
            self,
            "vertices",
            _minimal_rotation(self.vertices, key=_boundary_vertex_key),
        )

    @property
    def support(self) -> frozenset[BoundaryVertex]:
        return frozenset(self.vertices)


@dataclass(frozen=True)
class BoundaryTriangulation:
    vertices: tuple[BoundaryVertex, ...]
    triangles: tuple[OrientedTriangle, ...]

    def __post_init__(self) -> None:
        if type(self.vertices) is not tuple or any(
            type(vertex) not in (SemanticBoundaryVertex, BoundaryMeshVertex)
            for vertex in self.vertices
        ):
            raise TypeError("boundary vertices must be an immutable tuple of tagged values")
        if type(self.triangles) is not tuple or any(
            type(triangle) is not OrientedTriangle for triangle in self.triangles
        ):
            raise TypeError("boundary triangles must be an immutable exact tuple")
        vertices = tuple(sorted(self.vertices, key=_boundary_vertex_key))
        triangles = tuple(
            sorted(
                self.triangles,
                key=lambda triangle: tuple(
                    _boundary_vertex_key(vertex) for vertex in triangle.vertices
                ),
            )
        )
        object.__setattr__(self, "vertices", vertices)
        object.__setattr__(self, "triangles", triangles)
        if len(vertices) != len(set(vertices)):
            raise ValueError("boundary vertex declarations must be unique")
        vertex_set = set(vertices)
        if any(set(triangle.vertices) - vertex_set for triangle in triangles):
            raise ValueError("a boundary triangle mentions an undeclared vertex")
        if {vertex for triangle in triangles for vertex in triangle.vertices} != vertex_set:
            raise ValueError("every declared boundary vertex must occur in a triangle")
        supports = tuple(triangle.support for triangle in triangles)
        if len(supports) != len(set(supports)):
            raise ValueError("a boundary triangulation cannot repeat a triangle support")

    def oriented_chain(self) -> Counter[tuple[CarrierVertex, ...]]:
        chain: Counter[tuple[CarrierVertex, ...]] = Counter()
        for triangle in self.triangles:
            support, sign = _simplex_support_sign(
                tuple(triangle.vertices), _carrier_vertex_key
            )
            chain[support] += sign
        return Counter({support: value for support, value in chain.items() if value})


def face_star(sphere: SemanticSphere, face_identifier: int) -> tuple[OrientedTriangle, ...]:
    if type(sphere) is not SemanticSphere:
        raise TypeError("face_star requires an exact SemanticSphere")
    if type(face_identifier) is not int:
        raise TypeError("a face identifier must be an exact integer")
    try:
        face = sphere.face_map[face_identifier]
    except KeyError as exc:
        raise ValueError("the requested semantic face does not exist") from exc
    centre = BoundaryMeshVertex(face.identifier)
    return tuple(
        OrientedTriangle((
            SemanticBoundaryVertex(face.cycle[index]),
            SemanticBoundaryVertex(face.cycle[(index + 1) % len(face.cycle)]),
            centre,
        ))
        for index in range(len(face.cycle))
    )


def tau(sphere: SemanticSphere) -> BoundaryTriangulation:
    """The local, equivariant face-centre star triangulation ``tau(S)``."""

    if type(sphere) is not SemanticSphere:
        raise TypeError("tau requires an exact SemanticSphere")
    vertices: tuple[BoundaryVertex, ...] = (
        tuple(SemanticBoundaryVertex(vertex.identifier) for vertex in sphere.vertices)
        + tuple(BoundaryMeshVertex(face.identifier) for face in sphere.faces)
    )
    triangles = tuple(
        triangle
        for face in sphere.faces
        for triangle in face_star(sphere, face.identifier)
    )
    return BoundaryTriangulation(vertices, triangles)


def transport_tau(
    source: SemanticSphere,
    target: SemanticSphere,
    isomorphism: OrientedCellularIsomorphism,
) -> BoundaryTriangulation:
    """Transport ``tau(source)`` along an explicit oriented cell isomorphism."""

    if type(isomorphism) is not OrientedCellularIsomorphism:
        raise TypeError("tau transport needs an explicit oriented isomorphism")
    if not isomorphism.verifies(source, target):
        raise ValueError("the supplied map is not an oriented cellular isomorphism")
    vertex_map = dict(isomorphism.vertex_map)
    face_map = dict(isomorphism.face_map)

    def transport(vertex: BoundaryVertex) -> BoundaryVertex:
        if type(vertex) is SemanticBoundaryVertex:
            return SemanticBoundaryVertex(vertex_map[vertex.semantic_identifier])
        if type(vertex) is BoundaryMeshVertex:
            return BoundaryMeshVertex(face_map[vertex.owner_face])
        raise TypeError("tau contains an impossible boundary vertex sort")

    source_tau = tau(source)
    return BoundaryTriangulation(
        tuple(transport(vertex) for vertex in source_tau.vertices),
        tuple(
            OrientedTriangle(tuple(transport(vertex) for vertex in triangle.vertices))
            for triangle in source_tau.triangles
        ),
    )


def _permutation_sign(indices: Sequence[int]) -> int:
    inversions = sum(
        1
        for left in range(len(indices))
        for right in range(left + 1, len(indices))
        if indices[left] > indices[right]
    )
    return -1 if inversions % 2 else 1


def _simplex_support_sign(vertices: tuple, key) -> tuple[tuple, int]:
    support = tuple(sorted(vertices, key=key))
    positions = {vertex: index for index, vertex in enumerate(support)}
    indices = tuple(positions[vertex] for vertex in vertices)
    return support, _permutation_sign(indices)


_EVEN_FOUR_PERMUTATIONS = tuple(
    permutation
    for permutation in itertools.permutations(range(4))
    if _permutation_sign(permutation) == 1
)


@dataclass(frozen=True, order=True)
class OrientedTetrahedron:
    vertices: tuple[CarrierVertex, CarrierVertex, CarrierVertex, CarrierVertex]

    def __post_init__(self) -> None:
        if type(self.vertices) is not tuple or len(self.vertices) != 4:
            raise TypeError("an oriented tetrahedron needs one immutable vertex quadruple")
        if any(
            type(vertex) not in (
                SemanticBoundaryVertex,
                BoundaryMeshVertex,
                InteriorVertex,
            )
            for vertex in self.vertices
        ):
            raise TypeError("tetrahedra use only the three declared vertex sorts")
        if len(set(self.vertices)) != 4:
            raise ValueError("a tetrahedron needs four distinct vertices")
        candidates = tuple(
            tuple(self.vertices[index] for index in permutation)
            for permutation in _EVEN_FOUR_PERMUTATIONS
        )
        object.__setattr__(
            self,
            "vertices",
            min(candidates, key=lambda item: tuple(_carrier_vertex_key(v) for v in item)),
        )

    @property
    def support(self) -> frozenset[CarrierVertex]:
        return frozenset(self.vertices)


@dataclass(frozen=True)
class TriangulatedCarrier:
    """Strict finite oriented tetrahedral carrier data.

    This structure validates incidence and the oriented boundary chain.  It is
    not, by itself, a PL-ball recognizer; admission as a :class:`Macroball`
    additionally requires exact canonical-cone construction evidence.
    """

    boundary_vertices: tuple[BoundaryVertex, ...]
    interior_vertices: tuple[InteriorVertex, ...]
    tetrahedra: tuple[OrientedTetrahedron, ...]

    def __post_init__(self) -> None:
        if type(self.boundary_vertices) is not tuple or any(
            type(vertex) not in (SemanticBoundaryVertex, BoundaryMeshVertex)
            for vertex in self.boundary_vertices
        ):
            raise TypeError("carrier boundary vertices need one exact immutable tuple")
        if type(self.interior_vertices) is not tuple or any(
            type(vertex) is not InteriorVertex for vertex in self.interior_vertices
        ):
            raise TypeError("carrier interior vertices need one exact immutable tuple")
        if type(self.tetrahedra) is not tuple or any(
            type(tetrahedron) is not OrientedTetrahedron
            for tetrahedron in self.tetrahedra
        ):
            raise TypeError("carrier tetrahedra need one exact immutable tuple")
        if not self.tetrahedra:
            raise ValueError("an accepted carrier cannot be empty")

        boundary_vertices = tuple(sorted(self.boundary_vertices, key=_boundary_vertex_key))
        interior_vertices = tuple(
            sorted(self.interior_vertices, key=lambda item: item.identifier)
        )
        tetrahedra = tuple(
            sorted(
                self.tetrahedra,
                key=lambda tet: tuple(_carrier_vertex_key(vertex) for vertex in tet.vertices),
            )
        )
        object.__setattr__(self, "boundary_vertices", boundary_vertices)
        object.__setattr__(self, "interior_vertices", interior_vertices)
        object.__setattr__(self, "tetrahedra", tetrahedra)

        all_vertices: tuple[CarrierVertex, ...] = boundary_vertices + interior_vertices
        if len(all_vertices) != len(set(all_vertices)):
            raise ValueError("carrier vertex declarations must be unique")
        declared = set(all_vertices)
        used = {vertex for tetrahedron in tetrahedra for vertex in tetrahedron.vertices}
        if used != declared:
            raise ValueError("every and only declared carrier vertex must occur in a tetrahedron")
        supports = tuple(tetrahedron.support for tetrahedron in tetrahedra)
        if len(supports) != len(set(supports)):
            raise ValueError("a carrier cannot repeat a tetrahedron support")

        triangle_incidence: Counter[tuple[CarrierVertex, ...]] = Counter()
        boundary_chain: Counter[tuple[CarrierVertex, ...]] = Counter()
        for tetrahedron in tetrahedra:
            vertices = tetrahedron.vertices
            for index in range(4):
                face = vertices[:index] + vertices[index + 1:]
                support, orientation = _simplex_support_sign(face, _carrier_vertex_key)
                triangle_incidence[support] += 1
                boundary_chain[support] += (-1 if index % 2 else 1) * orientation
        if any(count not in (1, 2) for count in triangle_incidence.values()):
            raise ValueError("each carrier triangle must meet one or two tetrahedra")
        for support, count in triangle_incidence.items():
            coefficient = boundary_chain[support]
            if (count == 1 and abs(coefficient) != 1) or (count == 2 and coefficient != 0):
                raise ValueError("oriented tetrahedra do not cancel on internal triangles")

        boundary_supports = {
            support for support, coefficient in boundary_chain.items() if coefficient
        }
        actual_boundary_vertices = {
            vertex for support in boundary_supports for vertex in support
        }
        if actual_boundary_vertices != set(boundary_vertices):
            raise ValueError("declared boundary vertices must equal the chain boundary")
        if any(type(vertex) is InteriorVertex for vertex in actual_boundary_vertices):
            raise ValueError("an interior vertex cannot leak onto the carrier boundary")

        # Strong connectedness check on the tetrahedron dual graph.
        support_to_tets: dict[tuple[CarrierVertex, ...], list[int]] = defaultdict(list)
        for tet_index, tetrahedron in enumerate(tetrahedra):
            for index in range(4):
                face = tetrahedron.vertices[:index] + tetrahedron.vertices[index + 1:]
                support, _ = _simplex_support_sign(face, _carrier_vertex_key)
                support_to_tets[support].append(tet_index)
        adjacency: dict[int, set[int]] = defaultdict(set)
        for incident in support_to_tets.values():
            if len(incident) == 2:
                left, right = incident
                adjacency[left].add(right)
                adjacency[right].add(left)
        if not _connected(set(range(len(tetrahedra))), adjacency):
            raise ValueError("the tetrahedral carrier must be strongly connected")

    def oriented_boundary_chain(self) -> Counter[tuple[CarrierVertex, ...]]:
        chain: Counter[tuple[CarrierVertex, ...]] = Counter()
        for tetrahedron in self.tetrahedra:
            for index in range(4):
                face = tetrahedron.vertices[:index] + tetrahedron.vertices[index + 1:]
                support, orientation = _simplex_support_sign(face, _carrier_vertex_key)
                chain[support] += (-1 if index % 2 else 1) * orientation
        return Counter({support: coefficient for support, coefficient in chain.items() if coefficient})


class ConeOrigin(str, Enum):
    DIRECT = "direct-canonical-cone"
    OCCURRENCE_SECTION = "occurrence-section-recone"
    ZERO_PORT_SUM = "zero-port-sum-recone"
    SECTION1_PACK = "section1-pack-recone"


@dataclass(frozen=True)
class CanonicalConeEvidence:
    semantic_digest: str
    origin: ConeOrigin
    algorithm: str = "tau-face-centre-star/cone-v1"

    def __post_init__(self) -> None:
        if (
            type(self.semantic_digest) is not str
            or len(self.semantic_digest) != 64
            or any(character not in "0123456789abcdef" for character in self.semantic_digest)
        ):
            raise ValueError("canonical-cone evidence needs one lowercase SHA-256 digest")
        if type(self.origin) is not ConeOrigin:
            raise TypeError("canonical-cone origin must remain explicitly typed")
        if self.algorithm != "tau-face-centre-star/cone-v1":
            raise ValueError("unknown canonical-cone construction algorithm")


def canonical_carrier(sphere: SemanticSphere) -> TriangulatedCarrier:
    if type(sphere) is not SemanticSphere:
        raise TypeError("canonical_carrier requires an exact SemanticSphere")
    boundary = tau(sphere)
    apex = InteriorVertex(0)
    tetrahedra = tuple(
        OrientedTetrahedron((apex,) + triangle.vertices)
        for triangle in boundary.triangles
    )
    return TriangulatedCarrier(boundary.vertices, (apex,), tetrahedra)


@dataclass(frozen=True)
class Macroball:
    semantic: SemanticSphere
    carrier: TriangulatedCarrier
    evidence: CanonicalConeEvidence

    def __post_init__(self) -> None:
        if type(self.semantic) is not SemanticSphere:
            raise TypeError("a macroball needs one exact SemanticSphere")
        if type(self.carrier) is not TriangulatedCarrier:
            raise TypeError("a macroball needs one exact TriangulatedCarrier")
        if type(self.evidence) is not CanonicalConeEvidence:
            raise TypeError("a macroball needs explicit canonical-cone construction evidence")
        if self.evidence.semantic_digest != self.semantic.canonical_digest():
            raise ValueError("carrier evidence names a different semantic sphere")
        expected_boundary = tau(self.semantic).oriented_chain()
        if self.carrier.oriented_boundary_chain() != expected_boundary:
            raise ValueError("carrier boundary is not literally the oriented tau(S) chain")
        # Work 80 accepts only a replayable constructor image.  This equality
        # is intentionally stronger than a recognition or homology screen.
        if self.carrier != canonical_carrier(self.semantic):
            raise ValueError("Work-80 macroballs admit only the literal canonical cone")

    def canonical_key(self) -> tuple:
        # The carrier is a deterministic function of S, while evidence origin
        # records provenance rather than mathematical structure.
        boundary = tau(self.semantic)
        return (
            "arithmetic-macroball-v1",
            self.semantic.canonical_key(),
            len(boundary.vertices),
            len(boundary.triangles),
            len(self.carrier.interior_vertices),
            len(self.carrier.tetrahedra),
        )

    def canonical_serialization(self) -> str:
        return canonical_serialization(self)

    def canonical_digest(self) -> str:
        return canonical_digest(self)


def canonical_macroball(
    sphere: SemanticSphere,
    origin: ConeOrigin = ConeOrigin.DIRECT,
) -> Macroball:
    if type(sphere) is not SemanticSphere:
        raise TypeError("canonical_macroball requires an exact SemanticSphere")
    if type(origin) is not ConeOrigin:
        raise TypeError("canonical macroball origin must be a ConeOrigin")
    return Macroball(
        sphere,
        canonical_carrier(sphere),
        CanonicalConeEvidence(sphere.canonical_digest(), origin),
    )


# ---------------------------------------------------------------------------
# Original vertex-product Phi, raw occurrences, and the section G
# ---------------------------------------------------------------------------


@dataclass(frozen=True, order=True)
class SignedOccurrence:
    """One uncancelled signed monomial occurrence."""

    sign: int
    atoms: tuple[int, ...] = ()

    def __post_init__(self) -> None:
        if type(self.sign) is not int or self.sign not in (-1, 1):
            raise ValueError("an occurrence sign must be the exact integer -1 or 1")
        if type(self.atoms) is not tuple or any(
            type(atom) is not int or atom < 0 for atom in self.atoms
        ):
            raise TypeError("occurrence atoms must be an immutable tuple of exact codes")
        object.__setattr__(self, "atoms", tuple(sorted(self.atoms)))

    @property
    def degree(self) -> int:
        return len(self.atoms)

    def polynomial(self) -> sp.Expr:
        product: sp.Expr = sp.Integer(self.sign)
        for atom in self.atoms:
            product *= AtomicLabel.atom(atom).polynomial()
        return sp.expand(product)


@dataclass(frozen=True)
class OccurrenceBag:
    """Canonical multiset presentation; duplicates and opposite signs survive."""

    occurrences: tuple[SignedOccurrence, ...]

    def __post_init__(self) -> None:
        if type(self.occurrences) is not tuple or any(
            type(occurrence) is not SignedOccurrence
            for occurrence in self.occurrences
        ):
            raise TypeError("an occurrence bag needs an exact immutable tuple")
        object.__setattr__(self, "occurrences", tuple(sorted(self.occurrences)))

    def __len__(self) -> int:
        return len(self.occurrences)


def _semantic_of(value) -> SemanticSphere:
    if type(value) is SemanticSphere:
        return value
    if type(value) is Macroball:
        return value.semantic
    if type(value) is AdmissibleSection1Ball:
        return value.semantic
    raise TypeError("semantic evaluation requires a declared semantic object")


def semantic_face_product(sphere: SemanticSphere, face_identifier: int) -> sp.Expr:
    """Original product of the semantic labels on one macroface."""

    if type(sphere) is not SemanticSphere:
        raise TypeError("semantic_face_product requires an exact SemanticSphere")
    if type(face_identifier) is not int:
        raise TypeError("a semantic face identifier must be an exact integer")
    try:
        face = sphere.face_map[face_identifier]
    except KeyError as exc:
        raise ValueError("the requested semantic face does not exist") from exc
    labels = sphere.label_map
    product: sp.Expr = sp.Integer(1)
    for vertex in face.cycle:
        product *= labels[vertex].polynomial()
    return sp.expand(product)


def face_is_active(sphere: SemanticSphere, face_identifier: int) -> bool:
    """Syntactic activity: precisely absence of an original semantic zero."""

    if type(sphere) is not SemanticSphere:
        raise TypeError("face_is_active requires an exact SemanticSphere")
    if type(face_identifier) is not int:
        raise TypeError("a semantic face identifier must be an exact integer")
    try:
        face = sphere.face_map[face_identifier]
    except KeyError as exc:
        raise ValueError("the requested semantic face does not exist") from exc
    labels = sphere.label_map
    return all(labels[vertex].kind is not LabelKind.ZERO for vertex in face.cycle)


def phi_semantic(value: SemanticSphere | Macroball | "AdmissibleSection1Ball") -> sp.Expr:
    """Original macroface sum; geometric orientation contributes no sign."""

    sphere = _semantic_of(value)
    return sp.expand(sum(
        (semantic_face_product(sphere, face.identifier) for face in sphere.faces),
        sp.Integer(0),
    ))


def phi_mesh(macroball: Macroball) -> MeshPhiDiagnostic:
    """Named fine-mesh diagnostic; never the semantic macroface evaluator."""

    if type(macroball) is not Macroball:
        raise TypeError("phi_mesh is defined only on an exact Macroball")
    labels = macroball.semantic.label_map
    total: sp.Expr = sp.Integer(0)
    for triangle in tau(macroball.semantic).triangles:
        product: sp.Expr = sp.Integer(1)
        for vertex in triangle.vertices:
            if type(vertex) is SemanticBoundaryVertex:
                product *= labels[vertex.semantic_identifier].polynomial()
            elif type(vertex) is BoundaryMeshVertex:
                # The sole declared mesh diagnostic policy.  This factor is
                # absent, rather than equal to one, in phi_semantic.
                product *= sp.Integer(1)
            else:  # pragma: no cover - closed by OrientedTriangle
                raise TypeError("impossible boundary vertex sort")
        total += product
    return MeshPhiDiagnostic(sp.expand(total))


def u_occurrences(value: SemanticSphere | Macroball | "AdmissibleSection1Ball") -> tuple[SignedOccurrence, ...]:
    """Forget geometry while retaining every signed nonzero face occurrence.

    Sign comes only from the parity of semantic ``-1`` labels.  Reversing the
    geometric orientation cannot change it.
    """

    sphere = _semantic_of(value)
    labels = sphere.label_map
    out: list[SignedOccurrence] = []
    for face in sphere.faces:
        face_labels = tuple(labels[vertex] for vertex in face.cycle)
        if not face_is_active(sphere, face.identifier):
            continue
        sign = -1 if sum(
            label.kind is LabelKind.NEG_ONE for label in face_labels
        ) % 2 else 1
        atoms = tuple(
            label.atom_code
            for label in face_labels
            if label.kind is LabelKind.ATOM
        )
        if any(atom is None for atom in atoms):  # pragma: no cover - closed enum
            raise AssertionError("atom label lacked its code")
        out.append(SignedOccurrence(sign, tuple(int(atom) for atom in atoms)))
    return tuple(out)


def raw_occurrence_bag(
    occurrences: tuple[SignedOccurrence, ...] | OccurrenceBag,
) -> OccurrenceBag:
    if type(occurrences) is OccurrenceBag:
        return occurrences
    if type(occurrences) is not tuple:
        raise TypeError("raw occurrences must be supplied as an immutable tuple")
    return OccurrenceBag(occurrences)


def collect_occurrences(
    occurrences: tuple[SignedOccurrence, ...] | OccurrenceBag,
) -> sp.Expr:
    bag = raw_occurrence_bag(occurrences)
    return sp.expand(sum(
        (occurrence.polynomial() for occurrence in bag.occurrences),
        sp.Integer(0),
    ))


U = u_occurrences
collect = collect_occurrences


# ---------------------------------------------------------------------------
# Disjoint scratch data and semantic zero-port connected sums
# ---------------------------------------------------------------------------


def reindex_semantic_sphere(
    sphere: SemanticSphere,
    vertex_map: tuple[tuple[int, int], ...],
    face_map: tuple[tuple[int, int], ...],
    name: str | None = None,
) -> SemanticSphere:
    if type(sphere) is not SemanticSphere:
        raise TypeError("reindexing requires an exact SemanticSphere")
    isomorphism_shape = OrientedCellularIsomorphism(vertex_map, face_map)
    vertices = dict(isomorphism_shape.vertex_map)
    faces = dict(isomorphism_shape.face_map)
    if set(vertices) != set(sphere.label_map) or set(faces) != set(sphere.face_map):
        raise ValueError("reindexing maps must cover every source cell exactly")
    if name is not None and type(name) is not str:
        raise TypeError("an optional reindexed name must be a string")
    return SemanticSphere(
        tuple(
            SemanticVertex(vertices[vertex.identifier], vertex.label)
            for vertex in sphere.vertices
        ),
        tuple(
            SemanticFace(
                faces[face.identifier],
                tuple(vertices[vertex] for vertex in face.cycle),
            )
            for face in sphere.faces
        ),
        sphere.name if name is None else name,
    )


@dataclass(frozen=True)
class ScratchPair:
    source_left: SemanticSphere
    source_right: SemanticSphere
    left: SemanticSphere
    right: SemanticSphere
    left_vertex_map: tuple[tuple[int, int], ...]
    right_vertex_map: tuple[tuple[int, int], ...]
    left_face_map: tuple[tuple[int, int], ...]
    right_face_map: tuple[tuple[int, int], ...]

    def __post_init__(self) -> None:
        if (
            type(self.source_left) is not SemanticSphere
            or type(self.source_right) is not SemanticSphere
            or type(self.left) is not SemanticSphere
            or type(self.right) is not SemanticSphere
        ):
            raise TypeError("scratch sources and outputs must be exact semantic spheres")
        maps = (
            ("left vertex", self.left_vertex_map,
             set(self.source_left.label_map), set(self.left.label_map)),
            ("right vertex", self.right_vertex_map,
             set(self.source_right.label_map), set(self.right.label_map)),
            ("left face", self.left_face_map,
             set(self.source_left.face_map), set(self.left.face_map)),
            ("right face", self.right_face_map,
             set(self.source_right.face_map), set(self.right.face_map)),
        )
        for name, mapping, expected_domain, expected_image in maps:
            if type(mapping) is not tuple or any(
                type(pair) is not tuple
                or len(pair) != 2
                or type(pair[0]) is not int
                or type(pair[1]) is not int
                or pair[0] < 0
                or pair[1] < 0
                for pair in mapping
            ):
                raise TypeError(f"{name} scratch map must be an exact tuple of int pairs")
            domain = tuple(pair[0] for pair in mapping)
            image = tuple(pair[1] for pair in mapping)
            if len(domain) != len(set(domain)) or len(image) != len(set(image)):
                raise ValueError(f"{name} scratch map must be injective")
            if set(domain) != expected_domain or set(image) != expected_image:
                raise ValueError(f"{name} scratch map must be a covering bijection")

        if any(old != new for old, new in self.left_vertex_map) or any(
            old != new for old, new in self.left_face_map
        ):
            raise ValueError("the unchanged left scratch inclusion must be literal identity")
        if set(self.left.label_map) & set(self.right.label_map):
            raise ValueError("scratch semantic vertex namespaces must be disjoint")
        if set(self.left.face_map) & set(self.right.face_map):
            raise ValueError("scratch semantic face namespaces must be disjoint")
        vertex_shifts = {new - old for old, new in self.right_vertex_map}
        face_shifts = {new - old for old, new in self.right_face_map}
        if vertex_shifts != {max(self.source_left.label_map) + 1}:
            raise ValueError("the right vertex namespace must use the canonical shift")
        if face_shifts != {max(self.source_left.face_map) + 1}:
            raise ValueError("the right face namespace must use the canonical shift")
        if self.left != reindex_semantic_sphere(
            self.source_left, self.left_vertex_map, self.left_face_map
        ):
            raise ValueError("left scratch output does not replay from its two maps")
        if self.right != reindex_semantic_sphere(
            self.source_right, self.right_vertex_map, self.right_face_map
        ):
            raise ValueError("right scratch output does not replay from its two maps")


def freshen_disjoint(left: SemanticSphere, right: SemanticSphere) -> ScratchPair:
    """Embed two semantic spheres into disjoint numeric scopes.

    The left sphere is the unchanged context: its vertex and face identifiers
    are preserved literally, even when sparse.  Only the right sphere is
    translated beyond the largest left identifier.  Thus subsequent local
    gluing has an identity inclusion on every unremoved left cell.
    """

    if type(left) is not SemanticSphere or type(right) is not SemanticSphere:
        raise TypeError("freshen_disjoint requires two exact SemanticSphere values")
    left_vertex_map = tuple((old, old) for old in sorted(left.label_map))
    vertex_shift = max(left.label_map) + 1
    right_vertex_map = tuple(
        (old, old + vertex_shift) for old in sorted(right.label_map)
    )
    left_face_map = tuple((old, old) for old in sorted(left.face_map))
    face_shift = max(left.face_map) + 1
    right_face_map = tuple(
        (old, old + face_shift) for old in sorted(right.face_map)
    )
    return ScratchPair(
        left,
        right,
        left,
        reindex_semantic_sphere(right, right_vertex_map, right_face_map),
        left_vertex_map,
        right_vertex_map,
        left_face_map,
        right_face_map,
    )


def _is_zero_port(sphere: SemanticSphere, face_identifier: int) -> bool:
    face = sphere.face_map[face_identifier]
    if len(face.cycle) != 3:
        return False
    kinds = sorted(
        (sphere.label_map[vertex].kind for vertex in face.cycle),
        key=lambda kind: kind.value,
    )
    return kinds == sorted(
        (LabelKind.ZERO, LabelKind.ONE, LabelKind.ONE),
        key=lambda kind: kind.value,
    )


def zero_ports(sphere: SemanticSphere) -> tuple[int, ...]:
    if type(sphere) is not SemanticSphere:
        raise TypeError("zero_ports requires an exact SemanticSphere")
    return tuple(
        face.identifier for face in sphere.faces
        if _is_zero_port(sphere, face.identifier)
    )


def semantic_zero_port_sum(
    left: SemanticSphere,
    right: SemanticSphere,
    left_port: int | None = None,
    right_port: int | None = None,
    name: str = "zero-port-sum",
) -> SemanticSphere:
    """Oriented connected sum along two semantic ``(0,1,1)`` faces."""

    if type(left) is not SemanticSphere or type(right) is not SemanticSphere:
        raise TypeError("a semantic zero-port sum needs two exact spheres")
    if type(name) is not str:
        raise TypeError("a zero-port sum name must be a string")
    if left_port is None:
        ports = zero_ports(left)
        if not ports:
            raise ValueError("the left sphere has no semantic zero port")
        left_port = ports[0]
    if right_port is None:
        ports = zero_ports(right)
        if not ports:
            raise ValueError("the right sphere has no semantic zero port")
        right_port = ports[0]
    if type(left_port) is not int or type(right_port) is not int:
        raise TypeError("zero-port identifiers must be exact integers")
    if left_port not in left.face_map or not _is_zero_port(left, left_port):
        raise ValueError("the selected left face is not a semantic zero port")
    if right_port not in right.face_map or not _is_zero_port(right, right_port):
        raise ValueError("the selected right face is not a semantic zero port")

    scratch = freshen_disjoint(left, right)
    left_face_id = dict(scratch.left_face_map)[left_port]
    right_face_id = dict(scratch.right_face_map)[right_port]
    left_face = scratch.left.face_map[left_face_id]
    right_face = scratch.right.face_map[right_face_id]
    left_labels = scratch.left.label_map
    right_labels = scratch.right.label_map

    # Find every label-preserving map carrying the right oriented boundary to
    # the reversed left boundary, then take the deterministic lexicographic one.
    reversed_left = tuple(reversed(left_face.cycle))
    candidates: list[dict[int, int]] = []
    for shift in range(3):
        target = reversed_left[shift:] + reversed_left[:shift]
        mapping = dict(zip(right_face.cycle, target))
        if all(right_labels[old] == left_labels[new] for old, new in mapping.items()):
            candidates.append(mapping)
    if not candidates:
        raise ValueError("zero ports lack an orientation-reversing label isomorphism")
    port_map = min(candidates, key=lambda item: tuple(sorted(item.items())))

    combined_labels = dict(left_labels)
    for old, label in right_labels.items():
        new = port_map.get(old, old)
        if new in combined_labels and combined_labels[new] != label:
            raise ValueError("zero-port identification would change a semantic label")
        combined_labels[new] = label

    combined_faces = [
        face for face in scratch.left.faces if face.identifier != left_face_id
    ]
    combined_faces.extend(
        SemanticFace(
            face.identifier,
            tuple(port_map.get(vertex, vertex) for vertex in face.cycle),
        )
        for face in scratch.right.faces
        if face.identifier != right_face_id
    )
    return SemanticSphere(
        tuple(
            SemanticVertex(identifier, label)
            for identifier, label in sorted(combined_labels.items())
        ),
        tuple(combined_faces),
        name,
    )


@dataclass(frozen=True)
class ReconeDisclosure:
    left_digest: str
    right_digest: str
    result_semantic_digest: str
    statement: str = (
        "semantic zero-port gluing discards both input fine carriers and "
        "constructs the literal canonical cone over tau(result)"
    )

    def __post_init__(self) -> None:
        for field_name in ("left_digest", "right_digest", "result_semantic_digest"):
            value = getattr(self, field_name)
            if (
                type(value) is not str
                or len(value) != 64
                or any(character not in "0123456789abcdef" for character in value)
            ):
                raise ValueError("re-coning disclosure digests must be lowercase SHA-256")
        if self.statement != (
            "semantic zero-port gluing discards both input fine carriers and "
            "constructs the literal canonical cone over tau(result)"
        ):
            raise ValueError("the Work-80 re-coning disclosure cannot be weakened")


@dataclass(frozen=True)
class ReconeResult:
    macroball: Macroball
    disclosure: ReconeDisclosure

    def __post_init__(self) -> None:
        if type(self.macroball) is not Macroball or type(self.disclosure) is not ReconeDisclosure:
            raise TypeError("a zero-port sum result needs its macroball and disclosure")
        if self.disclosure.result_semantic_digest != self.macroball.semantic.canonical_digest():
            raise ValueError("re-coning disclosure names the wrong semantic result")


def zero_port_sum(
    left: Macroball,
    right: Macroball,
    left_port: int | None = None,
    right_port: int | None = None,
) -> ReconeResult:
    if type(left) is not Macroball or type(right) is not Macroball:
        raise TypeError("zero_port_sum requires two exact Macroball values")
    semantic = semantic_zero_port_sum(
        left.semantic, right.semantic, left_port, right_port
    )
    result = canonical_macroball(semantic, ConeOrigin.ZERO_PORT_SUM)
    return ReconeResult(
        result,
        ReconeDisclosure(
            left.canonical_digest(),
            right.canonical_digest(),
            semantic.canonical_digest(),
        ),
    )


def monomial_semantic_sphere(
    atoms: tuple[int, ...],
    sign: int = 1,
    name: str = "",
) -> SemanticSphere:
    """Semantic monomial pyramid with at least two standard zero ports."""

    occurrence = SignedOccurrence(sign, atoms)
    if type(name) is not str:
        raise TypeError("a monomial sphere name must be a string")
    base_labels = (
        (AtomicLabel.one() if occurrence.sign == 1 else AtomicLabel.neg_one()),
        *(AtomicLabel.atom(atom) for atom in occurrence.atoms),
        AtomicLabel.one(),
        AtomicLabel.one(),
        AtomicLabel.one(),
    )
    apex = SemanticVertex(0, AtomicLabel.zero())
    base_vertices = tuple(
        SemanticVertex(index + 1, label)
        for index, label in enumerate(base_labels)
    )
    base_cycle = tuple(vertex.identifier for vertex in base_vertices)
    faces = [SemanticFace(0, base_cycle)]
    for index in range(len(base_cycle)):
        # Opposite orientation along the shared base edge.
        faces.append(SemanticFace(
            index + 1,
            (0, base_cycle[(index + 1) % len(base_cycle)], base_cycle[index]),
        ))
    return SemanticSphere(
        (apex,) + base_vertices,
        tuple(faces),
        name or f"monomial-degree-{len(occurrence.atoms)}",
    )


def monomial_macroball(
    atoms: tuple[int, ...],
    sign: int = 1,
    name: str = "",
) -> Macroball:
    return canonical_macroball(
        monomial_semantic_sphere(atoms, sign, name),
        ConeOrigin.OCCURRENCE_SECTION,
    )


def _canonical_zero_semantic_sphere() -> SemanticSphere:
    # Boundary orientation of [0,1,2,3].  With two zero vertices every face
    # is inactive, while two faces are standard (0,1,1) ports.
    return SemanticSphere(
        (
            SemanticVertex(0, AtomicLabel.zero()),
            SemanticVertex(1, AtomicLabel.zero()),
            SemanticVertex(2, AtomicLabel.one()),
            SemanticVertex(3, AtomicLabel.one()),
        ),
        (
            SemanticFace(0, (1, 2, 3)),
            SemanticFace(1, (0, 3, 2)),
            SemanticFace(2, (0, 1, 3)),
            SemanticFace(3, (0, 2, 1)),
        ),
        "canonical-connected-zero",
    )


def canonical_zero_macroball() -> Macroball:
    return canonical_macroball(
        _canonical_zero_semantic_sphere(), ConeOrigin.OCCURRENCE_SECTION
    )


@dataclass(frozen=True)
class DegreeNShape:
    degree: int
    base_valence: int
    vertices: int
    edges: int
    faces: int
    tau_triangles: int
    carrier_tetrahedra: int

    def __post_init__(self) -> None:
        for field_name in (
            "degree", "base_valence", "vertices", "edges", "faces",
            "tau_triangles", "carrier_tetrahedra",
        ):
            if type(getattr(self, field_name)) is not int:
                raise TypeError("degree-shape entries must be exact integers")
        if self.degree < 0:
            raise ValueError("a monomial degree cannot be negative")
        expected = degree_n_shape(self.degree, _internal=True)
        if self != expected:
            raise ValueError("degree-shape record does not satisfy the all-n formulas")

    def verifies(self, macroball: Macroball) -> bool:
        if type(macroball) is not Macroball:
            return False
        sphere = macroball.semantic
        return (
            len(sphere.vertices) == self.vertices
            and sphere.edge_count == self.edges
            and len(sphere.faces) == self.faces
            and len(tau(sphere).triangles) == self.tau_triangles
            and len(macroball.carrier.tetrahedra) == self.carrier_tetrahedra
            and len(u_occurrences(sphere)) == 1
            and u_occurrences(sphere)[0].degree == self.degree
        )


def degree_n_shape(degree: int, _internal: bool = False) -> DegreeNShape:
    if type(degree) is not int or degree < 0:
        raise ValueError("degree must be one exact nonnegative integer")
    base = degree + 4
    values = dict(
        degree=degree,
        base_valence=base,
        vertices=degree + 5,
        edges=2 * base,
        faces=degree + 5,
        tau_triangles=4 * base,
        carrier_tetrahedra=4 * base,
    )
    if _internal:
        value = object.__new__(DegreeNShape)
        for key, item in values.items():
            object.__setattr__(value, key, item)
        return value
    return DegreeNShape(**values)


def degree_n_macroball(
    degree: int,
    atom_codes: tuple[int, ...] | None = None,
    sign: int = 1,
) -> tuple[Macroball, DegreeNShape]:
    if type(degree) is not int or degree < 0:
        raise ValueError("degree must be one exact nonnegative integer")
    if atom_codes is None:
        atoms = tuple(range(degree))
    else:
        if type(atom_codes) is not tuple or len(atom_codes) != degree:
            raise TypeError("atom_codes must be an immutable tuple of length degree")
        if any(type(atom) is not int or atom < 0 for atom in atom_codes):
            raise TypeError("atom_codes must contain exact nonnegative integers")
        atoms = atom_codes
    macroball = monomial_macroball(atoms, sign)
    shape = degree_n_shape(degree)
    if not shape.verifies(macroball):
        raise AssertionError("parametric monomial constructor violated its shape formula")
    return macroball, shape


def G(occurrences: tuple[SignedOccurrence, ...]) -> Macroball:
    """Connected zero-port section on every finite raw occurrence tuple."""

    if type(occurrences) is not tuple or any(
        type(occurrence) is not SignedOccurrence for occurrence in occurrences
    ):
        raise TypeError("G requires an immutable tuple of exact SignedOccurrence values")
    bag = raw_occurrence_bag(occurrences)
    if not bag.occurrences:
        result = canonical_zero_macroball()
    else:
        components = tuple(
            monomial_semantic_sphere(occurrence.atoms, occurrence.sign)
            for occurrence in bag.occurrences
        )
        semantic = components[0]
        for component in components[1:]:
            semantic = semantic_zero_port_sum(semantic, component)
        result = canonical_macroball(semantic, ConeOrigin.OCCURRENCE_SECTION)
    if raw_occurrence_bag(u_occurrences(result)) != bag:
        raise AssertionError("the occurrence section failed U(G(a)) = a as a bag")
    if sp.expand(phi_semantic(result) - collect_occurrences(bag)) != 0:
        raise AssertionError("the occurrence section failed Phi(G(a)) = collect(a)")
    return result


# ---------------------------------------------------------------------------
# Strict Section-1 comparison scope, pack, and erase
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Section1AdmissionEvidence:
    semantic_digest: str
    construction: str = "coarse-oriented-boundary-with-canonical-cone-v1"

    def __post_init__(self) -> None:
        if (
            type(self.semantic_digest) is not str
            or len(self.semantic_digest) != 64
            or any(character not in "0123456789abcdef" for character in self.semantic_digest)
        ):
            raise ValueError("Section-1 admission evidence needs one SHA-256 digest")
        if self.construction != "coarse-oriented-boundary-with-canonical-cone-v1":
            raise ValueError("unknown Section-1 admission construction")


@dataclass(frozen=True)
class AdmissibleSection1Ball:
    """Exact Work-80 comparison domain, narrower than raw ``ArithComplex``.

    Its coarse boundary is a validated oriented regular semantic sphere and
    its connected carrier is explicitly the canonical cone.  Consequently
    this type never treats a boundary-only declaration as a proved PL ball.
    """

    semantic: SemanticSphere
    carrier: TriangulatedCarrier
    evidence: Section1AdmissionEvidence

    def __post_init__(self) -> None:
        if type(self.semantic) is not SemanticSphere:
            raise TypeError("Section-1 admission needs an exact SemanticSphere")
        if type(self.carrier) is not TriangulatedCarrier:
            raise TypeError("Section-1 admission needs an explicit cone carrier")
        if type(self.evidence) is not Section1AdmissionEvidence:
            raise TypeError("Section-1 admission evidence cannot be a Boolean")
        if self.evidence.semantic_digest != self.semantic.canonical_digest():
            raise ValueError("Section-1 evidence names a different semantic boundary")
        if self.carrier != canonical_carrier(self.semantic):
            raise ValueError("the Work-80 Section-1 domain is exactly canonical-cone scoped")


def admissible_section1_ball(sphere: SemanticSphere) -> AdmissibleSection1Ball:
    if type(sphere) is not SemanticSphere:
        raise TypeError("Section-1 admission requires an exact SemanticSphere")
    return AdmissibleSection1Ball(
        sphere,
        canonical_carrier(sphere),
        Section1AdmissionEvidence(sphere.canonical_digest()),
    )


def phi_section1(ball: AdmissibleSection1Ball) -> sp.Expr:
    if type(ball) is not AdmissibleSection1Ball:
        raise TypeError("phi_section1 requires the strict admitted Section-1 type")
    return phi_semantic(ball.semantic)


ARITH_COMPLEX_PACKING_SCOPE = (
    "a boundary-only exact ArithComplex is frozen as an oriented regular "
    "semantic boundary and its absent or unspecified carrier is replaced by "
    "the canonical cone over tau(S); no inverse to an original carrier is claimed"
)


@dataclass(frozen=True)
class ArithComplexPackingWitness:
    """Immutable adapter data for one boundary-only ``ArithComplex``.

    ``atom_codes`` is the explicit injection from the source's exact SymPy
    symbols to Work-80 atom codes.  ``oriented_face_cycles`` supplies an
    orientation for every source boundary occurrence.  Admission checks the
    latter as a multiset, modulo rotation and reversal, before asking the
    strict :class:`SemanticSphere` constructor to validate the chosen global
    orientation and regular-sphere conditions.
    """

    atom_codes: tuple[tuple[sp.Symbol, int], ...]
    oriented_face_cycles: tuple[tuple[int, ...], ...]
    scope_statement: str = ARITH_COMPLEX_PACKING_SCOPE

    def __post_init__(self) -> None:
        if type(self.atom_codes) is not tuple or any(
            type(pair) is not tuple
            or len(pair) != 2
            or type(pair[0]) is not sp.Symbol
            or type(pair[1]) is not int
            or pair[1] < 0
            for pair in self.atom_codes
        ):
            raise TypeError(
                "atom_codes must be an immutable tuple of exact Symbol/code pairs"
            )
        symbols = tuple(symbol for symbol, _ in self.atom_codes)
        codes = tuple(code for _, code in self.atom_codes)
        if len(symbols) != len(set(symbols)) or len(codes) != len(set(codes)):
            raise ValueError("the atom-symbol/code map must be injective in both directions")
        if type(self.oriented_face_cycles) is not tuple or any(
            type(cycle) is not tuple
            or len(cycle) < 3
            or any(type(vertex) is not int or vertex < 0 for vertex in cycle)
            or len(cycle) != len(set(cycle))
            for cycle in self.oriented_face_cycles
        ):
            raise TypeError(
                "oriented_face_cycles must be an immutable tuple of regular int cycles"
            )
        if not self.oriented_face_cycles:
            raise ValueError("an ArithComplex packing witness needs boundary cycles")
        if (
            type(self.scope_statement) is not str
            or self.scope_statement != ARITH_COMPLEX_PACKING_SCOPE
        ):
            raise ValueError("the boundary-only canonical-cone replacement scope is fixed")

    @property
    def symbol_to_code(self) -> dict[sp.Symbol, int]:
        return dict(self.atom_codes)

    @property
    def code_to_symbol(self) -> dict[int, sp.Symbol]:
        return {code: symbol for symbol, code in self.atom_codes}


def _unoriented_cycle_key(cycle: tuple[int, ...]) -> tuple[int, ...]:
    readings = []
    for source in (cycle, tuple(reversed(cycle))):
        readings.extend(
            source[index:] + source[:index] for index in range(len(source))
        )
    return min(readings)


def _renamed_core_phi(
    value: sp.Expr,
    witness: ArithComplexPackingWitness,
) -> sp.Expr:
    replacements = {
        symbol: AtomicLabel.atom(code).polynomial()
        for symbol, code in witness.atom_codes
    }
    return sp.expand(value.xreplace(replacements))


@dataclass(frozen=True)
class PackEraseCoverage:
    exact_domain: str
    covered: tuple[str, ...]
    debts: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.exact_domain) is not str or not self.exact_domain:
            raise TypeError("pack/erase exact domain must be named")
        for field_name in ("covered", "debts"):
            value = getattr(self, field_name)
            if type(value) is not tuple or not value or any(
                type(item) is not str or not item for item in value
            ):
                raise TypeError(f"pack/erase {field_name} must be a nonempty string tuple")

    @property
    def coextensive(self) -> bool:
        return False


PACK_ERASE_COVERAGE = PackEraseCoverage(
    exact_domain=(
        "connected coarse Section-1 boundary presentations whose oriented "
        "regular S2 boundary is validated here and whose carrier is the canonical cone"
    ),
    covered=(
        "atomic semantic labels and original polygonal vertex-product Phi",
        "oriented regular semantic S2 boundaries",
        "literal face-centre-star relative triangulation tau(S)",
        "connected canonical-cone carriers",
        "witnessed exact ArithComplex boundary snapshots under explicit symbol-code renaming",
    ),
    debts=(
        "raw ArithComplex is boundary-only and carries no connected regular PL-ball proof",
        "admitted raw ArithComplex carriers are absent or unspecified and are replaced by the canonical cone",
        "arbitrary Section-1 cell carriers need a regular oriented boundary adapter",
        "pack replaces the input interior by the canonical cone and imposes tau(S)",
        "erase forgets fine carrier, mesh sorts, and construction provenance",
        "no path transport between an arbitrary carrier and its re-coned image is proved in Work 80",
    ),
)


def pack(ball: AdmissibleSection1Ball) -> Macroball:
    if type(ball) is not AdmissibleSection1Ball:
        raise TypeError("pack accepts only the strict witnessed Section-1 domain")
    result = canonical_macroball(ball.semantic, ConeOrigin.SECTION1_PACK)
    if sp.expand(phi_semantic(result) - phi_section1(ball)) != 0:
        raise AssertionError("pack failed to commute with Phi")
    return result


def erase(macroball: Macroball) -> AdmissibleSection1Ball:
    if type(macroball) is not Macroball:
        raise TypeError("erase accepts only an exact Macroball")
    result = admissible_section1_ball(macroball.semantic)
    if sp.expand(phi_section1(result) - phi_semantic(macroball)) != 0:
        raise AssertionError("erase failed to commute with Phi")
    return result


def admit_arith_complex(
    source,
    witness: ArithComplexPackingWitness | None = None,
) -> AdmissibleSection1Ball:
    """Freeze and admit one exact boundary-only core presentation.

    This is deliberately not structural typing: a raw or subclassed value and
    an unwitnessed value both fail closed.  The mutable core dictionaries and
    lists are copied into exact tuples before any semantic object is built, so
    subsequent source mutation cannot affect the admitted result.
    """

    from .core import ArithComplex

    if type(source) is not ArithComplex:
        raise TypeError("admission requires an exact ArithComplex")
    if type(witness) is not ArithComplexPackingWitness:
        raise TypeError("raw ArithComplex admission requires an immutable packing witness")
    if type(source.labels) is not dict or type(source.boundary) is not list:
        raise TypeError("ArithComplex labels and boundary must use their exact core containers")
    if type(source.name) is not str:
        raise TypeError("an ArithComplex name must be an exact string")

    labels_snapshot = tuple(sorted(source.labels.items(), key=lambda item: item[0]))
    boundary_snapshot = tuple(source.boundary)
    if not labels_snapshot or not boundary_snapshot:
        raise ValueError("the admitted ArithComplex boundary cannot be empty")
    if any(
        type(vertex) is not int
        or vertex < 0
        or (
            type(label) is not int
            and type(label) is not sp.Symbol
        )
        or (type(label) is int and label not in (-1, 0, 1))
        for vertex, label in labels_snapshot
    ):
        raise TypeError(
            "ArithComplex admission accepts exact nonnegative ids and exact atomic labels"
        )
    if any(
        type(face) is not tuple
        or len(face) < 3
        or any(type(vertex) is not int or vertex < 0 for vertex in face)
        or len(face) != len(set(face))
        for face in boundary_snapshot
    ):
        raise TypeError("the frozen ArithComplex boundary must contain exact regular tuples")
    declared_vertices = {vertex for vertex, _ in labels_snapshot}
    if any(vertex not in declared_vertices for face in boundary_snapshot for vertex in face):
        raise ValueError("every ArithComplex boundary vertex must have a declared label")

    used_symbols = {
        label for _, label in labels_snapshot if type(label) is sp.Symbol
    }
    if set(witness.symbol_to_code) != used_symbols:
        raise ValueError("the witness atom map must cover exactly the used source symbols")
    source_cycles = Counter(
        _unoriented_cycle_key(face) for face in boundary_snapshot
    )
    witnessed_cycles = Counter(
        _unoriented_cycle_key(face) for face in witness.oriented_face_cycles
    )
    if source_cycles != witnessed_cycles:
        raise ValueError(
            "oriented witness cycles must match source boundary occurrences with multiplicity"
        )

    symbol_to_code = witness.symbol_to_code
    semantic_labels = []
    for vertex, label in labels_snapshot:
        if type(label) is sp.Symbol:
            atomic = AtomicLabel.atom(symbol_to_code[label])
        elif label == -1:
            atomic = AtomicLabel.neg_one()
        elif label == 0:
            atomic = AtomicLabel.zero()
        else:
            atomic = AtomicLabel.one()
        semantic_labels.append(SemanticVertex(vertex, atomic))
    semantic = SemanticSphere(
        tuple(semantic_labels),
        tuple(
            SemanticFace(identifier, cycle)
            for identifier, cycle in enumerate(witness.oriented_face_cycles)
        ),
        source.name,
    )

    # Invoke the established core evaluator on a private snapshot.  This both
    # makes the bridge comparison literal and prevents later mutation of the
    # caller-owned ArithComplex from changing the admitted value.
    frozen_core = ArithComplex(
        labels=dict(labels_snapshot),
        boundary=list(boundary_snapshot),
        name=source.name,
    )
    renamed_value = _renamed_core_phi(frozen_core.value(), witness)
    if sp.expand(renamed_value - phi_semantic(semantic)) != 0:
        raise ValueError("renamed core Phi disagrees with the semantic boundary Phi")
    return admissible_section1_ball(semantic)


def pack_arith_complex(
    source,
    witness: ArithComplexPackingWitness | None = None,
) -> Macroball:
    """Pack a witnessed boundary-only core value by canonical re-coning."""

    return pack(admit_arith_complex(source, witness))


def erase_to_arith_complex(
    macroball: Macroball,
    witness: ArithComplexPackingWitness | None = None,
):
    """Erase to a boundary-only core value, never to an original carrier.

    With a witness, atom codes are renamed back to its source symbols.  With
    no witness, the canonical ``x_(code+1)`` symbols are retained.
    """

    from .core import ArithComplex

    if type(macroball) is not Macroball:
        raise TypeError("core erasure requires an exact Macroball")
    if witness is not None and type(witness) is not ArithComplexPackingWitness:
        raise TypeError("core erasure needs an exact packing witness when supplied")
    labels = macroball.semantic.label_map
    used_codes = {
        label.atom_code
        for label in labels.values()
        if label.kind is LabelKind.ATOM
    }
    if None in used_codes:  # pragma: no cover - closed by AtomicLabel
        raise AssertionError("semantic atom lost its code")
    if witness is not None and set(witness.code_to_symbol) != used_codes:
        raise ValueError("the erasure witness must cover exactly the used atom codes")

    code_to_symbol = {} if witness is None else witness.code_to_symbol
    core_labels = {}
    for vertex, label in labels.items():
        if label.kind is LabelKind.ZERO:
            value = 0
        elif label.kind is LabelKind.ONE:
            value = 1
        elif label.kind is LabelKind.NEG_ONE:
            value = -1
        elif witness is None:
            value = label.polynomial()
        else:
            if label.atom_code is None:  # pragma: no cover - closed invariant
                raise AssertionError("semantic atom lost its code")
            value = code_to_symbol[label.atom_code]
        core_labels[vertex] = value
    result = ArithComplex(
        labels=core_labels,
        boundary=[face.cycle for face in macroball.semantic.faces],
        name=macroball.semantic.name,
    )
    erased_value = result.value()
    if witness is not None:
        erased_value = _renamed_core_phi(erased_value, witness)
    if sp.expand(erased_value - phi_semantic(macroball)) != 0:
        raise AssertionError("boundary-only core erasure failed exact Phi parity")
    return result
