"""Geometric lift dispositions for Audit-4 Work 85.

The Work-84 presentation deliberately froze semantic patches before their
carrier lifts were known.  This module performs the missing geometric gate.
For the frozen presentation every endpoint has a patch edge incident to only
one selected face, while the declared interface contains vertices and no
edges.  Such a patch cannot meet an unchanged complement in a closed semantic
sphere exactly along that interface.  The obstruction is combinatorial and
independent of labels, substitutions, or bounded search.

Consequently the final Work-85 horizontal family is empty and ``M_total`` is
the literal four-schema Work-82 vertical manifest.  This is a result about the
eighteen frozen candidates, not a theorem that every possible finite local
presentation fails.  The correction-wallet pair retains a typed conditional
whole-sphere extension mechanism.  The zero-port pair retains only its
syntactic reindexing, refuted as an oriented-sphere patch by a same-direction
shared edge.  Neither record enters the horizontal generator selection.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
from typing import Mapping, Sequence

from . import geometric_polygraph as gp
from .arithmetic_macroball import (
    OrientedCellularIsomorphism,
    SemanticSphere,
)
from .boundary_fibration import (
    M_V,
    M_V_DIGEST,
    BoundaryReindexCertificate,
    CertifiedFibreCarrier,
    FibreReindexCertificate,
    canonical_fibre_carrier,
    certify_boundary_reindex,
    certify_fibre_reindex,
    fibre_base,
)


__all__ = [
    "LiftClassification",
    "GeometricAdmission",
    "PatchSide",
    "InterfaceObstructionKind",
    "StructuralExtensionRequirement",
    "StructuralReindexingStatus",
    "RescueRequirement",
    "OrientedEdgeIncidence",
    "EdgeMultiplicity",
    "OrientedPatchBoundary",
    "InterfaceClosureObstruction",
    "SyntacticPatchReindexing",
    "ConditionalStructuralLiftTemplate",
    "WholeSphereStructuralLift",
    "SchemaLiftDisposition",
    "FinalHorizontalPresentation",
    "FinalDigestGuard",
    "TotalMovePresentation",
    "KernelGadgetProbe",
    "oriented_patch_boundary",
    "interface_closure_obstruction",
    "syntactic_patch_reindexing",
    "conditional_structural_template",
    "certify_whole_sphere_structural_lift",
    "build_final_horizontal_presentation",
    "build_total_move_presentation",
    "build_kernel_gadget_probe",
]


class LiftClassification(str, Enum):
    GLOBALLY_LIFTED = "globally-lifted"
    CONDITIONALLY_LIFTED = "conditionally-lifted"
    BOUNDED_ONLY = "bounded-only"
    OBSTRUCTED = "obstructed"


class GeometricAdmission(str, Enum):
    HORIZONTAL_GENERATOR = "horizontal-generator"
    STRUCTURAL_ONLY = "structural-only"
    EXCLUDED = "excluded"


class PatchSide(str, Enum):
    SOURCE = "source"
    TARGET = "target"


class InterfaceObstructionKind(str, Enum):
    EXPOSED_EDGE_OUTSIDE_DECLARED_INTERFACE = (
        "exposed-edge-outside-declared-interface"
    )


class StructuralExtensionRequirement(str, Enum):
    WHOLE_SPHERE_ORIENTED_CELLULAR_EXTENSION = (
        "whole-sphere-oriented-cellular-extension"
    )


class StructuralReindexingStatus(str, Enum):
    EXTENSION_ANTECEDENT_OPEN = "extension-antecedent-open"
    REFUTED_BY_ORIENTATION_CONFLICT = "refuted-by-orientation-conflict"


class RescueRequirement(str, Enum):
    ZERO_PORT_ORIENTATION_REPAIR_AND_WHOLE_SPHERE_EXTENSION = (
        "zero-port-orientation-repair-and-whole-sphere-extension"
    )
    COMPLETE_FACE_STAR_COLLAR = "complete-face-star-collar"
    SYNCHRONIZED_NEIGHBOR_SUBDIVISION = "synchronized-neighbor-subdivision"
    TRANSPOSE_NEIGHBOR_COLLAR = "transpose-neighbor-collar"
    SYNCHRONIZED_SIGN_COLLAR = "synchronized-sign-collar"
    INVERSE_SYNCHRONIZED_COLLAR = "inverse-synchronized-collar"
    COMPLETE_STAR_SECTOR_DECOMPOSITION = "complete-star-sector-decomposition"
    CLOSED_ZERO_PORT_ENCLOSURE = "closed-zero-port-enclosure"
    WALLET_WHOLE_SPHERE_EXTENSION = "wallet-whole-sphere-extension"


_RESCUE_BY_FAMILY = {
    "zero-port-transport": (
        RescueRequirement.ZERO_PORT_ORIENTATION_REPAIR_AND_WHOLE_SPHERE_EXTENSION
    ),
    "local-face-isolation": RescueRequirement.COMPLETE_FACE_STAR_COLLAR,
    "neutral-one-insertion": RescueRequirement.SYNCHRONIZED_NEIGHBOR_SUBDIVISION,
    "adjacent-factor-transposition": RescueRequirement.TRANSPOSE_NEIGHBOR_COLLAR,
    "sign-pair-transport": RescueRequirement.SYNCHRONIZED_SIGN_COLLAR,
    "zero-scaffold-reduction": RescueRequirement.INVERSE_SYNCHRONIZED_COLLAR,
    "sector-splitting": RescueRequirement.COMPLETE_STAR_SECTOR_DECOMPOSITION,
    "opposite-sign-birth-death": RescueRequirement.CLOSED_ZERO_PORT_ENCLOSURE,
    "correction-wallet-transport": RescueRequirement.WALLET_WHOLE_SPHERE_EXTENSION,
}


def _key(value: object, noun: str) -> str:
    if type(value) is not str or not value or value.strip() != value:
        raise ValueError(f"{noun} must be one nonempty trim-stable string")
    return value


def _edge(left: str, right: str) -> tuple[str, str]:
    if type(left) is not str or type(right) is not str or left == right:
        raise ValueError("a patch edge needs two distinct literal vertex names")
    return (left, right) if left < right else (right, left)


def _rotation_equal(left: tuple, right: tuple) -> bool:
    if len(left) != len(right):
        return False
    return any(left[index:] + left[:index] == right for index in range(len(left)))


@dataclass(frozen=True, order=True)
class OrientedEdgeIncidence:
    face_identifier: str
    face_position: int
    source_vertex: str
    target_vertex: str

    def __post_init__(self) -> None:
        _key(self.face_identifier, "edge-incidence face")
        if type(self.face_position) is not int or self.face_position < 0:
            raise TypeError("edge-incidence position must be an exact nonnegative integer")
        _key(self.source_vertex, "directed-edge source")
        _key(self.target_vertex, "directed-edge target")
        if self.source_vertex == self.target_vertex:
            raise ValueError("a directed patch edge cannot be a loop")

    @property
    def undirected_edge(self) -> tuple[str, str]:
        return _edge(self.source_vertex, self.target_vertex)


@dataclass(frozen=True, order=True)
class EdgeMultiplicity:
    edge: tuple[str, str]
    total: int
    forward: int
    reverse: int

    def __post_init__(self) -> None:
        if (
            type(self.edge) is not tuple
            or len(self.edge) != 2
            or any(type(item) is not str or not item for item in self.edge)
            or self.edge[0] >= self.edge[1]
        ):
            raise ValueError("edge multiplicities use one canonical undirected edge")
        for value, noun in (
            (self.total, "edge total"),
            (self.forward, "forward incidence count"),
            (self.reverse, "reverse incidence count"),
        ):
            if type(value) is not int or value < 0:
                raise TypeError(f"{noun} must be an exact nonnegative integer")
        if self.total <= 0 or self.forward + self.reverse != self.total:
            raise ValueError("directed incidence counts must partition a positive total")


def _boundary_components(patch: gp.SemanticPatch) -> tuple[
    tuple[OrientedEdgeIncidence, ...],
    tuple[EdgeMultiplicity, ...],
    tuple[tuple[str, str], ...],
    tuple[tuple[str, str], ...],
    tuple[tuple[str, str], ...],
]:
    if type(patch) is not gp.SemanticPatch:
        raise TypeError("boundary extraction needs one literal Work-84 semantic patch")
    incidences = []
    for face in patch.faces:
        for index, source in enumerate(face.cycle):
            incidences.append(OrientedEdgeIncidence(
                face.identifier,
                index,
                source,
                face.cycle[(index + 1) % len(face.cycle)],
            ))
    incidences_tuple = tuple(sorted(incidences))
    by_edge: dict[tuple[str, str], list[OrientedEdgeIncidence]] = {}
    for row in incidences_tuple:
        by_edge.setdefault(row.undirected_edge, []).append(row)
    multiplicities = []
    exposed = []
    paired = []
    conflicts = []
    for edge, rows in sorted(by_edge.items()):
        forward = sum(
            row.source_vertex == edge[0] and row.target_vertex == edge[1]
            for row in rows
        )
        reverse = len(rows) - forward
        multiplicities.append(EdgeMultiplicity(edge, len(rows), forward, reverse))
        if len(rows) == 1:
            exposed.append(edge)
        elif len(rows) == 2 and forward == reverse == 1:
            paired.append(edge)
        else:
            conflicts.append(edge)
    return (
        incidences_tuple,
        tuple(multiplicities),
        tuple(exposed),
        tuple(paired),
        tuple(conflicts),
    )


@dataclass(frozen=True)
class OrientedPatchBoundary:
    patch: gp.SemanticPatch
    patch_digest: str
    incidences: tuple[OrientedEdgeIncidence, ...]
    multiplicities: tuple[EdgeMultiplicity, ...]
    exposed_edges: tuple[tuple[str, str], ...]
    oppositely_paired_edges: tuple[tuple[str, str], ...]
    orientation_conflicts: tuple[tuple[str, str], ...]
    declared_interface_vertices: tuple[str, ...]
    declared_interface_edges: tuple[tuple[str, str], ...] = ()

    def __post_init__(self) -> None:
        if type(self.patch) is not gp.SemanticPatch:
            raise TypeError("an oriented boundary retains one literal semantic patch")
        if type(self.patch_digest) is not str or len(self.patch_digest) != 64:
            raise ValueError("an oriented boundary needs one exact patch digest")
        if type(self.incidences) is not tuple or any(
            type(item) is not OrientedEdgeIncidence for item in self.incidences
        ):
            raise TypeError("oriented incidences must be a typed immutable tuple")
        if type(self.multiplicities) is not tuple or any(
            type(item) is not EdgeMultiplicity for item in self.multiplicities
        ):
            raise TypeError("edge multiplicities must be a typed immutable tuple")
        for value, noun in (
            (self.exposed_edges, "exposed edges"),
            (self.oppositely_paired_edges, "paired edges"),
            (self.orientation_conflicts, "orientation conflicts"),
            (self.declared_interface_edges, "declared interface edges"),
        ):
            if type(value) is not tuple or any(
                type(edge) is not tuple
                or len(edge) != 2
                or any(type(vertex) is not str for vertex in edge)
                for edge in value
            ):
                raise TypeError(f"{noun} must be an immutable edge tuple")
        if type(self.declared_interface_vertices) is not tuple or any(
            type(vertex) is not str for vertex in self.declared_interface_vertices
        ):
            raise TypeError("declared interface vertices must be an immutable tuple")

    def verifies(self, patch: gp.SemanticPatch) -> bool:
        if type(patch) is not gp.SemanticPatch:
            return False
        expected = _boundary_components(patch)
        return (
            self.patch == patch
            and self.patch_digest == gp._digest(patch)
            and self.incidences == expected[0]
            and self.multiplicities == expected[1]
            and self.exposed_edges == expected[2]
            and self.oppositely_paired_edges == expected[3]
            and self.orientation_conflicts == expected[4]
            and self.declared_interface_vertices == patch.interface_vertices
            # Work 84 froze only vertex names as the outer interface.  An
            # edge inferred from two interface vertices is not a declared
            # interface cell.
            and self.declared_interface_edges == ()
            and set(self.exposed_edges).isdisjoint(self.declared_interface_edges)
        )


def oriented_patch_boundary(patch: gp.SemanticPatch) -> OrientedPatchBoundary:
    components = _boundary_components(patch)
    result = OrientedPatchBoundary(
        patch,
        gp._digest(patch),
        components[0],
        components[1],
        components[2],
        components[3],
        components[4],
        patch.interface_vertices,
        (),
    )
    if not result.verifies(patch):
        raise AssertionError("oriented patch boundary failed literal replay")
    return result


@dataclass(frozen=True)
class InterfaceClosureObstruction:
    schema_identifier: str
    schema_digest: str
    side: PatchSide
    boundary: OrientedPatchBoundary
    witness_edge: tuple[str, str]
    kind: InterfaceObstructionKind
    substitution_keys: tuple[str, ...]
    context_generators: tuple[str, ...]

    def __post_init__(self) -> None:
        _key(self.schema_identifier, "obstruction schema identifier")
        if type(self.schema_digest) is not str or len(self.schema_digest) != 64:
            raise ValueError("an obstruction binds one complete schema digest")
        if type(self.side) is not PatchSide:
            raise TypeError("an obstruction side must be typed")
        if type(self.boundary) is not OrientedPatchBoundary:
            raise TypeError("an obstruction retains one exact boundary audit")
        if (
            type(self.witness_edge) is not tuple
            or len(self.witness_edge) != 2
            or any(type(vertex) is not str for vertex in self.witness_edge)
        ):
            raise TypeError("an obstruction needs one literal edge witness")
        if type(self.kind) is not InterfaceObstructionKind:
            raise TypeError("an interface obstruction kind must be typed")
        for value, noun in (
            (self.substitution_keys, "obstruction substitution keys"),
            (self.context_generators, "obstruction context generators"),
        ):
            if type(value) is not tuple or any(type(item) is not str for item in value):
                raise TypeError(f"{noun} must be an immutable string tuple")

    def verifies(self, schema: gp.SemanticSchema) -> bool:
        if type(schema) is not gp.SemanticSchema:
            return False
        patch = schema.source if self.side is PatchSide.SOURCE else schema.target
        return (
            self.schema_identifier == schema.identifier
            and self.schema_digest == gp._digest(schema)
            and self.boundary.verifies(patch)
            and self.witness_edge in self.boundary.exposed_edges
            and self.witness_edge not in self.boundary.declared_interface_edges
            and self.kind
            is InterfaceObstructionKind.EXPOSED_EDGE_OUTSIDE_DECLARED_INTERFACE
            and self.substitution_keys == tuple(row.key for row in schema.substitutions)
            and self.context_generators == schema.context.context_generators
            and schema.context.locally_admissible
        )


def interface_closure_obstruction(
    schema: gp.SemanticSchema, side: PatchSide
) -> InterfaceClosureObstruction:
    if type(schema) is not gp.SemanticSchema or type(side) is not PatchSide:
        raise TypeError("interface obstruction needs one schema and one typed side")
    patch = schema.source if side is PatchSide.SOURCE else schema.target
    boundary = oriented_patch_boundary(patch)
    if not boundary.exposed_edges:
        raise ValueError("this endpoint has no exposed edge outside its interface")
    result = InterfaceClosureObstruction(
        schema.identifier,
        gp._digest(schema),
        side,
        boundary,
        boundary.exposed_edges[0],
        InterfaceObstructionKind.EXPOSED_EDGE_OUTSIDE_DECLARED_INTERFACE,
        tuple(row.key for row in schema.substitutions),
        schema.context.context_generators,
    )
    if not result.verifies(schema):
        raise AssertionError("interface-closure obstruction failed replay")
    return result


@dataclass(frozen=True)
class SyntacticPatchReindexing:
    schema_identifier: str
    schema_digest: str
    vertex_map: tuple[tuple[str, str], ...]
    face_map: tuple[tuple[str, str], ...]
    fixed_interface_vertices: tuple[str, ...]
    source_orientation_conflicts: tuple[tuple[str, str], ...]
    target_orientation_conflicts: tuple[tuple[str, str], ...]
    status: StructuralReindexingStatus

    def __post_init__(self) -> None:
        _key(self.schema_identifier, "syntactic-reindexing schema identifier")
        if type(self.schema_digest) is not str or len(self.schema_digest) != 64:
            raise ValueError("a syntactic reindexing binds one schema digest")
        for mapping, noun in (
            (self.vertex_map, "syntactic vertex map"),
            (self.face_map, "syntactic face map"),
        ):
            if type(mapping) is not tuple or any(
                type(row) is not tuple
                or len(row) != 2
                or any(type(item) is not str or not item for item in row)
                for row in mapping
            ):
                raise TypeError(f"{noun} must be an immutable name-pair tuple")
            if len({row[0] for row in mapping}) != len(mapping) \
                    or len({row[1] for row in mapping}) != len(mapping):
                raise ValueError(f"{noun} must be bijective")
        if type(self.fixed_interface_vertices) is not tuple or any(
            type(item) is not str for item in self.fixed_interface_vertices
        ):
            raise TypeError("a syntactic reindexing retains the literal interface")
        for conflicts, noun in (
            (self.source_orientation_conflicts, "source orientation conflicts"),
            (self.target_orientation_conflicts, "target orientation conflicts"),
        ):
            if type(conflicts) is not tuple or any(
                type(edge) is not tuple
                or len(edge) != 2
                or any(type(vertex) is not str for vertex in edge)
                for edge in conflicts
            ):
                raise TypeError(f"{noun} must be an immutable edge tuple")
        if type(self.status) is not StructuralReindexingStatus:
            raise TypeError("a syntactic reindexing status must be typed")

    def verifies(self, schema: gp.SemanticSchema) -> bool:
        if type(schema) is not gp.SemanticSchema:
            return False
        vertices = dict(self.vertex_map)
        faces = dict(self.face_map)
        source_vertices = schema.source.vertex_map
        target_vertices = schema.target.vertex_map
        source_faces = {face.identifier: face for face in schema.source.faces}
        target_faces = {face.identifier: face for face in schema.target.faces}
        if (
            self.schema_identifier != schema.identifier
            or self.schema_digest != gp._digest(schema)
            or set(vertices) != set(source_vertices)
            or set(vertices.values()) != set(target_vertices)
            or set(faces) != set(source_faces)
            or set(faces.values()) != set(target_faces)
            or self.fixed_interface_vertices != schema.source.interface_vertices
            or schema.source.interface_vertices != schema.target.interface_vertices
            or any(vertices[item] != item for item in self.fixed_interface_vertices)
        ):
            return False
        if any(
            source_vertices[old].label != target_vertices[new].label
            for old, new in vertices.items()
        ):
            return False
        maps_faces = all(
            _rotation_equal(
                tuple(vertices[vertex] for vertex in source_faces[old].cycle),
                target_faces[new].cycle,
            )
            for old, new in faces.items()
        )
        source_conflicts = oriented_patch_boundary(
            schema.source
        ).orientation_conflicts
        target_conflicts = oriented_patch_boundary(
            schema.target
        ).orientation_conflicts
        expected_status = (
            StructuralReindexingStatus.EXTENSION_ANTECEDENT_OPEN
            if not source_conflicts and not target_conflicts
            else StructuralReindexingStatus.REFUTED_BY_ORIENTATION_CONFLICT
        )
        return (
            maps_faces
            and self.source_orientation_conflicts == source_conflicts
            and self.target_orientation_conflicts == target_conflicts
            and self.status is expected_status
        )


def syntactic_patch_reindexing(
    schema: gp.SemanticSchema,
) -> SyntacticPatchReindexing | None:
    if type(schema) is not gp.SemanticSchema:
        raise TypeError("syntactic reindexings need one Work-84 semantic schema")
    source_names = set(schema.source.vertex_map)
    if schema.family == "zero-port-transport":
        vertices = tuple(sorted({
            "a": "a", "b": "b", "p": "p", "q": "q",
            "z0": "z1", "z1": "z0",
        }.items()))
        faces = (("f", "g"), ("g", "f"))
    elif schema.family == "correction-wallet-transport":
        if "x0" in source_names:
            mapping = {
                "p": "p", "q": "q", "x0": "x2", "x1": "x3",
                "y0": "y2", "y1": "y3",
            }
        else:
            mapping = {
                "p": "p", "q": "q", "x2": "x0", "x3": "x1",
                "y2": "y0", "y3": "y1",
            }
        vertices = tuple(sorted(mapping.items()))
        faces = (("neg", "neg"), ("pos", "pos"))
    else:
        return None
    source_conflicts = oriented_patch_boundary(schema.source).orientation_conflicts
    target_conflicts = oriented_patch_boundary(schema.target).orientation_conflicts
    status = (
        StructuralReindexingStatus.EXTENSION_ANTECEDENT_OPEN
        if not source_conflicts and not target_conflicts
        else StructuralReindexingStatus.REFUTED_BY_ORIENTATION_CONFLICT
    )
    result = SyntacticPatchReindexing(
        schema.identifier,
        gp._digest(schema),
        vertices,
        tuple(sorted(faces)),
        schema.source.interface_vertices,
        source_conflicts,
        target_conflicts,
        status,
    )
    if not result.verifies(schema):
        raise AssertionError("syntactic patch reindexing failed literal replay")
    return result


@dataclass(frozen=True)
class ConditionalStructuralLiftTemplate:
    reindexing: SyntacticPatchReindexing
    requirement: StructuralExtensionRequirement
    admission: GeometricAdmission = GeometricAdmission.STRUCTURAL_ONLY

    def __post_init__(self) -> None:
        if type(self.reindexing) is not SyntacticPatchReindexing:
            raise TypeError("a conditional lift retains one syntactic reindexing")
        if self.reindexing.status is not StructuralReindexingStatus.EXTENSION_ANTECEDENT_OPEN:
            raise ValueError("an orientation-refuted reindexing cannot become a conditional lift")
        if type(self.requirement) is not StructuralExtensionRequirement:
            raise TypeError("a structural extension requirement must be typed")
        if self.admission is not GeometricAdmission.STRUCTURAL_ONLY:
            raise ValueError("a conditional whole-object transport is structural only")

    @property
    def schema_identifier(self) -> str:
        return self.reindexing.schema_identifier

    @property
    def schema_digest(self) -> str:
        return self.reindexing.schema_digest

    @property
    def vertex_map(self) -> tuple[tuple[str, str], ...]:
        return self.reindexing.vertex_map

    @property
    def face_map(self) -> tuple[tuple[str, str], ...]:
        return self.reindexing.face_map

    @property
    def fixed_interface_vertices(self) -> tuple[str, ...]:
        return self.reindexing.fixed_interface_vertices

    def verifies(self, schema: gp.SemanticSchema) -> bool:
        return (
            self.reindexing.verifies(schema)
            and self.reindexing.status
            is StructuralReindexingStatus.EXTENSION_ANTECEDENT_OPEN
            and self.requirement
            is StructuralExtensionRequirement.WHOLE_SPHERE_ORIENTED_CELLULAR_EXTENSION
            and self.admission is GeometricAdmission.STRUCTURAL_ONLY
        )


def conditional_structural_template(
    schema: gp.SemanticSchema,
) -> ConditionalStructuralLiftTemplate | None:
    reindexing = syntactic_patch_reindexing(schema)
    if reindexing is None or reindexing.status is not (
        StructuralReindexingStatus.EXTENSION_ANTECEDENT_OPEN
    ):
        return None
    result = ConditionalStructuralLiftTemplate(
        reindexing,
        StructuralExtensionRequirement.WHOLE_SPHERE_ORIENTED_CELLULAR_EXTENSION,
    )
    if not result.verifies(schema):
        raise AssertionError("conditional structural template failed replay")
    return result


def _embedding_map(
    rows: tuple[tuple[str, int], ...], expected: set[str]
) -> dict[str, int] | None:
    if type(rows) is not tuple or any(
        type(row) is not tuple
        or len(row) != 2
        or type(row[0]) is not str
        or type(row[1]) is not int
        or row[1] < 0
        for row in rows
    ):
        return None
    mapping = dict(rows)
    if len(mapping) != len(rows) or set(mapping) != expected \
            or len(set(mapping.values())) != len(mapping):
        return None
    return mapping


def _ground_patch_embeds(
    patch: gp.GroundSemanticPatch,
    sphere: SemanticSphere,
    vertex_embedding: tuple[tuple[str, int], ...],
    face_embedding: tuple[tuple[str, int], ...],
) -> bool:
    vertices = _embedding_map(vertex_embedding, set(patch.label_map))
    faces = _embedding_map(face_embedding, {face.identifier for face in patch.faces})
    if vertices is None or faces is None:
        return False
    sphere_vertices = sphere.label_map
    sphere_faces = sphere.face_map
    if not set(vertices.values()) <= set(sphere_vertices) \
            or not set(faces.values()) <= set(sphere_faces):
        return False
    if any(
        patch.label_map[name] != sphere_vertices[identifier]
        for name, identifier in vertices.items()
    ):
        return False
    return all(
        _rotation_equal(
            tuple(vertices[vertex] for vertex in face.cycle),
            sphere_faces[faces[face.identifier]].cycle,
        )
        for face in patch.faces
    )


@dataclass(frozen=True)
class WholeSphereStructuralLift:
    template: ConditionalStructuralLiftTemplate
    substitution: gp.Substitution
    source_sphere: SemanticSphere
    target_sphere: SemanticSphere
    source_vertex_embedding: tuple[tuple[str, int], ...]
    target_vertex_embedding: tuple[tuple[str, int], ...]
    source_face_embedding: tuple[tuple[str, int], ...]
    target_face_embedding: tuple[tuple[str, int], ...]
    cellular_isomorphism: OrientedCellularIsomorphism
    source_carrier: CertifiedFibreCarrier
    target_carrier: CertifiedFibreCarrier
    boundary_reindex: BoundaryReindexCertificate
    fibre_reindex: FibreReindexCertificate

    def verifies(self, schema: gp.SemanticSchema) -> bool:
        if (
            type(schema) is not gp.SemanticSchema
            or not self.template.verifies(schema)
            or self.substitution not in schema.substitutions
            or type(self.source_sphere) is not SemanticSphere
            or type(self.target_sphere) is not SemanticSphere
            or type(self.cellular_isomorphism) is not OrientedCellularIsomorphism
            or not self.cellular_isomorphism.verifies(
                self.source_sphere, self.target_sphere
            )
        ):
            return False
        source_patch = gp._ground_patch(schema.source, self.substitution)
        target_patch = gp._ground_patch(schema.target, self.substitution)
        if not _ground_patch_embeds(
            source_patch, self.source_sphere,
            self.source_vertex_embedding, self.source_face_embedding,
        ) or not _ground_patch_embeds(
            target_patch, self.target_sphere,
            self.target_vertex_embedding, self.target_face_embedding,
        ):
            return False
        source_vertices = dict(self.source_vertex_embedding)
        target_vertices = dict(self.target_vertex_embedding)
        source_faces = dict(self.source_face_embedding)
        target_faces = dict(self.target_face_embedding)
        whole_vertices = dict(self.cellular_isomorphism.vertex_map)
        whole_faces = dict(self.cellular_isomorphism.face_map)
        template_vertices = dict(self.template.vertex_map)
        template_faces = dict(self.template.face_map)
        try:
            if any(
                whole_vertices[source_vertices[name]]
                != target_vertices[template_vertices[name]]
                for name in source_vertices
            ) or any(
                whole_faces[source_faces[name]]
                != target_faces[template_faces[name]]
                for name in source_faces
            ):
                return False
        except KeyError:
            return False
        return (
            self.source_carrier == canonical_fibre_carrier(self.source_sphere)
            and self.target_carrier == canonical_fibre_carrier(self.target_sphere)
            and self.source_carrier.verifies()
            and self.target_carrier.verifies()
            and self.boundary_reindex.verifies()
            and self.boundary_reindex.source == fibre_base(self.source_sphere)
            and self.boundary_reindex.target == fibre_base(self.target_sphere)
            and self.boundary_reindex.semantic_isomorphism == self.cellular_isomorphism
            and self.fibre_reindex.verifies()
            and self.fibre_reindex.source == self.source_carrier.current
            and self.fibre_reindex.target == self.target_carrier.current
        )


def certify_whole_sphere_structural_lift(
    schema: gp.SemanticSchema,
    substitution: gp.Substitution,
    source_sphere: SemanticSphere,
    target_sphere: SemanticSphere,
    source_vertex_embedding: Sequence[Sequence[object]],
    target_vertex_embedding: Sequence[Sequence[object]],
    source_face_embedding: Sequence[Sequence[object]],
    target_face_embedding: Sequence[Sequence[object]],
    cellular_isomorphism: OrientedCellularIsomorphism,
) -> WholeSphereStructuralLift:
    template = conditional_structural_template(schema)
    if template is None:
        raise ValueError("this family has no conditional structural template")
    source_carrier = canonical_fibre_carrier(source_sphere)
    target_carrier = canonical_fibre_carrier(target_sphere)
    boundary = certify_boundary_reindex(
        source_carrier.base, target_carrier.base, cellular_isomorphism
    )
    source_interior = source_carrier.current.interior_vertices
    target_interior = target_carrier.current.interior_vertices
    if len(source_interior) != len(target_interior):
        raise ValueError("whole-sphere reindexing has incompatible interior arity")
    fibre = certify_fibre_reindex(
        source_carrier.current, boundary, tuple(zip(source_interior, target_interior))
    )
    result = WholeSphereStructuralLift(
        template,
        substitution,
        source_sphere,
        target_sphere,
        tuple(tuple(row) for row in source_vertex_embedding),
        tuple(tuple(row) for row in target_vertex_embedding),
        tuple(tuple(row) for row in source_face_embedding),
        tuple(tuple(row) for row in target_face_embedding),
        cellular_isomorphism,
        source_carrier,
        target_carrier,
        boundary,
        fibre,
    )
    if not result.verifies(schema):
        raise ValueError("whole-sphere structural lift failed exact replay")
    return result


@dataclass(frozen=True)
class SchemaLiftDisposition:
    schema_identifier: str
    schema_digest: str
    inverse_schema_identifier: str
    classification: LiftClassification
    admission: GeometricAdmission
    source_obstruction: InterfaceClosureObstruction
    target_obstruction: InterfaceClosureObstruction
    syntactic_reindexing: SyntacticPatchReindexing | None
    conditional_template: ConditionalStructuralLiftTemplate | None
    rescue_requirement: RescueRequirement
    failed_gate: gp.FailureGate

    def __post_init__(self) -> None:
        _key(self.schema_identifier, "lift-disposition schema identifier")
        _key(self.inverse_schema_identifier, "lift-disposition inverse identifier")
        if type(self.schema_digest) is not str or len(self.schema_digest) != 64:
            raise ValueError("a lift disposition binds one schema digest")
        if type(self.classification) is not LiftClassification:
            raise TypeError("lift classification must be typed")
        if type(self.admission) is not GeometricAdmission:
            raise TypeError("geometric admission must be typed")
        if type(self.source_obstruction) is not InterfaceClosureObstruction \
                or type(self.target_obstruction) is not InterfaceClosureObstruction:
            raise TypeError("a disposition retains both endpoint obstructions")
        if self.conditional_template is not None and type(
            self.conditional_template
        ) is not ConditionalStructuralLiftTemplate:
            raise TypeError("conditional structural evidence must be typed")
        if self.syntactic_reindexing is not None and type(
            self.syntactic_reindexing
        ) is not SyntacticPatchReindexing:
            raise TypeError("syntactic reindexing evidence must be typed")
        if type(self.rescue_requirement) is not RescueRequirement:
            raise TypeError("rescue requirements must be typed")
        if type(self.failed_gate) is not gp.FailureGate:
            raise TypeError("the failed geometric gate must be typed")

    def verifies(self, schema: gp.SemanticSchema) -> bool:
        expected_reindexing = syntactic_patch_reindexing(schema)
        expected_template = conditional_structural_template(schema)
        expected_classification = (
            LiftClassification.CONDITIONALLY_LIFTED
            if expected_template is not None
            else LiftClassification.OBSTRUCTED
        )
        expected_admission = (
            GeometricAdmission.STRUCTURAL_ONLY
            if expected_template is not None
            else GeometricAdmission.EXCLUDED
        )
        return (
            type(schema) is gp.SemanticSchema
            and self.schema_identifier == schema.identifier
            and self.schema_digest == gp._digest(schema)
            and self.inverse_schema_identifier == schema.inverse_schema_key
            and self.classification is expected_classification
            and self.admission is expected_admission
            and self.source_obstruction.side is PatchSide.SOURCE
            and self.source_obstruction.verifies(schema)
            and self.target_obstruction.side is PatchSide.TARGET
            and self.target_obstruction.verifies(schema)
            and self.syntactic_reindexing == expected_reindexing
            and (
                self.syntactic_reindexing is None
                or self.syntactic_reindexing.verifies(schema)
            )
            and self.conditional_template == expected_template
            and (
                self.conditional_template is None
                or self.conditional_template.verifies(schema)
            )
            and self.rescue_requirement == _RESCUE_BY_FAMILY[schema.family]
            and self.failed_gate is gp.FailureGate.CARRIER_PRESERVATION
            and schema.lift_obligation.status is gp.LiftObligationStatus.UNRESOLVED_WORK85
        )


def _schema_disposition(schema: gp.SemanticSchema) -> SchemaLiftDisposition:
    reindexing = syntactic_patch_reindexing(schema)
    template = conditional_structural_template(schema)
    result = SchemaLiftDisposition(
        schema.identifier,
        gp._digest(schema),
        schema.inverse_schema_key,
        (
            LiftClassification.CONDITIONALLY_LIFTED
            if template is not None
            else LiftClassification.OBSTRUCTED
        ),
        (
            GeometricAdmission.STRUCTURAL_ONLY
            if template is not None
            else GeometricAdmission.EXCLUDED
        ),
        interface_closure_obstruction(schema, PatchSide.SOURCE),
        interface_closure_obstruction(schema, PatchSide.TARGET),
        reindexing,
        template,
        _RESCUE_BY_FAMILY[schema.family],
        gp.FailureGate.CARRIER_PRESERVATION,
    )
    if not result.verifies(schema):
        raise AssertionError("schema lift disposition failed replay")
    return result


def _exclusion_reason(identifier: str) -> str:
    return f"Work 85 exposed-edge interface-closure obstruction for {identifier}"


@dataclass(frozen=True)
class FinalHorizontalPresentation:
    candidate: gp.SemanticCandidatePresentation
    candidate_digest: str
    dispositions: tuple[SchemaLiftDisposition, ...]
    selection: gp.HorizontalSchemaSelection
    selected_schemas: tuple[gp.SemanticSchema, ...]
    mh_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work85-final-M_h-v1",
            self.candidate_digest,
            self.dispositions,
            self.selection.selection_digest,
            self.selected_schemas,
        )

    def verifies(self) -> bool:
        if (
            type(self.candidate) is not gp.SemanticCandidatePresentation
            or not self.candidate.verifies()
            or self.candidate_digest != self.candidate.semantic_locality_digest
            or len(self.dispositions) != len(self.candidate.admitted) == 18
            or tuple(row.schema_identifier for row in self.dispositions)
            != tuple(row.identifier for row in self.candidate.admitted)
            or len({row.schema_identifier for row in self.dispositions}) != 18
            or any(
                not disposition.verifies(schema)
                for disposition, schema in zip(
                    self.dispositions, self.candidate.admitted
                )
            )
        ):
            return False
        lookup = {row.schema_identifier: row for row in self.dispositions}
        if not all(
            row.inverse_schema_identifier in lookup
            and lookup[row.inverse_schema_identifier].inverse_schema_identifier
            == row.schema_identifier
            and lookup[row.inverse_schema_identifier].classification
            is row.classification
            and lookup[row.inverse_schema_identifier].admission is row.admission
            for row in self.dispositions
        ):
            return False
        expected_reasons = tuple(
            (schema.identifier, _exclusion_reason(schema.identifier))
            for schema in self.candidate.admitted
        )
        try:
            expected_selection = gp.build_horizontal_schema_selection(
                self.candidate, (), exclusion_reasons=expected_reasons
            )
        except (TypeError, ValueError):
            return False
        return (
            self.selection == expected_selection
            and self.selection.verifies()
            and self.selection.selected_schema_ids == ()
            and self.selected_schemas == ()
            and self.mh_digest == gp._digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_final_horizontal_presentation() -> FinalHorizontalPresentation:
    candidate = gp.build_candidate_presentation()
    dispositions = tuple(_schema_disposition(schema) for schema in candidate.admitted)
    selection = gp.build_horizontal_schema_selection(
        candidate,
        (),
        exclusion_reasons=tuple(
            (schema.identifier, _exclusion_reason(schema.identifier))
            for schema in candidate.admitted
        ),
    )
    provisional = FinalHorizontalPresentation(
        candidate,
        candidate.semantic_locality_digest,
        dispositions,
        selection,
        (),
        "",
    )
    result = FinalHorizontalPresentation(
        provisional.candidate,
        provisional.candidate_digest,
        provisional.dispositions,
        provisional.selection,
        provisional.selected_schemas,
        gp._digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("final empty Work-85 horizontal presentation failed replay")
    return result


@dataclass(frozen=True)
class FinalDigestGuard:
    candidate_digest: str
    total_digest: str
    accepted_presentation: str = "M_total/Work85/v1"

    def __post_init__(self) -> None:
        for value, noun in (
            (self.candidate_digest, "candidate digest"),
            (self.total_digest, "total-presentation digest"),
        ):
            if type(value) is not str or len(value) != 64:
                raise ValueError(f"{noun} must be one SHA-256 digest")
        if self.candidate_digest == self.total_digest:
            raise ValueError("candidate and final total digests must remain distinct")
        if self.accepted_presentation != "M_total/Work85/v1":
            raise ValueError("the Work-87 presentation guard has one frozen version")

    def accepts(self, digest: str) -> bool:
        return type(digest) is str and digest == self.total_digest

    def rejects_candidate(self) -> bool:
        return not self.accepts(self.candidate_digest)


@dataclass(frozen=True)
class TotalMovePresentation:
    horizontal: FinalHorizontalPresentation
    vertical_selection: gp.VerticalSchemaSelection
    vertical: gp.VerticalFamilyParameter
    horizontal_parameter: gp.HorizontalPresentationParameter
    structural_theory: gp.StructuralEquationTheory
    g_total: gp.GeometricComputad
    total_digest: str
    work87_guard: FinalDigestGuard
    historical_bounded_control: tuple[str, str]
    nonclaims: tuple[str, ...]

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work85-M_total-v1",
            self.horizontal,
            M_V,
            M_V_DIGEST,
            self.vertical_selection,
            self.vertical,
            self.horizontal_parameter,
            self.structural_theory,
            self.g_total,
            self.historical_bounded_control,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        if not self.horizontal.verifies():
            return False
        vertical_ids = tuple(row.identifier for row in M_V)
        try:
            expected_vertical_selection = gp.build_vertical_schema_selection(vertical_ids)
        except (TypeError, ValueError):
            return False
        candidate = self.horizontal.candidate
        return (
            self.vertical_selection == expected_vertical_selection
            and self.vertical_selection.verifies()
            and self.vertical_selection.manifest == M_V
            and self.vertical_selection.manifest_digest == M_V_DIGEST
            and self.vertical_selection.selected_schema_ids == vertical_ids
            and self.vertical.verifies()
            and self.vertical.identifier == "M_v.Work82-final-v1"
            and self.vertical.schema_selection == self.vertical_selection
            and self.vertical.regression_ground_edges == ()
            and self.vertical.label_generators == ()
            and self.vertical.context_generators == ()
            and self.vertical.substitution_generators == ()
            and self.vertical.whiskering_generators == ("identity-whisker",)
            and self.vertical.index_kind is gp.ContextIndexKind.FINITE_GENERATORS
            and self.horizontal_parameter.verifies()
            and self.horizontal_parameter.presentation == candidate
            and self.horizontal_parameter.selection == self.horizontal.selection
            and self.horizontal_parameter.permitted_whiskering == ()
            and self.horizontal_parameter.whiskering_index_kind
            is gp.ContextIndexKind.FINITE_GENERATORS
            and self.structural_theory.verifies_against(candidate)
            and self.g_total.verifies()
            and self.g_total.regression_verifies()
            and self.g_total.vertical == self.vertical
            and self.g_total.horizontal == self.horizontal_parameter
            and self.g_total.horizontal_schema_generators == ()
            and self.g_total.vertical_schema_generators == M_V
            and self.g_total.indexing is not None
            and self.g_total.indexing.horizontal_generators == ()
            and self.g_total.indexing.vertical_generators == tuple(sorted(vertical_ids))
            and self.total_digest == gp._digest(self.canonical_payload)
            and self.work87_guard
            == FinalDigestGuard(candidate.semantic_locality_digest, self.total_digest)
            and self.work87_guard.accepts(self.total_digest)
            and self.work87_guard.rejects_candidate()
            and self.historical_bounded_control == (
                "Work54-four-Graver-swap-fixtures",
                "bounded two-dimensional endpoint classification only; no Work-85 lift promotion",
            )
            and self.nonclaims == (
                "all eighteen frozen Work-84 candidates fail only their declared interface-preserving global lift gate",
                "the empty horizontal family does not refute a revised finite local presentation with explicit collars",
                "freezing M_total does not prove that M_total generates every equal-Phi pair",
            )
        )


@lru_cache(maxsize=1)
def build_total_move_presentation() -> TotalMovePresentation:
    horizontal = build_final_horizontal_presentation()
    vertical_ids = tuple(row.identifier for row in M_V)
    vertical_selection = gp.build_vertical_schema_selection(vertical_ids)
    vertical = gp.VerticalFamilyParameter(
        "M_v.Work82-final-v1",
        (),
        (),
        (),
        (),
        ("identity-whisker",),
        schema_selection=vertical_selection,
    )
    horizontal_parameter = gp.HorizontalPresentationParameter(
        horizontal.candidate,
        (),
        selection=horizontal.selection,
    )
    structural = gp.StructuralEquationTheory(
        "E_geom", horizontal.candidate.structural_isomorphisms, True
    )
    g_total = gp.build_geometric_computad(
        vertical, horizontal_parameter, structural
    )
    bounded = (
        "Work54-four-Graver-swap-fixtures",
        "bounded two-dimensional endpoint classification only; no Work-85 lift promotion",
    )
    nonclaims = (
        "all eighteen frozen Work-84 candidates fail only their declared interface-preserving global lift gate",
        "the empty horizontal family does not refute a revised finite local presentation with explicit collars",
        "freezing M_total does not prove that M_total generates every equal-Phi pair",
    )
    payload = (
        "work85-M_total-v1",
        horizontal,
        M_V,
        M_V_DIGEST,
        vertical_selection,
        vertical,
        horizontal_parameter,
        structural,
        g_total,
        bounded,
        nonclaims,
    )
    total_digest = gp._digest(payload)
    result = TotalMovePresentation(
        horizontal,
        vertical_selection,
        vertical,
        horizontal_parameter,
        structural,
        g_total,
        total_digest,
        FinalDigestGuard(horizontal.candidate_digest, total_digest),
        bounded,
        nonclaims,
    )
    if not result.verifies():
        raise AssertionError("final Work-85 M_total presentation failed replay")
    return result


@dataclass(frozen=True)
class KernelGadgetProbe:
    total: TotalMovePresentation
    candidate_count: int
    obstructed_count: int
    syntactic_reindexing_count: int
    orientation_refuted_reindexing_count: int
    conditional_structural_template_count: int
    horizontal_generator_count: int
    vertical_schema_count: int
    source_exposed_edge_count: int
    target_exposed_edge_count: int
    probe_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.total.total_digest,
            self.candidate_count,
            self.obstructed_count,
            self.syntactic_reindexing_count,
            self.orientation_refuted_reindexing_count,
            self.conditional_structural_template_count,
            self.horizontal_generator_count,
            self.vertical_schema_count,
            self.source_exposed_edge_count,
            self.target_exposed_edge_count,
        )

    def verifies(self) -> bool:
        dispositions = self.total.horizontal.dispositions
        return (
            self.total.verifies()
            and self.candidate_count == len(dispositions) == 18
            and self.obstructed_count
            == sum(row.classification is LiftClassification.OBSTRUCTED for row in dispositions)
            == 16
            and self.syntactic_reindexing_count
            == sum(row.syntactic_reindexing is not None for row in dispositions)
            == 4
            and self.orientation_refuted_reindexing_count
            == sum(
                row.syntactic_reindexing is not None
                and row.syntactic_reindexing.status
                is StructuralReindexingStatus.REFUTED_BY_ORIENTATION_CONFLICT
                for row in dispositions
            )
            == 2
            and self.conditional_structural_template_count
            == sum(row.conditional_template is not None for row in dispositions)
            == 2
            and self.conditional_structural_template_count
            == sum(
                row.classification is LiftClassification.CONDITIONALLY_LIFTED
                and row.admission is GeometricAdmission.STRUCTURAL_ONLY
                for row in dispositions
            )
            and self.horizontal_generator_count
            == len(self.total.horizontal.selected_schemas) == 0
            and self.vertical_schema_count
            == len(self.total.vertical_selection.selected_schemas) == 4
            and self.source_exposed_edge_count
            == sum(len(row.source_obstruction.boundary.exposed_edges) for row in dispositions)
            and self.target_exposed_edge_count
            == sum(len(row.target_obstruction.boundary.exposed_edges) for row in dispositions)
            and self.source_exposed_edge_count > 0
            and self.target_exposed_edge_count > 0
            and self.probe_digest == gp._digest(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_kernel_gadget_probe() -> KernelGadgetProbe:
    total = build_total_move_presentation()
    dispositions = total.horizontal.dispositions
    provisional = KernelGadgetProbe(
        total,
        len(dispositions),
        sum(row.classification is LiftClassification.OBSTRUCTED for row in dispositions),
        sum(row.syntactic_reindexing is not None for row in dispositions),
        sum(
            row.syntactic_reindexing is not None
            and row.syntactic_reindexing.status
            is StructuralReindexingStatus.REFUTED_BY_ORIENTATION_CONFLICT
            for row in dispositions
        ),
        sum(row.conditional_template is not None for row in dispositions),
        len(total.horizontal.selected_schemas),
        len(total.vertical_selection.selected_schemas),
        sum(len(row.source_obstruction.boundary.exposed_edges) for row in dispositions),
        sum(len(row.target_obstruction.boundary.exposed_edges) for row in dispositions),
        "",
    )
    result = KernelGadgetProbe(
        provisional.total,
        provisional.candidate_count,
        provisional.obstructed_count,
        provisional.syntactic_reindexing_count,
        provisional.orientation_refuted_reindexing_count,
        provisional.conditional_structural_template_count,
        provisional.horizontal_generator_count,
        provisional.vertical_schema_count,
        provisional.source_exposed_edge_count,
        provisional.target_exposed_edge_count,
        gp._digest(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-85 kernel-gadget probe failed replay")
    return result
