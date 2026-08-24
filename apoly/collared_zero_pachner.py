"""Collared zero-labelled boundary Pachner calculus (Work 109).

This module restores the full edge interface already admitted by the Work-79
finite-pattern contract.  It adds two inverse-closed relative disk families,
``Z22`` and ``Z13/Z31``, and lifts every ground occurrence through the literal
Work-80 canonical cone without discarding the unchanged carrier.

The scope is deliberately narrow: all vertices in the changed semantic disk
are literally labelled zero, and all semantic faces are triangles.  No
evaluator, requested target, global search, or unbounded star metavariable is
part of matching.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import itertools
import json
from pathlib import Path
from typing import Iterable, Sequence

import sympy as sp

from . import arithmetic_macroball as am
from . import audit4_contracts as a4
from . import geometric_normalization as gn
from . import global_completion_contracts as gc
from . import post_audit4_contracts as pc
from . import versioned_geometric_presentation as vp
from . import versioned_kernel_classification as vk
from . import versioned_kernel_paths as vkp
from .proof_recognition import MacroballSnapshot


__all__ = [
    "COLLARED_PRESENTATION_IDENTIFIER",
    "TETRAHEDRAL_REINDEX_FAMILY_IDENTIFIER",
    "ZeroPachnerKind",
    "CollaredSchemaCell",
    "CollaredSemanticDisk",
    "SourceStructuralGuard",
    "GroundZeroPachnerOccurrence",
    "CanonicalConeSectorLift",
    "CertifiedZeroPachnerStep",
    "CollaredV3Presentation",
    "TetrahedralReindexFamily",
    "TetrahedralReindexCertificate",
    "BipyramidMinimalityCertificate",
    "BipyramidNormalizationPath",
    "BipyramidNormalizationTheorem",
    "Work109Report",
    "instantiate_z22",
    "instantiate_z13",
    "instantiate_z31",
    "instantiate_inverse",
    "compile_bipyramid_normalization",
    "build_collared_v3_presentation",
    "build_bipyramid_normalization_theorem",
    "build_work109_report",
]


COLLARED_PRESENTATION_IDENTIFIER = gc.COLLARED_PRESENTATION_FAMILY
TETRAHEDRAL_REINDEX_FAMILY_IDENTIFIER = (
    "E_geom/v3/all-zero-oriented-tetrahedron-reindex"
)
_LEAN_RELATIVE_THEOREM = "EnvLean.CollaredZeroPachner.relativeDiskConeReplacement"
_CONE_DISK_BALL_THEOREM = "finite-simplicial-cone-on-certified-disk-is-B3"


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _srepr(value: sp.Expr) -> str:
    return sp.srepr(sp.expand(value))


def _rotate_to(cycle: Sequence[int], first: int) -> tuple[int, ...]:
    values = tuple(cycle)
    index = values.index(first)
    return values[index:] + values[:index]


def _minimal_rotation(cycle: Sequence[int]) -> tuple[int, ...]:
    values = tuple(cycle)
    return min(values[index:] + values[:index] for index in range(len(values)))


def _rotation_equal(left: Sequence[int], right: Sequence[int]) -> bool:
    if len(left) != len(right):
        return False
    return tuple(right) in tuple(
        tuple(left)[index:] + tuple(left)[:index]
        for index in range(len(left))
    )


def _edge_support(edge: Sequence[int]) -> tuple[int, int]:
    if len(edge) != 2 or edge[0] == edge[1]:
        raise ValueError("an edge needs two distinct vertices")
    return tuple(sorted((int(edge[0]), int(edge[1]))))


def _sphere_edges(sphere: am.SemanticSphere) -> frozenset[tuple[int, int]]:
    return frozenset(
        _edge_support(edge)
        for face in sphere.faces
        for edge in face.directed_edges
    )


def _connected(nodes: set[object], adjacency: dict[object, set[object]]) -> bool:
    if not nodes:
        return False
    start = next(iter(nodes))
    seen = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in adjacency.get(node, set()):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return seen == nodes


def _oriented_semantic_boundary(
    faces: Sequence[am.SemanticFace],
) -> tuple[int, ...]:
    chain: Counter[tuple[int, int]] = Counter()
    multiplicity: Counter[tuple[int, int]] = Counter()
    for face in faces:
        for u, v in face.directed_edges:
            support = _edge_support((u, v))
            chain[support] += 1 if (u, v) == support else -1
            multiplicity[support] += 1
    if any(value not in (1, 2) for value in multiplicity.values()):
        raise ValueError("a selected disk edge must meet one or two selected faces")
    if any(chain[edge] != 0 for edge, count in multiplicity.items() if count == 2):
        raise ValueError("selected internal edges do not cancel orientably")
    directed = []
    for support, count in multiplicity.items():
        if count != 1:
            continue
        coefficient = chain[support]
        if coefficient not in (-1, 1):
            raise ValueError("a disk frontier edge needs unit orientation")
        directed.append(support if coefficient == 1 else tuple(reversed(support)))
    outgoing: dict[int, int] = {}
    incoming: Counter[int] = Counter()
    for u, v in directed:
        if u in outgoing:
            raise ValueError("the selected frontier is not one oriented cycle")
        outgoing[u] = v
        incoming[v] += 1
    vertices = set(outgoing) | set(incoming)
    if (
        not vertices
        or set(outgoing) != vertices
        or any(incoming[vertex] != 1 for vertex in vertices)
    ):
        raise ValueError("the selected frontier is not one oriented cycle")
    start = min(vertices)
    cycle = [start]
    cursor = outgoing[start]
    while cursor != start:
        if cursor in cycle:
            raise ValueError("the selected frontier has more than one component")
        cycle.append(cursor)
        cursor = outgoing.get(cursor, -1)
        if cursor == -1:
            raise ValueError("the selected frontier is open")
    if len(cycle) != len(vertices):
        raise ValueError("the selected frontier has more than one component")
    return tuple(cycle)


def _bv_token(vertex: am.BoundaryVertex) -> tuple[str, int]:
    if type(vertex) is am.SemanticBoundaryVertex:
        return "semantic", vertex.semantic_identifier
    if type(vertex) is am.BoundaryMeshVertex:
        return "mesh", vertex.owner_face
    raise TypeError("not a Work-80 boundary vertex")


def _cv_token(vertex: am.CarrierVertex) -> tuple[str, int]:
    if type(vertex) is am.InteriorVertex:
        return "interior", vertex.identifier
    return _bv_token(vertex)


def _tau_triangle_token(
    triangle: am.OrientedTriangle,
) -> tuple[tuple[str, int], ...]:
    return tuple(_bv_token(vertex) for vertex in triangle.vertices)


def _tetrahedron_token(
    tetrahedron: am.OrientedTetrahedron,
) -> tuple[tuple[str, int], ...]:
    return tuple(_cv_token(vertex) for vertex in tetrahedron.vertices)


def _permutation_sign(indices: Sequence[int]) -> int:
    inversions = sum(
        1
        for left in range(len(indices))
        for right in range(left + 1, len(indices))
        if indices[left] > indices[right]
    )
    return -1 if inversions % 2 else 1


def _simplex_support_sign(vertices: Sequence[tuple[str, int]]):
    support = tuple(sorted(vertices))
    position = {vertex: index for index, vertex in enumerate(support)}
    return support, _permutation_sign(tuple(position[vertex] for vertex in vertices))


def _oriented_boundary_chain(
    simplices: Sequence[Sequence[tuple[str, int]]],
) -> Counter[tuple[tuple[str, int], ...]]:
    chain: Counter[tuple[tuple[str, int], ...]] = Counter()
    for simplex in simplices:
        values = tuple(simplex)
        for index in range(len(values)):
            face = values[:index] + values[index + 1:]
            support, sign = _simplex_support_sign(face)
            chain[support] += (1 if index % 2 == 0 else -1) * sign
    return Counter({support: value for support, value in chain.items() if value})


def _closure(
    maximal: Sequence[Sequence[tuple[str, int]]],
) -> tuple[tuple[int, tuple[tuple[tuple[str, int], ...], ...]], ...]:
    by_dimension: dict[int, set[tuple[tuple[str, int], ...]]] = defaultdict(set)
    for simplex in maximal:
        support = tuple(sorted(simplex))
        for size in range(1, len(support) + 1):
            for face in itertools.combinations(support, size):
                by_dimension[size - 1].add(tuple(face))
    return tuple(
        (dimension, tuple(sorted(by_dimension[dimension])))
        for dimension in sorted(by_dimension)
    )


def _closure_map(
    maximal: Sequence[Sequence[tuple[str, int]]],
) -> dict[int, set[tuple[tuple[str, int], ...]]]:
    return {dimension: set(rows) for dimension, rows in _closure(maximal)}


def _closure_intersection(
    left: Sequence[Sequence[tuple[str, int]]],
    right: Sequence[Sequence[tuple[str, int]]],
) -> tuple[tuple[int, tuple[tuple[tuple[str, int], ...], ...]], ...]:
    lmap = _closure_map(left)
    rmap = _closure_map(right)
    return tuple(
        (dimension, tuple(sorted(lmap.get(dimension, set()) & rmap.get(dimension, set()))))
        for dimension in sorted(set(lmap) | set(rmap))
        if lmap.get(dimension, set()) & rmap.get(dimension, set())
    )


def _frontier_cone_closure(
    boundary_cycle: tuple[int, ...],
) -> tuple[tuple[int, tuple[tuple[tuple[str, int], ...], ...]], ...]:
    apex = ("interior", 0)
    maximal = tuple(
        (
            apex,
            ("semantic", boundary_cycle[index]),
            ("semantic", boundary_cycle[(index + 1) % len(boundary_cycle)]),
        )
        for index in range(len(boundary_cycle))
    )
    return _closure(maximal)


def _disk_analysis(
    sphere: am.SemanticSphere,
    selected_face_ids: tuple[int, ...],
) -> dict[str, object]:
    if (
        type(sphere) is not am.SemanticSphere
        or type(selected_face_ids) is not tuple
        or not selected_face_ids
        or any(type(value) is not int for value in selected_face_ids)
        or len(set(selected_face_ids)) != len(selected_face_ids)
    ):
        raise TypeError("a collared disk needs an exact sphere and face-id tuple")
    try:
        faces = tuple(sphere.face_map[identifier] for identifier in selected_face_ids)
    except KeyError as exc:
        raise ValueError("a selected disk face is absent") from exc
    if any(len(face.cycle) != 3 for face in faces):
        raise ValueError("Work-109 disk occurrences are triangular")

    boundary_cycle = _oriented_semantic_boundary(faces)
    edge_multiplicity: Counter[tuple[int, int]] = Counter(
        _edge_support(edge) for face in faces for edge in face.directed_edges
    )
    vertices = {vertex for face in faces for vertex in face.cycle}
    edges = set(edge_multiplicity)
    if len(vertices) - len(edges) + len(faces) != 1:
        raise ValueError("the selected semantic patch is not an Euler disk")
    face_adjacency: dict[int, set[int]] = defaultdict(set)
    edge_faces: dict[tuple[int, int], list[int]] = defaultdict(list)
    for face in faces:
        for edge in face.undirected_edges:
            edge_faces[tuple(sorted(edge))].append(face.identifier)
    for incident in edge_faces.values():
        if len(incident) == 2:
            left, right = incident
            face_adjacency[left].add(right)
            face_adjacency[right].add(left)
    if not _connected(set(selected_face_ids), face_adjacency):
        raise ValueError("the selected semantic disk is not face-connected")

    tau_triangles = tuple(
        triangle
        for identifier in selected_face_ids
        for triangle in am.face_star(sphere, identifier)
    )
    tau_tokens = tuple(_tau_triangle_token(triangle) for triangle in tau_triangles)
    tau_edges: Counter[tuple[tuple[str, int], ...]] = Counter()
    for triangle in tau_tokens:
        for edge in itertools.combinations(tuple(sorted(triangle)), 2):
            tau_edges[edge] += 1
    if any(count not in (1, 2) for count in tau_edges.values()):
        raise ValueError("the tagged disk triangulation is not a 2-pseudomanifold")
    tau_boundary = _oriented_boundary_chain(tau_tokens)
    expected_tau_boundary: Counter[tuple[tuple[str, int], ...]] = Counter()
    for index, u in enumerate(boundary_cycle):
        v = boundary_cycle[(index + 1) % len(boundary_cycle)]
        support, sign = _simplex_support_sign((("semantic", u), ("semantic", v)))
        expected_tau_boundary[support] += sign
    expected_tau_boundary = Counter(
        {support: value for support, value in expected_tau_boundary.items() if value}
    )
    if tau_boundary != expected_tau_boundary:
        raise ValueError("tau(D) does not retain the literal oriented frontier")
    tau_vertices = {vertex for triangle in tau_tokens for vertex in triangle}
    if len(tau_vertices) - len(tau_edges) + len(tau_tokens) != 1:
        raise ValueError("the tagged refinement is not an Euler disk")

    zero = am.AtomicLabel.zero()
    patch_zero = all(sphere.label_map[vertex] == zero for vertex in vertices)
    return {
        "faces": tuple((face.identifier, face.cycle) for face in faces),
        "boundary_cycle": boundary_cycle,
        "boundary_edges": tuple(
            (boundary_cycle[index], boundary_cycle[(index + 1) % len(boundary_cycle)])
            for index in range(len(boundary_cycle))
        ),
        "interior_edges": tuple(sorted(
            edge for edge, count in edge_multiplicity.items() if count == 2
        )),
        "semantic_counts": (len(vertices), len(edges), len(faces)),
        "tau_counts": (len(tau_vertices), len(tau_edges), len(tau_tokens)),
        "tau_triangles": tuple(sorted(tau_tokens)),
        "tau_boundary_chain": tuple(sorted(tau_boundary.items())),
        "all_vertices_zero": patch_zero,
    }


@dataclass(frozen=True)
class CollaredSemanticDisk:
    semantic_digest: str
    selected_face_ids: tuple[int, ...]
    selected_faces: tuple[tuple[int, tuple[int, ...]], ...]
    boundary_cycle: tuple[int, ...]
    boundary_edges: tuple[tuple[int, int], ...]
    interior_edges: tuple[tuple[int, int], ...]
    semantic_counts: tuple[int, int, int]
    tau_counts: tuple[int, int, int]
    tau_triangles: tuple[tuple[tuple[str, int], ...], ...]
    tau_boundary_chain: tuple[
        tuple[tuple[tuple[str, int], ...], int], ...
    ]
    all_vertices_zero: bool
    disk_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work109-collared-semantic-disk-v1",
            self.semantic_digest,
            self.selected_face_ids,
            self.selected_faces,
            self.boundary_cycle,
            self.boundary_edges,
            self.interior_edges,
            self.semantic_counts,
            self.tau_counts,
            self.tau_triangles,
            self.tau_boundary_chain,
            self.all_vertices_zero,
        )

    @lru_cache(maxsize=None)
    def verifies(self, sphere: am.SemanticSphere) -> bool:
        if type(sphere) is not am.SemanticSphere:
            return False
        try:
            data = _disk_analysis(sphere, self.selected_face_ids)
        except (TypeError, ValueError, KeyError):
            return False
        return (
            self.semantic_digest == sphere.canonical_digest()
            and self.selected_faces == data["faces"]
            and self.boundary_cycle == data["boundary_cycle"]
            and self.boundary_edges == data["boundary_edges"]
            and self.interior_edges == data["interior_edges"]
            and self.semantic_counts == data["semantic_counts"]
            and self.tau_counts == data["tau_counts"]
            and self.tau_triangles == data["tau_triangles"]
            and self.tau_boundary_chain == data["tau_boundary_chain"]
            and self.all_vertices_zero is data["all_vertices_zero"]
            and self.disk_digest == _sha256(self.canonical_payload)
        )


def _build_disk(
    sphere: am.SemanticSphere,
    selected_face_ids: tuple[int, ...],
) -> CollaredSemanticDisk:
    data = _disk_analysis(sphere, selected_face_ids)
    provisional = CollaredSemanticDisk(
        sphere.canonical_digest(),
        selected_face_ids,
        data["faces"],
        data["boundary_cycle"],
        data["boundary_edges"],
        data["interior_edges"],
        data["semantic_counts"],
        data["tau_counts"],
        data["tau_triangles"],
        data["tau_boundary_chain"],
        data["all_vertices_zero"],
        "",
    )
    result = CollaredSemanticDisk(
        provisional.semantic_digest,
        provisional.selected_face_ids,
        provisional.selected_faces,
        provisional.boundary_cycle,
        provisional.boundary_edges,
        provisional.interior_edges,
        provisional.semantic_counts,
        provisional.tau_counts,
        provisional.tau_triangles,
        provisional.tau_boundary_chain,
        provisional.all_vertices_zero,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(sphere):
        raise AssertionError("a Work-109 collared disk failed replay")
    return result


class ZeroPachnerKind(str, Enum):
    Z22_FORWARD = "Z22/ac-to-bd"
    Z22_REVERSE = "Z22/bd-to-ac"
    Z13 = "Z13/one-to-three"
    Z31 = "Z31/three-to-one"


def _inverse_kind(kind: ZeroPachnerKind) -> ZeroPachnerKind:
    return {
        ZeroPachnerKind.Z22_FORWARD: ZeroPachnerKind.Z22_REVERSE,
        ZeroPachnerKind.Z22_REVERSE: ZeroPachnerKind.Z22_FORWARD,
        ZeroPachnerKind.Z13: ZeroPachnerKind.Z31,
        ZeroPachnerKind.Z31: ZeroPachnerKind.Z13,
    }[kind]


def _label_zero() -> a4.LabelTerm:
    return a4.LabelTerm(a4.LabelTermKind.CONSTANT, "0")


def _pattern(
    vertices: tuple[str, ...],
    edges: tuple[tuple[str, str, str], ...],
    faces: tuple[tuple[str, tuple[str, ...]], ...],
    interface: tuple[str, ...],
) -> a4.FinitePatchPattern:
    nodes = tuple(
        a4.PatchNode(vertex, a4.PatchNodeSort.SEMANTIC_VERTEX, _label_zero())
        for vertex in vertices
    ) + tuple(
        a4.PatchNode(identifier, a4.PatchNodeSort.EDGE, None)
        for identifier, _, _ in edges
    ) + tuple(
        a4.PatchNode(identifier, a4.PatchNodeSort.FACE, None)
        for identifier, _ in faces
    )
    incidences = []
    edge_lookup = {identifier: (left, right) for identifier, left, right in edges}
    for identifier, left, right in edges:
        incidences.extend((
            a4.PatchIncidence(left, identifier),
            a4.PatchIncidence(right, identifier),
        ))
    for face, boundary_edges in faces:
        for edge in boundary_edges:
            if edge not in edge_lookup:
                raise ValueError("a schema face references an undeclared edge")
            incidences.append(a4.PatchIncidence(edge, face))
    return a4.FinitePatchPattern(
        nodes,
        tuple(sorted(incidences, key=lambda row: (row.lower, row.upper))),
        interface,
    )


@lru_cache(maxsize=None)
def _schema_for_kind(kind: ZeroPachnerKind) -> a4.LocalSchema:
    if kind in (ZeroPachnerKind.Z22_FORWARD, ZeroPachnerKind.Z22_REVERSE):
        vertices = ("a", "b", "c", "d")
        outer = (
            ("eab", "a", "b"),
            ("ebc", "b", "c"),
            ("ecd", "c", "d"),
            ("eda", "d", "a"),
        )
        interface = ("a", "eab", "b", "ebc", "c", "ecd", "d", "eda")
        ac = _pattern(
            vertices,
            outer + (("eac", "a", "c"),),
            (("sabc", ("eab", "ebc", "eac")),
             ("sacd", ("eac", "ecd", "eda"))),
            interface,
        )
        bd = _pattern(
            vertices,
            outer + (("ebd", "b", "d"),),
            (("tbcd", ("ebc", "ecd", "ebd")),
             ("tbda", ("ebd", "eda", "eab"))),
            interface,
        )
        before, after = (ac, bd) if kind is ZeroPachnerKind.Z22_FORWARD else (bd, ac)
        family = "Mh/v3/collared-zero/Z22"
    else:
        outer_vertices = ("a", "b", "c")
        outer = (
            ("eab", "a", "b"),
            ("ebc", "b", "c"),
            ("eca", "c", "a"),
        )
        interface = ("a", "eab", "b", "ebc", "c", "eca")
        one = _pattern(
            outer_vertices,
            outer,
            (("sabc", ("eab", "ebc", "eca")),),
            interface,
        )
        three = _pattern(
            outer_vertices + ("x",),
            outer + (
                ("eax", "a", "x"),
                ("ebx", "b", "x"),
                ("ecx", "c", "x"),
            ),
            (("tabx", ("eab", "ebx", "eax")),
             ("tbcx", ("ebc", "ecx", "ebx")),
             ("tcax", ("eca", "eax", "ecx"))),
            interface,
        )
        before, after = (one, three) if kind is ZeroPachnerKind.Z13 else (three, one)
        family = "Mh/v3/collared-zero/Z13-Z31"
    return a4.LocalSchema(
        f"{family}/{kind.value}",
        family,
        a4.GeneratorLevel.SCHEMA,
        before,
        after,
        a4.BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
    )


@dataclass(frozen=True)
class CollaredSchemaCell:
    kind: ZeroPachnerKind
    family_identifier: str
    local_schema: a4.LocalSchema
    oriented_frontier: tuple[str, ...]
    interface_edge_nodes: tuple[str, ...]
    inverse_identifier: str
    source_structural_guards: tuple[str, ...]
    schema_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.kind.value,
            self.family_identifier,
            a4._schema_payload_digest(self.local_schema),
            self.oriented_frontier,
            self.interface_edge_nodes,
            self.inverse_identifier,
            self.source_structural_guards,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        expected = _schema_for_kind(self.kind)
        node_map = {node.identifier: node for node in self.local_schema.before.nodes}
        interface = self.local_schema.before.interface_nodes
        edge_positions = tuple(
            index for index, identifier in enumerate(interface)
            if node_map[identifier].sort is a4.PatchNodeSort.EDGE
        )
        vertex_positions = tuple(
            index for index, identifier in enumerate(interface)
            if node_map[identifier].sort is a4.PatchNodeSort.SEMANTIC_VERTEX
        )
        expected_guards = {
            ZeroPachnerKind.Z22_FORWARD: (
                "source diagonal has exactly two incident triangles",
                "opposite diagonal is absent in the source",
                "all four patch vertices are literally zero",
            ),
            ZeroPachnerKind.Z22_REVERSE: (
                "source diagonal has exactly two incident triangles",
                "opposite diagonal is absent in the source",
                "all four patch vertices are literally zero",
            ),
            ZeroPachnerKind.Z13: (
                "selected source face is one triangle",
                "new vertex and two new face identifiers are fresh",
                "all source and introduced patch vertices are literally zero",
            ),
            ZeroPachnerKind.Z31: (
                "deleted vertex has complete link equal to one outer triangle",
                "the replacement outer triangle is absent in the source complement",
                "all four source patch vertices are literally zero",
            ),
        }[self.kind]
        return (
            self.local_schema == expected
            and self.family_identifier == expected.family_identifier
            and self.oriented_frontier
            == (("a", "b", "c", "d") if "Z22" in self.kind.value else ("a", "b", "c"))
            and self.interface_edge_nodes
            == (("eab", "ebc", "ecd", "eda")
                if "Z22" in self.kind.value else ("eab", "ebc", "eca"))
            and edge_positions == tuple(range(1, len(interface), 2))
            and vertex_positions == tuple(range(0, len(interface), 2))
            and self.inverse_identifier
            == _schema_for_kind(_inverse_kind(self.kind)).identifier
            and self.source_structural_guards == expected_guards
            and self.schema_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def _build_schema_cell(kind: ZeroPachnerKind) -> CollaredSchemaCell:
    schema = _schema_for_kind(kind)
    z22 = kind in (ZeroPachnerKind.Z22_FORWARD, ZeroPachnerKind.Z22_REVERSE)
    guards = (
        (
            "source diagonal has exactly two incident triangles",
            "opposite diagonal is absent in the source",
            "all four patch vertices are literally zero",
        ) if z22 else (
            (
                "selected source face is one triangle",
                "new vertex and two new face identifiers are fresh",
                "all source and introduced patch vertices are literally zero",
            ) if kind is ZeroPachnerKind.Z13 else (
                "deleted vertex has complete link equal to one outer triangle",
                "the replacement outer triangle is absent in the source complement",
                "all four source patch vertices are literally zero",
            )
        )
    )
    provisional = CollaredSchemaCell(
        kind,
        schema.family_identifier,
        schema,
        ("a", "b", "c", "d") if z22 else ("a", "b", "c"),
        ("eab", "ebc", "ecd", "eda") if z22 else ("eab", "ebc", "eca"),
        _schema_for_kind(_inverse_kind(kind)).identifier,
        guards,
        "",
    )
    result = CollaredSchemaCell(
        provisional.kind,
        provisional.family_identifier,
        provisional.local_schema,
        provisional.oriented_frontier,
        provisional.interface_edge_nodes,
        provisional.inverse_identifier,
        provisional.source_structural_guards,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-109 collared schema failed replay")
    return result


@dataclass(frozen=True)
class SourceStructuralGuard:
    kind: ZeroPachnerKind
    source_snapshot_digest: str
    local_choice: tuple[int, ...]
    checked_facts: tuple[str, ...]
    uses_requested_target: bool
    uses_phi_oracle: bool
    uses_unbounded_star_metavariable: bool
    guard_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.kind.value,
            self.source_snapshot_digest,
            self.local_choice,
            self.checked_facts,
            self.uses_requested_target,
            self.uses_phi_oracle,
            self.uses_unbounded_star_metavariable,
        )

    @lru_cache(maxsize=None)
    def verifies(self, source: MacroballSnapshot) -> bool:
        return (
            type(self.kind) is ZeroPachnerKind
            and self.source_snapshot_digest == source.digest
            and type(self.local_choice) is tuple
            and bool(self.local_choice)
            and all(type(value) is int for value in self.local_choice)
            and self.checked_facts == _build_schema_cell(self.kind).source_structural_guards
            and self.uses_requested_target is False
            and self.uses_phi_oracle is False
            and self.uses_unbounded_star_metavariable is False
            and self.guard_digest == _sha256(self.canonical_payload)
        )


def _replace_semantic_sphere(
    source: am.SemanticSphere,
    remove_faces: tuple[int, ...],
    add_faces: tuple[tuple[int, tuple[int, ...]], ...],
    remove_vertices: tuple[int, ...] = (),
    add_vertices: tuple[am.SemanticVertex, ...] = (),
) -> am.SemanticSphere:
    removed_faces = set(remove_faces)
    removed_vertices = set(remove_vertices)
    faces = tuple(
        face for face in source.faces if face.identifier not in removed_faces
    ) + tuple(am.SemanticFace(identifier, cycle) for identifier, cycle in add_faces)
    vertices = tuple(
        vertex for vertex in source.vertices if vertex.identifier not in removed_vertices
    ) + add_vertices
    return am.SemanticSphere(vertices, faces, source.name)


def _as_macroball(value: am.SemanticSphere | am.Macroball) -> am.Macroball:
    if type(value) is am.Macroball:
        return value
    if type(value) is am.SemanticSphere:
        return am.canonical_macroball(value)
    raise TypeError("a zero-Pachner occurrence needs an exact semantic sphere or macroball")


@dataclass(frozen=True)
class GroundZeroPachnerOccurrence:
    kind: ZeroPachnerKind
    schema_digest: str
    source: MacroballSnapshot
    target: MacroballSnapshot
    source_disk: CollaredSemanticDisk
    target_disk: CollaredSemanticDisk
    source_selected_faces: tuple[tuple[int, tuple[int, ...]], ...]
    target_selected_faces: tuple[tuple[int, tuple[int, ...]], ...]
    unchanged_face_ids: tuple[int, ...]
    added_vertices: tuple[tuple[int, str], ...]
    removed_vertices: tuple[tuple[int, str], ...]
    guard: SourceStructuralGuard
    source_phi_srepr: str
    target_phi_srepr: str
    exact_inverse_replay: bool
    inverse_kind: ZeroPachnerKind
    occurrence_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work109-ground-zero-pachner-occurrence-v1",
            self.kind.value,
            self.schema_digest,
            self.source.digest,
            self.target.digest,
            self.source_disk.disk_digest,
            self.target_disk.disk_digest,
            self.source_selected_faces,
            self.target_selected_faces,
            self.unchanged_face_ids,
            self.added_vertices,
            self.removed_vertices,
            self.guard.guard_digest,
            self.source_phi_srepr,
            self.target_phi_srepr,
            self.exact_inverse_replay,
            self.inverse_kind.value,
        )

    def _verifies(self, *, check_inverse: bool) -> bool:
        try:
            source = self.source.rebuild()
            target = self.target.rebuild()
        except (TypeError, ValueError, AssertionError):
            return False
        source_faces = source.semantic.face_map
        target_faces = target.semantic.face_map
        source_selected_ids = tuple(identifier for identifier, _ in self.source_selected_faces)
        target_selected_ids = tuple(identifier for identifier, _ in self.target_selected_faces)
        source_context = tuple(
            (identifier, source_faces[identifier].cycle)
            for identifier in self.unchanged_face_ids
        )
        target_context = tuple(
            (identifier, target_faces[identifier].cycle)
            for identifier in self.unchanged_face_ids
        )
        source_vertices = source.semantic.label_map
        target_vertices = target.semantic.label_map
        added = {identifier for identifier, _ in self.added_vertices}
        removed = {identifier for identifier, _ in self.removed_vertices}
        common_vertices = set(source_vertices) - removed
        common_target = set(target_vertices) - added
        literal_zero = am.AtomicLabel.zero()
        expected_target = _replace_semantic_sphere(
            source.semantic,
            source_selected_ids,
            self.target_selected_faces,
            tuple(identifier for identifier, _ in self.removed_vertices),
            tuple(am.SemanticVertex(identifier, literal_zero)
                  for identifier, label in self.added_vertices if label == "zero"),
        )
        return (
            self.schema_digest == _build_schema_cell(self.kind).schema_digest
            and self.source_disk.verifies(source.semantic)
            and self.target_disk.verifies(target.semantic)
            and self.source_selected_faces == self.source_disk.selected_faces
            and self.target_selected_faces == self.target_disk.selected_faces
            and self.source_disk.boundary_cycle == self.target_disk.boundary_cycle
            and self.source_disk.boundary_edges == self.target_disk.boundary_edges
            and self.source_disk.all_vertices_zero
            and self.target_disk.all_vertices_zero
            and set(self.unchanged_face_ids)
            == set(source_faces) - set(source_selected_ids)
            == set(target_faces) - set(target_selected_ids)
            and self.unchanged_face_ids
            == tuple(sorted(set(self.unchanged_face_ids)))
            and source_context == target_context
            and common_vertices == common_target
            and all(source_vertices[identifier] == target_vertices[identifier]
                    for identifier in common_vertices)
            and all(label == "zero" for _, label in self.added_vertices)
            and all(label == "zero" for _, label in self.removed_vertices)
            and expected_target == target.semantic
            and _kind_shape_and_guard_replay(self, source.semantic, target.semantic)
            and self.guard.verifies(self.source)
            and self.source_phi_srepr == _srepr(am.phi_semantic(source))
            and self.target_phi_srepr == _srepr(am.phi_semantic(target))
            and self.source_phi_srepr == self.target_phi_srepr
            and all(am.semantic_face_product(source.semantic, identifier) == 0
                    for identifier in source_selected_ids)
            and all(am.semantic_face_product(target.semantic, identifier) == 0
                    for identifier in target_selected_ids)
            and (
                not check_inverse
                or (
                    self.exact_inverse_replay is True
                    and self.inverse_kind is _inverse_kind(self.kind)
                    and _inverse_replays(self)
                )
            )
            and self.occurrence_digest == _sha256(self.canonical_payload)
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return self._verifies(check_inverse=True)


def _kind_shape_and_guard_replay(
    occurrence: GroundZeroPachnerOccurrence,
    source: am.SemanticSphere,
    target: am.SemanticSphere,
) -> bool:
    """Replay the kind-specific bounded source guard from literal incidence.

    This prevents a correctly hashed occurrence from borrowing a schema digest
    while changing a larger disk.  Only the named local edge, face, or vertex
    star is inspected; the complement is compared separately by identity.
    """

    source_ids = tuple(identifier for identifier, _ in occurrence.source_selected_faces)
    target_ids = tuple(identifier for identifier, _ in occurrence.target_selected_faces)
    choice = occurrence.guard.local_choice
    source_edges = _sphere_edges(source)
    target_edges = _sphere_edges(target)
    zero = am.AtomicLabel.zero()
    if occurrence.kind in (
        ZeroPachnerKind.Z22_FORWARD,
        ZeroPachnerKind.Z22_REVERSE,
    ):
        if len(choice) != 4:
            return False
        a, c, b, d = choice
        return (
            len({a, b, c, d}) == 4
            and len(source_ids) == len(target_ids) == 2
            and occurrence.source_disk.semantic_counts == (4, 5, 2)
            and occurrence.target_disk.semantic_counts == (4, 5, 2)
            and occurrence.source_disk.interior_edges == (_edge_support((a, c)),)
            and occurrence.target_disk.interior_edges == (_edge_support((b, d)),)
            and _rotation_equal(occurrence.source_disk.boundary_cycle, (a, b, c, d))
            and _rotation_equal(occurrence.target_disk.boundary_cycle, (a, b, c, d))
            and tuple(sorted(face.identifier for face in _triangle_incident_faces(source, (a, c))))
            == tuple(sorted(source_ids))
            and tuple(sorted(face.identifier for face in _triangle_incident_faces(target, (b, d))))
            == tuple(sorted(target_ids))
            and _edge_support((b, d)) not in source_edges
            and _edge_support((a, c)) not in target_edges
            and occurrence.added_vertices == occurrence.removed_vertices == ()
            and all(source.label_map[vertex] == zero for vertex in (a, b, c, d))
        )
    if occurrence.kind is ZeroPachnerKind.Z13:
        if len(choice) != 4:
            return False
        face_id, x, new_face_1, new_face_2 = choice
        return (
            source_ids == (face_id,)
            and set(target_ids) == {face_id, new_face_1, new_face_2}
            and occurrence.source_disk.semantic_counts == (3, 3, 1)
            and occurrence.target_disk.semantic_counts == (4, 6, 3)
            and occurrence.added_vertices == ((x, "zero"),)
            and occurrence.removed_vertices == ()
            and x not in source.label_map
            and target.label_map.get(x) == zero
            and tuple(sorted(face.identifier for face in target.faces if x in face.cycle))
            == tuple(sorted(target_ids))
            and x not in occurrence.source_disk.boundary_cycle
            and x not in occurrence.target_disk.boundary_cycle
        )
    if occurrence.kind is ZeroPachnerKind.Z31:
        if len(choice) != 5:
            return False
        x, a, b, c, target_face = choice
        incident = tuple(face.identifier for face in source.faces if x in face.cycle)
        return (
            len(source_ids) == 3
            and target_ids == (target_face,)
            and target_face in source_ids
            and occurrence.source_disk.semantic_counts == (4, 6, 3)
            and occurrence.target_disk.semantic_counts == (3, 3, 1)
            and occurrence.removed_vertices == ((x, "zero"),)
            and occurrence.added_vertices == ()
            and source.label_map.get(x) == zero
            and x not in target.label_map
            and tuple(sorted(incident)) == tuple(sorted(source_ids))
            and _rotation_equal(occurrence.source_disk.boundary_cycle, (a, b, c))
            and _rotation_equal(occurrence.target_disk.boundary_cycle, (a, b, c))
            and not any(
                face.identifier not in source_ids
                and frozenset(face.cycle) == frozenset((a, b, c))
                for face in source.faces
            )
        )
    return False


def _instantiate_declared_inverse_occurrence(
    occurrence: GroundZeroPachnerOccurrence,
    *,
    check_inverse: bool,
) -> GroundZeroPachnerOccurrence:
    target = occurrence.target.rebuild()
    if occurrence.kind in (
        ZeroPachnerKind.Z22_FORWARD,
        ZeroPachnerKind.Z22_REVERSE,
    ):
        _, _, b, d = occurrence.guard.local_choice
        return _instantiate_z22_occurrence(
            target,
            (b, d),
            occurrence.inverse_kind,
            check_inverse=check_inverse,
        )
    if occurrence.kind is ZeroPachnerKind.Z13:
        x = occurrence.added_vertices[0][0]
        source_face_identifier = occurrence.source_selected_faces[0][0]
        return _instantiate_z31_occurrence(
            target,
            x,
            target_face_identifier=source_face_identifier,
            check_inverse=check_inverse,
        )

    x = occurrence.removed_vertices[0][0]
    target_face_identifier = occurrence.target_selected_faces[0][0]
    face = target.semantic.face_map[target_face_identifier]
    a, b, c = face.cycle
    source_face_map = dict(occurrence.source_selected_faces)

    def matching_identifier(cycle: tuple[int, int, int]) -> int:
        matches = tuple(
            identifier for identifier, source_cycle in source_face_map.items()
            if _rotation_equal(source_cycle, cycle)
        )
        if len(matches) != 1:
            raise ValueError("the Z31 inverse face transport is not unique")
        return matches[0]

    assignment = (
        matching_identifier((a, b, x)),
        matching_identifier((b, c, x)),
        matching_identifier((c, a, x)),
    )
    fresh_identifiers = tuple(
        identifier for identifier in assignment
        if identifier != target_face_identifier
    )
    if len(fresh_identifiers) != 2:
        raise ValueError("the Z31 inverse did not expose two fresh face names")
    return _instantiate_z13_occurrence(
        target,
        target_face_identifier,
        new_vertex_identifier=x,
        new_face_identifiers=fresh_identifiers,
        target_face_identifier_assignment=assignment,
        check_inverse=check_inverse,
    )


def _inverse_replays(occurrence: GroundZeroPachnerOccurrence) -> bool:
    """Instantiate the declared inverse schema and compare literal endpoints.

    The inverse is built with its own bounded source guard, disk records, and
    schema digest.  Its nested inverse check is disabled only while closing
    this two-cycle; every other occurrence invariant is replayed.
    """

    try:
        inverse = _instantiate_declared_inverse_occurrence(
            occurrence, check_inverse=False
        )
    except (TypeError, ValueError, KeyError, IndexError, AssertionError):
        return False
    return (
        inverse.kind is occurrence.inverse_kind
        and inverse.inverse_kind is occurrence.kind
        and inverse.exact_inverse_replay is True
        and inverse.schema_digest
        == _build_schema_cell(occurrence.inverse_kind).schema_digest
        and inverse._verifies(check_inverse=False)
        and inverse.source == occurrence.target
        and inverse.target == occurrence.source
    )


def _build_occurrence(
    kind: ZeroPachnerKind,
    source_macroball: am.Macroball,
    target_sphere: am.SemanticSphere,
    source_face_ids: tuple[int, ...],
    target_face_ids: tuple[int, ...],
    local_choice: tuple[int, ...],
    added_vertices: tuple[tuple[int, str], ...] = (),
    removed_vertices: tuple[tuple[int, str], ...] = (),
    *,
    check_inverse: bool = True,
) -> GroundZeroPachnerOccurrence:
    target_macroball = am.canonical_macroball(
        target_sphere, source_macroball.evidence.origin
    )
    source_snapshot = MacroballSnapshot.from_macroball(source_macroball)
    target_snapshot = MacroballSnapshot.from_macroball(target_macroball)
    source_disk = _build_disk(source_macroball.semantic, source_face_ids)
    target_disk = _build_disk(target_sphere, target_face_ids)
    if not source_disk.all_vertices_zero or not target_disk.all_vertices_zero:
        raise ValueError("a Work-109 occurrence requires a literally all-zero changed disk")
    if source_disk.boundary_cycle != target_disk.boundary_cycle:
        raise ValueError("source and target disks do not share one oriented frontier")
    schema = _build_schema_cell(kind)
    guard_provisional = SourceStructuralGuard(
        kind,
        source_snapshot.digest,
        local_choice,
        schema.source_structural_guards,
        False,
        False,
        False,
        "",
    )
    guard = SourceStructuralGuard(
        guard_provisional.kind,
        guard_provisional.source_snapshot_digest,
        guard_provisional.local_choice,
        guard_provisional.checked_facts,
        guard_provisional.uses_requested_target,
        guard_provisional.uses_phi_oracle,
        guard_provisional.uses_unbounded_star_metavariable,
        _sha256(guard_provisional.canonical_payload),
    )
    source_faces = source_macroball.semantic.face_map
    target_faces = target_sphere.face_map
    source_selected = tuple(
        (identifier, source_faces[identifier].cycle) for identifier in source_face_ids
    )
    target_selected = tuple(
        (identifier, target_faces[identifier].cycle) for identifier in target_face_ids
    )
    unchanged = tuple(sorted(set(source_faces) - set(source_face_ids)))
    provisional = GroundZeroPachnerOccurrence(
        kind,
        schema.schema_digest,
        source_snapshot,
        target_snapshot,
        source_disk,
        target_disk,
        source_selected,
        target_selected,
        unchanged,
        added_vertices,
        removed_vertices,
        guard,
        _srepr(am.phi_semantic(source_macroball)),
        _srepr(am.phi_semantic(target_macroball)),
        True,
        _inverse_kind(kind),
        "",
    )
    result = GroundZeroPachnerOccurrence(
        provisional.kind,
        provisional.schema_digest,
        provisional.source,
        provisional.target,
        provisional.source_disk,
        provisional.target_disk,
        provisional.source_selected_faces,
        provisional.target_selected_faces,
        provisional.unchanged_face_ids,
        provisional.added_vertices,
        provisional.removed_vertices,
        provisional.guard,
        provisional.source_phi_srepr,
        provisional.target_phi_srepr,
        provisional.exact_inverse_replay,
        provisional.inverse_kind,
        _sha256(provisional.canonical_payload),
    )
    if not result._verifies(check_inverse=check_inverse):
        raise AssertionError("a Work-109 ground occurrence failed replay")
    return result


def _triangle_incident_faces(
    sphere: am.SemanticSphere,
    edge: tuple[int, int],
) -> tuple[am.SemanticFace, ...]:
    support = frozenset(edge)
    return tuple(face for face in sphere.faces if support in face.undirected_edges)


def _instantiate_z22_occurrence(
    source: am.SemanticSphere | am.Macroball,
    diagonal: tuple[int, int],
    kind: ZeroPachnerKind,
    *,
    check_inverse: bool = True,
) -> GroundZeroPachnerOccurrence:
    macroball = _as_macroball(source)
    sphere = macroball.semantic
    if (
        type(diagonal) is not tuple
        or len(diagonal) != 2
        or any(type(vertex) is not int for vertex in diagonal)
        or diagonal[0] == diagonal[1]
    ):
        raise TypeError("Z22 needs one ordered source diagonal")
    a, c = diagonal
    incident = _triangle_incident_faces(sphere, (a, c))
    if len(incident) != 2 or any(len(face.cycle) != 3 for face in incident):
        raise ValueError("the Z22 source diagonal needs exactly two incident triangles")
    face_ac = next((face for face in incident if (a, c) in face.directed_edges), None)
    face_ca = next((face for face in incident if (c, a) in face.directed_edges), None)
    if face_ac is None or face_ca is None:
        raise ValueError("the Z22 source triangles have incompatible orientations")
    cycle_ac = _rotate_to(face_ac.cycle, a)
    cycle_ca = _rotate_to(face_ca.cycle, a)
    if cycle_ac[1] != c or cycle_ca[2] != c:
        raise ValueError("the selected diagonal did not occupy the expected oriented corners")
    d = cycle_ac[2]
    b = cycle_ca[1]
    if len({a, b, c, d}) != 4:
        raise ValueError("a Z22 quadrilateral needs four distinct vertices")
    if _edge_support((b, d)) in _sphere_edges(sphere):
        raise ValueError("the opposite Z22 diagonal is already present")
    if any(sphere.label_map[vertex] != am.AtomicLabel.zero()
           for vertex in (a, b, c, d)):
        raise ValueError("Z22 is admitted only on a literally all-zero quadrilateral")
    source_ids = (face_ca.identifier, face_ac.identifier)
    # The reverse directed schema transports the two internal face names
    # contragrediently.  With this direction-aware assignment, applying the
    # declared inverse schema restores the literal face-id/cycle association,
    # rather than merely an oriented-isomorphic disk.
    target_faces = (
        (
            face_ac.identifier if kind is ZeroPachnerKind.Z22_REVERSE
            else face_ca.identifier,
            (b, c, d),
        ),
        (
            face_ca.identifier if kind is ZeroPachnerKind.Z22_REVERSE
            else face_ac.identifier,
            (b, d, a),
        ),
    )
    target = _replace_semantic_sphere(sphere, source_ids, target_faces)
    return _build_occurrence(
        kind,
        macroball,
        target,
        source_ids,
        tuple(identifier for identifier, _ in target_faces),
        (a, c, b, d),
        check_inverse=check_inverse,
    )


def instantiate_z22(
    source: am.SemanticSphere | am.Macroball,
    diagonal: tuple[int, int],
    *,
    reverse_schema: bool = False,
) -> "CertifiedZeroPachnerStep":
    kind = ZeroPachnerKind.Z22_REVERSE if reverse_schema else ZeroPachnerKind.Z22_FORWARD
    occurrence = _instantiate_z22_occurrence(source, diagonal, kind)
    return _certify_step(occurrence)


def _instantiate_z13_occurrence(
    source: am.SemanticSphere | am.Macroball,
    face_identifier: int,
    *,
    new_vertex_identifier: int | None = None,
    new_face_identifiers: tuple[int, int] | None = None,
    target_face_identifier_assignment: tuple[int, int, int] | None = None,
    check_inverse: bool = True,
) -> GroundZeroPachnerOccurrence:
    macroball = _as_macroball(source)
    sphere = macroball.semantic
    if type(face_identifier) is not int or face_identifier not in sphere.face_map:
        raise ValueError("Z13 needs one existing source face")
    face = sphere.face_map[face_identifier]
    if len(face.cycle) != 3:
        raise ValueError("Z13 is triangular")
    if any(sphere.label_map[vertex] != am.AtomicLabel.zero() for vertex in face.cycle):
        raise ValueError("Z13 is admitted only on a literally all-zero triangle")
    if new_vertex_identifier is None:
        new_vertex_identifier = max(sphere.label_map) + 1
    if type(new_vertex_identifier) is not int or new_vertex_identifier < 0:
        raise TypeError("a fresh Z13 vertex identifier must be a nonnegative integer")
    if new_vertex_identifier in sphere.label_map:
        raise ValueError("the Z13 vertex identifier is not fresh")
    if new_face_identifiers is None:
        first = max(sphere.face_map) + 1
        new_face_identifiers = (first, first + 1)
    if (
        type(new_face_identifiers) is not tuple
        or len(new_face_identifiers) != 2
        or any(type(value) is not int or value < 0 for value in new_face_identifiers)
        or len(set(new_face_identifiers)) != 2
        or any(value in sphere.face_map for value in new_face_identifiers)
        or face_identifier in new_face_identifiers
    ):
        raise ValueError("Z13 needs two distinct fresh face identifiers")
    a, b, c = face.cycle
    x = new_vertex_identifier
    f1, f2 = new_face_identifiers
    if target_face_identifier_assignment is None:
        target_face_identifier_assignment = (face_identifier, f1, f2)
    if (
        type(target_face_identifier_assignment) is not tuple
        or len(target_face_identifier_assignment) != 3
        or set(target_face_identifier_assignment) != {face_identifier, f1, f2}
    ):
        raise ValueError("Z13 face transport must biject the three target sectors")
    target_faces = tuple(zip(
        target_face_identifier_assignment,
        ((a, b, x), (b, c, x), (c, a, x)),
    ))
    target = _replace_semantic_sphere(
        sphere,
        (face_identifier,),
        target_faces,
        add_vertices=(am.SemanticVertex(x, am.AtomicLabel.zero()),),
    )
    occurrence = _build_occurrence(
        ZeroPachnerKind.Z13,
        macroball,
        target,
        (face_identifier,),
        tuple(identifier for identifier, _ in target_faces),
        (face_identifier, x, f1, f2),
        added_vertices=((x, "zero"),),
        check_inverse=check_inverse,
    )
    return occurrence


def instantiate_z13(
    source: am.SemanticSphere | am.Macroball,
    face_identifier: int,
    *,
    new_vertex_identifier: int | None = None,
    new_face_identifiers: tuple[int, int] | None = None,
) -> "CertifiedZeroPachnerStep":
    return _certify_step(_instantiate_z13_occurrence(
        source,
        face_identifier,
        new_vertex_identifier=new_vertex_identifier,
        new_face_identifiers=new_face_identifiers,
    ))


def _instantiate_z31_occurrence(
    source: am.SemanticSphere | am.Macroball,
    vertex_identifier: int,
    *,
    target_face_identifier: int | None = None,
    check_inverse: bool = True,
) -> GroundZeroPachnerOccurrence:
    macroball = _as_macroball(source)
    sphere = macroball.semantic
    if type(vertex_identifier) is not int or vertex_identifier not in sphere.label_map:
        raise ValueError("Z31 needs one existing semantic vertex")
    if sphere.label_map[vertex_identifier] != am.AtomicLabel.zero():
        raise ValueError("Z31 deletes only a literally zero-labelled vertex")
    incident = tuple(face for face in sphere.faces if vertex_identifier in face.cycle)
    if len(incident) != 3 or any(len(face.cycle) != 3 for face in incident):
        raise ValueError("the deleted Z31 vertex must have complete triangular link")
    source_ids = tuple(sorted(face.identifier for face in incident))
    disk = _build_disk(sphere, source_ids)
    if len(disk.boundary_cycle) != 3:
        raise ValueError("the complete Z31 link is not one outer triangle")
    if any(sphere.label_map[vertex] != am.AtomicLabel.zero()
           for vertex in disk.boundary_cycle):
        raise ValueError("Z31 is admitted only on a literally all-zero star")
    outer_support = frozenset(disk.boundary_cycle)
    if any(
        face.identifier not in source_ids and frozenset(face.cycle) == outer_support
        for face in sphere.faces
    ):
        raise ValueError("the Z31 replacement triangle already exists in the complement")
    if target_face_identifier is None:
        target_face_identifier = min(source_ids)
    if type(target_face_identifier) is not int or target_face_identifier not in source_ids:
        raise ValueError("the Z31 target face must reuse one removed face identifier")
    # Rotate the outer face so the retained face identifier is attached to
    # the same star triangle that a literal inverse Z13 will retain.  This is
    # naming data, not a geometric change; `_build_disk` still derives the
    # same canonical oriented boundary cycle at both endpoints.
    retained = sphere.face_map[target_face_identifier]
    boundary_cycle = disk.boundary_cycle
    rotated_boundary = None
    for index in range(3):
        candidate = boundary_cycle[index:] + boundary_cycle[:index]
        if _rotation_equal(retained.cycle, (candidate[0], candidate[1], vertex_identifier)):
            rotated_boundary = candidate
            break
    if rotated_boundary is None:
        raise ValueError("the retained Z31 face does not meet one oriented frontier edge")
    target_faces = ((target_face_identifier, rotated_boundary),)
    target = _replace_semantic_sphere(
        sphere,
        source_ids,
        target_faces,
        remove_vertices=(vertex_identifier,),
    )
    occurrence = _build_occurrence(
        ZeroPachnerKind.Z31,
        macroball,
        target,
        source_ids,
        (target_face_identifier,),
        (vertex_identifier, *disk.boundary_cycle, target_face_identifier),
        removed_vertices=((vertex_identifier, "zero"),),
        check_inverse=check_inverse,
    )
    return occurrence


def instantiate_z31(
    source: am.SemanticSphere | am.Macroball,
    vertex_identifier: int,
    *,
    target_face_identifier: int | None = None,
) -> "CertifiedZeroPachnerStep":
    return _certify_step(_instantiate_z31_occurrence(
        source,
        vertex_identifier,
        target_face_identifier=target_face_identifier,
    ))


def instantiate_inverse(
    value: GroundZeroPachnerOccurrence | "CertifiedZeroPachnerStep",
) -> "CertifiedZeroPachnerStep":
    """Build the literal occurrence of the declared inverse schema.

    Face and vertex identifiers are transported from the forward occurrence;
    the result therefore composes by snapshot equality, not only up to an
    oriented cellular isomorphism.
    """

    occurrence = value.occurrence if type(value) is CertifiedZeroPachnerStep else value
    if type(occurrence) is not GroundZeroPachnerOccurrence:
        raise TypeError("an inverse replay needs a certified zero-Pachner occurrence")
    inverse = _instantiate_declared_inverse_occurrence(
        occurrence, check_inverse=True
    )
    if inverse.source != occurrence.target or inverse.target != occurrence.source:
        raise AssertionError("the declared inverse occurrence did not compose literally")
    return _certify_step(inverse)


def _sector_tetrahedra(
    macroball: am.Macroball,
    face_ids: tuple[int, ...],
) -> tuple[tuple[tuple[str, int], ...], ...]:
    selected = set(face_ids)
    rows = []
    for tetrahedron in macroball.carrier.tetrahedra:
        owners = tuple(
            vertex.owner_face
            for vertex in tetrahedron.vertices
            if type(vertex) is am.BoundaryMeshVertex
        )
        if len(owners) != 1:
            raise ValueError("a canonical-cone tetrahedron lost its unique face centre")
        if owners[0] in selected:
            rows.append(_tetrahedron_token(tetrahedron))
    return tuple(sorted(rows))


def _complement_tetrahedra(
    macroball: am.Macroball,
    face_ids: tuple[int, ...],
) -> tuple[tuple[tuple[str, int], ...], ...]:
    selected = set(face_ids)
    rows = []
    for tetrahedron in macroball.carrier.tetrahedra:
        owners = tuple(
            vertex.owner_face
            for vertex in tetrahedron.vertices
            if type(vertex) is am.BoundaryMeshVertex
        )
        if len(owners) != 1:
            raise ValueError("a canonical-cone tetrahedron lost its unique face centre")
        if owners[0] not in selected:
            rows.append(_tetrahedron_token(tetrahedron))
    return tuple(sorted(rows))


def _cone_sector_is_ball(
    disk: CollaredSemanticDisk,
    sector: tuple[tuple[tuple[str, int], ...], ...],
) -> bool:
    apex = ("interior", 0)
    expected_supports = tuple(sorted(
        tuple(sorted((apex, *triangle))) for triangle in disk.tau_triangles
    ))
    sector_supports = tuple(sorted(tuple(sorted(tetrahedron)) for tetrahedron in sector))
    if (
        sector_supports != expected_supports
        or any(len(tetrahedron) != 4 for tetrahedron in sector)
    ):
        return False
    closure = _closure_map(sector)
    if not closure or 3 not in closure:
        return False
    triangle_incidence: Counter[tuple[tuple[str, int], ...]] = Counter()
    tet_rows = list(sector)
    dual: dict[int, set[int]] = defaultdict(set)
    owner: dict[tuple[tuple[str, int], ...], list[int]] = defaultdict(list)
    for index, tetrahedron in enumerate(tet_rows):
        support = tuple(sorted(tetrahedron))
        for triangle in itertools.combinations(support, 3):
            triangle_incidence[triangle] += 1
            owner[triangle].append(index)
    if any(value not in (1, 2) for value in triangle_incidence.values()):
        return False
    for rows in owner.values():
        if len(rows) == 2:
            left, right = rows
            dual[left].add(right)
            dual[right].add(left)
    if not _connected(set(range(len(tet_rows))), dual):
        return False
    boundary_triangles = tuple(
        triangle for triangle, count in triangle_incidence.items() if count == 1
    )
    boundary_edges: Counter[tuple[tuple[str, int], ...]] = Counter()
    boundary_vertices = set()
    for triangle in boundary_triangles:
        boundary_vertices.update(triangle)
        for edge in itertools.combinations(triangle, 2):
            boundary_edges[edge] += 1
    if any(value != 2 for value in boundary_edges.values()):
        return False
    boundary_euler = (
        len(boundary_vertices) - len(boundary_edges) + len(boundary_triangles)
    )
    ball_euler = sum(
        ((-1) ** dimension) * len(rows) for dimension, rows in closure.items()
    )
    return boundary_euler == 2 and ball_euler == 1


@dataclass(frozen=True)
class CanonicalConeSectorLift:
    occurrence_digest: str
    source_sector: tuple[tuple[tuple[str, int], ...], ...]
    target_sector: tuple[tuple[tuple[str, int], ...], ...]
    source_complement: tuple[tuple[tuple[str, int], ...], ...]
    target_complement: tuple[tuple[tuple[str, int], ...], ...]
    common_frontier_cone: tuple[
        tuple[int, tuple[tuple[tuple[str, int], ...], ...]], ...
    ]
    source_intersection: tuple[
        tuple[int, tuple[tuple[tuple[str, int], ...], ...]], ...
    ]
    target_intersection: tuple[
        tuple[int, tuple[tuple[tuple[str, int], ...], ...]], ...
    ]
    source_sector_is_certified_ball: bool
    target_sector_is_certified_ball: bool
    unchanged_complement_literal: bool
    exact_carrier_replacement: bool
    construction_theorem: str
    formal_relative_theorem: str
    lift_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work109-canonical-cone-sector-lift-v1",
            self.occurrence_digest,
            self.source_sector,
            self.target_sector,
            self.source_complement,
            self.target_complement,
            self.common_frontier_cone,
            self.source_intersection,
            self.target_intersection,
            self.source_sector_is_certified_ball,
            self.target_sector_is_certified_ball,
            self.unchanged_complement_literal,
            self.exact_carrier_replacement,
            self.construction_theorem,
            self.formal_relative_theorem,
        )

    @lru_cache(maxsize=None)
    def verifies(self, occurrence: GroundZeroPachnerOccurrence) -> bool:
        if not occurrence.verifies():
            return False
        source = occurrence.source.rebuild()
        target = occurrence.target.rebuild()
        source_ids = tuple(identifier for identifier, _ in occurrence.source_selected_faces)
        target_ids = tuple(identifier for identifier, _ in occurrence.target_selected_faces)
        source_sector = _sector_tetrahedra(source, source_ids)
        target_sector = _sector_tetrahedra(target, target_ids)
        source_complement = _complement_tetrahedra(source, source_ids)
        target_complement = _complement_tetrahedra(target, target_ids)
        common = _frontier_cone_closure(occurrence.source_disk.boundary_cycle)
        source_intersection = _closure_intersection(source_sector, source_complement)
        target_intersection = _closure_intersection(target_sector, target_complement)
        replacement = tuple(sorted((*source_complement, *target_sector)))
        target_full = tuple(sorted(
            _tetrahedron_token(tetrahedron)
            for tetrahedron in target.carrier.tetrahedra
        ))
        return (
            self.occurrence_digest == occurrence.occurrence_digest
            and self.source_sector == source_sector
            and self.target_sector == target_sector
            and self.source_complement == source_complement
            and self.target_complement == target_complement
            and self.common_frontier_cone == common
            and self.source_intersection == source_intersection == common
            and self.target_intersection == target_intersection == common
            and self.source_sector_is_certified_ball
            is _cone_sector_is_ball(occurrence.source_disk, source_sector)
            is True
            and self.target_sector_is_certified_ball
            is _cone_sector_is_ball(occurrence.target_disk, target_sector)
            is True
            and self.unchanged_complement_literal
            is (source_complement == target_complement)
            is True
            and self.exact_carrier_replacement
            is (replacement == target_full)
            is True
            and target.carrier == am.canonical_carrier(target.semantic)
            and self.construction_theorem == _CONE_DISK_BALL_THEOREM
            and self.formal_relative_theorem == _LEAN_RELATIVE_THEOREM
            and self.lift_digest == _sha256(self.canonical_payload)
        )


def _build_sector_lift(
    occurrence: GroundZeroPachnerOccurrence,
) -> CanonicalConeSectorLift:
    source = occurrence.source.rebuild()
    target = occurrence.target.rebuild()
    source_ids = tuple(identifier for identifier, _ in occurrence.source_selected_faces)
    target_ids = tuple(identifier for identifier, _ in occurrence.target_selected_faces)
    source_sector = _sector_tetrahedra(source, source_ids)
    target_sector = _sector_tetrahedra(target, target_ids)
    source_complement = _complement_tetrahedra(source, source_ids)
    target_complement = _complement_tetrahedra(target, target_ids)
    common = _frontier_cone_closure(occurrence.source_disk.boundary_cycle)
    source_intersection = _closure_intersection(source_sector, source_complement)
    target_intersection = _closure_intersection(target_sector, target_complement)
    replacement = tuple(sorted((*source_complement, *target_sector)))
    target_full = tuple(sorted(
        _tetrahedron_token(tetrahedron) for tetrahedron in target.carrier.tetrahedra
    ))
    provisional = CanonicalConeSectorLift(
        occurrence.occurrence_digest,
        source_sector,
        target_sector,
        source_complement,
        target_complement,
        common,
        source_intersection,
        target_intersection,
        _cone_sector_is_ball(occurrence.source_disk, source_sector),
        _cone_sector_is_ball(occurrence.target_disk, target_sector),
        source_complement == target_complement,
        replacement == target_full,
        _CONE_DISK_BALL_THEOREM,
        _LEAN_RELATIVE_THEOREM,
        "",
    )
    result = CanonicalConeSectorLift(
        provisional.occurrence_digest,
        provisional.source_sector,
        provisional.target_sector,
        provisional.source_complement,
        provisional.target_complement,
        provisional.common_frontier_cone,
        provisional.source_intersection,
        provisional.target_intersection,
        provisional.source_sector_is_certified_ball,
        provisional.target_sector_is_certified_ball,
        provisional.unchanged_complement_literal,
        provisional.exact_carrier_replacement,
        provisional.construction_theorem,
        provisional.formal_relative_theorem,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(occurrence):
        raise AssertionError("a Work-109 canonical cone-sector lift failed replay")
    return result


@dataclass(frozen=True)
class CertifiedZeroPachnerStep:
    occurrence: GroundZeroPachnerOccurrence
    lift: CanonicalConeSectorLift
    step_digest: str

    @property
    def source(self) -> MacroballSnapshot:
        return self.occurrence.source

    @property
    def target(self) -> MacroballSnapshot:
        return self.occurrence.target

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.occurrence.occurrence_digest,
            self.lift.lift_digest,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return (
            self.occurrence.verifies()
            and self.lift.verifies(self.occurrence)
            and self.lift.occurrence_digest == self.occurrence.occurrence_digest
            and self.step_digest == _sha256(self.canonical_payload)
        )


def _certify_step(occurrence: GroundZeroPachnerOccurrence) -> CertifiedZeroPachnerStep:
    lift = _build_sector_lift(occurrence)
    provisional = CertifiedZeroPachnerStep(occurrence, lift, "")
    result = CertifiedZeroPachnerStep(
        provisional.occurrence,
        provisional.lift,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-109 certified step failed replay")
    return result


@dataclass(frozen=True)
class TetrahedralReindexFamily:
    """Bounded structural equation for all-zero oriented tetrahedra.

    The frozen v2 registry contains only two ground equations.  Work 109 adds
    this one explicit schema family so a terminal tetrahedron is not silently
    identified with K0 by an unregistered isomorphism.
    """

    identifier: str
    generator_level: str
    semantic_cell_profile: tuple[int, int, int]
    canonical_carrier_profile: tuple[int, int]
    label_requirement: str
    orientation_requirement: str
    bound_policy: str
    structural_cost: int
    family_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work109-tetrahedral-reindex-family-v1",
            self.identifier,
            self.generator_level,
            self.semantic_cell_profile,
            self.canonical_carrier_profile,
            self.label_requirement,
            self.orientation_requirement,
            self.bound_policy,
            self.structural_cost,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        return (
            self.identifier == TETRAHEDRAL_REINDEX_FAMILY_IDENTIFIER
            and self.generator_level == "structural-schema-family"
            and self.semantic_cell_profile == (4, 6, 4)
            and self.canonical_carrier_profile == (12, 12)
            and self.label_requirement == "all four semantic labels are literal zero"
            and self.orientation_requirement
            == "explicit orientation-preserving vertex and face bijections"
            and self.bound_policy == "uniform whole-sphere bound: 4 vertices, 6 edges, 4 faces"
            and self.structural_cost == 0
            and self.family_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def _build_tetrahedral_reindex_family() -> TetrahedralReindexFamily:
    provisional = TetrahedralReindexFamily(
        TETRAHEDRAL_REINDEX_FAMILY_IDENTIFIER,
        "structural-schema-family",
        (4, 6, 4),
        (12, 12),
        "all four semantic labels are literal zero",
        "explicit orientation-preserving vertex and face bijections",
        "uniform whole-sphere bound: 4 vertices, 6 edges, 4 faces",
        0,
        "",
    )
    result = TetrahedralReindexFamily(
        provisional.identifier,
        provisional.generator_level,
        provisional.semantic_cell_profile,
        provisional.canonical_carrier_profile,
        provisional.label_requirement,
        provisional.orientation_requirement,
        provisional.bound_policy,
        provisional.structural_cost,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-109 structural reindex family failed replay")
    return result


@dataclass(frozen=True)
class CollaredV3Presentation:
    identifier: str
    audit6_contract_digest: str
    predecessor_identifier: str
    predecessor_digest: str
    schema_cells: tuple[CollaredSchemaCell, ...]
    reversible_family_ids: tuple[str, ...]
    retained_v2_horizontal_digest: str
    retained_v2_directed_count: int
    retained_v2_structural_count: int
    tetrahedral_reindex_family: TetrahedralReindexFamily
    locality_kind: str
    permitted_whiskering: tuple[str, ...]
    presentation_digest: str
    nonclaims: tuple[str, ...]

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work109-collared-v3-presentation-v1",
            self.identifier,
            self.audit6_contract_digest,
            self.predecessor_identifier,
            self.predecessor_digest,
            tuple(row.schema_digest for row in self.schema_cells),
            self.reversible_family_ids,
            self.retained_v2_horizontal_digest,
            self.retained_v2_directed_count,
            self.retained_v2_structural_count,
            self.tetrahedral_reindex_family.family_digest,
            self.locality_kind,
            self.permitted_whiskering,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        contract = gc.build_global_completion_contract()
        predecessor = vp.build_versioned_presentation_report()
        expected = tuple(_build_schema_cell(kind) for kind in ZeroPachnerKind)
        return (
            contract.verifies()
            and self.identifier == COLLARED_PRESENTATION_IDENTIFIER
            and self.audit6_contract_digest == contract.contract_digest
            and self.predecessor_identifier == predecessor.total.identifier
            == gc.PREDECESSOR_PRESENTATION
            and self.predecessor_digest == predecessor.total.total_digest
            == gc.PREDECESSOR_PRESENTATION_DIGEST
            and self.schema_cells == expected
            and all(row.verifies() for row in self.schema_cells)
            and self.reversible_family_ids
            == ("Mh/v3/collared-zero/Z22", "Mh/v3/collared-zero/Z13-Z31")
            and {row.family_identifier for row in self.schema_cells}
            == set(self.reversible_family_ids)
            and all(
                next(cell for cell in self.schema_cells
                     if cell.local_schema.identifier == row.inverse_identifier)
                .inverse_identifier == row.local_schema.identifier
                for row in self.schema_cells
            )
            and self.retained_v2_horizontal_digest
            == predecessor.total.horizontal.presentation_digest
            and self.retained_v2_directed_count
            == len(predecessor.total.horizontal.semantic_generators) == 4
            and self.retained_v2_structural_count
            == predecessor.total.computad.structural_equation_count == 2
            and self.tetrahedral_reindex_family
            == _build_tetrahedral_reindex_family()
            and self.tetrahedral_reindex_family.verifies()
            and self.locality_kind == "finite-relative-disk/full-oriented-edge-interface"
            and self.permitted_whiskering
            == ("arbitrary literal unchanged semantic complement",)
            and self.nonclaims == (
                "the v3 zero-Pachner families are restricted to literally all-zero triangular disks",
                "bipyramid normalization does not prove arbitrary-sphere or geometric-kernel completeness",
                "the new cells and bounded tetrahedral structural family version rather than invalidate the exact v1 and v2 no-path theorems",
                "component completeness, coherence, and finite derivation type remain unproved",
            )
            and self.presentation_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_collared_v3_presentation() -> CollaredV3Presentation:
    contract = gc.build_global_completion_contract()
    predecessor = vp.build_versioned_presentation_report()
    schemas = tuple(_build_schema_cell(kind) for kind in ZeroPachnerKind)
    nonclaims = (
        "the v3 zero-Pachner families are restricted to literally all-zero triangular disks",
        "bipyramid normalization does not prove arbitrary-sphere or geometric-kernel completeness",
        "the new cells and bounded tetrahedral structural family version rather than invalidate the exact v1 and v2 no-path theorems",
        "component completeness, coherence, and finite derivation type remain unproved",
    )
    provisional = CollaredV3Presentation(
        COLLARED_PRESENTATION_IDENTIFIER,
        contract.contract_digest,
        predecessor.total.identifier,
        predecessor.total.total_digest,
        schemas,
        ("Mh/v3/collared-zero/Z22", "Mh/v3/collared-zero/Z13-Z31"),
        predecessor.total.horizontal.presentation_digest,
        len(predecessor.total.horizontal.semantic_generators),
        predecessor.total.computad.structural_equation_count,
        _build_tetrahedral_reindex_family(),
        "finite-relative-disk/full-oriented-edge-interface",
        ("arbitrary literal unchanged semantic complement",),
        "",
        nonclaims,
    )
    result = CollaredV3Presentation(
        provisional.identifier,
        provisional.audit6_contract_digest,
        provisional.predecessor_identifier,
        provisional.predecessor_digest,
        provisional.schema_cells,
        provisional.reversible_family_ids,
        provisional.retained_v2_horizontal_digest,
        provisional.retained_v2_directed_count,
        provisional.retained_v2_structural_count,
        provisional.tetrahedral_reindex_family,
        provisional.locality_kind,
        provisional.permitted_whiskering,
        _sha256(provisional.canonical_payload),
        provisional.nonclaims,
    )
    if not result.verifies():
        raise AssertionError("the Work-109 v3 presentation failed replay")
    return result


def _find_oriented_tetra_iso(
    source: am.SemanticSphere,
    target: am.SemanticSphere,
) -> am.OrientedCellularIsomorphism:
    if len(source.vertices) != len(target.vertices) or len(source.faces) != len(target.faces):
        raise ValueError("tetrahedral reindexing needs equal cell counts")
    source_ids = tuple(sorted(source.label_map))
    target_ids = tuple(sorted(target.label_map))
    target_faces = target.face_map
    for image in itertools.permutations(target_ids):
        vertex_map = dict(zip(source_ids, image))
        if any(source.label_map[old] != target.label_map[new]
               for old, new in vertex_map.items()):
            continue
        face_pairs = []
        used = set()
        valid = True
        for source_face in source.faces:
            mapped = tuple(vertex_map[vertex] for vertex in source_face.cycle)
            matches = tuple(
                identifier for identifier, face in target_faces.items()
                if identifier not in used and _rotation_equal(mapped, face.cycle)
            )
            if len(matches) != 1:
                valid = False
                break
            used.add(matches[0])
            face_pairs.append((source_face.identifier, matches[0]))
        if valid:
            certificate = am.OrientedCellularIsomorphism(
                tuple(sorted(vertex_map.items())), tuple(sorted(face_pairs))
            )
            if certificate.verifies(source, target):
                return certificate
    raise ValueError("no orientation-preserving labelled tetrahedral reindexing exists")


@dataclass(frozen=True)
class TetrahedralReindexCertificate:
    family_identifier: str
    family_digest: str
    source: MacroballSnapshot
    target: MacroballSnapshot
    isomorphism: am.OrientedCellularIsomorphism
    source_tau_triangles: int
    target_tau_triangles: int
    source_carrier_tetrahedra: int
    target_carrier_tetrahedra: int
    structural_cost: int
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work109-ground-tetrahedral-reindex-v1",
            self.family_identifier,
            self.family_digest,
            self.source.digest,
            self.target.digest,
            self.isomorphism.vertex_map,
            self.isomorphism.face_map,
            self.source_tau_triangles,
            self.target_tau_triangles,
            self.source_carrier_tetrahedra,
            self.target_carrier_tetrahedra,
            self.structural_cost,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        family = _build_tetrahedral_reindex_family()
        try:
            source = self.source.rebuild()
            target = self.target.rebuild()
        except (TypeError, ValueError):
            return False
        return (
            family.verifies()
            and self.family_identifier == family.identifier
            and self.family_digest == family.family_digest
            and len(source.semantic.vertices) == len(target.semantic.vertices) == 4
            and len(source.semantic.faces) == len(target.semantic.faces) == 4
            and source.semantic.edge_count == target.semantic.edge_count == 6
            and all(label == am.AtomicLabel.zero()
                    for label in source.semantic.label_map.values())
            and all(label == am.AtomicLabel.zero()
                    for label in target.semantic.label_map.values())
            and self.isomorphism.verifies(source.semantic, target.semantic)
            and self.source_tau_triangles == len(am.tau(source.semantic).triangles)
            and self.target_tau_triangles == len(am.tau(target.semantic).triangles)
            and self.source_tau_triangles == self.target_tau_triangles == 12
            and self.source_carrier_tetrahedra == len(source.carrier.tetrahedra)
            and self.target_carrier_tetrahedra == len(target.carrier.tetrahedra)
            and self.source_carrier_tetrahedra == self.target_carrier_tetrahedra == 12
            and self.structural_cost == family.structural_cost == 0
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _build_terminal_reindex(source: am.Macroball) -> TetrahedralReindexCertificate:
    target = pc.tetra_macroball(pc.K0_BITS)
    iso = _find_oriented_tetra_iso(source.semantic, target.semantic)
    provisional = TetrahedralReindexCertificate(
        _build_tetrahedral_reindex_family().identifier,
        _build_tetrahedral_reindex_family().family_digest,
        MacroballSnapshot.from_macroball(source),
        MacroballSnapshot.from_macroball(target),
        iso,
        len(am.tau(source.semantic).triangles),
        len(am.tau(target.semantic).triangles),
        len(source.carrier.tetrahedra),
        len(target.carrier.tetrahedra),
        0,
        "",
    )
    result = TetrahedralReindexCertificate(
        provisional.family_identifier,
        provisional.family_digest,
        provisional.source,
        provisional.target,
        provisional.isomorphism,
        provisional.source_tau_triangles,
        provisional.target_tau_triangles,
        provisional.source_carrier_tetrahedra,
        provisional.target_carrier_tetrahedra,
        provisional.structural_cost,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-109 terminal reindex failed replay")
    return result


def _semantic_degrees(sphere: am.SemanticSphere) -> tuple[tuple[int, int], ...]:
    adjacency: dict[int, set[int]] = defaultdict(set)
    for face in sphere.faces:
        for u, v in face.directed_edges:
            adjacency[u].add(v)
            adjacency[v].add(u)
    return tuple(sorted((vertex, len(adjacency[vertex])) for vertex in sphere.label_map))


@dataclass(frozen=True)
class BipyramidMinimalityCertificate:
    equator_size: int
    source_vertices: int
    target_vertices: int
    required_net_vertex_deletions: int
    initial_degree_three_vertices: tuple[int, ...]
    required_opening_steps: int
    required_relabel_steps: int
    topology_lower_bound: int
    total_lower_bound: int
    achieved_topology_length: int
    achieved_total_length: int
    shortest_in_declared_v3: bool
    proof_lines: tuple[str, ...]
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.equator_size,
            self.source_vertices,
            self.target_vertices,
            self.required_net_vertex_deletions,
            self.initial_degree_three_vertices,
            self.required_opening_steps,
            self.required_relabel_steps,
            self.topology_lower_bound,
            self.total_lower_bound,
            self.achieved_topology_length,
            self.achieved_total_length,
            self.shortest_in_declared_v3,
            self.proof_lines,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if type(self.equator_size) is not int or self.equator_size < 3:
            return False
        source = vk.all_zero_bipyramid_macroball(self.equator_size)
        degrees = _semantic_degrees(source.semantic)
        degree_three = tuple(vertex for vertex, degree in degrees if degree == 3)
        expected_opening = 0 if self.equator_size == 3 else 1
        expected_topology = 1 if self.equator_size == 3 else self.equator_size - 1
        expected_total = 3 if self.equator_size == 3 else self.equator_size + 1
        return (
            self.source_vertices == len(source.semantic.vertices)
            == self.equator_size + 2
            and self.target_vertices == 4
            and self.required_net_vertex_deletions
            == self.source_vertices - self.target_vertices
            == self.equator_size - 2
            and self.initial_degree_three_vertices == degree_three
            and ((self.equator_size == 3 and len(degree_three) == 2)
                 or (self.equator_size >= 4 and degree_three == ()))
            and self.required_opening_steps == expected_opening
            and self.required_relabel_steps == 2
            and self.topology_lower_bound
            == self.required_net_vertex_deletions + self.required_opening_steps
            == expected_topology
            and self.total_lower_bound
            == self.topology_lower_bound + self.required_relabel_steps
            == expected_total
            and self.achieved_topology_length == expected_topology
            and self.achieved_total_length == expected_total
            and self.shortest_in_declared_v3 is True
            and self.proof_lines == (
                "Z31 changes the semantic vertex count by minus one, Z13 by plus one, and Z22 plus inherited relabelling and structural steps by zero",
                "reducing n+2 semantic vertices to four therefore requires at least n-2 net Z31 deletions",
                "for n>=4 the initial bipyramid has no degree-three vertex, so at least one nondeleting topology step precedes the first Z31 deletion",
                "zero-Pachner and structural steps preserve the all-zero label multiset while G(empty) has two one labels, so the exact Work-105 lower bound requires two inherited relabel steps",
                "the compiled path attains all applicable lower bounds",
            )
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


def _build_minimality(n: int, topology_length: int) -> BipyramidMinimalityCertificate:
    source = vk.all_zero_bipyramid_macroball(n)
    degree_three = tuple(
        vertex for vertex, degree in _semantic_degrees(source.semantic) if degree == 3
    )
    opening = 0 if n == 3 else 1
    total = 3 if n == 3 else n + 1
    lines = (
        "Z31 changes the semantic vertex count by minus one, Z13 by plus one, and Z22 plus inherited relabelling and structural steps by zero",
        "reducing n+2 semantic vertices to four therefore requires at least n-2 net Z31 deletions",
        "for n>=4 the initial bipyramid has no degree-three vertex, so at least one nondeleting topology step precedes the first Z31 deletion",
        "zero-Pachner and structural steps preserve the all-zero label multiset while G(empty) has two one labels, so the exact Work-105 lower bound requires two inherited relabel steps",
        "the compiled path attains all applicable lower bounds",
    )
    provisional = BipyramidMinimalityCertificate(
        n,
        len(source.semantic.vertices),
        4,
        n - 2,
        degree_three,
        opening,
        2,
        n - 2 + opening,
        total,
        topology_length,
        total,
        True,
        lines,
        "",
    )
    result = BipyramidMinimalityCertificate(
        provisional.equator_size,
        provisional.source_vertices,
        provisional.target_vertices,
        provisional.required_net_vertex_deletions,
        provisional.initial_degree_three_vertices,
        provisional.required_opening_steps,
        provisional.required_relabel_steps,
        provisional.topology_lower_bound,
        provisional.total_lower_bound,
        provisional.achieved_topology_length,
        provisional.achieved_total_length,
        provisional.shortest_in_declared_v3,
        provisional.proof_lines,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-109 bipyramid lower bound failed replay")
    return result


@dataclass(frozen=True)
class BipyramidNormalizationPath:
    equator_size: int
    presentation_digest: str
    source: MacroballSnapshot
    zero_pachner_steps: tuple[CertifiedZeroPachnerStep, ...]
    terminal: MacroballSnapshot
    terminal_reindex: TetrahedralReindexCertificate
    v2_suffix: vkp.CertifiedK0ShortestPath
    topology_length: int
    total_length: int
    shape_trace: tuple[tuple[int, int, int, int, int], ...]
    carrier_tetrahedron_trace: tuple[int, ...]
    maximum_carrier_tetrahedra: int
    minimality: BipyramidMinimalityCertificate
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work109-all-zero-bipyramid-normalization-v1",
            self.equator_size,
            self.presentation_digest,
            self.source.digest,
            tuple(row.step_digest for row in self.zero_pachner_steps),
            self.terminal.digest,
            self.terminal_reindex.certificate_digest,
            self.v2_suffix.certificate_digest,
            self.topology_length,
            self.total_length,
            self.shape_trace,
            self.carrier_tetrahedron_trace,
            self.maximum_carrier_tetrahedra,
            self.minimality.certificate_digest,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if type(self.equator_size) is not int or self.equator_size < 3:
            return False
        presentation = build_collared_v3_presentation()
        source = vk.all_zero_bipyramid_macroball(self.equator_size)
        if not self.zero_pachner_steps or not all(row.verifies() for row in self.zero_pachner_steps):
            return False
        chain = (self.source,) + tuple(row.target for row in self.zero_pachner_steps)
        if any(
            self.zero_pachner_steps[index].source
            != (self.source if index == 0 else self.zero_pachner_steps[index - 1].target)
            for index in range(len(self.zero_pachner_steps))
        ):
            return False
        macroballs = tuple(snapshot.rebuild() for snapshot in chain)
        shapes = tuple(gn.macroball_shape(value).canonical_payload for value in macroballs)
        carrier_trace = tuple(len(value.carrier.tetrahedra) for value in macroballs)
        expected_topology = 1 if self.equator_size == 3 else self.equator_size - 1
        expected_total = 3 if self.equator_size == 3 else self.equator_size + 1
        return (
            self.presentation_digest == presentation.presentation_digest
            and self.source == MacroballSnapshot.from_macroball(source)
            and self.terminal == self.zero_pachner_steps[-1].target
            and len(self.terminal.semantic_vertices) == 4
            and len(self.terminal.semantic_faces) == 4
            and self.terminal_reindex.source == self.terminal
            and self.terminal_reindex.verifies()
            and self.terminal_reindex.family_identifier
            == presentation.tetrahedral_reindex_family.identifier
            and self.terminal_reindex.family_digest
            == presentation.tetrahedral_reindex_family.family_digest
            and self.terminal_reindex.target == self.v2_suffix.source
            and self.v2_suffix == vkp.build_certified_k0_shortest_path()
            and self.v2_suffix.verifies()
            and self.topology_length == len(self.zero_pachner_steps)
            == expected_topology
            and self.total_length
            == self.topology_length + self.terminal_reindex.structural_cost
            + self.v2_suffix.path_length
            == expected_total
            and self.shape_trace == shapes
            and self.carrier_tetrahedron_trace == carrier_trace
            and self.maximum_carrier_tetrahedra
            == max(carrier_trace) == 6 * self.equator_size
            and all(am.U(value) == () and am.phi_semantic(value) == 0
                    for value in macroballs)
            and all(
                (left[0] - right[0], left[1] - right[1],
                 left[2] - right[2], left[3] - right[3],
                 left[4] - right[4])
                in ((0, 0, 0, 0, 0), (1, 3, 2, 6, 6))
                for left, right in zip(self.shape_trace, self.shape_trace[1:])
            )
            and self.minimality.verifies()
            and self.minimality.achieved_total_length == self.total_length
            and self.path_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=None)
def compile_bipyramid_normalization(equator_size: int) -> BipyramidNormalizationPath:
    if type(equator_size) is not int or equator_size < 3:
        raise ValueError("the bipyramid compiler requires an integer n>=3")
    presentation = build_collared_v3_presentation()
    source = vk.all_zero_bipyramid_macroball(equator_size)
    current = source
    steps: list[CertifiedZeroPachnerStep] = []
    if equator_size == 3:
        step = instantiate_z31(current, 0)
        steps.append(step)
        current = step.target.rebuild()
    else:
        equator = tuple(range(2, equator_size + 2))
        step = instantiate_z22(current, (equator[0], equator[1]))
        steps.append(step)
        current = step.target.rebuild()
        deletion_order = (equator[0], *tuple(reversed(equator[3:])))
        if len(deletion_order) != equator_size - 2:
            raise AssertionError("the bipyramid deletion recurrence has the wrong length")
        for vertex in deletion_order:
            step = instantiate_z31(current, vertex)
            steps.append(step)
            current = step.target.rebuild()
    terminal_reindex = _build_terminal_reindex(current)
    suffix = vkp.build_certified_k0_shortest_path()
    snapshots = (MacroballSnapshot.from_macroball(source),) + tuple(row.target for row in steps)
    macroballs = tuple(snapshot.rebuild() for snapshot in snapshots)
    shapes = tuple(gn.macroball_shape(value).canonical_payload for value in macroballs)
    carrier_trace = tuple(len(value.carrier.tetrahedra) for value in macroballs)
    topology_length = len(steps)
    total_length = topology_length + suffix.path_length
    minimality = _build_minimality(equator_size, topology_length)
    provisional = BipyramidNormalizationPath(
        equator_size,
        presentation.presentation_digest,
        snapshots[0],
        tuple(steps),
        snapshots[-1],
        terminal_reindex,
        suffix,
        topology_length,
        total_length,
        shapes,
        carrier_trace,
        max(carrier_trace),
        minimality,
        "",
    )
    result = BipyramidNormalizationPath(
        provisional.equator_size,
        provisional.presentation_digest,
        provisional.source,
        provisional.zero_pachner_steps,
        provisional.terminal,
        provisional.terminal_reindex,
        provisional.v2_suffix,
        provisional.topology_length,
        provisional.total_length,
        provisional.shape_trace,
        provisional.carrier_tetrahedron_trace,
        provisional.maximum_carrier_tetrahedra,
        provisional.minimality,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-109 bipyramid path failed replay")
    return result


@dataclass(frozen=True)
class BipyramidNormalizationTheorem:
    presentation_digest: str
    minimum_equator_size: int
    path_length_formula: tuple[str, ...]
    topology_length_formula: tuple[str, ...]
    maximum_carrier_formula: str
    shape_formula: tuple[str, ...]
    panel_sizes: tuple[int, ...]
    panel_paths: tuple[BipyramidNormalizationPath, ...]
    universally_compiled: bool
    induction_lines: tuple[str, ...]
    theorem_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work109-bipyramid-normalization-theorem-v1",
            self.presentation_digest,
            self.minimum_equator_size,
            self.path_length_formula,
            self.topology_length_formula,
            self.maximum_carrier_formula,
            self.shape_formula,
            self.panel_sizes,
            tuple(row.path_digest for row in self.panel_paths),
            self.universally_compiled,
            self.induction_lines,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        presentation = build_collared_v3_presentation()
        expected_paths = tuple(compile_bipyramid_normalization(n) for n in self.panel_sizes)
        return (
            self.presentation_digest == presentation.presentation_digest
            and self.minimum_equator_size == 3
            and self.path_length_formula == ("L(3)=3", "L(n)=n+1 for n>=4")
            and self.topology_length_formula
            == ("L0(3)=1", "L0(n)=n-1 for n>=4")
            and self.maximum_carrier_formula == "max_tetrahedra(n)=6*n"
            and self.shape_formula
            == ("vertices=n+2", "edges=3*n", "faces=2*n",
                "tau_triangles=6*n", "carrier_tetrahedra=6*n")
            and self.panel_sizes == (3, 4, 5, 8, 16)
            and self.panel_paths == expected_paths
            and all(row.verifies() for row in self.panel_paths)
            and tuple(row.total_length for row in self.panel_paths)
            == (3, 5, 6, 9, 17)
            and tuple(row.maximum_carrier_tetrahedra for row in self.panel_paths)
            == tuple(6 * n for n in self.panel_sizes)
            and self.universally_compiled is True
            and self.induction_lines == (
                "the n=3 triangular bipyramid has a valid Z31 pole deletion to a tetrahedral sphere",
                "for n>=4 one Z22 equator flip creates the pole edge and a degree-three equator vertex",
                "deleting that vertex exposes the preceding equator vertex with the same complete triangular link",
                "n-2 repeated Z31 deletions therefore leave an oriented all-zero tetrahedral sphere",
                "a ground instance of the registered bounded tetrahedral reindex family reaches exact K0 at structural cost zero and the certified Work-105 suffix has length two",
            )
            and self.theorem_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_bipyramid_normalization_theorem() -> BipyramidNormalizationTheorem:
    presentation = build_collared_v3_presentation()
    panels = (3, 4, 5, 8, 16)
    paths = tuple(compile_bipyramid_normalization(n) for n in panels)
    lines = (
        "the n=3 triangular bipyramid has a valid Z31 pole deletion to a tetrahedral sphere",
        "for n>=4 one Z22 equator flip creates the pole edge and a degree-three equator vertex",
        "deleting that vertex exposes the preceding equator vertex with the same complete triangular link",
        "n-2 repeated Z31 deletions therefore leave an oriented all-zero tetrahedral sphere",
        "a ground instance of the registered bounded tetrahedral reindex family reaches exact K0 at structural cost zero and the certified Work-105 suffix has length two",
    )
    provisional = BipyramidNormalizationTheorem(
        presentation.presentation_digest,
        3,
        ("L(3)=3", "L(n)=n+1 for n>=4"),
        ("L0(3)=1", "L0(n)=n-1 for n>=4"),
        "max_tetrahedra(n)=6*n",
        ("vertices=n+2", "edges=3*n", "faces=2*n",
         "tau_triangles=6*n", "carrier_tetrahedra=6*n"),
        panels,
        paths,
        True,
        lines,
        "",
    )
    result = BipyramidNormalizationTheorem(
        provisional.presentation_digest,
        provisional.minimum_equator_size,
        provisional.path_length_formula,
        provisional.topology_length_formula,
        provisional.maximum_carrier_formula,
        provisional.shape_formula,
        provisional.panel_sizes,
        provisional.panel_paths,
        provisional.universally_compiled,
        provisional.induction_lines,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-109 bipyramid theorem failed replay")
    return result


@dataclass(frozen=True)
class Work109Report:
    audit6_contract_digest: str
    presentation: CollaredV3Presentation
    arbitrary_context_samples: tuple[CertifiedZeroPachnerStep, ...]
    bipyramid_theorem: BipyramidNormalizationTheorem
    lean_source_sha256: str
    lean_theorems: tuple[str, ...]
    disposition: str
    scope: str
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work109-report-v1",
            self.audit6_contract_digest,
            self.presentation.presentation_digest,
            tuple(row.step_digest for row in self.arbitrary_context_samples),
            self.bipyramid_theorem.theorem_digest,
            self.lean_source_sha256,
            self.lean_theorems,
            self.disposition,
            self.scope,
            self.nonclaims,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        contract = gc.build_global_completion_contract()
        presentation = build_collared_v3_presentation()
        theorem = build_bipyramid_normalization_theorem()
        root = Path(__file__).resolve().parents[1]
        lean_path = root / "env-lean/EnvLean/CollaredZeroPachner.lean"
        source = _contextual_bipyramid_sample()
        z22 = instantiate_z22(source, (2, 3))
        z13 = instantiate_z13(source, source.semantic.faces[0].identifier)
        z31 = instantiate_z31(z13.target.rebuild(), z13.occurrence.added_vertices[0][0])
        expected_samples = (z22, z13, z31)
        return (
            contract.verifies()
            and self.audit6_contract_digest == contract.contract_digest
            and self.presentation == presentation
            and self.presentation.verifies()
            and self.arbitrary_context_samples == expected_samples
            and all(row.verifies() for row in self.arbitrary_context_samples)
            and {row.occurrence.kind for row in self.arbitrary_context_samples}
            == {ZeroPachnerKind.Z22_FORWARD, ZeroPachnerKind.Z13, ZeroPachnerKind.Z31}
            and all(len(row.occurrence.unchanged_face_ids) > 0
                    for row in self.arbitrary_context_samples)
            and self.bipyramid_theorem == theorem
            and self.bipyramid_theorem.verifies()
            and lean_path.is_file()
            and self.lean_source_sha256
            == hashlib.sha256(lean_path.read_bytes()).hexdigest()
            and self.lean_theorems == (
                "bipyramidCounts_recurrence",
                "bipyramidCarrierTetrahedra_mono",
                "bipyramidSymbolicTotalLength_of_three_le",
                "triangularBipyramid_lowerBound",
                "bipyramid_lowerBound_of_four_le",
                "relativeDiskConeReplacement",
            )
            and all(f"theorem {name}" in lean_path.read_text()
                    for name in self.lean_theorems)
            and self.disposition == "proved-collared-zero-pachner-bipyramid-normalization-v3"
            and self.scope
            == "all literally all-zero triangulated n-gonal bipyramids for every integer n>=3, plus arbitrary-context ground lifts of the declared finite disk schemas"
            and self.nonclaims == self.presentation.nonclaims
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_work109_report() -> Work109Report:
    contract = gc.build_global_completion_contract()
    presentation = build_collared_v3_presentation()
    theorem = build_bipyramid_normalization_theorem()
    source = _contextual_bipyramid_sample()
    z22 = instantiate_z22(source, (2, 3))
    z13 = instantiate_z13(source, source.semantic.faces[0].identifier)
    new_vertex = z13.occurrence.added_vertices[0][0]
    z31 = instantiate_z31(z13.target.rebuild(), new_vertex)
    lean_path = Path(__file__).resolve().parents[1] / "env-lean/EnvLean/CollaredZeroPachner.lean"
    lean_theorems = (
        "bipyramidCounts_recurrence",
        "bipyramidCarrierTetrahedra_mono",
        "bipyramidSymbolicTotalLength_of_three_le",
        "triangularBipyramid_lowerBound",
        "bipyramid_lowerBound_of_four_le",
        "relativeDiskConeReplacement",
    )
    provisional = Work109Report(
        contract.contract_digest,
        presentation,
        (z22, z13, z31),
        theorem,
        hashlib.sha256(lean_path.read_bytes()).hexdigest(),
        lean_theorems,
        "proved-collared-zero-pachner-bipyramid-normalization-v3",
        "all literally all-zero triangulated n-gonal bipyramids for every integer n>=3, plus arbitrary-context ground lifts of the declared finite disk schemas",
        presentation.nonclaims,
        "",
    )
    result = Work109Report(
        provisional.audit6_contract_digest,
        provisional.presentation,
        provisional.arbitrary_context_samples,
        provisional.bipyramid_theorem,
        provisional.lean_source_sha256,
        provisional.lean_theorems,
        provisional.disposition,
        provisional.scope,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-109 report failed replay")
    return result


def _contextual_bipyramid_sample() -> am.Macroball:
    """A nonzero decoration outside each selected Work-109 disk.

    The Z22 sample uses equator edge ``(2,3)`` and the Z13 sample uses face
    ``0``; vertex ``4`` lies in their unchanged complements.  Its atom label
    demonstrates that matching and lifting do not require an all-zero whole
    sphere.
    """

    source = vk.all_zero_bipyramid_macroball(5)
    vertices = tuple(
        am.SemanticVertex(
            vertex.identifier,
            am.AtomicLabel.atom(0) if vertex.identifier == 4 else vertex.label,
        )
        for vertex in source.semantic.vertices
    )
    sphere = am.SemanticSphere(vertices, source.semantic.faces, "work109-context-sample")
    return am.canonical_macroball(sphere)
