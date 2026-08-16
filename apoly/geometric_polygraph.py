"""Finite horizontal semantic candidates for Audit-4 Work 84.

The central object in this module is the frozen *semantic candidate*
presentation ``M_h^sem``.  It is not the geometrically lifted presentation of
Work 85.  Every admitted schema has a literal bounded source and target, a
total finite substitution table, a source-only matcher, an exact symbolic
defect calculation in ``ZZ[X]``, a separately declared inverse, concrete
Work-79 locality data, and a Work-80 evaluator adapter.  Every carrier-lift
obligation remains visibly unresolved.

Structural isomorphisms, quotient-sound edges, balanced-debt edges, rejected
proposals, vertical moves, and the Work-86 signed-occurrence presentation are
different types.  In particular, a finite tuple of Python constructors is not
reported as a finite computad when labels, contexts, substitutions, or
whiskering retain an undeclared infinite index.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
from functools import lru_cache
from hashlib import sha256
import itertools
import json
import re
from typing import Sequence

import sympy as sp

from .arithmetic_macroball import (
    AtomicLabel,
    LabelKind,
    OccurrenceBag,
    SignedOccurrence,
)
from .audit4_contracts import (
    BoundPolicy,
    FiniteLocalityBound,
    FinitePatchPattern,
    ForwardSchemaDeclaration,
    ForwardSchemaRegistry,
    GeneratorLevel,
    LabelTerm,
    LabelTermKind,
    LocalSchema,
    PatchIncidence,
    PatchNode,
    PatchNodeSort,
)
from .boundary_fibration import M_V, M_V_DIGEST, VerticalSchema
from .kernel_gap import FinitePermutation, PresentationParameter


__all__ = [
    "SemanticEvidenceKind",
    "FailureGate",
    "MatcherKind",
    "ContextIndexKind",
    "LiftObligationStatus",
    "CellDimension",
    "OneCellKind",
    "SchemaDispositionStatus",
    "SymbolicVertex",
    "SymbolicFace",
    "SemanticPatch",
    "Substitution",
    "FiniteAtomicLabelAlphabet",
    "ContextWord",
    "ContextWindow",
    "SymbolicDefectCertificate",
    "Work79LocalityAdapter",
    "Work80EvaluatorAdapter",
    "CarrierLiftObligation",
    "SemanticInverseWitness",
    "SemanticSchema",
    "RejectedSchema",
    "StructuralIsomorphism",
    "GeometricOneCell",
    "GeometricPath",
    "ConfluenceCell",
    "IdentityAmongConfluences",
    "GroundFace",
    "GroundSemanticPatch",
    "GroundStabilizerCertificate",
    "ContextStabilizerCertificate",
    "GroundOccurrence",
    "SourceMatchCertificate",
    "SemanticCandidatePresentation",
    "DimensionGrade",
    "GeometricPathCategory",
    "HorizontalSchemaDisposition",
    "HorizontalSchemaSelection",
    "VerticalSchemaDisposition",
    "VerticalSchemaSelection",
    "VerticalGroundRegressionEdge",
    "VerticalFamilyParameter",
    "HorizontalPresentationParameter",
    "StructuralEquationTheory",
    "FiniteIndexingData",
    "FiniteIndexingObligation",
    "GeometricComputad",
    "SignedOccurrenceObject",
    "SignedOccurrenceEdge",
    "SignedOccurrenceComparison",
    "SignedOccurrenceEndpointObligation",
    "SemanticPresentationProbe",
    "symbolic_defect",
    "enumerate_ground_occurrences",
    "instantiate_ground_occurrence",
    "match_semantic_source",
    "build_candidate_presentation",
    "build_horizontal_schema_selection",
    "build_vertical_schema_selection",
    "build_geometric_computad",
    "build_signed_occurrence_comparison",
    "build_semantic_presentation_probe",
]


class SemanticEvidenceKind(str, Enum):
    EXACT = "exact-ZZ[X]"
    QUOTIENT = "quotient-only"
    DEBT = "balanced-debt"
    REJECTED = "rejected"


class FailureGate(str, Enum):
    SEMANTIC_SOUNDNESS = "semantic-soundness"
    LOCALITY = "locality"
    REGULARITY = "regularity"
    CARRIER_PRESERVATION = "carrier-preservation"
    INVERTIBILITY = "invertibility"
    EFFECTIVE_MATCHING = "effective-matching"


_FAILURE_ORDER = tuple(FailureGate)


class MatcherKind(str, Enum):
    SOURCE_STRUCTURAL = "source-structural"
    TARGET_AWARE = "target-aware"
    PHI_ORACLE = "Phi-equality-oracle"
    GLOBAL_SEARCH = "successful-global-search"


class ContextIndexKind(str, Enum):
    FINITE_GENERATORS = "finite-context-generators"
    BOUNDED_TABLE = "bounded-ground-context-table"
    UNBOUNDED_LIST_METAVARIABLE = "unbounded-list-metavariable"


class LiftObligationStatus(str, Enum):
    UNRESOLVED_WORK85 = "unresolved-Work85"
    DISCHARGED = "discharged"
    REFUTED = "refuted"


class CellDimension(int, Enum):
    OBJECT = 0
    PATH = 1
    CONFLUENCE = 2
    IDENTITY_AMONG_CONFLUENCES = 3


class OneCellKind(str, Enum):
    STRUCTURAL_EQUATION = "structural-equation"
    VERTICAL_MOVE = "vertical-move"
    HORIZONTAL_MOVE = "horizontal-move"
    IDENTITY_PATH = "identity-path"


class SchemaDispositionStatus(str, Enum):
    SELECTED = "selected"
    EXCLUDED = "excluded-with-reason"


def _key(value: object, noun: str) -> str:
    if type(value) is not str or not value or value.strip() != value:
        raise ValueError(f"{noun} must be one nonempty trim-stable string")
    return value


def _exact_nonnegative(value: object, noun: str) -> int:
    if type(value) is not int or value < 0:
        raise TypeError(f"{noun} must be an exact nonnegative integer")
    return value


def _exact_positive(value: object, noun: str) -> int:
    if type(value) is not int or value <= 0:
        raise TypeError(f"{noun} must be an exact positive integer")
    return value


def _exact_bool(value: object, noun: str) -> bool:
    if type(value) is not bool:
        raise TypeError(f"{noun} must be an exact bool")
    return value


def _label_term_expression(term: LabelTerm) -> sp.Expr:
    if type(term) is not LabelTerm:
        raise TypeError("symbolic labels must be Work-79 LabelTerm values")
    if term.kind is LabelTermKind.CONSTANT:
        return sp.Integer(int(term.token))
    if term.kind is LabelTermKind.ATOM_VARIABLE:
        return sp.Symbol(term.token, integer=True)
    raise ValueError("inert labels cannot enter semantic macroface Phi")


@dataclass(frozen=True, order=True)
class SymbolicVertex:
    identifier: str
    label: LabelTerm

    def __post_init__(self) -> None:
        if re.fullmatch(r"[a-z][a-z0-9_]*", self.identifier) is None:
            raise ValueError("symbolic vertex identifiers must be plain local names")
        if type(self.label) is not LabelTerm or self.label.kind is LabelTermKind.INERT:
            raise TypeError("symbolic semantic vertices need non-inert Work-79 label terms")


def _minimal_rotation(word: tuple[str, ...]) -> tuple[str, ...]:
    return min(word[index:] + word[:index] for index in range(len(word)))


@dataclass(frozen=True, order=True)
class SymbolicFace:
    identifier: str
    cycle: tuple[str, ...]

    def __post_init__(self) -> None:
        if re.fullmatch(r"[a-z][a-z0-9_]*", self.identifier) is None:
            raise ValueError("symbolic face identifiers must be plain local names")
        if type(self.cycle) is not tuple or len(self.cycle) < 3:
            raise TypeError("a symbolic macroface needs an immutable cycle of length at least three")
        if any(re.fullmatch(r"[a-z][a-z0-9_]*", vertex) is None for vertex in self.cycle):
            raise ValueError("symbolic face cycles use plain local vertex names")
        if len(set(self.cycle)) != len(self.cycle):
            raise ValueError("a regular symbolic macroface cannot repeat a vertex")
        object.__setattr__(self, "cycle", _minimal_rotation(self.cycle))


@dataclass(frozen=True)
class SemanticPatch:
    """One literal finite semantic patch; no evaluator or callable matcher."""

    vertices: tuple[SymbolicVertex, ...]
    faces: tuple[SymbolicFace, ...]
    interface_vertices: tuple[str, ...]
    fine_cells: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if type(self.vertices) is not tuple or not self.vertices or any(
            type(value) is not SymbolicVertex for value in self.vertices
        ):
            raise TypeError("a semantic patch needs a nonempty tuple of symbolic vertices")
        if type(self.faces) is not tuple or not self.faces or any(
            type(value) is not SymbolicFace for value in self.faces
        ):
            raise TypeError("a semantic patch needs a nonempty tuple of symbolic faces")
        if type(self.interface_vertices) is not tuple or not self.interface_vertices or any(
            type(value) is not str for value in self.interface_vertices
        ):
            raise TypeError("a semantic patch needs a nonempty literal interface tuple")
        if type(self.fine_cells) is not tuple or any(type(value) is not str or not value for value in self.fine_cells):
            raise TypeError("fine-cell names must be nonempty strings in a tuple")
        vertices = tuple(sorted(self.vertices))
        faces = tuple(sorted(self.faces))
        fine = tuple(sorted(self.fine_cells))
        object.__setattr__(self, "vertices", vertices)
        object.__setattr__(self, "faces", faces)
        object.__setattr__(self, "fine_cells", fine)
        vertex_map = {value.identifier: value for value in vertices}
        if len(vertex_map) != len(vertices):
            raise ValueError("symbolic patch vertex identifiers must be unique")
        if len({value.identifier for value in faces}) != len(faces):
            raise ValueError("symbolic patch face identifiers must be unique")
        if len(set(self.interface_vertices)) != len(self.interface_vertices) or not set(self.interface_vertices) <= set(vertex_map):
            raise ValueError("literal interface vertices must be unique declared vertices")
        if len(set(fine)) != len(fine):
            raise ValueError("fine-cell names must be unique")
        if any(set(face.cycle) - set(vertex_map) for face in faces):
            raise ValueError("a symbolic face references an undeclared vertex")
        if {vertex for face in faces for vertex in face.cycle} != set(vertex_map):
            raise ValueError("every symbolic patch vertex must occur in a face")
        supports = tuple(frozenset(face.cycle) for face in faces)
        if len(supports) != len(set(supports)):
            raise ValueError("a regular semantic patch cannot repeat a face support")
        # Polyhedral intersection: two regular faces meet in no more than one
        # edge.  This is a local regularity gate, not a disk/ball theorem.
        for left, right in itertools.combinations(faces, 2):
            common = set(left.cycle) & set(right.cycle)
            if len(common) > 2:
                raise ValueError("two regular patch faces cannot overlap in three vertices")
            if len(common) == 2:
                pair = frozenset(common)
                left_edges = {frozenset((left.cycle[index], left.cycle[(index + 1) % len(left.cycle)])) for index in range(len(left.cycle))}
                right_edges = {frozenset((right.cycle[index], right.cycle[(index + 1) % len(right.cycle)])) for index in range(len(right.cycle))}
                if pair not in left_edges or pair not in right_edges:
                    raise ValueError("a two-vertex face intersection must be one common edge")

    @property
    def vertex_map(self) -> dict[str, SymbolicVertex]:
        return {value.identifier: value for value in self.vertices}

    @property
    def label_variables(self) -> tuple[str, ...]:
        return tuple(sorted({
            value.label.token for value in self.vertices
            if value.label.kind is LabelTermKind.ATOM_VARIABLE
        }))

    @property
    def expression(self) -> sp.Expr:
        vertices = self.vertex_map
        return sp.expand(sum((
            sp.prod(_label_term_expression(vertices[vertex].label) for vertex in face.cycle)
            for face in self.faces
        ), sp.Integer(0)))

    @property
    def incidence_count(self) -> int:
        return sum(len(face.cycle) for face in self.faces)


@dataclass(frozen=True)
class Substitution:
    key: str
    images: tuple[tuple[str, AtomicLabel], ...]

    def __post_init__(self) -> None:
        _key(self.key, "substitution key")
        if type(self.images) is not tuple or any(
            type(row) is not tuple or len(row) != 2
            or type(row[0]) is not str
            or re.fullmatch(r"[a-z][a-z0-9_]*", row[0]) is None
            or type(row[1]) is not AtomicLabel
            for row in self.images
        ):
            raise TypeError("a substitution is an immutable tuple from variable names to AtomicLabel")
        if tuple(sorted(self.images, key=lambda row: row[0])) != self.images:
            raise ValueError("substitution images must be in canonical variable order")
        if len({row[0] for row in self.images}) != len(self.images):
            raise ValueError("a total substitution cannot assign one variable twice")

    @property
    def mapping(self) -> dict[str, AtomicLabel]:
        return dict(self.images)


@dataclass(frozen=True)
class FiniteAtomicLabelAlphabet:
    """One literal finite atom scope; constants remain fixed label syntax."""

    atoms: tuple[AtomicLabel, ...]
    constant_policy: str = "the constants -1, 0, and 1 are fixed and are not substitution images"

    def __post_init__(self) -> None:
        if type(self.atoms) is not tuple or not self.atoms or any(
            type(atom) is not AtomicLabel or atom.kind is not LabelKind.ATOM
            for atom in self.atoms
        ):
            raise TypeError("the finite atomic alphabet needs a nonempty tuple of atom labels")
        if tuple(sorted(set(self.atoms))) != self.atoms:
            raise ValueError("finite atom labels must be unique and canonical")
        if self.constant_policy != "the constants -1, 0, and 1 are fixed and are not substitution images":
            raise ValueError("the Work-84 constant substitution policy is frozen")

    def complete_substitutions(self, variables: tuple[str, ...]) -> tuple[Substitution, ...]:
        if type(variables) is not tuple or tuple(sorted(set(variables))) != variables or any(
            re.fullmatch(r"[a-z][a-z0-9_]*", variable) is None for variable in variables
        ):
            raise ValueError("substitution variables must be unique canonical local names")
        if not variables:
            return (Substitution("empty", ()),)
        rows = []
        for index, images in enumerate(itertools.product(self.atoms, repeat=len(variables))):
            rows.append(Substitution(
                f"cartesian_{index:0{max(1, len(str(len(self.atoms) ** len(variables) - 1)))}d}",
                tuple(zip(variables, images)),
            ))
        return tuple(rows)

    def verifies_complete(self, variables: tuple[str, ...], substitutions: tuple[Substitution, ...]) -> bool:
        return substitutions == self.complete_substitutions(variables)


@dataclass(frozen=True)
class ContextWord:
    """An arbitrary finite word over finitely many declared context generators."""

    generators: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if type(self.generators) is not tuple or any(
            type(item) is not str or re.fullmatch(r"[a-z][a-z0-9_]*", item) is None
            for item in self.generators
        ):
            raise TypeError("a context word is a finite tuple of local generator names")

    @property
    def identifier(self) -> str:
        return "ctx_empty" if not self.generators else "ctx." + ".".join(self.generators)

    def verifies(self, window: "ContextWindow") -> bool:
        return (
            type(window) is ContextWindow
            and window.index_kind is ContextIndexKind.FINITE_GENERATORS
            and set(self.generators) <= set(window.context_generators)
            and not window.rewrites_whole_context
        )


@dataclass(frozen=True)
class ContextWindow:
    changed_incidence_bound: int
    inspected_incidence_bound: int
    context_generators: tuple[str, ...]
    ground_contexts: tuple[str, ...]
    index_kind: ContextIndexKind
    rewrites_whole_context: bool = False

    def __post_init__(self) -> None:
        _exact_positive(self.changed_incidence_bound, "changed-incidence bound")
        _exact_positive(self.inspected_incidence_bound, "inspected-incidence bound")
        for value, noun in (
            (self.context_generators, "context generators"),
            (self.ground_contexts, "ground contexts"),
        ):
            if type(value) is not tuple or not value or any(type(item) is not str or not item for item in value):
                raise TypeError(f"{noun} must be a nonempty immutable string tuple")
            if len(set(value)) != len(value):
                raise ValueError(f"{noun} cannot repeat an index")
            if any(re.fullmatch(r"[a-z][a-z0-9_]*", item) is None for item in value):
                raise ValueError(f"{noun} must use finite local generator names, not list syntax")
        if type(self.index_kind) is not ContextIndexKind:
            raise TypeError("context index kind must be typed")
        _exact_bool(self.rewrites_whole_context, "whole-context flag")

    @property
    def locally_admissible(self) -> bool:
        return (
            self.index_kind in {
                ContextIndexKind.FINITE_GENERATORS,
                ContextIndexKind.BOUNDED_TABLE,
            }
            and not self.rewrites_whole_context
        )

    @property
    def regression_contexts(self) -> tuple[str, ...]:
        """Names of finite test words, never an exhaustive context language."""

        return self.ground_contexts


@dataclass(frozen=True)
class SymbolicDefectCertificate:
    source_expression: sp.Expr
    target_expression: sp.Expr
    expanded_defect: sp.Expr
    variables: tuple[str, ...]
    derivation: tuple[str, ...]

    def verifies(self, source: SemanticPatch, target: SemanticPatch) -> bool:
        if type(source) is not SemanticPatch or type(target) is not SemanticPatch:
            return False
        expected_source = sp.expand(source.expression)
        expected_target = sp.expand(target.expression)
        expected_defect = sp.expand(expected_source - expected_target)
        return (
            sp.expand(self.source_expression - expected_source) == 0
            and sp.expand(self.target_expression - expected_target) == 0
            and sp.expand(self.expanded_defect - expected_defect) == 0
            and self.variables == tuple(sorted(set(source.label_variables) | set(target.label_variables)))
            and type(self.derivation) is tuple
            and self.derivation == (
                "expand literal source macroface products in ZZ[X]",
                "expand literal target macroface products in ZZ[X]",
                "subtract target from source and collect exact coefficients",
            )
        )


def symbolic_defect(source: SemanticPatch, target: SemanticPatch) -> SymbolicDefectCertificate:
    if type(source) is not SemanticPatch or type(target) is not SemanticPatch:
        raise TypeError("symbolic defect needs two literal semantic patches")
    result = SymbolicDefectCertificate(
        source.expression,
        target.expression,
        sp.expand(source.expression - target.expression),
        tuple(sorted(set(source.label_variables) | set(target.label_variables))),
        (
            "expand literal source macroface products in ZZ[X]",
            "expand literal target macroface products in ZZ[X]",
            "subtract target from source and collect exact coefficients",
        ),
    )
    if not result.verifies(source, target):
        raise AssertionError("literal symbolic defect failed replay")
    return result


# ---------------------------------------------------------------------------
# Literal Work-79 locality and Work-80 evaluation adapters
# ---------------------------------------------------------------------------


def _work79_pattern(patch: SemanticPatch) -> FinitePatchPattern:
    vertex_nodes = tuple(
        PatchNode(vertex.identifier, PatchNodeSort.SEMANTIC_VERTEX, vertex.label)
        for vertex in patch.vertices
    )
    face_nodes = tuple(
        PatchNode(f"face_{face.identifier}", PatchNodeSort.FACE, None)
        for face in patch.faces
    )
    cyclic_nodes: list[PatchNode] = []
    cyclic_incidences: list[PatchIncidence] = []
    for face in patch.faces:
        face_key = f"face_{face.identifier}"
        for index, vertex in enumerate(face.cycle):
            following = face.cycle[(index + 1) % len(face.cycle)]
            previous = face.cycle[(index - 1) % len(face.cycle)]
            edge_key = (
                f"edge_{face.identifier}_{index}_"
                f"s{len(vertex)}_{vertex}_t{len(following)}_{following}"
            )
            corner_key = (
                f"corner_{face.identifier}_{index}_"
                f"p{len(previous)}_{previous}_v{len(vertex)}_{vertex}_"
                f"n{len(following)}_{following}"
            )
            cyclic_nodes.extend((
                PatchNode(edge_key, PatchNodeSort.EDGE, None),
                PatchNode(corner_key, PatchNodeSort.EDGE, None),
            ))
            # The directed endpoint roles and cyclic predecessor/successor are
            # encoded injectively in the node keys.  The incidence poset then
            # retains the actual attaching cycle instead of only vertex-face
            # membership, which would lose adjacent transpositions.
            cyclic_incidences.extend((
                PatchIncidence(vertex, edge_key),
                PatchIncidence(following, edge_key),
                PatchIncidence(edge_key, face_key),
                PatchIncidence(vertex, corner_key),
                PatchIncidence(corner_key, face_key),
            ))
    nodes = vertex_nodes + face_nodes + tuple(cyclic_nodes)
    incidences = tuple(sorted(cyclic_incidences, key=lambda row: (row.lower, row.upper)))
    return FinitePatchPattern(nodes, incidences, patch.interface_vertices)


@dataclass(frozen=True)
class Work79LocalityAdapter:
    identifier: str
    local_schema: LocalSchema
    finite_bound: FiniteLocalityBound
    changed_semantic_cells: int
    changed_fine_cells: int
    changed_incidences: int
    context_rule: str = (
        "an arbitrary unchanged boundary word passes through the fixed interface; "
        "only the finite inspected window may be changed"
    )

    def verifies(self, schema: "SemanticSchema") -> bool:
        if type(schema) is not SemanticSchema:
            return False
        try:
            expected = LocalSchema(
                schema.identifier,
                schema.family,
                GeneratorLevel.SCHEMA,
                _work79_pattern(schema.source),
                _work79_pattern(schema.target),
                BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
            )
        except (TypeError, ValueError):
            return False
        return (
            self.identifier == "adapter.work79.finite-local-schema-v1"
            and self.local_schema == expected
            and self.finite_bound == expected.bound
            and type(self.changed_semantic_cells) is int
            and type(self.changed_fine_cells) is int
            and type(self.changed_incidences) is int
            and self.changed_semantic_cells == schema.changed_semantic_cells
            and self.changed_fine_cells == schema.changed_fine_cells
            and self.changed_incidences == schema.changed_incidences
            and 0 <= self.changed_incidences <= self.finite_bound.changed_incidence_bound
            and self.finite_bound.outer_interface_bound == len(schema.source.interface_vertices)
            and self.context_rule
            == "an arbitrary unchanged boundary word passes through the fixed interface; only the finite inspected window may be changed"
        )


def _atomic_constant(term: LabelTerm) -> AtomicLabel:
    if term.kind is not LabelTermKind.CONSTANT:
        raise TypeError("only constant Work-79 terms have canonical AtomicLabel values")
    return {
        "-1": AtomicLabel.neg_one(),
        "0": AtomicLabel.zero(),
        "1": AtomicLabel.one(),
    }[term.token]


@dataclass(frozen=True, order=True)
class GroundFace:
    identifier: str
    cycle: tuple[str, ...]

    def __post_init__(self) -> None:
        if re.fullmatch(r"[a-z][a-z0-9_]*", self.identifier) is None:
            raise ValueError("ground face identifiers must be plain local names")
        if (
            type(self.cycle) is not tuple
            or len(self.cycle) < 3
            or any(
                type(vertex) is not str
                or re.fullmatch(r"[a-z][a-z0-9_]*", vertex) is None
                for vertex in self.cycle
            )
            or len(set(self.cycle)) != len(self.cycle)
        ):
            raise ValueError("a ground face needs one regular immutable cycle")
        object.__setattr__(self, "cycle", _minimal_rotation(self.cycle))


@dataclass(frozen=True)
class GroundSemanticPatch:
    vertex_labels: tuple[tuple[str, AtomicLabel], ...]
    faces: tuple[GroundFace, ...]
    interface_vertices: tuple[str, ...]
    fine_cells: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.vertex_labels) is not tuple or not self.vertex_labels or any(
            type(row) is not tuple or len(row) != 2
            or type(row[0]) is not str or type(row[1]) is not AtomicLabel
            for row in self.vertex_labels
        ):
            raise TypeError("ground vertices need an immutable identifier/AtomicLabel table")
        if tuple(sorted(self.vertex_labels, key=lambda row: row[0])) != self.vertex_labels:
            raise ValueError("ground vertex labels must be canonically ordered")
        if len({row[0] for row in self.vertex_labels}) != len(self.vertex_labels):
            raise ValueError("ground vertex identifiers must be unique")
        if any(
            re.fullmatch(r"[a-z][a-z0-9_]*", row[0]) is None
            for row in self.vertex_labels
        ):
            raise ValueError("ground vertex identifiers must be plain local names")
        if type(self.faces) is not tuple or not self.faces or any(type(face) is not GroundFace for face in self.faces):
            raise TypeError("ground faces must be a nonempty immutable tuple")
        if tuple(sorted(self.faces)) != self.faces:
            raise ValueError("ground faces must be canonically ordered")
        if (
            type(self.interface_vertices) is not tuple
            or not self.interface_vertices
            or any(type(vertex) is not str for vertex in self.interface_vertices)
        ):
            raise TypeError("ground interfaces must be nonempty string tuples")
        if len(set(self.interface_vertices)) != len(self.interface_vertices):
            raise ValueError("ground interfaces cannot repeat a vertex")
        if (
            type(self.fine_cells) is not tuple
            or any(type(cell) is not str or not cell for cell in self.fine_cells)
        ):
            raise TypeError("ground fine cells must be an immutable string tuple")
        if tuple(sorted(self.fine_cells)) != self.fine_cells or len(set(self.fine_cells)) != len(self.fine_cells):
            raise ValueError("ground fine cells must be unique and canonical")
        vertex_keys = {row[0] for row in self.vertex_labels}
        if not set(self.interface_vertices) <= vertex_keys:
            raise ValueError("a ground interface vertex is undeclared")
        if any(set(face.cycle) - vertex_keys for face in self.faces):
            raise ValueError("a ground face uses an undeclared vertex")
        if len({face.identifier for face in self.faces}) != len(self.faces):
            raise ValueError("ground face identifiers must be unique")
        supports = tuple(frozenset(face.cycle) for face in self.faces)
        if len(set(supports)) != len(supports):
            raise ValueError("a ground patch cannot repeat a face support")
        if {vertex for face in self.faces for vertex in face.cycle} != vertex_keys:
            raise ValueError("every ground vertex must occur in a face")
        for left, right in itertools.combinations(self.faces, 2):
            common = set(left.cycle) & set(right.cycle)
            if len(common) > 2:
                raise ValueError("two regular ground faces cannot overlap in three vertices")
            if len(common) == 2:
                pair = frozenset(common)
                left_edges = {
                    frozenset((left.cycle[index], left.cycle[(index + 1) % len(left.cycle)]))
                    for index in range(len(left.cycle))
                }
                right_edges = {
                    frozenset((right.cycle[index], right.cycle[(index + 1) % len(right.cycle)]))
                    for index in range(len(right.cycle))
                }
                if pair not in left_edges or pair not in right_edges:
                    raise ValueError("a two-vertex ground-face intersection must be one common edge")

    @property
    def label_map(self) -> dict[str, AtomicLabel]:
        return dict(self.vertex_labels)

    @property
    def polynomial(self) -> sp.Expr:
        labels = self.label_map
        return sp.expand(sum((
            sp.prod(labels[vertex].polynomial() for vertex in face.cycle)
            for face in self.faces
        ), sp.Integer(0)))

    @property
    def occurrence_bag(self) -> OccurrenceBag:
        labels = self.label_map
        occurrences = []
        for face in self.faces:
            row = tuple(labels[vertex] for vertex in face.cycle)
            if any(label.kind is LabelKind.ZERO for label in row):
                continue
            sign = -1 if sum(label.kind is LabelKind.NEG_ONE for label in row) % 2 else 1
            atoms = tuple(
                int(label.atom_code)
                for label in row
                if label.kind is LabelKind.ATOM and label.atom_code is not None
            )
            occurrences.append(SignedOccurrence(sign, atoms))
        return OccurrenceBag(tuple(occurrences))

    @property
    def digest(self) -> str:
        return _digest(self)


def _ground_patch(patch: SemanticPatch, substitution: Substitution) -> GroundSemanticPatch:
    if type(patch) is not SemanticPatch or type(substitution) is not Substitution:
        raise TypeError("grounding needs a literal semantic patch and total substitution")
    mapping = substitution.mapping
    if set(mapping) != set(patch.label_variables):
        raise ValueError("the substitution is not total on this literal patch")
    rows = []
    for vertex in patch.vertices:
        label = (
            mapping[vertex.label.token]
            if vertex.label.kind is LabelTermKind.ATOM_VARIABLE
            else _atomic_constant(vertex.label)
        )
        rows.append((vertex.identifier, label))
    return GroundSemanticPatch(
        tuple(sorted(rows)),
        tuple(GroundFace(face.identifier, face.cycle) for face in patch.faces),
        patch.interface_vertices,
        patch.fine_cells,
    )


@dataclass(frozen=True)
class Work80EvaluatorAdapter:
    identifier: str
    coefficient_ring: str
    evaluator: str

    def evaluate(self, patch: SemanticPatch, substitution: Substitution) -> sp.Expr:
        if self.identifier != "adapter.work80.atomic-macroface-Phi-v1":
            raise ValueError("unknown Work-80 evaluator adapter")
        return _ground_patch(patch, substitution).polynomial

    def verifies(self, schema: "SemanticSchema") -> bool:
        if (
            type(schema) is not SemanticSchema
            or self.identifier != "adapter.work80.atomic-macroface-Phi-v1"
            or self.coefficient_ring != "ZZ[X]"
            or self.evaluator
            != "AtomicLabel.polynomial followed by literal semantic macroface product-sum"
        ):
            return False
        if not all(
            set(substitution.mapping)
            == set(schema.source.label_variables) | set(schema.target.label_variables)
            for substitution in schema.substitutions
        ):
            return False
        try:
            return all(
                sp.expand(
                    self.evaluate(schema.source, substitution)
                    - self.evaluate(schema.target, substitution)
                )
                == sp.expand(schema.defect.expanded_defect.subs({
                    sp.Symbol(variable, integer=True): substitution.mapping[variable].polynomial()
                    for variable in schema.defect.variables
                }))
                for substitution in schema.substitutions
            )
        except (KeyError, TypeError, ValueError):
            return False


# ---------------------------------------------------------------------------
# Schema evidence, admission, inverses, and literal ground occurrences
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class CarrierLiftObligation:
    identifier: str
    status: LiftObligationStatus
    required_artifact: str
    statement: str
    source: SemanticPatch
    target: SemanticPatch
    oriented_interface: tuple[SymbolicVertex, ...]
    local_schema: LocalSchema
    context: ContextWindow
    locality_coordinates: tuple[int, int, int]
    source_digest: str
    target_digest: str
    interface_digest: str
    locality_digest: str

    def __post_init__(self) -> None:
        _key(self.identifier, "carrier-lift obligation")
        if type(self.status) is not LiftObligationStatus:
            raise TypeError("carrier-lift obligation status must be typed")
        _key(self.required_artifact, "required lift artifact")
        _key(self.statement, "carrier-lift statement")
        if type(self.source) is not SemanticPatch or type(self.target) is not SemanticPatch:
            raise TypeError("carrier-lift debt retains literal semantic endpoints")
        if type(self.oriented_interface) is not tuple or not self.oriented_interface or any(
            type(item) is not SymbolicVertex for item in self.oriented_interface
        ):
            raise TypeError("carrier-lift debt retains the literal oriented interface")
        if type(self.local_schema) is not LocalSchema or type(self.context) is not ContextWindow:
            raise TypeError("carrier-lift debt retains exact locality payloads")
        if type(self.locality_coordinates) is not tuple or len(self.locality_coordinates) != 3 or any(
            type(item) is not int or item < 0 for item in self.locality_coordinates
        ):
            raise TypeError("carrier-lift locality coordinates are exact nonnegative integers")
        for value, noun in (
            (self.source_digest, "lift source digest"),
            (self.target_digest, "lift target digest"),
            (self.interface_digest, "lift interface digest"),
            (self.locality_digest, "lift locality digest"),
        ):
            if type(value) is not str or len(value) != 64:
                raise ValueError(f"{noun} must be one SHA-256 digest")

    def verifies(self, schema: "SemanticSchema") -> bool:
        if type(schema) is not SemanticSchema:
            return False
        expected_artifact = (
            f"Work85.geometric-lift[{schema.identifier}]::"
            "bounded-sector-or-collar-or-zero-port-gadget"
        )
        expected_statement = (
            f"Work 85 must construct the ball-preserving geometric lift of "
            f"{schema.identifier} from its literal source to target while fixing "
            f"the oriented interface {schema.source.interface_vertices!r}"
        )
        return (
            self.identifier == f"lift.{schema.identifier}"
            and self.status is LiftObligationStatus.UNRESOLVED_WORK85
            and self.required_artifact == expected_artifact
            and self.statement == expected_statement
            and self.source == schema.source
            and self.target == schema.target
            and self.oriented_interface == tuple(
                schema.source.vertex_map[key] for key in schema.source.interface_vertices
            )
            and self.local_schema == schema.work79_adapter.local_schema
            and self.context == schema.context
            and self.locality_coordinates == (
                schema.changed_semantic_cells,
                schema.changed_fine_cells,
                schema.changed_incidences,
            )
            and self.source_digest == _digest(schema.source)
            and self.target_digest == _digest(schema.target)
            and self.interface_digest == _digest((
                schema.source.interface_vertices,
                tuple(schema.source.vertex_map[key] for key in schema.source.interface_vertices),
            ))
            and self.locality_digest == _digest((
                schema.work79_adapter.local_schema,
                schema.context,
                schema.changed_semantic_cells,
                schema.changed_fine_cells,
                schema.changed_incidences,
            ))
        )


@dataclass(frozen=True)
class SemanticInverseWitness:
    """Literal reverse endpoint data; a name alone is never an inverse proof."""

    inverse_schema_key: str
    reverse_source: SemanticPatch
    reverse_target: SemanticPatch
    reverse_source_digest: str
    reverse_target_digest: str
    derivation: tuple[str, ...]

    def __post_init__(self) -> None:
        _key(self.inverse_schema_key, "inverse-witness schema key")
        if type(self.reverse_source) is not SemanticPatch \
                or type(self.reverse_target) is not SemanticPatch:
            raise TypeError("inverse witnesses retain literal reverse endpoints")
        for value, noun in (
            (self.reverse_source_digest, "inverse source digest"),
            (self.reverse_target_digest, "inverse target digest"),
        ):
            if type(value) is not str or len(value) != 64:
                raise ValueError(f"{noun} must be one SHA-256 digest")
        if type(self.derivation) is not tuple or self.derivation != (
            "the reverse source is literally the declared forward target",
            "the reverse target is literally the declared forward source",
            "the named inverse must be paired mutually in M_h^sem",
        ):
            raise ValueError("inverse witness derivation is frozen and immutable")

    def verifies(self, schema: "SemanticSchema") -> bool:
        return (
            type(schema) is SemanticSchema
            and self.inverse_schema_key == schema.inverse_schema_key
            and self.reverse_source == schema.target
            and self.reverse_target == schema.source
            and self.reverse_source_digest == _digest(schema.target)
            and self.reverse_target_digest == _digest(schema.source)
            and self.derivation == (
                "the reverse source is literally the declared forward target",
                "the reverse target is literally the declared forward source",
                "the named inverse must be paired mutually in M_h^sem",
            )
        )


@dataclass(frozen=True)
class SemanticSchema:
    identifier: str
    family: str
    source: SemanticPatch
    target: SemanticPatch
    label_alphabet: FiniteAtomicLabelAlphabet
    substitutions: tuple[Substitution, ...]
    context: ContextWindow
    matcher: MatcherKind
    evidence_kind: SemanticEvidenceKind
    defect: SymbolicDefectCertificate
    inverse_schema_key: str
    inverse_witness: SemanticInverseWitness
    changed_semantic_cells: int
    changed_fine_cells: int
    changed_incidences: int
    work79_adapter: Work79LocalityAdapter
    work80_adapter: Work80EvaluatorAdapter
    lift_obligation: CarrierLiftObligation
    quotient_ideal: tuple[sp.Expr, ...] = ()
    debt_path: tuple[sp.Expr, ...] = ()

    def __post_init__(self) -> None:
        _key(self.identifier, "semantic schema identifier")
        _key(self.family, "semantic schema family")
        if type(self.source) is not SemanticPatch or type(self.target) is not SemanticPatch:
            raise TypeError("semantic schema endpoints must be literal SemanticPatch values")
        if type(self.label_alphabet) is not FiniteAtomicLabelAlphabet:
            raise TypeError("semantic schemas need one explicit finite atomic alphabet")
        if type(self.substitutions) is not tuple or not self.substitutions or any(
            type(row) is not Substitution for row in self.substitutions
        ):
            raise TypeError("a semantic schema needs a nonempty finite substitution table")
        if tuple(sorted(self.substitutions, key=lambda row: row.key)) != self.substitutions:
            raise ValueError("schema substitutions must be in canonical key order")
        if len({row.key for row in self.substitutions}) != len(self.substitutions):
            raise ValueError("schema substitution keys must be unique")
        if type(self.context) is not ContextWindow or type(self.matcher) is not MatcherKind:
            raise TypeError("schema context and matcher must be typed")
        if type(self.evidence_kind) is not SemanticEvidenceKind or self.evidence_kind is SemanticEvidenceKind.REJECTED:
            raise ValueError("non-rejected schemas use exact, quotient, or debt evidence")
        if type(self.defect) is not SymbolicDefectCertificate:
            raise TypeError("schema defect evidence must retain its exact expressions")
        _key(self.inverse_schema_key, "inverse schema key")
        if type(self.inverse_witness) is not SemanticInverseWitness:
            raise TypeError("semantic schemas need a literal replayable inverse witness")
        for value, noun in (
            (self.changed_semantic_cells, "changed semantic cells"),
            (self.changed_fine_cells, "changed fine cells"),
            (self.changed_incidences, "changed incidences"),
        ):
            _exact_nonnegative(value, noun)
        if type(self.work79_adapter) is not Work79LocalityAdapter or type(self.work80_adapter) is not Work80EvaluatorAdapter:
            raise TypeError("semantic schemas need concrete Work-79 and Work-80 adapters")
        if type(self.lift_obligation) is not CarrierLiftObligation:
            raise TypeError("semantic schemas retain a typed carrier-lift obligation")
        if type(self.quotient_ideal) is not tuple or type(self.debt_path) is not tuple:
            raise TypeError("quotient and debt evidence must be immutable tuples")

    @property
    def variables(self) -> tuple[str, ...]:
        return tuple(sorted(set(self.source.label_variables) | set(self.target.label_variables)))

    @property
    def semantically_exact(self) -> bool:
        return self.evidence_kind is SemanticEvidenceKind.EXACT and sp.expand(self.defect.expanded_defect) == 0

    def verifies(self) -> bool:
        if self.source.interface_vertices != self.target.interface_vertices:
            return False
        if self.inverse_schema_key == self.identifier:
            return False
        source_vertices = self.source.vertex_map
        target_vertices = self.target.vertex_map
        if any(source_vertices[key] != target_vertices[key] for key in self.source.interface_vertices):
            return False
        if any(set(row.mapping) != set(self.variables) for row in self.substitutions):
            return False
        if not self.label_alphabet.verifies_complete(self.variables, self.substitutions):
            return False
        if not self.defect.verifies(self.source, self.target):
            return False
        if not self.inverse_witness.verifies(self):
            return False
        if not self.work79_adapter.verifies(self) or not self.work80_adapter.verifies(self):
            return False
        if self.changed_semantic_cells != (
            len(set(self.source.vertices) ^ set(self.target.vertices))
            + len(set(self.source.faces) ^ set(self.target.faces))
        ):
            return False
        if self.changed_fine_cells != len(set(self.source.fine_cells) ^ set(self.target.fine_cells)):
            return False
        if self.changed_incidences != _changed_incidences(self.source, self.target):
            return False
        if self.changed_incidences > self.context.changed_incidence_bound:
            return False
        if self.context.inspected_incidence_bound < max(
            len(_work79_pattern(self.source).incidences),
            len(_work79_pattern(self.target).incidences),
        ):
            return False
        if self.matcher is not MatcherKind.SOURCE_STRUCTURAL or not self.context.locally_admissible:
            return False
        if self.evidence_kind is SemanticEvidenceKind.EXACT:
            if sp.expand(self.defect.expanded_defect) != 0 or self.quotient_ideal or self.debt_path:
                return False
            if not all(
                sp.expand(self.work80_adapter.evaluate(self.source, row)
                          - self.work80_adapter.evaluate(self.target, row)) == 0
                for row in self.substitutions
            ):
                return False
        elif self.evidence_kind is SemanticEvidenceKind.QUOTIENT:
            if sp.expand(self.defect.expanded_defect) == 0 or not self.quotient_ideal or self.debt_path:
                return False
            variables = tuple(sp.Symbol(value, integer=True) for value in self.variables)
            try:
                if sp.reduced(self.defect.expanded_defect, self.quotient_ideal, *variables)[1] != 0:
                    return False
            except (KeyError, TypeError, ValueError):
                return False
        elif self.evidence_kind is SemanticEvidenceKind.DEBT:
            if sp.expand(self.defect.expanded_defect) == 0 or self.quotient_ideal or not self.debt_path:
                return False
            if sp.expand(sum(self.debt_path, sp.Integer(0))) != 0:
                return False
            if sp.expand(self.debt_path[0] - self.defect.expanded_defect) != 0:
                return False
        return (
            self.lift_obligation.status is LiftObligationStatus.UNRESOLVED_WORK85
            and self.lift_obligation.verifies(self)
        )


@dataclass(frozen=True)
class RejectedSchema:
    identifier: str
    family: str
    source: SemanticPatch | None
    target: SemanticPatch | None
    evidence_kind: SemanticEvidenceKind
    first_failed_gate: FailureGate
    failed_gates: tuple[FailureGate, ...]
    reason: str

    def __post_init__(self) -> None:
        _key(self.identifier, "rejected-schema identifier")
        _key(self.family, "rejected-schema family")
        if self.source is not None and type(self.source) is not SemanticPatch:
            raise TypeError("a rejected source must remain a literal SemanticPatch when present")
        if self.target is not None and type(self.target) is not SemanticPatch:
            raise TypeError("a rejected target must remain a literal SemanticPatch when present")
        if type(self.evidence_kind) is not SemanticEvidenceKind:
            raise TypeError("rejected evidence kind must be typed")
        if type(self.first_failed_gate) is not FailureGate:
            raise TypeError("the first failed gate must be typed")
        if type(self.failed_gates) is not tuple or not self.failed_gates or any(type(row) is not FailureGate for row in self.failed_gates):
            raise TypeError("all failed gates must be retained in a nonempty tuple")
        if self.first_failed_gate != min(self.failed_gates, key=_FAILURE_ORDER.index):
            raise ValueError("a rejection must retain its first failed gate")
        _key(self.reason, "rejection reason")


def _encode(value: object) -> object:
    """Canonical, executable-data-only encoding used by every frozen digest."""

    if isinstance(value, Enum):
        return value.value
    if isinstance(value, sp.Basic):
        return {"sympy-srepr": sp.srepr(value)}
    if is_dataclass(value):
        return {
            field.name: _encode(getattr(value, field.name))
            for field in fields(value)
        }
    if isinstance(value, tuple):
        return [_encode(item) for item in value]
    if isinstance(value, frozenset):
        return sorted((_encode(item) for item in value), key=repr)
    if isinstance(value, dict):
        return {
            str(key): _encode(item)
            for key, item in sorted(value.items(), key=lambda row: str(row[0]))
        }
    if value is None or type(value) in {str, int, bool}:
        return value
    raise TypeError(f"unsupported canonical payload value {type(value).__name__}")


def _digest(value: object) -> str:
    payload = json.dumps(
        _encode(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")
    return sha256(payload).hexdigest()


def _transported_cycles(
    patch: GroundSemanticPatch, permutation: FinitePermutation
) -> tuple[tuple[str, ...], ...]:
    order = tuple(vertex for vertex, _ in patch.vertex_labels)
    if len(permutation.images) != len(order):
        raise ValueError("ground transport permutation has the wrong degree")
    image = {
        order[index]: order[permutation.images[index]]
        for index in range(len(order))
    }
    return tuple(sorted(
        _minimal_rotation(tuple(image[vertex] for vertex in face.cycle))
        for face in patch.faces
    ))


def _stabilizer_candidates(
    patch: GroundSemanticPatch,
) -> tuple[FinitePermutation, ...]:
    order = tuple(vertex for vertex, _ in patch.vertex_labels)
    labels = patch.label_map
    interface = set(patch.interface_vertices)
    free_groups: dict[AtomicLabel, list[int]] = {}
    for index, vertex in enumerate(order):
        if vertex not in interface:
            free_groups.setdefault(labels[vertex], []).append(index)
    groups = tuple(
        tuple(group) for _, group in sorted(free_groups.items(), key=lambda row: row[0])
    )
    choices = tuple(tuple(itertools.permutations(group)) for group in groups)
    results = []
    for images_by_group in itertools.product(*choices) if choices else ((),):
        images = list(range(len(order)))
        for group, group_images in zip(groups, images_by_group):
            for source, target in zip(group, group_images):
                images[source] = target
        results.append(FinitePermutation(tuple(images)))
    return tuple(sorted(results))


@dataclass(frozen=True)
class GroundStabilizerCertificate:
    """The full boundary-fixed, label-preserving oriented stabilizer."""

    patch: GroundSemanticPatch
    patch_digest: str
    vertex_order: tuple[str, ...]
    boundary_fixed: tuple[str, ...]
    elements: tuple[FinitePermutation, ...]
    exhaustive_candidates: int

    def __post_init__(self) -> None:
        if type(self.patch) is not GroundSemanticPatch:
            raise TypeError("a ground stabilizer retains its complete literal patch")
        if type(self.patch_digest) is not str or len(self.patch_digest) != 64:
            raise ValueError("a ground stabilizer needs one SHA-256 patch digest")
        if type(self.vertex_order) is not tuple or any(type(item) is not str for item in self.vertex_order):
            raise TypeError("stabilizer vertex order must be a string tuple")
        if type(self.boundary_fixed) is not tuple or any(type(item) is not str for item in self.boundary_fixed):
            raise TypeError("stabilizer boundary must be a string tuple")
        if type(self.elements) is not tuple or not self.elements or any(
            type(item) is not FinitePermutation for item in self.elements
        ):
            raise TypeError("stabilizer elements must be a nonempty finite-permutation tuple")
        _exact_positive(self.exhaustive_candidates, "stabilizer candidate count")

    def verifies(self, patch: GroundSemanticPatch) -> bool:
        if type(patch) is not GroundSemanticPatch:
            return False
        order = tuple(vertex for vertex, _ in patch.vertex_labels)
        candidates = _stabilizer_candidates(patch)
        original_cycles = tuple(sorted(face.cycle for face in patch.faces))
        expected = tuple(
            permutation for permutation in candidates
            if _transported_cycles(patch, permutation) == original_cycles
        )
        values = set(self.elements)
        identity = FinitePermutation.identity(len(order))
        return (
            self.patch_digest == patch.digest
            and self.patch == patch
            and self.vertex_order == order
            and self.boundary_fixed == patch.interface_vertices
            and self.exhaustive_candidates == len(candidates)
            and self.elements == expected
            and identity in values
            and all(item.inverse() in values for item in values)
            and all(left.compose(right) in values for left in values for right in values)
        )


def _ground_stabilizer(patch: GroundSemanticPatch) -> GroundStabilizerCertificate:
    candidates = _stabilizer_candidates(patch)
    original_cycles = tuple(sorted(face.cycle for face in patch.faces))
    result = GroundStabilizerCertificate(
        patch,
        patch.digest,
        tuple(vertex for vertex, _ in patch.vertex_labels),
        patch.interface_vertices,
        tuple(
            permutation for permutation in candidates
            if _transported_cycles(patch, permutation) == original_cycles
        ),
        len(candidates),
    )
    if not result.verifies(patch):
        raise AssertionError("full literal ground stabilizer failed replay")
    return result


@dataclass(frozen=True)
class ContextStabilizerCertificate:
    """Bind both endpoint actions to the unchanged arbitrary context word."""

    context_word: ContextWord
    source_patch: GroundSemanticPatch
    target_patch: GroundSemanticPatch
    source_stabilizer: GroundStabilizerCertificate
    target_stabilizer: GroundStabilizerCertificate
    source_patch_digest: str
    target_patch_digest: str
    source_actions: tuple[tuple[int, ...], ...]
    target_actions: tuple[tuple[int, ...], ...]
    action_rule: str = "every endpoint stabilizer acts on its literal patch and fixes the entire context word pointwise"

    def __post_init__(self) -> None:
        if type(self.context_word) is not ContextWord:
            raise TypeError("context-stabilizer evidence needs one explicit context word")
        if type(self.source_patch) is not GroundSemanticPatch \
                or type(self.target_patch) is not GroundSemanticPatch:
            raise TypeError("context-stabilizer evidence retains literal endpoint patches")
        if type(self.source_stabilizer) is not GroundStabilizerCertificate \
                or type(self.target_stabilizer) is not GroundStabilizerCertificate:
            raise TypeError("context-stabilizer evidence retains literal endpoint stabilizers")
        for value in (self.source_patch_digest, self.target_patch_digest):
            if type(value) is not str or len(value) != 64:
                raise ValueError("context-stabilizer endpoints need SHA-256 metadata")
        for value, noun in (
            (self.source_actions, "source context actions"),
            (self.target_actions, "target context actions"),
        ):
            if type(value) is not tuple or not value or any(
                type(row) is not tuple or any(type(item) is not int for item in row)
                for row in value
            ):
                raise TypeError(f"{noun} must explicitly list every permutation action")
        if self.action_rule != "every endpoint stabilizer acts on its literal patch and fixes the entire context word pointwise":
            raise ValueError("the unchanged-context stabilizer action is frozen")

    def verifies(
        self,
        source: GroundSemanticPatch,
        target: GroundSemanticPatch,
        source_stabilizer: GroundStabilizerCertificate,
        target_stabilizer: GroundStabilizerCertificate,
        window: ContextWindow,
    ) -> bool:
        return (
            self.context_word.verifies(window)
            and self.source_patch == source
            and self.target_patch == target
            and self.source_stabilizer == source_stabilizer
            and self.target_stabilizer == target_stabilizer
            and self.source_patch_digest == source.digest
            and self.target_patch_digest == target.digest
            and source_stabilizer.verifies(source)
            and target_stabilizer.verifies(target)
            and self.source_actions == tuple(row.images for row in source_stabilizer.elements)
            and self.target_actions == tuple(row.images for row in target_stabilizer.elements)
        )


@dataclass(frozen=True)
class GroundOccurrence:
    identifier: str
    schema_identifier: str
    substitution: Substitution
    context_word: ContextWord
    source: GroundSemanticPatch
    target: GroundSemanticPatch
    source_stabilizer: GroundStabilizerCertificate
    target_stabilizer: GroundStabilizerCertificate
    context_stabilizer: ContextStabilizerCertificate

    def __post_init__(self) -> None:
        _key(self.identifier, "ground occurrence identifier")
        _key(self.schema_identifier, "ground occurrence schema")
        if type(self.substitution) is not Substitution:
            raise TypeError("ground occurrences retain their total substitution")
        if type(self.context_word) is not ContextWord:
            raise TypeError("ground occurrences retain an arbitrary finite context word")
        if type(self.source) is not GroundSemanticPatch or type(self.target) is not GroundSemanticPatch:
            raise TypeError("ground occurrences retain literal endpoints")
        if type(self.source_stabilizer) is not GroundStabilizerCertificate \
                or type(self.target_stabilizer) is not GroundStabilizerCertificate:
            raise TypeError("ground occurrences retain both full stabilizers")
        if type(self.context_stabilizer) is not ContextStabilizerCertificate:
            raise TypeError("ground occurrences retain the unchanged-context action")

    @property
    def context_key(self) -> str:
        return self.context_word.identifier

    def verifies(self, schema: SemanticSchema) -> bool:
        if type(schema) is not SemanticSchema:
            return False
        try:
            expected_source = _ground_patch(schema.source, self.substitution)
            expected_target = _ground_patch(schema.target, self.substitution)
        except (KeyError, TypeError, ValueError):
            return False
        return (
            schema.evidence_kind is SemanticEvidenceKind.EXACT
            and self.schema_identifier == schema.identifier
            and self.substitution in schema.substitutions
            and self.context_word.verifies(schema.context)
            and self.identifier
            == f"occ.{schema.identifier}.{self.substitution.key}.{self.context_word.identifier}"
            and self.source == expected_source
            and self.target == expected_target
            and sp.expand(self.source.polynomial - self.target.polynomial) == 0
            and self.source_stabilizer.verifies(self.source)
            and self.target_stabilizer.verifies(self.target)
            and self.context_stabilizer.verifies(
                self.source,
                self.target,
                self.source_stabilizer,
                self.target_stabilizer,
                schema.context,
            )
        )


@dataclass(frozen=True)
class SourceMatchCertificate:
    """Replayable source-only decision; no target, Phi, or search input exists."""

    schema_identifier: str
    substitution: Substitution
    context_word: ContextWord
    candidate_source: GroundSemanticPatch
    expected_source: GroundSemanticPatch
    structural_equal: bool
    accepted: bool
    derivation: tuple[str, ...]

    def __post_init__(self) -> None:
        _key(self.schema_identifier, "source-match schema")
        if type(self.substitution) is not Substitution or type(self.context_word) is not ContextWord:
            raise TypeError("source matches retain exact substitution and context inputs")
        if type(self.candidate_source) is not GroundSemanticPatch \
                or type(self.expected_source) is not GroundSemanticPatch:
            raise TypeError("source matches compare complete literal ground patches")
        _exact_bool(self.structural_equal, "source structural-equality decision")
        _exact_bool(self.accepted, "source match decision")
        if type(self.derivation) is not tuple or not self.derivation:
            raise TypeError("source match needs a nonempty deterministic derivation tuple")

    def verifies(self, schema: SemanticSchema) -> bool:
        if type(schema) is not SemanticSchema or schema.matcher is not MatcherKind.SOURCE_STRUCTURAL:
            return False
        if self.substitution not in schema.substitutions:
            return False
        expected = _ground_patch(schema.source, self.substitution)
        equal = self.candidate_source == expected
        return (
            self.schema_identifier == schema.identifier
            and self.expected_source == expected
            and self.structural_equal is equal
            and self.accepted is (equal and self.context_word.verifies(schema.context))
            and self.derivation == (
                "ground the declared source AST under the allowed total substitution",
                "compare full vertex labels, oriented faces, interface, and fine cells",
                "validate the finite context word against declared source-side generators",
            )
        )


def match_semantic_source(
    schema: SemanticSchema,
    substitution: Substitution,
    candidate_source: GroundSemanticPatch,
    context_word: ContextWord,
) -> SourceMatchCertificate:
    """Effective matcher whose public signature has no target/evaluator slot."""

    if type(schema) is not SemanticSchema or schema.matcher is not MatcherKind.SOURCE_STRUCTURAL:
        raise TypeError("source matching needs one source-structural semantic schema")
    if substitution not in schema.substitutions:
        raise ValueError("source matcher substitution is outside the complete finite table")
    if type(candidate_source) is not GroundSemanticPatch:
        raise TypeError("source matcher candidate must be a literal ground patch")
    if type(context_word) is not ContextWord:
        raise TypeError("source matcher context must be one finite word")
    expected = _ground_patch(schema.source, substitution)
    equal = candidate_source == expected
    valid_context = context_word.verifies(schema.context)
    result = SourceMatchCertificate(
        schema.identifier,
        substitution,
        context_word,
        candidate_source,
        expected,
        equal,
        equal and valid_context,
        (
            "ground the declared source AST under the allowed total substitution",
            "compare full vertex labels, oriented faces, interface, and fine cells",
            "validate the finite context word against declared source-side generators",
        ),
    )
    if not result.verifies(schema):
        raise AssertionError("source-only matcher certificate failed replay")
    return result


def _inverse_registry_binds(
    schema: SemanticSchema,
    registry: tuple[SemanticSchema, ...],
) -> bool:
    if type(registry) is not tuple or any(type(row) is not SemanticSchema for row in registry):
        return False
    lookup = {row.identifier: row for row in registry}
    inverse = lookup.get(schema.inverse_schema_key)
    return (
        len(lookup) == len(registry)
        and lookup.get(schema.identifier) == schema
        and inverse is not None
        and inverse.identifier != schema.identifier
        and inverse.source == schema.target
        and inverse.target == schema.source
        and inverse.inverse_schema_key == schema.identifier
        and schema.inverse_witness.verifies(schema)
        and inverse.inverse_witness.verifies(inverse)
        and schema.inverse_witness.reverse_source == inverse.source
        and schema.inverse_witness.reverse_target == inverse.target
    )


def _instantiate_ground_occurrence_from_registry(
    schema: SemanticSchema,
    substitution: Substitution,
    context_word: ContextWord,
    registry: tuple[SemanticSchema, ...],
) -> GroundOccurrence:
    """Internal total replayer after a literal mutual-inverse registry check."""

    if (
        type(schema) is not SemanticSchema
        or not schema.semantically_exact
        or not schema.verifies()
        or not _inverse_registry_binds(schema, registry)
    ):
        raise ValueError("ground occurrence construction needs one admitted exact schema")
    if substitution not in schema.substitutions:
        raise ValueError("substitution is outside the complete frozen atomic table")
    if type(context_word) is not ContextWord or not context_word.verifies(schema.context):
        raise ValueError("context word uses an undeclared generator")
    source = _ground_patch(schema.source, substitution)
    match = match_semantic_source(schema, substitution, source, context_word)
    if not match.accepted:
        raise AssertionError("declared source failed its own effective matcher")
    target = _ground_patch(schema.target, substitution)
    source_stabilizer = _ground_stabilizer(source)
    target_stabilizer = _ground_stabilizer(target)
    context_stabilizer = ContextStabilizerCertificate(
        context_word,
        source,
        target,
        source_stabilizer,
        target_stabilizer,
        source.digest,
        target.digest,
        tuple(row.images for row in source_stabilizer.elements),
        tuple(row.images for row in target_stabilizer.elements),
    )
    result = GroundOccurrence(
        f"occ.{schema.identifier}.{substitution.key}.{context_word.identifier}",
        schema.identifier,
        substitution,
        context_word,
        source,
        target,
        source_stabilizer,
        target_stabilizer,
        context_stabilizer,
    )
    if not result.verifies(schema):
        raise AssertionError("literal ground occurrence failed replay")
    return result


def instantiate_ground_occurrence(
    presentation: "SemanticCandidatePresentation",
    schema: SemanticSchema,
    substitution: Substitution,
    context_word: ContextWord,
) -> GroundOccurrence:
    """Replay one occurrence only through the frozen mutual-inverse registry."""

    if type(presentation) is not SemanticCandidatePresentation or not presentation.verifies():
        raise ValueError("occurrence construction requires the frozen M_h^sem presentation registry")
    return _instantiate_ground_occurrence_from_registry(
        schema, substitution, context_word, presentation.admitted
    )


def _regression_ground_occurrences(
    schema: SemanticSchema,
    registry: tuple[SemanticSchema, ...],
) -> tuple[GroundOccurrence, ...]:
    """Finite regression census, not all words in the generated context monoid."""

    regression_words = (
        ContextWord(()),
        ContextWord(("left_whisker",)),
        ContextWord(("right_whisker",)),
    )
    return tuple(
        _instantiate_ground_occurrence_from_registry(
            schema, substitution, context_word, registry
        )
        for substitution in schema.substitutions
        for context_word in regression_words
    )


def enumerate_ground_occurrences(
    presentation: "SemanticCandidatePresentation",
    schema: SemanticSchema,
) -> tuple[GroundOccurrence, ...]:
    """Public regression census through the frozen presentation registry."""

    if type(presentation) is not SemanticCandidatePresentation or not presentation.verifies():
        raise ValueError("occurrence enumeration requires the frozen M_h^sem presentation registry")
    return _regression_ground_occurrences(schema, presentation.admitted)


@dataclass(frozen=True)
class StructuralIsomorphism:
    """A declared reindexing, deliberately not a horizontal generator."""

    identifier: str
    source: GroundSemanticPatch
    target: GroundSemanticPatch
    vertex_bijection: tuple[tuple[str, str], ...]
    face_bijection: tuple[tuple[str, str], ...]
    equation: str

    def __post_init__(self) -> None:
        _key(self.identifier, "structural-isomorphism identifier")
        if type(self.source) is not GroundSemanticPatch or type(self.target) is not GroundSemanticPatch:
            raise TypeError("a structural isomorphism needs literal ground endpoints")
        if type(self.vertex_bijection) is not tuple or any(
            type(row) is not tuple or len(row) != 2
            or any(type(item) is not str for item in row)
            for row in self.vertex_bijection
        ):
            raise TypeError("a structural isomorphism needs an explicit vertex bijection")
        if type(self.face_bijection) is not tuple or any(
            type(row) is not tuple or len(row) != 2
            or any(type(item) is not str for item in row)
            for row in self.face_bijection
        ):
            raise TypeError("a structural isomorphism needs an explicit face bijection")
        _key(self.equation, "structural equation")

    def verifies(self) -> bool:
        mapping = dict(self.vertex_bijection)
        if len(mapping) != len(self.vertex_bijection):
            return False
        source_vertices = tuple(vertex for vertex, _ in self.source.vertex_labels)
        target_vertices = tuple(vertex for vertex, _ in self.target.vertex_labels)
        if set(mapping) != set(source_vertices) or set(mapping.values()) != set(target_vertices):
            return False
        face_mapping = dict(self.face_bijection)
        if len(face_mapping) != len(self.face_bijection):
            return False
        source_faces = {face.identifier: face for face in self.source.faces}
        target_faces = {face.identifier: face for face in self.target.faces}
        if set(face_mapping) != set(source_faces) or set(face_mapping.values()) != set(target_faces):
            return False
        source_labels = self.source.label_map
        target_labels = self.target.label_map
        if any(source_labels[left] != target_labels[right] for left, right in mapping.items()):
            return False
        transported = {
            face_mapping[identifier]: _minimal_rotation(tuple(mapping[vertex] for vertex in face.cycle))
            for identifier, face in source_faces.items()
        }
        return (
            transported == {identifier: face.cycle for identifier, face in target_faces.items()}
            and tuple(mapping[vertex] for vertex in self.source.interface_vertices)
            == self.target.interface_vertices
            and self.source.fine_cells == self.target.fine_cells
            and self.source.occurrence_bag == self.target.occurrence_bag
            and sp.expand(self.source.polynomial - self.target.polynomial) == 0
        )


# ---------------------------------------------------------------------------
# Frozen semantic candidate catalogue
# ---------------------------------------------------------------------------


def _constant(token: str) -> LabelTerm:
    return LabelTerm(LabelTermKind.CONSTANT, token)


def _variable(token: str) -> LabelTerm:
    return LabelTerm(LabelTermKind.ATOM_VARIABLE, token)


def _patch(
    vertices: Sequence[tuple[str, LabelTerm]],
    faces: Sequence[tuple[str, tuple[str, ...]]],
    interface: tuple[str, ...],
    fine_cells: tuple[str, ...] = (),
) -> SemanticPatch:
    return SemanticPatch(
        tuple(SymbolicVertex(identifier, label) for identifier, label in vertices),
        tuple(SymbolicFace(identifier, cycle) for identifier, cycle in faces),
        interface,
        fine_cells,
    )


def _changed_incidences(source: SemanticPatch, target: SemanticPatch) -> int:
    before = {
        (row.lower, row.upper) for row in _work79_pattern(source).incidences
    }
    after = {
        (row.lower, row.upper) for row in _work79_pattern(target).incidences
    }
    # One changed attachment replaces one old incidence by one new incidence;
    # insertions/deletions contribute their unmatched tail.  Taking the larger
    # directed difference is symmetric and remains bounded by the larger
    # literal endpoint incidence table.
    return max(len(before - after), len(after - before))


def _work84_alphabet() -> FiniteAtomicLabelAlphabet:
    return FiniteAtomicLabelAlphabet((AtomicLabel.atom(0), AtomicLabel.atom(1)))


def _schema_substitutions(source: SemanticPatch, target: SemanticPatch) -> tuple[Substitution, ...]:
    variables = tuple(sorted(set(source.label_variables) | set(target.label_variables)))
    return _work84_alphabet().complete_substitutions(variables)


def _make_schema(
    identifier: str,
    family: str,
    source: SemanticPatch,
    target: SemanticPatch,
    inverse_schema_key: str,
    evidence_kind: SemanticEvidenceKind = SemanticEvidenceKind.EXACT,
    quotient_ideal: tuple[sp.Expr, ...] = (),
    debt_path: tuple[sp.Expr, ...] = (),
) -> SemanticSchema:
    changed_semantic = (
        len(set(source.vertices) ^ set(target.vertices))
        + len(set(source.faces) ^ set(target.faces))
    )
    changed_fine = len(set(source.fine_cells) ^ set(target.fine_cells))
    changed_incidence = _changed_incidences(source, target)
    local_schema = LocalSchema(
        identifier,
        family,
        GeneratorLevel.SCHEMA,
        _work79_pattern(source),
        _work79_pattern(target),
        BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
    )
    work79 = Work79LocalityAdapter(
        "adapter.work79.finite-local-schema-v1",
        local_schema,
        local_schema.bound,
        changed_semantic,
        changed_fine,
        changed_incidence,
    )
    work80 = Work80EvaluatorAdapter(
        "adapter.work80.atomic-macroface-Phi-v1",
        "ZZ[X]",
        "AtomicLabel.polynomial followed by literal semantic macroface product-sum",
    )
    defect = symbolic_defect(source, target)
    context = ContextWindow(
        max(1, changed_incidence),
        max(
            len(_work79_pattern(source).incidences),
            len(_work79_pattern(target).incidences),
        ),
        ("left_whisker", "right_whisker"),
        ("empty", "left", "right"),
        ContextIndexKind.FINITE_GENERATORS,
    )
    lift = CarrierLiftObligation(
        f"lift.{identifier}",
        LiftObligationStatus.UNRESOLVED_WORK85,
        f"Work85.geometric-lift[{identifier}]::bounded-sector-or-collar-or-zero-port-gadget",
        (
            f"Work 85 must construct the ball-preserving geometric lift of {identifier} "
            f"from its literal source to target while fixing the oriented interface "
            f"{source.interface_vertices!r}"
        ),
        source,
        target,
        tuple(source.vertex_map[key] for key in source.interface_vertices),
        local_schema,
        context,
        (changed_semantic, changed_fine, changed_incidence),
        _digest(source),
        _digest(target),
        _digest((
            source.interface_vertices,
            tuple(source.vertex_map[key] for key in source.interface_vertices),
        )),
        _digest((local_schema, context, changed_semantic, changed_fine, changed_incidence)),
    )
    inverse_witness = SemanticInverseWitness(
        inverse_schema_key,
        target,
        source,
        _digest(target),
        _digest(source),
        (
            "the reverse source is literally the declared forward target",
            "the reverse target is literally the declared forward source",
            "the named inverse must be paired mutually in M_h^sem",
        ),
    )
    result = SemanticSchema(
        identifier=identifier,
        family=family,
        source=source,
        target=target,
        label_alphabet=_work84_alphabet(),
        substitutions=_schema_substitutions(source, target),
        context=context,
        matcher=MatcherKind.SOURCE_STRUCTURAL,
        evidence_kind=evidence_kind,
        defect=defect,
        inverse_schema_key=inverse_schema_key,
        inverse_witness=inverse_witness,
        changed_semantic_cells=changed_semantic,
        changed_fine_cells=changed_fine,
        changed_incidences=changed_incidence,
        work79_adapter=work79,
        work80_adapter=work80,
        lift_obligation=lift,
        quotient_ideal=quotient_ideal,
        debt_path=debt_path,
    )
    if not result.verifies():
        raise AssertionError(f"semantic schema {identifier} failed its frozen replay")
    return result


@lru_cache(maxsize=1)
def _candidate_endpoint_pairs() -> tuple[tuple[str, SemanticPatch, SemanticPatch], ...]:
    one, zero, neg = _constant("1"), _constant("0"), _constant("-1")
    x, y = _variable("x"), _variable("y")

    zero_port_source = _patch(
        (("a", x), ("b", y), ("p", one), ("q", one), ("z0", zero), ("z1", zero)),
        (("f", ("p", "z0", "a", "q")), ("g", ("p", "z1", "b", "q"))),
        ("p", "q"),
    )
    zero_port_target = _patch(
        (("a", x), ("b", y), ("p", one), ("q", one), ("z0", zero), ("z1", zero)),
        (("f", ("p", "z0", "b", "q")), ("g", ("p", "z1", "a", "q"))),
        ("p", "q"),
    )

    isolation_source = _patch(
        (("p", one), ("q", one), ("r", one), ("s", one), ("x", x)),
        (("f", ("p", "x", "q")), ("g", ("r", "x", "s"))),
        ("p", "q", "r", "s"),
    )
    isolation_target = _patch(
        (("p", one), ("q", one), ("r", one), ("s", one), ("x0", x), ("x1", x)),
        (("f", ("p", "x0", "q")), ("g", ("r", "x1", "s"))),
        ("p", "q", "r", "s"),
    )

    neutral_source = _patch(
        (("p", one), ("q", one), ("x", x)),
        (("f", ("p", "x", "q")),),
        ("p", "q"),
    )
    neutral_target = _patch(
        (("p", one), ("q", one), ("u", one), ("x", x)),
        (("f", ("p", "u", "x", "q")),),
        ("p", "q"),
    )

    transpose_source = _patch(
        (("p", one), ("q", one), ("x", x), ("y", y)),
        (("f", ("p", "x", "y", "q")),),
        ("p", "q"),
    )
    transpose_target = _patch(
        (("p", one), ("q", one), ("x", x), ("y", y)),
        (("f", ("p", "y", "x", "q")),),
        ("p", "q"),
    )

    sign_source = neutral_source
    sign_target = _patch(
        (("n0", neg), ("n1", neg), ("p", one), ("q", one), ("x", x)),
        (("f", ("p", "n0", "n1", "x", "q")),),
        ("p", "q"),
    )

    scaffold_source = _patch(
        (("p", one), ("q", one), ("u0", one), ("u1", one), ("z", zero)),
        (("f", ("p", "z", "u0", "u1", "q")),),
        ("p", "q"),
    )
    scaffold_target = _patch(
        (("p", one), ("q", one), ("z", zero)),
        (("f", ("p", "z", "q")),),
        ("p", "q"),
    )

    sector_source = _patch(
        (
            ("p0", one), ("p1", one), ("p2", one),
            ("q0", one), ("q1", one), ("q2", one), ("x", x),
        ),
        (
            ("f0", ("p0", "x", "q0")),
            ("f1", ("p1", "x", "q1")),
            ("f2", ("p2", "x", "q2")),
        ),
        ("p0", "q0", "p1", "q1", "p2", "q2"),
    )
    sector_target = _patch(
        (
            ("p0", one), ("p1", one), ("p2", one),
            ("q0", one), ("q1", one), ("q2", one),
            ("x0", x), ("x1", x), ("x2", x),
        ),
        (
            ("f0", ("p0", "x0", "q0")),
            ("f1", ("p1", "x1", "q1")),
            ("f2", ("p2", "x2", "q2")),
        ),
        ("p0", "q0", "p1", "q1", "p2", "q2"),
    )

    birth_source = _patch(
        (("p", one), ("q", one), ("x0", x), ("y0", y), ("z0", zero), ("z1", zero)),
        (("s0", ("p", "z0", "x0")), ("s1", ("q", "z1", "y0"))),
        ("p", "q"),
    )
    birth_target = _patch(
        (
            ("a", one), ("b", neg), ("p", one), ("q", one),
            ("x0", x), ("x1", x), ("x2", x),
            ("y0", y), ("y1", y), ("y2", y),
            ("z0", zero), ("z1", zero),
        ),
        (
            ("neg", ("b", "x2", "y2")),
            ("pos", ("a", "x1", "y1")),
            ("s0", ("p", "z0", "x0")),
            ("s1", ("q", "z1", "y0")),
        ),
        ("p", "q"),
    )

    wallet_source = _patch(
        (("p", one), ("q", neg), ("x0", x), ("x1", x), ("y0", y), ("y1", y)),
        (("neg", ("q", "x1", "y1")), ("pos", ("p", "x0", "y0"))),
        ("p", "q"),
    )
    wallet_target = _patch(
        (("p", one), ("q", neg), ("x2", x), ("x3", x), ("y2", y), ("y3", y)),
        (("neg", ("q", "x3", "y3")), ("pos", ("p", "x2", "y2"))),
        ("p", "q"),
    )

    return (
        ("zero-port-transport", zero_port_source, zero_port_target),
        ("local-face-isolation", isolation_source, isolation_target),
        ("neutral-one-insertion", neutral_source, neutral_target),
        ("adjacent-factor-transposition", transpose_source, transpose_target),
        ("sign-pair-transport", sign_source, sign_target),
        ("zero-scaffold-reduction", scaffold_source, scaffold_target),
        ("sector-splitting", sector_source, sector_target),
        ("opposite-sign-birth-death", birth_source, birth_target),
        ("correction-wallet-transport", wallet_source, wallet_target),
    )


@lru_cache(maxsize=1)
def _exact_catalogue() -> tuple[SemanticSchema, ...]:
    result = []
    for family, source, target in _candidate_endpoint_pairs():
        forward = f"sem.{family}.forward"
        reverse = f"sem.{family}.reverse"
        result.extend((
            _make_schema(forward, family, source, target, reverse),
            _make_schema(reverse, family, target, source, forward),
        ))
    return tuple(sorted(result, key=lambda row: row.identifier))


@lru_cache(maxsize=1)
def _diagnostic_catalogue() -> tuple[tuple[SemanticSchema, ...], tuple[SemanticSchema, ...]]:
    one, x = _constant("1"), _variable("x")
    source = _patch(
        (("p", one), ("x0", x), ("x1", x)),
        (("f", ("p", "x0", "x1")),),
        ("p",),
    )
    target = _patch(
        (("p", one), ("u", one), ("x0", x)),
        (("f", ("p", "x0", "u")),),
        ("p",),
    )
    variable = sp.Symbol("x", integer=True)
    quotient = (
        _make_schema(
            "diagnostic.idempotent-quotient.forward",
            "idempotent-quotient-control",
            source,
            target,
            "diagnostic.idempotent-quotient.reverse",
            SemanticEvidenceKind.QUOTIENT,
            (variable ** 2 - variable,),
        ),
        _make_schema(
            "diagnostic.idempotent-quotient.reverse",
            "idempotent-quotient-control",
            target,
            source,
            "diagnostic.idempotent-quotient.forward",
            SemanticEvidenceKind.QUOTIENT,
            (variable ** 2 - variable,),
        ),
    )
    forward_defect = symbolic_defect(source, target).expanded_defect
    reverse_defect = symbolic_defect(target, source).expanded_defect
    debt = (
        _make_schema(
            "diagnostic.balanced-debt.forward",
            "balanced-debt-control",
            source,
            target,
            "diagnostic.balanced-debt.reverse",
            SemanticEvidenceKind.DEBT,
            debt_path=(forward_defect, -forward_defect),
        ),
        _make_schema(
            "diagnostic.balanced-debt.reverse",
            "balanced-debt-control",
            target,
            source,
            "diagnostic.balanced-debt.forward",
            SemanticEvidenceKind.DEBT,
            debt_path=(reverse_defect, -reverse_defect),
        ),
    )
    return quotient, debt


@lru_cache(maxsize=1)
def _rejected_catalogue() -> tuple[RejectedSchema, ...]:
    pairs = _candidate_endpoint_pairs()
    exact_source, exact_target = pairs[2][1], pairs[2][2]
    nonexact_source, nonexact_target = _diagnostic_catalogue()[0][0].source, _diagnostic_catalogue()[0][0].target
    rows = (
        RejectedSchema(
            "reject.sampled-idempotence-as-exact", "sampled-idempotence-as-exact",
            nonexact_source, nonexact_target, SemanticEvidenceKind.REJECTED,
            FailureGate.SEMANTIC_SOUNDNESS, (FailureGate.SEMANTIC_SOUNDNESS,),
            "the exact defect is x**2-x; quotient reduction and samples cannot certify equality in ZZ[X]",
        ),
        RejectedSchema(
            "reject.whole-list-context", "whole-list-context",
            exact_source, exact_target, SemanticEvidenceKind.REJECTED,
            FailureGate.LOCALITY, (FailureGate.LOCALITY,),
            "an unbounded list metavariable is rewritten in full, so no uniform changed-incidence bound exists",
        ),
        RejectedSchema(
            "reject.nonregular-repeated-vertex", "nonregular-repeated-vertex",
            None, None, SemanticEvidenceKind.REJECTED,
            FailureGate.REGULARITY, (FailureGate.REGULARITY,),
            "the proposed polygon repeats a vertex and cannot inhabit the regular SemanticPatch type",
        ),
        RejectedSchema(
            "reject.uncertified-carrier-surgery", "uncertified-carrier-surgery",
            exact_source, exact_target, SemanticEvidenceKind.REJECTED,
            FailureGate.CARRIER_PRESERVATION, (FailureGate.CARRIER_PRESERVATION,),
            "semantic equality alone supplies no ball-preserving carrier surgery",
        ),
        RejectedSchema(
            "reject.mismatched-named-inverse", "mismatched-named-inverse",
            exact_source, exact_target, SemanticEvidenceKind.REJECTED,
            FailureGate.INVERTIBILITY, (FailureGate.INVERTIBILITY,),
            "the named reverse does not literally swap source and target",
        ),
        RejectedSchema(
            "reject.target-aware-normalizer", "target-aware-normalizer",
            exact_source, exact_target, SemanticEvidenceKind.REJECTED,
            FailureGate.EFFECTIVE_MATCHING, (FailureGate.EFFECTIVE_MATCHING,),
            "the occurrence predicate queries the requested target/Phi oracle rather than matching the source AST",
        ),
    )
    return tuple(sorted(rows, key=lambda row: row.identifier))


@lru_cache(maxsize=2)
def _structural_catalogue(admitted: tuple[SemanticSchema, ...]) -> tuple[StructuralIsomorphism, ...]:
    schema = next(row for row in admitted if row.identifier == "sem.neutral-one-insertion.forward")
    substitution = schema.substitutions[0]
    source = _ground_patch(schema.source, substitution)
    mapping = tuple((vertex, f"r{index}") for index, (vertex, _) in enumerate(source.vertex_labels))
    target_labels = tuple(sorted(
        (dict(mapping)[vertex], label) for vertex, label in source.vertex_labels
    ))
    target_faces = tuple(sorted(
        GroundFace(face.identifier, tuple(dict(mapping)[vertex] for vertex in face.cycle))
        for face in source.faces
    ))
    target = GroundSemanticPatch(
        target_labels,
        target_faces,
        tuple(dict(mapping)[vertex] for vertex in source.interface_vertices),
        source.fine_cells,
    )
    forward = StructuralIsomorphism(
        "struct.orientation-preserving-reindex.forward",
        source,
        target,
        mapping,
        tuple((face.identifier, face.identifier) for face in source.faces),
        "orientation-preserving vertex reindexing",
    )
    reverse_mapping = tuple(sorted((right, left) for left, right in mapping))
    reverse = StructuralIsomorphism(
        "struct.orientation-preserving-reindex.reverse",
        target,
        source,
        reverse_mapping,
        tuple((face.identifier, face.identifier) for face in target.faces),
        "inverse orientation-preserving vertex reindexing",
    )
    if not forward.verifies() or not reverse.verifies():
        raise AssertionError("structural reindexing failed replay")
    return (forward, reverse)


@dataclass(frozen=True)
class SemanticCandidatePresentation:
    name: str
    label_alphabet: FiniteAtomicLabelAlphabet
    candidate_census: tuple[tuple[str, int, str], ...]
    admitted: tuple[SemanticSchema, ...]
    work79_forward_registry: ForwardSchemaRegistry
    quotient_schemas: tuple[SemanticSchema, ...]
    debt_schemas: tuple[SemanticSchema, ...]
    rejected: tuple[RejectedSchema, ...]
    structural_isomorphisms: tuple[StructuralIsomorphism, ...]
    ground_occurrences: tuple[GroundOccurrence, ...]
    work83_parameter: PresentationParameter
    semantic_locality_digest: str
    nonclaims: tuple[str, ...]

    @property
    def schemas(self) -> tuple[SemanticSchema, ...]:
        return self.admitted

    @property
    def structural_digest(self) -> str:
        """Compatibility name emphasizing that the hash binds full payload."""

        return self.semantic_locality_digest

    @property
    def regression_ground_occurrences(self) -> tuple[GroundOccurrence, ...]:
        return self.ground_occurrences

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.name,
            self.label_alphabet,
            self.candidate_census,
            self.admitted,
            self.work79_forward_registry,
            self.quotient_schemas,
            self.debt_schemas,
            self.rejected,
            self.structural_isomorphisms,
            self.ground_occurrences,
            self.work83_parameter,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        if self.name != "M_h^sem" or self.work83_parameter != PresentationParameter.seed("M_h^sem"):
            return False
        expected_admitted = _exact_catalogue()
        expected_quotient, expected_debt = _diagnostic_catalogue()
        if (
            self.admitted != expected_admitted
            or self.quotient_schemas != expected_quotient
            or self.debt_schemas != expected_debt
            or self.rejected != _rejected_catalogue()
            or self.structural_isomorphisms != _structural_catalogue(expected_admitted)
        ):
            return False
        if self.label_alphabet != _work84_alphabet() or any(
            row.label_alphabet != self.label_alphabet for row in self.admitted
        ):
            return False
        if len(self.admitted) != 18 or len({row.identifier for row in self.admitted}) != 18:
            return False
        if tuple(sorted(self.admitted, key=lambda row: row.identifier)) != self.admitted:
            return False
        lookup = {row.identifier: row for row in self.admitted}
        if not all(row.verifies() and row.semantically_exact for row in self.admitted):
            return False
        if not all(
            row.inverse_schema_key in lookup
            and lookup[row.inverse_schema_key].source == row.target
            and lookup[row.inverse_schema_key].target == row.source
            and lookup[row.inverse_schema_key].inverse_schema_key == row.identifier
            for row in self.admitted
        ):
            return False
        expected_declarations = tuple(
            ForwardSchemaDeclaration(
                f"work84.{schema.identifier}",
                84,
                "Work 84 M_h^sem exact semantic candidate",
                schema.work79_adapter.local_schema,
            )
            for schema in self.admitted
        )
        if self.work79_forward_registry != ForwardSchemaRegistry(
            "work84.M_h_sem.forward-registry-v1",
            "M_h^sem/v1",
            expected_declarations,
        ):
            return False
        if not all(row.verifies() and row.evidence_kind is SemanticEvidenceKind.QUOTIENT for row in self.quotient_schemas):
            return False
        if not all(row.verifies() and row.evidence_kind is SemanticEvidenceKind.DEBT for row in self.debt_schemas):
            return False
        if any(row.evidence_kind is not SemanticEvidenceKind.REJECTED for row in self.rejected):
            return False
        if not all(row.verifies() for row in self.structural_isomorphisms):
            return False
        expected_occurrences = tuple(
            occurrence
            for schema in self.admitted
            for occurrence in _regression_ground_occurrences(schema, self.admitted)
        )
        if self.ground_occurrences != expected_occurrences:
            return False
        if len({row.identifier for row in self.ground_occurrences}) != len(self.ground_occurrences):
            return False
        expected_census = tuple(
            (family, 2, "admitted-exact-with-unresolved-Work85-lifts")
            for family, _, _ in _candidate_endpoint_pairs()
        )
        return (
            self.candidate_census == expected_census
            and self.semantic_locality_digest == _digest(self.canonical_payload)
            and self.nonclaims == (
                "no semantic candidate is claimed to possess a geometric lift before Work 85",
                "finite presentation data do not prove kernel completeness, connectivity, convergence, coherence, or FDT",
                "the signed-occurrence presentation is separate and receives only explicit endpoint maps",
            )
        )


@lru_cache(maxsize=1)
def build_candidate_presentation() -> SemanticCandidatePresentation:
    admitted = _exact_catalogue()
    work79_registry = ForwardSchemaRegistry(
        "work84.M_h_sem.forward-registry-v1",
        "M_h^sem/v1",
        tuple(
            ForwardSchemaDeclaration(
                f"work84.{schema.identifier}",
                84,
                "Work 84 M_h^sem exact semantic candidate",
                schema.work79_adapter.local_schema,
            )
            for schema in admitted
        ),
    )
    quotient, debt = _diagnostic_catalogue()
    rejected = _rejected_catalogue()
    structural = _structural_catalogue(admitted)
    occurrences = tuple(
        occurrence
        for schema in admitted
        for occurrence in _regression_ground_occurrences(schema, admitted)
    )
    census = tuple(
        (family, 2, "admitted-exact-with-unresolved-Work85-lifts")
        for family, _, _ in _candidate_endpoint_pairs()
    )
    nonclaims = (
        "no semantic candidate is claimed to possess a geometric lift before Work 85",
        "finite presentation data do not prove kernel completeness, connectivity, convergence, coherence, or FDT",
        "the signed-occurrence presentation is separate and receives only explicit endpoint maps",
    )
    provisional = SemanticCandidatePresentation(
        "M_h^sem",
        _work84_alphabet(),
        census,
        admitted,
        work79_registry,
        quotient,
        debt,
        rejected,
        structural,
        occurrences,
        PresentationParameter.seed("M_h^sem"),
        "",
        nonclaims,
    )
    result = SemanticCandidatePresentation(
        provisional.name,
        provisional.label_alphabet,
        provisional.candidate_census,
        provisional.admitted,
        provisional.work79_forward_registry,
        provisional.quotient_schemas,
        provisional.debt_schemas,
        provisional.rejected,
        provisional.structural_isomorphisms,
        provisional.ground_occurrences,
        provisional.work83_parameter,
        _digest(provisional.canonical_payload),
        provisional.nonclaims,
    )
    if not result.verifies():
        raise AssertionError("frozen M_h^sem presentation failed replay")
    return result


# ---------------------------------------------------------------------------
# Geometric path category, dimension grading, and finite-indexing boundary
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DimensionGrade:
    dimension: CellDimension
    inhabitants: str
    excluded_identification: str
    declared_cell_count: int

    def __post_init__(self) -> None:
        if type(self.dimension) is not CellDimension:
            raise TypeError("a dimension grade needs an exact CellDimension")
        _key(self.inhabitants, "dimension inhabitants")
        _key(self.excluded_identification, "dimension exclusion")
        _exact_nonnegative(self.declared_cell_count, "declared dimension-cell count")


def _dimension_table(
    object_count: int,
    one_cell_count: int,
    two_cell_count: int,
    three_cell_count: int,
) -> tuple[DimensionGrade, ...]:
    return (
        DimensionGrade(
            CellDimension.OBJECT,
            "literal ground semantic endpoints serving as candidate geometric objects before Work 85 lifts",
            "equal Phi values are not object equality",
            object_count,
        ),
        DimensionGrade(
            CellDimension.PATH,
            "directed structural, vertical, or frozen horizontal move paths",
            "identity paths and endpoint equations are not generating moves",
            one_cell_count,
        ),
        DimensionGrade(
            CellDimension.CONFLUENCE,
            "explicit confluence or interchange cells between parallel paths",
            "endpoint joinability is not proof-path coherence",
            two_cell_count,
        ),
        DimensionGrade(
            CellDimension.IDENTITY_AMONG_CONFLUENCES,
            "explicit identities among confluence cells",
            "a rank count is not a three-dimensional filler",
            three_cell_count,
        ),
    )


_HORIZONTAL_SELECTED_REASON = "selected in the horizontal schema manifest"
_HORIZONTAL_EXCLUDED_REASON = "excluded from the horizontal schema manifest by the caller"
_VERTICAL_SELECTED_REASON = "selected from the Work-82 M_v schema manifest"
_VERTICAL_EXCLUDED_REASON = "excluded from the Work-82 M_v schema manifest by the caller"


@dataclass(frozen=True)
class HorizontalSchemaDisposition:
    """One selected/excluded row in the complete frozen ``M_h^sem`` census."""

    schema_identifier: str
    schema: SemanticSchema
    status: SchemaDispositionStatus
    reason: str
    presentation_digest: str

    def __post_init__(self) -> None:
        _key(self.schema_identifier, "horizontal disposition schema identifier")
        if type(self.schema) is not SemanticSchema:
            raise TypeError("a horizontal disposition retains its full semantic schema")
        if type(self.status) is not SchemaDispositionStatus:
            raise TypeError("horizontal disposition status must be typed")
        _key(self.reason, "horizontal disposition reason")
        if type(self.presentation_digest) is not str or len(self.presentation_digest) != 64:
            raise ValueError("a horizontal disposition binds one frozen presentation digest")


@dataclass(frozen=True)
class HorizontalSchemaSelection:
    """Digest-bound selection with a disposition for every one of the 18 candidates."""

    presentation: SemanticCandidatePresentation
    presentation_digest: str
    selected_schema_ids: tuple[str, ...]
    selected_schemas: tuple[SemanticSchema, ...]
    dispositions: tuple[HorizontalSchemaDisposition, ...]
    selection_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work84-horizontal-schema-selection-v1",
            self.presentation_digest,
            self.selected_schema_ids,
            self.selected_schemas,
            self.dispositions,
        )

    def __post_init__(self) -> None:
        if type(self.presentation) is not SemanticCandidatePresentation:
            raise TypeError("a horizontal selection retains the complete frozen presentation")
        for value, noun in (
            (self.presentation_digest, "horizontal-selection presentation digest"),
            (self.selection_digest, "horizontal-selection digest"),
        ):
            if type(value) is not str or len(value) != 64:
                raise ValueError(f"{noun} must be one SHA-256 hexadecimal digest")
        if type(self.selected_schema_ids) is not tuple or any(
            type(item) is not str or not item for item in self.selected_schema_ids
        ):
            raise TypeError("selected horizontal schema identifiers must be an immutable string tuple")
        if type(self.selected_schemas) is not tuple or any(
            type(item) is not SemanticSchema for item in self.selected_schemas
        ):
            raise TypeError("selected horizontal schemas must be an immutable typed tuple")
        if type(self.dispositions) is not tuple or any(
            type(item) is not HorizontalSchemaDisposition for item in self.dispositions
        ):
            raise TypeError("horizontal dispositions must be an immutable typed tuple")

    def verifies(self) -> bool:
        if (
            not self.presentation.verifies()
            or self.presentation_digest != self.presentation.semantic_locality_digest
            or len(set(self.selected_schema_ids)) != len(self.selected_schema_ids)
        ):
            return False
        selected = set(self.selected_schema_ids)
        admitted_ids = tuple(row.identifier for row in self.presentation.admitted)
        if not selected <= set(admitted_ids):
            return False
        canonical_ids = tuple(identifier for identifier in admitted_ids if identifier in selected)
        canonical_schemas = tuple(
            schema for schema in self.presentation.admitted if schema.identifier in selected
        )
        if (
            self.selected_schema_ids != canonical_ids
            or self.selected_schemas != canonical_schemas
            or len(self.dispositions) != len(self.presentation.admitted)
            or len(self.presentation.admitted) != 18
        ):
            return False
        for disposition, schema in zip(self.dispositions, self.presentation.admitted):
            expected_status = (
                SchemaDispositionStatus.SELECTED
                if schema.identifier in selected
                else SchemaDispositionStatus.EXCLUDED
            )
            if (
                disposition.schema_identifier != schema.identifier
                or disposition.schema != schema
                or disposition.presentation_digest != self.presentation_digest
                or disposition.status is not expected_status
                or (
                    expected_status is SchemaDispositionStatus.SELECTED
                    and disposition.reason != _HORIZONTAL_SELECTED_REASON
                )
                or (
                    expected_status is SchemaDispositionStatus.EXCLUDED
                    and (
                        not disposition.reason
                        or disposition.reason == _HORIZONTAL_SELECTED_REASON
                    )
                )
            ):
                return False
        return self.selection_digest == _digest(self.canonical_payload)


def _exclusion_reason_map(
    excluded_ids: tuple[str, ...],
    exclusion_reasons: tuple[tuple[str, str], ...] | None,
    default_reason: str,
    noun: str,
) -> dict[str, str]:
    if exclusion_reasons is None:
        return {identifier: default_reason for identifier in excluded_ids}
    if type(exclusion_reasons) is not tuple or any(
        type(row) is not tuple
        or len(row) != 2
        or type(row[0]) is not str
        or type(row[1]) is not str
        or not row[0]
        or not row[1]
        for row in exclusion_reasons
    ):
        raise TypeError(f"{noun} exclusion reasons must be immutable key/reason pairs")
    reasons = dict(exclusion_reasons)
    if len(reasons) != len(exclusion_reasons) or set(reasons) != set(excluded_ids):
        raise ValueError(f"{noun} exclusion reasons must cover exactly the excluded schemas")
    for reason in reasons.values():
        _key(reason, f"{noun} exclusion reason")
    return reasons


def build_horizontal_schema_selection(
    presentation: SemanticCandidatePresentation | None = None,
    selected_schema_ids: tuple[str, ...] | None = None,
    *,
    exclusion_reasons: tuple[tuple[str, str], ...] | None = None,
) -> HorizontalSchemaSelection:
    """Select any ordered subset while accounting for all 18 frozen candidates."""

    if presentation is None:
        presentation = build_candidate_presentation()
    if type(presentation) is not SemanticCandidatePresentation or not presentation.verifies():
        raise TypeError("horizontal selection needs the complete replayable M_h^sem presentation")
    admitted_ids = tuple(row.identifier for row in presentation.admitted)
    if selected_schema_ids is None:
        selected_schema_ids = admitted_ids
    if type(selected_schema_ids) is not tuple or any(
        type(item) is not str or not item for item in selected_schema_ids
    ):
        raise TypeError("selected horizontal schema identifiers must be an immutable string tuple")
    if len(set(selected_schema_ids)) != len(selected_schema_ids):
        raise ValueError("selected horizontal schema identifiers cannot repeat")
    if not set(selected_schema_ids) <= set(admitted_ids):
        raise ValueError("a selected horizontal schema is foreign to M_h^sem")
    canonical_ids = tuple(identifier for identifier in admitted_ids if identifier in set(selected_schema_ids))
    if selected_schema_ids != canonical_ids:
        raise ValueError("selected horizontal schemas must follow the frozen presentation order")
    excluded_ids = tuple(identifier for identifier in admitted_ids if identifier not in set(canonical_ids))
    reasons = _exclusion_reason_map(
        excluded_ids, exclusion_reasons, _HORIZONTAL_EXCLUDED_REASON, "horizontal"
    )
    digest = presentation.semantic_locality_digest
    selected_schemas = tuple(
        schema for schema in presentation.admitted if schema.identifier in set(canonical_ids)
    )
    dispositions = tuple(
        HorizontalSchemaDisposition(
            schema.identifier,
            schema,
            (
                SchemaDispositionStatus.SELECTED
                if schema.identifier in set(canonical_ids)
                else SchemaDispositionStatus.EXCLUDED
            ),
            (
                _HORIZONTAL_SELECTED_REASON
                if schema.identifier in set(canonical_ids)
                else reasons[schema.identifier]
            ),
            digest,
        )
        for schema in presentation.admitted
    )
    payload = (
        "work84-horizontal-schema-selection-v1",
        digest,
        canonical_ids,
        selected_schemas,
        dispositions,
    )
    result = HorizontalSchemaSelection(
        presentation,
        digest,
        canonical_ids,
        selected_schemas,
        dispositions,
        _digest(payload),
    )
    if not result.verifies():
        raise AssertionError("horizontal schema selection failed replay")
    return result


@dataclass(frozen=True)
class VerticalSchemaDisposition:
    """One selected/excluded row in the complete Work-82 ``M_V`` manifest."""

    schema_identifier: str
    schema: VerticalSchema
    status: SchemaDispositionStatus
    reason: str
    manifest_digest: str

    def __post_init__(self) -> None:
        _key(self.schema_identifier, "vertical disposition schema identifier")
        if type(self.schema) is not VerticalSchema:
            raise TypeError("a vertical disposition retains its full Work-82 schema")
        if type(self.status) is not SchemaDispositionStatus:
            raise TypeError("vertical disposition status must be typed")
        _key(self.reason, "vertical disposition reason")
        if type(self.manifest_digest) is not str or len(self.manifest_digest) != 64:
            raise ValueError("a vertical disposition binds the Work-82 M_V digest")


@dataclass(frozen=True)
class VerticalSchemaSelection:
    """A selection from the literal Work-82 manifest, including all dispositions."""

    manifest: tuple[VerticalSchema, ...]
    manifest_digest: str
    selected_schema_ids: tuple[str, ...]
    selected_schemas: tuple[VerticalSchema, ...]
    dispositions: tuple[VerticalSchemaDisposition, ...]
    selection_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work84-vertical-schema-selection-v1",
            self.manifest,
            self.manifest_digest,
            self.selected_schema_ids,
            self.selected_schemas,
            self.dispositions,
        )

    def __post_init__(self) -> None:
        if type(self.manifest) is not tuple or any(
            type(item) is not VerticalSchema for item in self.manifest
        ):
            raise TypeError("a vertical selection retains the typed Work-82 schema manifest")
        for value, noun in (
            (self.manifest_digest, "vertical manifest digest"),
            (self.selection_digest, "vertical-selection digest"),
        ):
            if type(value) is not str or len(value) != 64:
                raise ValueError(f"{noun} must be one SHA-256 hexadecimal digest")
        if type(self.selected_schema_ids) is not tuple or any(
            type(item) is not str or not item for item in self.selected_schema_ids
        ):
            raise TypeError("selected vertical schema identifiers must be an immutable string tuple")
        if type(self.selected_schemas) is not tuple or any(
            type(item) is not VerticalSchema for item in self.selected_schemas
        ):
            raise TypeError("selected vertical schemas must be an immutable typed tuple")
        if type(self.dispositions) is not tuple or any(
            type(item) is not VerticalSchemaDisposition for item in self.dispositions
        ):
            raise TypeError("vertical dispositions must be an immutable typed tuple")

    def verifies(self) -> bool:
        manifest_ids = tuple(row.identifier for row in M_V)
        selected = set(self.selected_schema_ids)
        canonical_ids = tuple(identifier for identifier in manifest_ids if identifier in selected)
        canonical_schemas = tuple(schema for schema in M_V if schema.identifier in selected)
        if (
            self.manifest != M_V
            or self.manifest_digest != M_V_DIGEST
            or len(set(self.selected_schema_ids)) != len(self.selected_schema_ids)
            or not selected <= set(manifest_ids)
            or self.selected_schema_ids != canonical_ids
            or self.selected_schemas != canonical_schemas
            or len(self.dispositions) != len(M_V)
        ):
            return False
        for disposition, schema in zip(self.dispositions, M_V):
            expected_status = (
                SchemaDispositionStatus.SELECTED
                if schema.identifier in selected
                else SchemaDispositionStatus.EXCLUDED
            )
            if (
                disposition.schema_identifier != schema.identifier
                or disposition.schema != schema
                or disposition.manifest_digest != M_V_DIGEST
                or disposition.status is not expected_status
                or (
                    expected_status is SchemaDispositionStatus.SELECTED
                    and disposition.reason != _VERTICAL_SELECTED_REASON
                )
                or (
                    expected_status is SchemaDispositionStatus.EXCLUDED
                    and (
                        not disposition.reason
                        or disposition.reason == _VERTICAL_SELECTED_REASON
                    )
                )
            ):
                return False
        return self.selection_digest == _digest(self.canonical_payload)


def build_vertical_schema_selection(
    selected_schema_ids: tuple[str, ...] = (),
    *,
    exclusion_reasons: tuple[tuple[str, str], ...] | None = None,
) -> VerticalSchemaSelection:
    """Select any ordered subset of the four literal Work-82 vertical schemas."""

    if type(selected_schema_ids) is not tuple or any(
        type(item) is not str or not item for item in selected_schema_ids
    ):
        raise TypeError("selected vertical schema identifiers must be an immutable string tuple")
    manifest_ids = tuple(row.identifier for row in M_V)
    if len(set(selected_schema_ids)) != len(selected_schema_ids):
        raise ValueError("selected vertical schema identifiers cannot repeat")
    if not set(selected_schema_ids) <= set(manifest_ids):
        raise ValueError("a selected vertical schema is foreign to Work-82 M_V")
    canonical_ids = tuple(identifier for identifier in manifest_ids if identifier in set(selected_schema_ids))
    if selected_schema_ids != canonical_ids:
        raise ValueError("selected vertical schemas must follow the Work-82 manifest order")
    excluded_ids = tuple(identifier for identifier in manifest_ids if identifier not in set(canonical_ids))
    reasons = _exclusion_reason_map(
        excluded_ids, exclusion_reasons, _VERTICAL_EXCLUDED_REASON, "vertical"
    )
    selected_schemas = tuple(schema for schema in M_V if schema.identifier in set(canonical_ids))
    dispositions = tuple(
        VerticalSchemaDisposition(
            schema.identifier,
            schema,
            (
                SchemaDispositionStatus.SELECTED
                if schema.identifier in set(canonical_ids)
                else SchemaDispositionStatus.EXCLUDED
            ),
            (
                _VERTICAL_SELECTED_REASON
                if schema.identifier in set(canonical_ids)
                else reasons[schema.identifier]
            ),
            M_V_DIGEST,
        )
        for schema in M_V
    )
    payload = (
        "work84-vertical-schema-selection-v1",
        M_V,
        M_V_DIGEST,
        canonical_ids,
        selected_schemas,
        dispositions,
    )
    result = VerticalSchemaSelection(
        M_V,
        M_V_DIGEST,
        canonical_ids,
        selected_schemas,
        dispositions,
        _digest(payload),
    )
    if not result.verifies():
        raise AssertionError("vertical schema selection failed replay")
    return result


@dataclass(frozen=True)
class VerticalGroundRegressionEdge:
    """Optional ground instance used only by the auxiliary path regression."""

    identifier: str
    schema_identifier: str
    source: GroundSemanticPatch
    target: GroundSemanticPatch
    manifest_digest: str = M_V_DIGEST

    def __post_init__(self) -> None:
        _key(self.identifier, "vertical regression-edge identifier")
        _key(self.schema_identifier, "vertical regression-edge schema identifier")
        if type(self.source) is not GroundSemanticPatch or type(self.target) is not GroundSemanticPatch:
            raise TypeError("a vertical regression edge retains two literal ground endpoints")
        if type(self.manifest_digest) is not str or len(self.manifest_digest) != 64:
            raise ValueError("a vertical regression edge binds the Work-82 manifest digest")

    def verifies(self, selection: VerticalSchemaSelection | None = None) -> bool:
        if self.manifest_digest != M_V_DIGEST \
                or self.schema_identifier not in {row.identifier for row in M_V}:
            return False
        return selection is None or (
            selection.verifies()
            and self.schema_identifier in selection.selected_schema_ids
        )


@dataclass(frozen=True)
class GeometricOneCell:
    identifier: str
    kind: OneCellKind
    source_object: GroundSemanticPatch
    target_object: GroundSemanticPatch
    generator_reference: str
    presentation_digest: str
    ground_occurrence: GroundOccurrence | None = None
    horizontal_schema: SemanticSchema | None = None
    structural_isomorphism: StructuralIsomorphism | None = None
    vertical_generator: VerticalGroundRegressionEdge | None = None

    def __post_init__(self) -> None:
        for value, noun in (
            (self.identifier, "one-cell identifier"),
            (self.generator_reference, "one-cell generator reference"),
        ):
            _key(value, noun)
        if type(self.source_object) is not GroundSemanticPatch \
                or type(self.target_object) is not GroundSemanticPatch:
            raise TypeError("one-cell endpoints retain complete literal ground patches")
        if type(self.kind) is not OneCellKind:
            raise TypeError("one-cell kind must be typed")
        if type(self.presentation_digest) is not str or len(self.presentation_digest) != 64:
            raise ValueError("one-cells must bind one frozen presentation digest")
        if self.kind is OneCellKind.HORIZONTAL_MOVE:
            if type(self.ground_occurrence) is not GroundOccurrence:
                raise TypeError("a regression horizontal one-cell retains its full GroundOccurrence payload")
            if type(self.horizontal_schema) is not SemanticSchema:
                raise TypeError("a regression horizontal one-cell retains its full semantic schema")
            if (
                self.ground_occurrence.source != self.source_object
                or self.ground_occurrence.target != self.target_object
                or self.ground_occurrence.schema_identifier != self.generator_reference
                or self.horizontal_schema.identifier != self.generator_reference
                or not self.ground_occurrence.verifies(self.horizontal_schema)
                or self.structural_isomorphism is not None
                or self.vertical_generator is not None
            ):
                raise ValueError("horizontal one-cell payload does not match its literal endpoints/schema")
        elif self.kind is OneCellKind.STRUCTURAL_EQUATION:
            if type(self.structural_isomorphism) is not StructuralIsomorphism:
                raise TypeError("a structural one-cell retains its full E_geom isomorphism")
            if (
                self.structural_isomorphism.identifier != self.generator_reference
                or self.structural_isomorphism.source != self.source_object
                or self.structural_isomorphism.target != self.target_object
                or not self.structural_isomorphism.verifies()
                or self.ground_occurrence is not None
                or self.horizontal_schema is not None
                or self.vertical_generator is not None
            ):
                raise ValueError("structural one-cell payload does not match its E_geom member")
        elif self.kind is OneCellKind.VERTICAL_MOVE:
            if type(self.vertical_generator) is not VerticalGroundRegressionEdge:
                raise TypeError("a vertical one-cell retains its full auxiliary ground-edge payload")
            if (
                self.vertical_generator.identifier != self.generator_reference
                or self.vertical_generator.source != self.source_object
                or self.vertical_generator.target != self.target_object
                or not self.vertical_generator.verifies()
                or self.ground_occurrence is not None
                or self.horizontal_schema is not None
                or self.structural_isomorphism is not None
            ):
                raise ValueError("vertical one-cell payload does not match its auxiliary ground edge")
        elif any(value is not None for value in (
            self.ground_occurrence,
            self.horizontal_schema,
            self.structural_isomorphism,
            self.vertical_generator,
        )):
            raise ValueError("identity syntax cannot carry a generating-registry payload")


@dataclass(frozen=True)
class GeometricPath:
    presentation_digest: str
    source: GroundSemanticPatch
    target: GroundSemanticPatch
    steps: tuple[GeometricOneCell, ...]

    def __post_init__(self) -> None:
        if type(self.presentation_digest) is not str or len(self.presentation_digest) != 64:
            raise ValueError("a geometric path binds one frozen presentation")
        if type(self.source) is not GroundSemanticPatch or type(self.target) is not GroundSemanticPatch:
            raise TypeError("path endpoints retain full literal ground patches")
        if type(self.steps) is not tuple or any(type(step) is not GeometricOneCell for step in self.steps):
            raise TypeError("a path is an immutable tuple of typed one-cells")

    @classmethod
    def identity(cls, presentation_digest: str, obj: GroundSemanticPatch) -> "GeometricPath":
        return cls(presentation_digest, obj, obj, ())

    @classmethod
    def generator(cls, cell: GeometricOneCell) -> "GeometricPath":
        if type(cell) is not GeometricOneCell:
            raise TypeError("generator path needs one typed one-cell")
        return cls(cell.presentation_digest, cell.source_object, cell.target_object, (cell,))

    def verifies(self, generators: tuple[GeometricOneCell, ...]) -> bool:
        if any(step not in generators or step.presentation_digest != self.presentation_digest for step in self.steps):
            return False
        if not self.steps:
            return self.source == self.target
        return (
            self.source == self.steps[0].source_object
            and self.target == self.steps[-1].target_object
            and all(
                left.target_object == right.source_object
                for left, right in zip(self.steps, self.steps[1:])
            )
        )

    def then(self, other: "GeometricPath") -> "GeometricPath":
        if type(other) is not GeometricPath:
            raise TypeError("path composition needs another geometric path")
        if self.presentation_digest != other.presentation_digest or self.target != other.source:
            raise ValueError("geometric paths compose only at literally equal endpoints")
        return GeometricPath(
            self.presentation_digest,
            self.source,
            other.target,
            self.steps + other.steps,
        )


@dataclass(frozen=True)
class ConfluenceCell:
    identifier: str
    source_path: GeometricPath
    target_path: GeometricPath
    boundary_statement: str

    def __post_init__(self) -> None:
        _key(self.identifier, "confluence-cell identifier")
        if type(self.source_path) is not GeometricPath or type(self.target_path) is not GeometricPath:
            raise TypeError("a confluence cell needs two explicit typed boundary paths")
        _key(self.boundary_statement, "confluence boundary statement")

    def verifies(self, generators: tuple[GeometricOneCell, ...]) -> bool:
        return (
            self.source_path.verifies(generators)
            and self.target_path.verifies(generators)
            and self.source_path.presentation_digest == self.target_path.presentation_digest
            and self.source_path.source == self.target_path.source
            and self.source_path.target == self.target_path.target
        )


@dataclass(frozen=True)
class IdentityAmongConfluences:
    identifier: str
    source_cells: tuple[str, ...]
    target_cells: tuple[str, ...]
    boundary_statement: str

    def __post_init__(self) -> None:
        _key(self.identifier, "identity-among-confluences identifier")
        for value in (self.source_cells, self.target_cells):
            if type(value) is not tuple or not value or any(type(item) is not str or not item for item in value):
                raise TypeError("a three-cell boundary is a nonempty confluence-key tuple")
        _key(self.boundary_statement, "three-cell boundary statement")

    def verifies(self, confluences: tuple[ConfluenceCell, ...]) -> bool:
        keys = {row.identifier for row in confluences}
        return set(self.source_cells) <= keys and set(self.target_cells) <= keys


@dataclass(frozen=True)
class GeometricPathCategory:
    presentation_digest: str
    objects: tuple[GroundSemanticPatch, ...]
    generating_one_cells: tuple[GeometricOneCell, ...]
    horizontal_schema_keys: tuple[str, ...]
    vertical_schema_keys: tuple[str, ...]
    vertical_generator_keys: tuple[str, ...]
    structural_equation_keys: tuple[str, ...]
    confluence_cells: tuple[ConfluenceCell, ...]
    identities_among_confluences: tuple[IdentityAmongConfluences, ...]
    composition: str
    identity_policy: str
    dimension_grading: tuple[DimensionGrade, ...]
    scope: str = (
        "finite regression ground path category over three context words and only "
        "explicitly supplied vertical ground instances; "
        "not the finite schema-level geometric computad and not exhaustive over "
        "arbitrary finite generated context words"
    )

    def __post_init__(self) -> None:
        if type(self.presentation_digest) is not str or len(self.presentation_digest) != 64:
            raise ValueError("path category must bind one frozen presentation")
        if type(self.objects) is not tuple or not self.objects or any(
            type(item) is not GroundSemanticPatch for item in self.objects
        ):
            raise TypeError("path-category objects retain full ground patches")
        if len(set(self.objects)) != len(self.objects):
            raise ValueError("path-category objects cannot repeat")
        for value, noun in (
            (self.horizontal_schema_keys, "horizontal schema keys"),
            (self.vertical_schema_keys, "vertical schema keys"),
            (self.vertical_generator_keys, "vertical generator keys"),
            (self.structural_equation_keys, "structural equation keys"),
        ):
            if type(value) is not tuple or any(type(item) is not str or not item for item in value):
                raise TypeError(f"{noun} must be an immutable string tuple")
            if tuple(sorted(set(value))) != value:
                raise ValueError(f"{noun} must be unique and canonical")
        if type(self.generating_one_cells) is not tuple or any(
            type(item) is not GeometricOneCell for item in self.generating_one_cells
        ):
            raise TypeError("path category generators must be typed one-cells")
        if type(self.confluence_cells) is not tuple or any(
            type(item) is not ConfluenceCell for item in self.confluence_cells
        ):
            raise TypeError("declared confluences must be a typed tuple")
        if type(self.identities_among_confluences) is not tuple or any(
            type(item) is not IdentityAmongConfluences for item in self.identities_among_confluences
        ):
            raise TypeError("declared three-cells must be a typed tuple")
        _key(self.composition, "path composition")
        _key(self.identity_policy, "identity policy")
        if type(self.dimension_grading) is not tuple or any(
            type(item) is not DimensionGrade for item in self.dimension_grading
        ):
            raise TypeError("path category needs a typed dimension table")
        if self.scope != (
            "finite regression ground path category over three context words and only "
            "explicitly supplied vertical ground instances; "
            "not the finite schema-level geometric computad and not exhaustive over "
            "arbitrary finite generated context words"
        ):
            raise ValueError("the ground path category regression scope is frozen")

    def verifies(self) -> bool:
        object_set = set(self.objects)
        horizontal = set(self.horizontal_schema_keys)
        vertical_schemas = set(self.vertical_schema_keys)
        vertical = set(self.vertical_generator_keys)
        structural = set(self.structural_equation_keys)
        return (
            tuple(sorted(self.objects, key=lambda row: json.dumps(_encode(row), sort_keys=True))) == self.objects
            and tuple(sorted(self.generating_one_cells, key=lambda row: row.identifier))
            == self.generating_one_cells
            and len({row.identifier for row in self.generating_one_cells})
            == len(self.generating_one_cells)
            and all(
                row.presentation_digest == self.presentation_digest
                and row.source_object in object_set
                and row.target_object in object_set
                and (
                    row.kind is OneCellKind.HORIZONTAL_MOVE
                    and row.generator_reference in horizontal
                    and row.ground_occurrence is not None
                    and row.horizontal_schema is not None
                    and row.ground_occurrence.verifies(row.horizontal_schema)
                    and row.structural_isomorphism is None
                    and row.vertical_generator is None
                    or row.kind is OneCellKind.VERTICAL_MOVE
                    and row.generator_reference in vertical
                    and row.ground_occurrence is None
                    and row.horizontal_schema is None
                    and row.structural_isomorphism is None
                    and row.vertical_generator is not None
                    and row.vertical_generator.identifier == row.generator_reference
                    and row.vertical_generator.source == row.source_object
                    and row.vertical_generator.target == row.target_object
                    and row.vertical_generator.verifies()
                    and row.vertical_generator.schema_identifier in vertical_schemas
                    or row.kind is OneCellKind.STRUCTURAL_EQUATION
                    and row.generator_reference in structural
                    and row.ground_occurrence is None
                    and row.horizontal_schema is None
                    and row.vertical_generator is None
                    and row.structural_isomorphism is not None
                    and row.structural_isomorphism.identifier == row.generator_reference
                    and row.structural_isomorphism.source == row.source_object
                    and row.structural_isomorphism.target == row.target_object
                    and row.structural_isomorphism.verifies()
                )
                and row.kind is not OneCellKind.IDENTITY_PATH
                for row in self.generating_one_cells
            )
            and {
                row.generator_reference for row in self.generating_one_cells
                if row.kind is OneCellKind.HORIZONTAL_MOVE
            } == horizontal
            and {
                row.generator_reference for row in self.generating_one_cells
                if row.kind is OneCellKind.VERTICAL_MOVE
            } == vertical
            and {
                row.generator_reference for row in self.generating_one_cells
                if row.kind is OneCellKind.STRUCTURAL_EQUATION
            } == structural
            and self.composition == "endpoint-matching concatenation of directed paths"
            and self.identity_policy == "one empty path per object; identities are not generators"
            and self.scope == (
                "finite regression ground path category over three context words and only "
                "explicitly supplied vertical ground instances; "
                "not the finite schema-level geometric computad and not exhaustive over "
                "arbitrary finite generated context words"
            )
            and all(row.verifies(self.generating_one_cells) for row in self.confluence_cells)
            and all(row.verifies(self.confluence_cells) for row in self.identities_among_confluences)
            and len({row.identifier for row in self.confluence_cells}) == len(self.confluence_cells)
            and len({row.identifier for row in self.identities_among_confluences}) == len(self.identities_among_confluences)
            and self.dimension_grading == _dimension_table(
                len(self.objects),
                len(self.generating_one_cells),
                len(self.confluence_cells),
                len(self.identities_among_confluences),
            )
        )

    def identity(self, obj: GroundSemanticPatch) -> GeometricPath:
        if obj not in self.objects:
            raise ValueError("identity requested at an undeclared object")
        return GeometricPath.identity(self.presentation_digest, obj)

    def generator_path(self, cell: GeometricOneCell) -> GeometricPath:
        if cell not in self.generating_one_cells:
            raise ValueError("one-cell is not a declared category generator")
        return GeometricPath.generator(cell)

    def compose(self, left: GeometricPath, right: GeometricPath) -> GeometricPath:
        if not left.verifies(self.generating_one_cells) or not right.verifies(self.generating_one_cells):
            raise ValueError("only declared geometric paths may be composed")
        return left.then(right)


@dataclass(frozen=True)
class VerticalFamilyParameter:
    identifier: str
    regression_ground_edges: tuple[VerticalGroundRegressionEdge, ...]
    label_generators: tuple[str, ...]
    context_generators: tuple[str, ...]
    substitution_generators: tuple[str, ...]
    whiskering_generators: tuple[str, ...]
    index_kind: ContextIndexKind = ContextIndexKind.FINITE_GENERATORS
    schema_selection: VerticalSchemaSelection | None = None

    def __post_init__(self) -> None:
        _key(self.identifier, "vertical-family identifier")
        if self.schema_selection is None:
            object.__setattr__(self, "schema_selection", build_vertical_schema_selection(()))
        if type(self.schema_selection) is not VerticalSchemaSelection:
            raise TypeError("a vertical parameter carries one typed Work-82 schema selection")
        if type(self.regression_ground_edges) is not tuple or any(
            type(row) is not VerticalGroundRegressionEdge
            for row in self.regression_ground_edges
        ):
            raise TypeError("vertical ground regressions need typed auxiliary edges")
        if len({row.identifier for row in self.regression_ground_edges}) \
                != len(self.regression_ground_edges):
            raise ValueError("vertical regression-edge identifiers cannot repeat")
        for value, noun in (
            (self.label_generators, "vertical label generators"),
            (self.context_generators, "vertical context generators"),
            (self.substitution_generators, "vertical substitution generators"),
            (self.whiskering_generators, "vertical whiskering generators"),
        ):
            if type(value) is not tuple or any(type(item) is not str or not item for item in value):
                raise TypeError(f"{noun} must be a finite string tuple")
            if len(set(value)) != len(value):
                raise ValueError(f"{noun} cannot repeat an entry")
        if type(self.index_kind) is not ContextIndexKind:
            raise TypeError("vertical indexing kind must be typed")

    @property
    def generator_edges(self) -> tuple[VerticalGroundRegressionEdge, ...]:
        """Compatibility view; these are auxiliary ground rows, not schema generators."""

        return self.regression_ground_edges

    def verifies(self) -> bool:
        selection = self.schema_selection
        return (
            type(selection) is VerticalSchemaSelection
            and selection.verifies()
            and all(row.verifies(selection) for row in self.regression_ground_edges)
        )


@dataclass(frozen=True)
class HorizontalPresentationParameter:
    presentation: SemanticCandidatePresentation
    permitted_whiskering: tuple[str, ...]
    whiskering_index_kind: ContextIndexKind = ContextIndexKind.FINITE_GENERATORS
    selection: HorizontalSchemaSelection | None = None

    def __post_init__(self) -> None:
        if type(self.presentation) is not SemanticCandidatePresentation:
            raise TypeError("horizontal parameter must retain the complete frozen presentation")
        if self.selection is None:
            object.__setattr__(
                self, "selection", build_horizontal_schema_selection(self.presentation)
            )
        if type(self.selection) is not HorizontalSchemaSelection:
            raise TypeError("a horizontal parameter carries one typed schema selection")
        if type(self.permitted_whiskering) is not tuple or any(
            type(item) is not str or not item for item in self.permitted_whiskering
        ):
            raise TypeError("horizontal whiskering must be an immutable string tuple")
        if len(set(self.permitted_whiskering)) != len(self.permitted_whiskering):
            raise ValueError("horizontal whiskering cannot repeat an index")
        if type(self.whiskering_index_kind) is not ContextIndexKind:
            raise TypeError("horizontal whiskering index kind must be typed")

    def verifies(self) -> bool:
        selection = self.selection
        if type(selection) is not HorizontalSchemaSelection:
            return False
        expected = tuple(sorted({
            generator
            for schema in selection.selected_schemas
            for generator in schema.context.context_generators
        }))
        return (
            self.presentation.verifies()
            and selection.verifies()
            and selection.presentation == self.presentation
            and selection.presentation_digest == self.presentation.semantic_locality_digest
            and self.permitted_whiskering == expected
        )


@dataclass(frozen=True)
class StructuralEquationTheory:
    identifier: str
    equations: tuple[StructuralIsomorphism, ...]
    equation_index_finite: bool = True

    def __post_init__(self) -> None:
        _key(self.identifier, "structural equation theory")
        if type(self.equations) is not tuple or any(
            type(item) is not StructuralIsomorphism for item in self.equations
        ):
            raise TypeError("structural equations need explicit isomorphisms")
        _exact_bool(self.equation_index_finite, "structural-equation finiteness flag")

    def verifies_against(self, presentation: SemanticCandidatePresentation) -> bool:
        return (
            type(presentation) is SemanticCandidatePresentation
            and self.identifier == "E_geom"
            and self.equations == presentation.structural_isomorphisms
            and all(row.verifies() for row in self.equations)
        )


@dataclass(frozen=True)
class FiniteIndexingData:
    presentation_digest: str
    vertical_generators: tuple[str, ...]
    horizontal_generators: tuple[str, ...]
    structural_equations: tuple[str, ...]
    label_generators: tuple[str, ...]
    context_generators: tuple[str, ...]
    substitution_generators: tuple[str, ...]
    whiskering_generators: tuple[str, ...]
    derivation: tuple[str, ...]

    def __post_init__(self) -> None:
        if type(self.presentation_digest) is not str or len(self.presentation_digest) != 64:
            raise ValueError("finite indexing data must bind the presentation digest")
        for field in fields(self):
            if field.name in {"presentation_digest", "derivation"}:
                continue
            value = getattr(self, field.name)
            if type(value) is not tuple or any(type(item) is not str or not item for item in value):
                raise TypeError(f"{field.name} must be a finite string tuple")
            if tuple(sorted(set(value))) != value:
                raise ValueError(f"{field.name} must be unique and canonical")
        if type(self.derivation) is not tuple or not self.derivation:
            raise TypeError("finite indexing needs a nonempty derivation transcript")


@dataclass(frozen=True)
class FiniteIndexingObligation:
    presentation_digest: str
    missing_finite_indices: tuple[str, ...]
    exact_obligations: tuple[str, ...]
    finite_computad_claim: bool = False

    def __post_init__(self) -> None:
        if type(self.presentation_digest) is not str or len(self.presentation_digest) != 64:
            raise ValueError("indexing obligations bind the presentation digest")
        if type(self.missing_finite_indices) is not tuple or not self.missing_finite_indices:
            raise TypeError("an indexing obligation must name missing finite indices")
        if type(self.exact_obligations) is not tuple or len(self.exact_obligations) != len(self.missing_finite_indices):
            raise TypeError("every missing index needs one exact obligation")
        _exact_bool(self.finite_computad_claim, "finite-computad claim")
        if self.finite_computad_claim:
            raise ValueError("an unresolved indexing obligation cannot claim a finite computad")


def _actual_indexing_data(
    vertical: VerticalFamilyParameter,
    horizontal: HorizontalPresentationParameter,
    equations: StructuralEquationTheory,
) -> FiniteIndexingData:
    presentation = horizontal.presentation
    horizontal_selection = horizontal.selection
    vertical_selection = vertical.schema_selection
    if type(horizontal_selection) is not HorizontalSchemaSelection \
            or type(vertical_selection) is not VerticalSchemaSelection:
        raise TypeError("finite indexing requires typed horizontal and vertical selections")
    substitutions = tuple(sorted({
        f"{schema.identifier}:{substitution.key}:{_digest(substitution)}"
        for schema in horizontal_selection.selected_schemas
        for substitution in schema.substitutions
    } | set(vertical.substitution_generators)))
    labels = tuple(sorted({
        f"{row.kind.value}:{-1 if row.atom_code is None else row.atom_code}"
        for schema in horizontal_selection.selected_schemas
        for substitution in schema.substitutions
        for _, row in substitution.images
    } | set(vertical.label_generators) | {"constant:-1", "constant:0", "constant:1"}))
    contexts = tuple(sorted({
        context
        for schema in horizontal_selection.selected_schemas
        for context in schema.context.context_generators
    } | set(vertical.context_generators)))
    return FiniteIndexingData(
        presentation.semantic_locality_digest,
        tuple(sorted(vertical_selection.selected_schema_ids)),
        tuple(sorted(horizontal_selection.selected_schema_ids)),
        tuple(sorted(row.identifier for row in equations.equations)),
        labels,
        contexts,
        substitutions,
        tuple(sorted(set(horizontal.permitted_whiskering) | set(vertical.whiskering_generators))),
        (
            "derive horizontal generators/substitutions/contexts/labels from the digest-bound M_h^sem selection",
            "derive structural equations from the verified E_geom isomorphism registry",
            "derive vertical schema generators from the Work-82 M_V manifest selection, never from auxiliary ground regressions",
            "derive remaining vertical and whiskering indices from their explicit finite parameter values",
        ),
    )


@dataclass(frozen=True)
class GeometricComputad:
    vertical: VerticalFamilyParameter
    horizontal: HorizontalPresentationParameter
    structural_theory: StructuralEquationTheory
    horizontal_schema_generators: tuple[SemanticSchema, ...]
    indexing: FiniteIndexingData | None
    indexing_obligation: FiniteIndexingObligation | None
    regression_category: GeometricPathCategory | None
    finite_computad: bool

    def __post_init__(self) -> None:
        if type(self.vertical) is not VerticalFamilyParameter \
                or type(self.horizontal) is not HorizontalPresentationParameter \
                or type(self.structural_theory) is not StructuralEquationTheory:
            raise TypeError("a geometric computad needs typed M_v, M_h, and E_geom parameters")
        if type(self.horizontal_schema_generators) is not tuple or any(
            type(item) is not SemanticSchema for item in self.horizontal_schema_generators
        ):
            raise TypeError("the computad carries an immutable horizontal schema-generator tuple")
        if self.indexing is not None and type(self.indexing) is not FiniteIndexingData:
            raise TypeError("computad indexing must be exact finite data when present")
        if self.indexing_obligation is not None and type(self.indexing_obligation) is not FiniteIndexingObligation:
            raise TypeError("computad indexing obligation must be typed")
        if self.regression_category is not None and type(self.regression_category) is not GeometricPathCategory:
            raise TypeError("computad regression category must be typed")
        _exact_bool(self.finite_computad, "finite-computad flag")

    def verifies(self) -> bool:
        presentation = self.horizontal.presentation
        if (
            not self.vertical.verifies()
            or not self.horizontal.verifies()
            or not self.structural_theory.verifies_against(presentation)
        ):
            return False
        horizontal_selection = self.horizontal.selection
        if type(horizontal_selection) is not HorizontalSchemaSelection:
            return False
        if (
            self.horizontal_schema_generators != horizontal_selection.selected_schemas
            or any(not row.verifies() for row in self.horizontal_schema_generators)
        ):
            return False
        missing = []
        if self.vertical.index_kind is ContextIndexKind.UNBOUNDED_LIST_METAVARIABLE:
            missing.append("vertical labels/contexts/substitutions")
        if self.horizontal.whiskering_index_kind is ContextIndexKind.UNBOUNDED_LIST_METAVARIABLE:
            missing.append("horizontal whiskering")
        if not self.structural_theory.equation_index_finite:
            missing.append("structural equations")
        if missing:
            return (
                not self.finite_computad
                and self.indexing is None
                and self.regression_category is None
                and self.indexing_obligation is not None
                and self.indexing_obligation.presentation_digest == presentation.semantic_locality_digest
                and self.indexing_obligation.missing_finite_indices == tuple(missing)
                and self.indexing_obligation.exact_obligations == tuple(
                    f"supply finitely many declared generators for {item}" for item in missing
                )
            )
        expected_indexing = _actual_indexing_data(self.vertical, self.horizontal, self.structural_theory)
        return (
            self.finite_computad
            and self.indexing == expected_indexing
            and self.indexing_obligation is None
        )

    def regression_verifies(self) -> bool:
        """Check the auxiliary census without using it as finiteness evidence."""

        if not self.finite_computad:
            return self.regression_category is None
        return (
            self.regression_category is not None
            and self.regression_category.verifies()
            and self.regression_category
            == _path_category(self.vertical, self.horizontal, self.structural_theory)
        )

    @property
    def schema_generator_count(self) -> int:
        return len(self.horizontal_schema_generators)

    @property
    def vertical_schema_generators(self) -> tuple[VerticalSchema, ...]:
        """Primary Work-82 schema generators, independent of ground regressions."""

        selection = self.vertical.schema_selection
        if type(selection) is not VerticalSchemaSelection:
            raise AssertionError("computad vertical parameter lost its typed selection")
        return selection.selected_schemas

    @property
    def vertical_schema_generator_count(self) -> int:
        return len(self.vertical_schema_generators)

    def instantiate_horizontal_schema(
        self,
        schema: SemanticSchema,
        substitution: Substitution,
        context_word: ContextWord,
    ) -> GeometricOneCell:
        """Instantiate any finite generated context without enumerating them all."""

        if schema not in self.horizontal_schema_generators:
            raise ValueError("horizontal schema is not a generator of this computad")
        occurrence = instantiate_ground_occurrence(
            self.horizontal.presentation, schema, substitution, context_word
        )
        return GeometricOneCell(
            f"h.{occurrence.identifier}",
            OneCellKind.HORIZONTAL_MOVE,
            occurrence.source,
            occurrence.target,
            schema.identifier,
            self.horizontal.presentation.semantic_locality_digest,
            occurrence,
            schema,
        )


def _path_category(
    vertical: VerticalFamilyParameter,
    horizontal: HorizontalPresentationParameter,
    equations: StructuralEquationTheory,
) -> GeometricPathCategory:
    presentation = horizontal.presentation
    horizontal_selection = horizontal.selection
    vertical_selection = vertical.schema_selection
    if (
        type(horizontal_selection) is not HorizontalSchemaSelection
        or type(vertical_selection) is not VerticalSchemaSelection
        or not horizontal.verifies()
        or not vertical.verifies()
    ):
        raise ValueError("regression category requires replayable schema selections")
    selected_horizontal_ids = set(horizontal_selection.selected_schema_ids)
    selected_occurrences = tuple(
        occurrence for occurrence in presentation.ground_occurrences
        if occurrence.schema_identifier in selected_horizontal_ids
    )
    object_rows: list[GroundSemanticPatch] = []
    for occurrence in selected_occurrences:
        for patch in (occurrence.source, occurrence.target):
            if patch not in object_rows:
                object_rows.append(patch)
    for isomorphism in equations.equations:
        for patch in (isomorphism.source, isomorphism.target):
            if patch not in object_rows:
                object_rows.append(patch)
    for edge in vertical.regression_ground_edges:
        for patch in (edge.source, edge.target):
            if patch not in object_rows:
                object_rows.append(patch)
    objects = tuple(sorted(
        object_rows,
        key=lambda row: json.dumps(_encode(row), sort_keys=True, separators=(",", ":")),
    ))
    cells = []
    schema_lookup = {row.identifier: row for row in horizontal_selection.selected_schemas}
    for occurrence in selected_occurrences:
        cells.append(GeometricOneCell(
            f"h.{occurrence.identifier}",
            OneCellKind.HORIZONTAL_MOVE,
            occurrence.source,
            occurrence.target,
            occurrence.schema_identifier,
            presentation.semantic_locality_digest,
            occurrence,
            schema_lookup[occurrence.schema_identifier],
        ))
    for isomorphism in equations.equations:
        cells.append(GeometricOneCell(
            f"e.{isomorphism.identifier}",
            OneCellKind.STRUCTURAL_EQUATION,
            isomorphism.source,
            isomorphism.target,
            isomorphism.identifier,
            presentation.semantic_locality_digest,
            structural_isomorphism=isomorphism,
        ))
    for edge in vertical.regression_ground_edges:
        cells.append(GeometricOneCell(
            f"v.{edge.identifier}", OneCellKind.VERTICAL_MOVE,
            edge.source, edge.target, edge.identifier, presentation.semantic_locality_digest,
            vertical_generator=edge,
        ))
    result = GeometricPathCategory(
        presentation.semantic_locality_digest,
        objects,
        tuple(sorted(cells, key=lambda row: row.identifier)),
        tuple(sorted(horizontal_selection.selected_schema_ids)),
        tuple(sorted(vertical_selection.selected_schema_ids)),
        tuple(sorted(row.identifier for row in vertical.regression_ground_edges)),
        tuple(sorted(row.identifier for row in equations.equations)),
        (),
        (),
        "endpoint-matching concatenation of directed paths",
        "one empty path per object; identities are not generators",
        _dimension_table(len(objects), len(cells), 0, 0),
    )
    if not result.verifies():
        raise AssertionError("geometric path category failed replay")
    return result


def build_geometric_computad(
    vertical: VerticalFamilyParameter | None = None,
    horizontal: HorizontalPresentationParameter | None = None,
    structural_theory: StructuralEquationTheory | None = None,
) -> GeometricComputad:
    """Build ``G(M_v,M_h,E_geom)`` or return its exact indexing debt.

    No independent caller-provided indexing table is accepted.  The witness is
    derived from the actual three parameter payloads.
    """

    if horizontal is None:
        presentation = build_candidate_presentation()
        horizontal = HorizontalPresentationParameter(
            presentation,
            tuple(sorted({
                generator
                for schema in presentation.admitted
                for generator in schema.context.context_generators
            })),
            selection=build_horizontal_schema_selection(presentation),
        )
    if type(horizontal) is not HorizontalPresentationParameter:
        raise TypeError("horizontal parameter must be typed")
    presentation = horizontal.presentation
    if vertical is None:
        vertical = VerticalFamilyParameter(
            "M_v.empty-Work84-parameter",
            (), (), (), (), ("identity-whisker",),
            schema_selection=build_vertical_schema_selection(()),
        )
    if structural_theory is None:
        structural_theory = StructuralEquationTheory(
            "E_geom", presentation.structural_isomorphisms, True
        )
    if type(vertical) is not VerticalFamilyParameter or type(structural_theory) is not StructuralEquationTheory:
        raise TypeError("vertical family and equation theory must be typed")
    if (
        not vertical.verifies()
        or not horizontal.verifies()
        or not structural_theory.verifies_against(presentation)
    ):
        raise ValueError("M_v, M_h, or E_geom is not bound to its frozen manifest")
    selection = horizontal.selection
    if type(selection) is not HorizontalSchemaSelection:
        raise AssertionError("verified horizontal parameter lost its typed selection")
    missing = []
    if vertical.index_kind is ContextIndexKind.UNBOUNDED_LIST_METAVARIABLE:
        missing.append("vertical labels/contexts/substitutions")
    if horizontal.whiskering_index_kind is ContextIndexKind.UNBOUNDED_LIST_METAVARIABLE:
        missing.append("horizontal whiskering")
    if not structural_theory.equation_index_finite:
        missing.append("structural equations")
    if missing:
        result = GeometricComputad(
            vertical, horizontal, structural_theory, selection.selected_schemas, None,
            FiniteIndexingObligation(
                presentation.semantic_locality_digest,
                tuple(missing),
                tuple(f"supply finitely many declared generators for {item}" for item in missing),
            ),
            None,
            False,
        )
    else:
        result = GeometricComputad(
            vertical,
            horizontal,
            structural_theory,
            selection.selected_schemas,
            _actual_indexing_data(vertical, horizontal, structural_theory),
            None,
            _path_category(vertical, horizontal, structural_theory),
            True,
        )
    if not result.verifies():
        raise AssertionError("presentation-parameterized computad failed replay")
    return result


# ---------------------------------------------------------------------------
# Separate signed-occurrence comparison (explicit endpoints only)
# ---------------------------------------------------------------------------


def _occurrence_polynomial(bag: OccurrenceBag) -> sp.Expr:
    if type(bag) is not OccurrenceBag:
        raise TypeError("signed-occurrence evaluation needs an OccurrenceBag")
    return sp.expand(sum(
        (row.polynomial() for row in bag.occurrences), sp.Integer(0)
    ))


@dataclass(frozen=True)
class SignedOccurrenceObject:
    identifier: str
    endpoint: GroundSemanticPatch
    image: OccurrenceBag
    orientation_rule: str

    def __post_init__(self) -> None:
        _key(self.identifier, "signed-occurrence object identifier")
        if type(self.endpoint) is not GroundSemanticPatch or type(self.image) is not OccurrenceBag:
            raise TypeError("signed-occurrence objects retain literal endpoints and bags")
        if self.orientation_rule != "multiply -1 labels for sign; retain every atom occurrence with multiplicity; zero faces contribute nothing":
            raise ValueError("the signed-occurrence orientation rule is frozen")

    def verifies(self) -> bool:
        return (
            self.image == self.endpoint.occurrence_bag
            and sp.expand(_occurrence_polynomial(self.image) - self.endpoint.polynomial) == 0
        )

    @property
    def patch(self) -> GroundSemanticPatch:
        return self.endpoint


@dataclass(frozen=True)
class SignedOccurrenceEdge:
    identifier: str
    occurrence: GroundOccurrence
    source_object: SignedOccurrenceObject
    target_object: SignedOccurrenceObject
    source_image: OccurrenceBag
    target_image: OccurrenceBag
    endpoint_equation: sp.Expr
    orientation: str

    def __post_init__(self) -> None:
        _key(self.identifier, "signed-occurrence edge identifier")
        if type(self.occurrence) is not GroundOccurrence:
            raise TypeError("signed-occurrence edges retain one explicit ground occurrence")
        if type(self.source_object) is not SignedOccurrenceObject \
                or type(self.target_object) is not SignedOccurrenceObject:
            raise TypeError("signed-occurrence edges retain typed literal object maps")
        if type(self.source_image) is not OccurrenceBag or type(self.target_image) is not OccurrenceBag:
            raise TypeError("signed-occurrence edge images must be exact bags")
        if not isinstance(self.endpoint_equation, sp.Basic):
            raise TypeError("signed-occurrence endpoint equation must be exact symbolic data")
        if self.orientation != "source-to-target orientation of the declared semantic schema":
            raise ValueError("signed-occurrence edge orientation is frozen")

    def verifies(self, presentation: SemanticCandidatePresentation) -> bool:
        schemas = {row.identifier: row for row in presentation.admitted}
        schema = schemas.get(self.occurrence.schema_identifier)
        return (
            schema is not None
            and self.occurrence.verifies(schema)
            and self.identifier == f"signed.{self.occurrence.identifier}"
            and self.source_object.endpoint == self.occurrence.source
            and self.target_object.endpoint == self.occurrence.target
            and self.source_object.verifies()
            and self.target_object.verifies()
            and self.source_image == self.source_object.image
            and self.target_image == self.target_object.image
            and sp.expand(
                self.endpoint_equation
                - (_occurrence_polynomial(self.source_image)
                   - _occurrence_polynomial(self.target_image))
            ) == 0
            and sp.expand(self.endpoint_equation) == 0
        )

    @property
    def source_object_identifier(self) -> str:
        return self.source_object.identifier

    @property
    def target_object_identifier(self) -> str:
        return self.target_object.identifier


@dataclass(frozen=True)
class SignedOccurrenceEndpointObligation:
    presentation: SemanticCandidatePresentation
    requested_edge_key: str
    missing_literal_data: tuple[str, ...]
    statement: str
    map_exists: bool = False

    def __post_init__(self) -> None:
        if type(self.presentation) is not SemanticCandidatePresentation:
            raise TypeError("endpoint obligations retain the complete source presentation")
        _key(self.requested_edge_key, "requested signed-occurrence edge")
        if type(self.missing_literal_data) is not tuple or not self.missing_literal_data or any(
            type(item) is not str or not item for item in self.missing_literal_data
        ):
            raise TypeError("endpoint obligations must list missing literal data")
        _key(self.statement, "signed-occurrence endpoint obligation")
        _exact_bool(self.map_exists, "signed-occurrence map-existence flag")
        if self.map_exists:
            raise ValueError("missing endpoint data cannot define an occurrence map")

    def verifies(self) -> bool:
        return (
            self.presentation.verifies()
            and self.requested_edge_key not in {
                row.identifier for row in self.presentation.ground_occurrences
            }
            and self.missing_literal_data == (
                "literal GroundOccurrence source",
                "literal GroundOccurrence target",
                "orientation and endpoint equation",
            )
            and self.statement
            == "supply and replay explicit source/target data before defining a Work-86 comparison edge"
            and not self.map_exists
        )


@dataclass(frozen=True)
class SignedOccurrenceComparison:
    source_presentation: SemanticCandidatePresentation
    target_presentation_name: str
    objects: tuple[SignedOccurrenceObject, ...]
    edges: tuple[SignedOccurrenceEdge, ...]
    endpoint_obligations: tuple[SignedOccurrenceEndpointObligation, ...]
    comparison_digest: str
    nonclaim: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.source_presentation,
            self.target_presentation_name,
            self.objects,
            self.edges,
            self.endpoint_obligations,
            self.nonclaim,
        )

    def verifies(self) -> bool:
        if not self.source_presentation.verifies():
            return False
        if self.target_presentation_name != "Work86.signed-occurrence-rewrite-presentation":
            return False
        if tuple(sorted(self.objects, key=lambda row: row.identifier)) != self.objects \
                or len({row.identifier for row in self.objects}) != len(self.objects):
            return False
        if tuple(sorted(self.edges, key=lambda row: row.identifier)) != self.edges \
                or len({row.identifier for row in self.edges}) != len(self.edges):
            return False
        if not all(row.verifies() for row in self.objects):
            return False
        if not all(row.verifies(self.source_presentation) for row in self.edges):
            return False
        if any(row.source_object not in self.objects or row.target_object not in self.objects for row in self.edges):
            return False
        if self.endpoint_obligations:
            return False
        return (
            self.comparison_digest == _digest(self.canonical_payload)
            and self.nonclaim
            == "this explicit endpoint map is not a Work-86 completeness, functoriality, or rewrite-generation theorem"
        )


def build_signed_occurrence_comparison(
    presentation: SemanticCandidatePresentation | None = None,
    occurrences: tuple[GroundOccurrence, ...] | None = None,
    requested_edge_key: str | None = None,
) -> SignedOccurrenceComparison | SignedOccurrenceEndpointObligation:
    if presentation is None:
        presentation = build_candidate_presentation()
    if type(presentation) is not SemanticCandidatePresentation or not presentation.verifies():
        raise ValueError("signed-occurrence comparison needs the complete frozen presentation")
    if requested_edge_key is not None:
        _key(requested_edge_key, "requested signed-occurrence edge")
        matches = tuple(
            row for row in presentation.ground_occurrences
            if row.identifier == requested_edge_key
        )
        if not matches:
            return SignedOccurrenceEndpointObligation(
                presentation,
                requested_edge_key,
                ("literal GroundOccurrence source", "literal GroundOccurrence target", "orientation and endpoint equation"),
                "supply and replay explicit source/target data before defining a Work-86 comparison edge",
            )
        occurrences = matches
    if occurrences is None:
        occurrences = presentation.ground_occurrences
    if type(occurrences) is not tuple or any(type(row) is not GroundOccurrence for row in occurrences):
        raise TypeError("comparison occurrence input must be a literal ground-occurrence tuple")
    schema_lookup = {row.identifier: row for row in presentation.admitted}
    if any(
        row.schema_identifier not in schema_lookup
        or not row.verifies(schema_lookup[row.schema_identifier])
        for row in occurrences
    ):
        raise ValueError("a comparison edge lacks replayable explicit endpoints")

    patches: list[GroundSemanticPatch] = []
    for occurrence in occurrences:
        for patch in (occurrence.source, occurrence.target):
            if patch not in patches:
                patches.append(patch)
    patches.sort(key=lambda row: json.dumps(_encode(row), sort_keys=True, separators=(",", ":")))
    objects = tuple(
        SignedOccurrenceObject(
            f"signed-object-{index:03d}",
            patch,
            patch.occurrence_bag,
            "multiply -1 labels for sign; retain every atom occurrence with multiplicity; zero faces contribute nothing",
        )
        for index, patch in enumerate(patches)
    )

    def object_for(patch: GroundSemanticPatch) -> SignedOccurrenceObject:
        matches = tuple(row for row in objects if row.endpoint == patch)
        if len(matches) != 1:
            raise AssertionError("literal signed endpoint object lookup is not unique")
        return matches[0]

    edges = tuple(sorted((
        SignedOccurrenceEdge(
            f"signed.{occurrence.identifier}",
            occurrence,
            object_for(occurrence.source),
            object_for(occurrence.target),
            occurrence.source.occurrence_bag,
            occurrence.target.occurrence_bag,
            sp.expand(
                _occurrence_polynomial(occurrence.source.occurrence_bag)
                - _occurrence_polynomial(occurrence.target.occurrence_bag)
            ),
            "source-to-target orientation of the declared semantic schema",
        )
        for occurrence in occurrences
    ), key=lambda row: row.identifier))
    provisional = SignedOccurrenceComparison(
        presentation,
        "Work86.signed-occurrence-rewrite-presentation",
        objects,
        edges,
        (),
        "",
        "this explicit endpoint map is not a Work-86 completeness, functoriality, or rewrite-generation theorem",
    )
    result = SignedOccurrenceComparison(
        provisional.source_presentation,
        provisional.target_presentation_name,
        provisional.objects,
        provisional.edges,
        provisional.endpoint_obligations,
        _digest(provisional.canonical_payload),
        provisional.nonclaim,
    )
    if not result.verifies():
        raise AssertionError("explicit signed-occurrence comparison failed replay")
    return result


# ---------------------------------------------------------------------------
# Public deterministic Work-84 probe
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SemanticPresentationProbe:
    candidate_census: tuple[tuple[str, int, str], ...]
    presentation: SemanticCandidatePresentation
    rejected: tuple[RejectedSchema, ...]
    regression_ground_occurrences: tuple[GroundOccurrence, ...]
    arbitrary_context_witness: GroundOccurrence
    dimension_grading: tuple[DimensionGrade, ...]
    regression_category: GeometricPathCategory
    finite_computad: GeometricComputad
    indexing_obligation: GeometricComputad
    signed_occurrence_comparison: SignedOccurrenceComparison
    probe_digest: str
    nonclaims: tuple[str, ...]

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.candidate_census,
            self.presentation,
            self.rejected,
            self.regression_ground_occurrences,
            self.arbitrary_context_witness,
            self.dimension_grading,
            self.regression_category,
            self.finite_computad,
            self.indexing_obligation,
            self.signed_occurrence_comparison,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        if not self.presentation.verifies():
            return False
        if self.candidate_census != self.presentation.candidate_census \
                or self.rejected != self.presentation.rejected \
                or self.regression_ground_occurrences != self.presentation.ground_occurrences:
            return False
        schema = self.presentation.admitted[0]
        if not self.arbitrary_context_witness.verifies(schema) \
                or len(self.arbitrary_context_witness.context_word.generators) != 37:
            return False
        if not self.finite_computad.verifies() or not self.finite_computad.finite_computad:
            return False
        horizontal_selection = self.finite_computad.horizontal.selection
        vertical_selection = self.finite_computad.vertical.schema_selection
        if (
            type(horizontal_selection) is not HorizontalSchemaSelection
            or not horizontal_selection.verifies()
            or horizontal_selection.selected_schemas != self.presentation.admitted
            or len(horizontal_selection.dispositions) != 18
            or any(
                row.status is not SchemaDispositionStatus.SELECTED
                for row in horizontal_selection.dispositions
            )
            or self.finite_computad.horizontal_schema_generators
            != self.presentation.admitted
            or self.finite_computad.schema_generator_count != 18
            or type(vertical_selection) is not VerticalSchemaSelection
            or not vertical_selection.verifies()
            or vertical_selection.manifest != M_V
            or vertical_selection.manifest_digest != M_V_DIGEST
            or vertical_selection.selected_schemas
            or any(
                row.status is not SchemaDispositionStatus.EXCLUDED
                for row in vertical_selection.dispositions
            )
            or self.finite_computad.vertical.regression_ground_edges
        ):
            return False
        if not self.finite_computad.regression_verifies():
            return False
        if not self.indexing_obligation.verifies() or self.indexing_obligation.finite_computad:
            return False
        if not self.indexing_obligation.regression_verifies():
            return False
        if self.indexing_obligation.indexing_obligation is None:
            return False
        return (
            self.regression_category == self.finite_computad.regression_category
            and self.regression_category.verifies()
            and self.dimension_grading == self.regression_category.dimension_grading
            and self.signed_occurrence_comparison.verifies()
            and self.signed_occurrence_comparison.source_presentation == self.presentation
            and self.probe_digest == _digest(self.canonical_payload)
            and self.nonclaims == self.presentation.nonclaims
        )

    @property
    def path_category(self) -> GeometricPathCategory:
        """Backward-compatible name for the explicitly regression-only category."""

        return self.regression_category


@lru_cache(maxsize=1)
def build_semantic_presentation_probe() -> SemanticPresentationProbe:
    presentation = build_candidate_presentation()
    horizontal = HorizontalPresentationParameter(
        presentation,
        tuple(sorted({
            generator
            for schema in presentation.admitted
            for generator in schema.context.context_generators
        })),
        selection=build_horizontal_schema_selection(presentation),
    )
    equations = StructuralEquationTheory(
        "E_geom", presentation.structural_isomorphisms, True
    )
    finite = build_geometric_computad(
        VerticalFamilyParameter(
            "M_v.empty-Work84-parameter", (), (), (), (), ("identity-whisker",),
            schema_selection=build_vertical_schema_selection(()),
        ),
        horizontal,
        equations,
    )
    unbounded = build_geometric_computad(
        VerticalFamilyParameter(
            "M_v.unbounded-adversarial-parameter", (), (), (), (), (),
            ContextIndexKind.UNBOUNDED_LIST_METAVARIABLE,
            schema_selection=build_vertical_schema_selection(()),
        ),
        horizontal,
        equations,
    )
    arbitrary = instantiate_ground_occurrence(
        presentation,
        presentation.admitted[0],
        presentation.admitted[0].substitutions[0],
        ContextWord(("left_whisker", "right_whisker") * 18 + ("left_whisker",)),
    )
    signed = build_signed_occurrence_comparison(presentation)
    if type(signed) is not SignedOccurrenceComparison:
        raise AssertionError("explicit default signed comparison returned an obligation")
    regression = finite.regression_category
    if regression is None:
        raise AssertionError("finite schema computad lost its auxiliary regression category")
    provisional = SemanticPresentationProbe(
        presentation.candidate_census,
        presentation,
        presentation.rejected,
        presentation.ground_occurrences,
        arbitrary,
        regression.dimension_grading,
        regression,
        finite,
        unbounded,
        signed,
        "",
        presentation.nonclaims,
    )
    result = SemanticPresentationProbe(
        provisional.candidate_census,
        provisional.presentation,
        provisional.rejected,
        provisional.regression_ground_occurrences,
        provisional.arbitrary_context_witness,
        provisional.dimension_grading,
        provisional.regression_category,
        provisional.finite_computad,
        provisional.indexing_obligation,
        provisional.signed_occurrence_comparison,
        _digest(provisional.canonical_payload),
        provisional.nonclaims,
    )
    if not result.verifies():
        raise AssertionError("Work-84 semantic presentation probe failed replay")
    return result
