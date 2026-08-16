"""Executable trust and quantifier contracts for Audit 4 (Work 79).

This module freezes definitions; it proves no recognition, connectivity, or
finite-generation theorem.  In particular, source pins are bibliographic
inputs whose hypotheses must be discharged by later adapters, and planned
ledger rows are not evidence for their eventual claims.

All public records are frozen and contain only immutable payloads.  The
canonical verifier checks both local well-formedness and exact equality with
the reviewed Work-79 manifest, so a well-typed replacement cannot silently
weaken a hypothesis or change a quantifier.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
import hashlib
import json
from pathlib import Path
import re
from typing import Iterable, Mapping


__all__ = [
    "MachineStatus",
    "MarkdownDisposition",
    "PhiLevel",
    "CarrierEvidence",
    "MoveClass",
    "GeneratorLevel",
    "BoundPolicy",
    "MatcherCapability",
    "ContextCapability",
    "SubstitutionCapability",
    "DirectionCapability",
    "AdapterObligationKind",
    "AdapterEvidenceKind",
    "OwnerDuty",
    "PatchNodeSort",
    "LabelTermKind",
    "StructuralGuardKind",
    "TraversalDirection",
    "LedgerActionKind",
    "EffortLane",
    "VocabularyContract",
    "KernelObjectContract",
    "TypeDistinction",
    "FiniteLocalityBound",
    "LocalityContract",
    "LabelTerm",
    "PatchNode",
    "PatchIncidence",
    "StructuralGuard",
    "FinitePatchPattern",
    "LocalSchema",
    "ForwardSchemaDeclaration",
    "ForwardSchemaRegistry",
    "SchemaTraversal",
    "MoveTyping",
    "SourcePin",
    "AdapterObligation",
    "SourceAdapter",
    "AdapterDischarge",
    "AdapterAudit",
    "AccountableOwner",
    "LedgerAction",
    "Audit4Stage",
    "ResearchUnit",
    "HistoricalPrefix",
    "ContractManifest",
    "ContractAudit",
    "RepositorySurfaceAudit",
    "vocabulary_contract",
    "kernel_object_contract",
    "type_distinction_manifest",
    "locality_contract",
    "make_contract_schema_fixture",
    "make_contract_schema_registry",
    "move_typing_manifest",
    "source_manifest",
    "source_adapter_manifest",
    "audit_source_adapter",
    "owner_manifest",
    "stage_manifest",
    "research_unit_manifest",
    "historical_prefix_manifest",
    "build_contract_manifest",
    "audit_contract_manifest",
    "canonical_contract_digest",
    "audit_repository_surfaces",
]


class MachineStatus(str, Enum):
    PROVED = "proved"
    COMPUTED = "computed"
    FINITE_EVIDENCE = "finite_evidence"
    CONDITIONAL = "conditional"
    OPEN = "open"
    REFUTED = "refuted"
    RETRACTED = "retracted"
    DEFINITION = "definition"
    SCREEN = "screen"
    PRESENTATION_ONLY = "presentation_only"


class MarkdownDisposition(str, Enum):
    CORRECTED = "corrected"
    PROVED = "proved"
    COMPUTED = "computed"
    COUNTEREXAMPLE = "counterexample"
    PLANNED = "planned"
    DEFERRED = "deferred"


class PhiLevel(str, Enum):
    SEMANTIC_MACROFACE = "semantic-macroface"
    FINE_MESH_DIAGNOSTIC = "fine-mesh-diagnostic"


class CarrierEvidence(str, Enum):
    RECOGNIZED = "recognized-ball"
    CERTIFIED = "certified-ball"


class MoveClass(str, Enum):
    EXACT = "M_exact"
    QUOTIENT = "M_quotient(I)"
    DEBT = "M_debt"


class GeneratorLevel(str, Enum):
    SCHEMA = "finite-local-schema"
    GROUND_OCCURRENCE = "ground-occurrence"


class BoundPolicy(str, Enum):
    PER_SCHEMA_UNIFORM_FINITE = "per-schema-uniform-finite"
    CAMPAIGN_GLOBAL_MAXIMUM = "campaign-global-maximum"
    INPUT_DEPENDENT = "input-dependent"
    UNBOUNDED_METAVARIABLE = "unbounded-metavariable"


class MatcherCapability(str, Enum):
    LOCAL_PATCH_AND_INTERFACE = "local-patch-and-interface"
    REQUESTED_TARGET = "requested-target"
    EVALUATOR_ORACLE = "evaluator-oracle"
    WHOLE_INPUT = "whole-input"


class ContextCapability(str, Enum):
    INTERFACE_PRESERVING_WHISKERING = "interface-preserving-whiskering"
    UNBOUNDED_PATCH_SPLICE = "unbounded-patch-splice"
    WHOLE_INPUT_SPLICE = "whole-input-splice"


class SubstitutionCapability(str, Enum):
    LABEL_ATOMS_IN_CHANGED_PATCH = "label-atoms-in-changed-patch"
    ARBITRARY_REDECORATION = "arbitrary-redecoration"


class DirectionCapability(str, Enum):
    DECLARED_FORWARD_RULE = "declared-forward-rule"
    RETAINED_INVERSE_CERTIFICATE = "retained-inverse-certificate"


class AdapterObligationKind(str, Enum):
    OBJECT_HYPOTHESIS = "object-hypothesis"
    BOUNDARY_HYPOTHESIS = "boundary-hypothesis"
    MOVE_TRANSLATION = "move-translation"
    DECORATION_TRANSPORT = "decoration-transport"
    RAW_PATH_DATA = "raw-path-data"
    FINITE_COMPUTAD = "finite-computad"
    CONVERGENCE = "convergence"
    TIETZE_TRANSFER = "tietze-transfer"
    EQUATION_ACTION = "equation-action"
    DIMENSION_SCOPE = "dimension-scope"
    SIZE_MEASURE = "size-measure"
    TRUST_IMPORT = "trust-import"


class AdapterEvidenceKind(str, Enum):
    LOCAL_REPLAY = "local-replay"
    CHECKED_FORMAL_PROOF = "checked-formal-proof"
    PINNED_EXTERNAL_IMPORT = "pinned-external-import"


class OwnerDuty(str, Enum):
    IMPLEMENTER = "implementer"
    INDEPENDENT_REVIEWER = "independent-reviewer"


class PatchNodeSort(str, Enum):
    SEMANTIC_VERTEX = "semantic-vertex"
    MESH_VERTEX = "mesh-vertex"
    INTERIOR_VERTEX = "interior-vertex"
    EDGE = "edge"
    FACE = "face"
    TETRAHEDRON = "tetrahedron"


class LabelTermKind(str, Enum):
    CONSTANT = "constant"
    ATOM_VARIABLE = "atom-variable"
    INERT = "inert"


class StructuralGuardKind(str, Enum):
    SAME_ORIENTATION = "same-orientation"
    OPPOSITE_ORIENTATION = "opposite-orientation"
    SAME_LABEL_ATOM = "same-label-atom"


class TraversalDirection(str, Enum):
    FORWARD = "forward"
    REVERSE = "reverse-traversal-of-declared-forward"


class LedgerActionKind(str, Enum):
    NEW_RECORD = "new-record"
    GUARDED_UPDATE = "guarded-update"


class EffortLane(str, Enum):
    CENTRAL_KERNEL = "central-kernel"
    COHERENCE = "coherence"
    DETECTOR_RESCUE = "detector-rescue"


_MACHINE_STATUSES = tuple(item.value for item in MachineStatus)
_MARKDOWN_DISPOSITIONS = tuple(item.value for item in MarkdownDisposition)
_STATUS_MAPPING = (
    ("proved", "proved"),
    ("computed", "computed"),
    ("finite_evidence", "corrected"),
    ("conditional", "corrected"),
    ("open", "planned"),
    ("refuted", "counterexample"),
    ("retracted", "corrected"),
    ("definition", "corrected"),
    ("screen", "corrected"),
    ("presentation_only", "corrected"),
)


def _nonempty(value: object, name: str) -> str:
    if type(value) is not str or not value.strip():
        raise TypeError(f"{name} must be a nonempty string")
    return value


def _strings(value: object, name: str, *, allow_empty: bool = False) -> tuple[str, ...]:
    if type(value) is not tuple or any(type(item) is not str or not item for item in value):
        raise TypeError(f"{name} must be a tuple of nonempty strings")
    if not allow_empty and not value:
        raise ValueError(f"{name} must be nonempty")
    if len(value) != len(set(value)):
        raise ValueError(f"{name} must not contain duplicates")
    return value


def _exact_bool(value: object, name: str) -> bool:
    if type(value) is not bool:
        raise TypeError(f"{name} must be a bool")
    return value


def _positive_int(value: object, name: str) -> int:
    if type(value) is not int or value <= 0:
        raise TypeError(f"{name} must be a positive integer")
    return value


@dataclass(frozen=True)
class VocabularyContract:
    machine_statuses: tuple[str, ...]
    markdown_dispositions: tuple[str, ...]
    machine_to_markdown: tuple[tuple[str, str], ...]

    def __post_init__(self) -> None:
        _strings(self.machine_statuses, "machine statuses")
        _strings(self.markdown_dispositions, "Markdown dispositions")
        if type(self.machine_to_markdown) is not tuple or any(
            type(item) is not tuple or len(item) != 2
            or any(type(value) is not str or not value for value in item)
            for item in self.machine_to_markdown
        ):
            raise TypeError("machine-to-Markdown mapping must be string pairs")
        keys = tuple(item[0] for item in self.machine_to_markdown)
        if len(keys) != len(set(keys)):
            raise ValueError("machine-to-Markdown mapping has duplicate keys")
        if set(keys) != set(self.machine_statuses):
            raise ValueError("every machine status needs exactly one Markdown mapping")
        if not set(item[1] for item in self.machine_to_markdown) <= set(
            self.markdown_dispositions
        ):
            raise ValueError("mapping uses an unknown Markdown disposition")


@dataclass(frozen=True)
class KernelObjectContract:
    coefficient_ring: str
    atomic_labels: tuple[str, ...]
    orientation: str
    carrier: str
    endpoint_equality: str
    zero_representative: str
    theorem_evaluator: PhiLevel
    mesh_evaluator: PhiLevel
    arithmetic_location: str
    explicit_nonclaim: str

    def __post_init__(self) -> None:
        for field in (
            "coefficient_ring", "orientation", "carrier", "endpoint_equality",
            "zero_representative", "arithmetic_location", "explicit_nonclaim",
        ):
            _nonempty(getattr(self, field), field)
        _strings(self.atomic_labels, "atomic labels")
        if type(self.theorem_evaluator) is not PhiLevel \
                or type(self.mesh_evaluator) is not PhiLevel:
            raise TypeError("evaluators must be PhiLevel values")
        if self.theorem_evaluator is not PhiLevel.SEMANTIC_MACROFACE:
            raise ValueError("the kernel theorem must use semantic macroface Phi")
        if self.mesh_evaluator is not PhiLevel.FINE_MESH_DIAGNOSTIC:
            raise ValueError("fine-mesh Phi must remain a diagnostic")


@dataclass(frozen=True)
class TypeDistinction:
    identifier: str
    left: str
    right: str
    invariant: str
    forbidden_coercion: str

    def __post_init__(self) -> None:
        for field in ("identifier", "left", "right", "invariant", "forbidden_coercion"):
            _nonempty(getattr(self, field), field)
        if self.left == self.right:
            raise ValueError("a distinction needs different endpoint types")


@dataclass(frozen=True)
class FiniteLocalityBound:
    """A derived uniform bound belonging to one schema family only."""

    policy: BoundPolicy
    changed_incidence_bound: int
    outer_interface_bound: int
    derived_from: str

    def __post_init__(self) -> None:
        if type(self.policy) is not BoundPolicy:
            raise TypeError("bound policy must be a BoundPolicy")
        if self.policy is not BoundPolicy.PER_SCHEMA_UNIFORM_FINITE:
            raise ValueError("Audit 4 accepts only a per-schema uniform finite bound")
        _positive_int(self.changed_incidence_bound, "changed-incidence bound")
        _positive_int(self.outer_interface_bound, "outer-interface bound")
        _nonempty(self.derived_from, "locality-bound derivation")


@dataclass(frozen=True)
class LocalityContract:
    bound_policy: BoundPolicy
    matcher: MatcherCapability
    context: ContextCapability
    substitution: SubstitutionCapability
    direction: DirectionCapability
    unchanged_context_rule: str
    explicit_nonclaim: str

    def __post_init__(self) -> None:
        expected = (
            BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
            MatcherCapability.LOCAL_PATCH_AND_INTERFACE,
            ContextCapability.INTERFACE_PRESERVING_WHISKERING,
            SubstitutionCapability.LABEL_ATOMS_IN_CHANGED_PATCH,
            DirectionCapability.DECLARED_FORWARD_RULE,
        )
        observed = (
            self.bound_policy, self.matcher, self.context,
            self.substitution, self.direction,
        )
        if observed != expected:
            raise ValueError("locality contract contains a forbidden structural capability")
        _nonempty(self.unchanged_context_rule, "unchanged-context rule")
        _nonempty(self.explicit_nonclaim, "locality nonclaim")


@dataclass(frozen=True)
class LabelTerm:
    kind: LabelTermKind
    token: str

    def __post_init__(self) -> None:
        if type(self.kind) is not LabelTermKind:
            raise TypeError("label term kind must be typed")
        _nonempty(self.token, "label-term token")
        if self.kind is LabelTermKind.CONSTANT and self.token not in {"-1", "0", "1"}:
            raise ValueError("constant label term must be -1, 0, or 1")
        if self.kind is LabelTermKind.ATOM_VARIABLE \
                and re.fullmatch(r"[a-z][a-z0-9_]*", self.token) is None:
            raise ValueError("atom-variable label must be a plain local identifier")
        if self.kind is LabelTermKind.INERT and self.token != "inert":
            raise ValueError("the inert label has one canonical token")


@dataclass(frozen=True)
class PatchNode:
    identifier: str
    sort: PatchNodeSort
    label: LabelTerm | None

    def __post_init__(self) -> None:
        if re.fullmatch(r"[a-z][a-z0-9_]*", self.identifier) is None:
            raise ValueError("patch-node identifier must be a plain local identifier")
        if type(self.sort) is not PatchNodeSort:
            raise TypeError("patch-node sort must be typed")
        if self.sort is PatchNodeSort.SEMANTIC_VERTEX:
            if type(self.label) is not LabelTerm or self.label.kind is LabelTermKind.INERT:
                raise ValueError("semantic vertices need a non-inert closed label term")
        elif self.sort in {PatchNodeSort.MESH_VERTEX, PatchNodeSort.INTERIOR_VERTEX}:
            if self.label != LabelTerm(LabelTermKind.INERT, "inert"):
                raise ValueError("mesh and interior vertices have the canonical inert label")
        elif self.label is not None:
            raise ValueError("only vertices carry labels")


@dataclass(frozen=True)
class PatchIncidence:
    lower: str
    upper: str

    def __post_init__(self) -> None:
        for field in ("lower", "upper"):
            if re.fullmatch(r"[a-z][a-z0-9_]*", getattr(self, field)) is None:
                raise ValueError("incidence endpoints must be local node identifiers")
        if self.lower == self.upper:
            raise ValueError("incidence endpoints must differ")


@dataclass(frozen=True)
class StructuralGuard:
    kind: StructuralGuardKind
    left: str
    right: str

    def __post_init__(self) -> None:
        if type(self.kind) is not StructuralGuardKind:
            raise TypeError("only closed structural guard kinds are representable")
        for field in ("left", "right"):
            if re.fullmatch(r"[a-z][a-z0-9_]*", getattr(self, field)) is None:
                raise ValueError("guard endpoints must be local node identifiers")
        if self.left == self.right:
            raise ValueError("a structural guard must compare distinct local nodes")


_SORT_RANK = {
    PatchNodeSort.SEMANTIC_VERTEX: 0,
    PatchNodeSort.MESH_VERTEX: 0,
    PatchNodeSort.INTERIOR_VERTEX: 0,
    PatchNodeSort.EDGE: 1,
    PatchNodeSort.FACE: 2,
    PatchNodeSort.TETRAHEDRON: 3,
}


@dataclass(frozen=True)
class FinitePatchPattern:
    """A nonrecursive finite AST; matching is structural embedding only."""

    nodes: tuple[PatchNode, ...]
    incidences: tuple[PatchIncidence, ...]
    interface_nodes: tuple[str, ...]
    guards: tuple[StructuralGuard, ...] = ()

    def __post_init__(self) -> None:
        if type(self.nodes) is not tuple or not self.nodes \
                or any(type(item) is not PatchNode for item in self.nodes):
            raise TypeError("patch nodes must be a nonempty tuple of exact PatchNode AST nodes")
        if type(self.incidences) is not tuple or any(
            type(item) is not PatchIncidence for item in self.incidences
        ):
            raise TypeError("patch incidences must be a tuple of exact PatchIncidence nodes")
        _strings(self.interface_nodes, "interface nodes")
        if type(self.guards) is not tuple or any(
            type(item) is not StructuralGuard for item in self.guards
        ):
            raise TypeError("patch guards must be a tuple of exact StructuralGuard nodes")
        node_map = {item.identifier: item for item in self.nodes}
        if len(node_map) != len(self.nodes):
            raise ValueError("patch-node identifiers must be unique")
        if not set(self.interface_nodes) <= set(node_map):
            raise ValueError("every interface node must occur in the finite patch")
        incidence_pairs = tuple((item.lower, item.upper) for item in self.incidences)
        if len(incidence_pairs) != len(set(incidence_pairs)):
            raise ValueError("patch incidences must not repeat")
        for item in self.incidences:
            if item.lower not in node_map or item.upper not in node_map:
                raise ValueError("incidence endpoint is not a patch node")
            if _SORT_RANK[node_map[item.lower].sort] >= _SORT_RANK[node_map[item.upper].sort]:
                raise ValueError("incidence must increase cell dimension")
        for guard in self.guards:
            if guard.left not in node_map or guard.right not in node_map:
                raise ValueError("guard endpoint is not a patch node")
            if guard.kind is StructuralGuardKind.SAME_LABEL_ATOM and (
                node_map[guard.left].sort is not PatchNodeSort.SEMANTIC_VERTEX
                or node_map[guard.right].sort is not PatchNodeSort.SEMANTIC_VERTEX
            ):
                raise ValueError("label guards apply only to semantic vertices")

    @property
    def finite_size(self) -> int:
        return len(self.nodes) + len(self.incidences) + len(self.guards)

    @property
    def label_variables(self) -> frozenset[str]:
        return frozenset(
            node.label.token for node in self.nodes
            if node.label is not None
            and node.label.kind is LabelTermKind.ATOM_VARIABLE
        )


@dataclass(frozen=True)
class LocalSchema:
    """A closed before/after patch AST; no callable or free matcher slot exists."""

    identifier: str
    family_identifier: str
    level: GeneratorLevel
    before: FinitePatchPattern
    after: FinitePatchPattern
    bound_policy: BoundPolicy

    def __post_init__(self) -> None:
        for field in ("identifier", "family_identifier"):
            _nonempty(getattr(self, field), field)
        if type(self.level) is not GeneratorLevel:
            raise TypeError("schema level must be a GeneratorLevel")
        if self.level is not GeneratorLevel.SCHEMA:
            raise ValueError("a finite presentation is frozen at schema, not occurrence, level")
        if type(self.before) is not FinitePatchPattern \
                or type(self.after) is not FinitePatchPattern:
            raise TypeError("schema endpoints must be closed finite patch ASTs")
        if self.bound_policy is not BoundPolicy.PER_SCHEMA_UNIFORM_FINITE:
            raise ValueError("schema family must use its own uniform finite AST bound")
        before_nodes = {item.identifier: item for item in self.before.nodes}
        after_nodes = {item.identifier: item for item in self.after.nodes}
        if self.before.interface_nodes != self.after.interface_nodes:
            raise ValueError("before/after interface order must agree literally")
        for identifier in self.before.interface_nodes:
            if before_nodes[identifier] != after_nodes[identifier]:
                raise ValueError("interface nodes and labels cannot be redecorated")
        before_interface_incidence = {
            (item.lower, item.upper) for item in self.before.incidences
            if item.lower in self.before.interface_nodes
            and item.upper in self.before.interface_nodes
        }
        after_interface_incidence = {
            (item.lower, item.upper) for item in self.after.incidences
            if item.lower in self.after.interface_nodes
            and item.upper in self.after.interface_nodes
        }
        if before_interface_incidence != after_interface_incidence:
            raise ValueError("interface incidence cannot change")
        if not self.after.label_variables <= self.before.label_variables:
            raise ValueError("after patch cannot introduce a fresh arbitrary label atom")

    @property
    def bound(self) -> FiniteLocalityBound:
        return FiniteLocalityBound(
            self.bound_policy,
            max(self.before.finite_size, self.after.finite_size),
            len(self.before.interface_nodes),
            f"derived from closed finite AST family {self.family_identifier}",
        )


def _schema_payload_digest(schema: LocalSchema) -> str:
    """Hash endpoint order as well as every closed finite-AST field."""

    if type(schema) is not LocalSchema:
        raise TypeError("schema digest needs an exact LocalSchema")

    def encode(value: object) -> object:
        if isinstance(value, Enum):
            return value.value
        if hasattr(value, "__dataclass_fields__"):
            return {key: encode(item) for key, item in asdict(value).items()}
        if isinstance(value, (tuple, list)):
            return [encode(item) for item in value]
        return value

    return hashlib.sha256(json.dumps(
        encode(schema), sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")).hexdigest()


@dataclass(frozen=True)
class ForwardSchemaDeclaration:
    """One primary forward declaration; inverse motion is never another schema."""

    declaration_id: str
    origin_work: int
    provenance: str
    schema: LocalSchema

    def __post_init__(self) -> None:
        _nonempty(self.declaration_id, "forward declaration identifier")
        if type(self.origin_work) is not int or not 79 <= self.origin_work <= 98:
            raise TypeError("forward declaration Work must lie in 79..98")
        _nonempty(self.provenance, "forward declaration provenance")
        if type(self.schema) is not LocalSchema:
            raise TypeError("forward declaration needs an exact LocalSchema")

    @property
    def schema_digest(self) -> str:
        return _schema_payload_digest(self.schema)


@dataclass(frozen=True)
class ForwardSchemaRegistry:
    """Frozen admission surface for forward schemata at one presentation version."""

    registry_id: str
    presentation_version: str
    declarations: tuple[ForwardSchemaDeclaration, ...]

    def __post_init__(self) -> None:
        for field in ("registry_id", "presentation_version"):
            _nonempty(getattr(self, field), field)
        if type(self.declarations) is not tuple or not self.declarations \
                or any(type(item) is not ForwardSchemaDeclaration
                       for item in self.declarations):
            raise TypeError("forward registry needs declared forward schemata")
        identifiers = tuple(item.declaration_id for item in self.declarations)
        if len(identifiers) != len(set(identifiers)):
            raise ValueError("forward declaration identifiers must be unique")
        digests = tuple(item.schema_digest for item in self.declarations)
        if len(digests) != len(set(digests)):
            raise ValueError("the same ordered schema cannot be double-declared")

    def admits(self, declaration: ForwardSchemaDeclaration) -> bool:
        """Admission is exact declaration equality, not a caller-chosen label."""

        return type(declaration) is ForwardSchemaDeclaration \
            and declaration in self.declarations


@dataclass(frozen=True)
class SchemaTraversal:
    """Ground path direction references one frozen forward declaration."""

    declaration_id: str
    declaration_digest: str
    occurrence_id: str
    direction: TraversalDirection

    def __post_init__(self) -> None:
        for field in ("declaration_id", "occurrence_id"):
            _nonempty(getattr(self, field), field)
        if re.fullmatch(r"[0-9a-f]{64}", self.declaration_digest) is None:
            raise ValueError("traversal needs the exact forward-schema digest")
        if type(self.direction) is not TraversalDirection:
            raise TypeError("traversal direction must be typed")

    def verifies(self, registry: ForwardSchemaRegistry) -> bool:
        matches = tuple(
            item for item in registry.declarations
            if item.declaration_id == self.declaration_id
        )
        return len(matches) == 1 and matches[0].schema_digest == self.declaration_digest


@dataclass(frozen=True)
class MoveTyping:
    move_class: MoveClass
    preserves_phi_per_edge: bool
    quotient_ideal_required: bool
    path_balance_required: bool
    eligible_for_geometric_kernel: bool
    explicit_nonclaim: str

    def __post_init__(self) -> None:
        if type(self.move_class) is not MoveClass:
            raise TypeError("move class must be a MoveClass")
        for field in (
            "preserves_phi_per_edge", "quotient_ideal_required",
            "path_balance_required", "eligible_for_geometric_kernel",
        ):
            _exact_bool(getattr(self, field), field)
        _nonempty(self.explicit_nonclaim, "move nonclaim")
        expected = {
            MoveClass.EXACT: (True, False, False, True),
            MoveClass.QUOTIENT: (False, True, False, False),
            MoveClass.DEBT: (False, False, True, False),
        }[self.move_class]
        observed = (
            self.preserves_phi_per_edge, self.quotient_ideal_required,
            self.path_balance_required, self.eligible_for_geometric_kernel,
        )
        if observed != expected:
            raise ValueError(f"invalid typing for {self.move_class.value}")


@dataclass(frozen=True)
class SourcePin:
    identifier: str
    authors: tuple[str, ...]
    title: str
    url: str
    locator: str
    source_local_statement: str
    hypotheses: tuple[str, ...]
    adapter_identifier: str
    explicit_nonclaim: str

    def __post_init__(self) -> None:
        for field in (
            "identifier", "title", "url", "locator", "source_local_statement",
            "adapter_identifier", "explicit_nonclaim",
        ):
            _nonempty(getattr(self, field), field)
        _strings(self.authors, "source authors")
        _strings(self.hypotheses, "source hypotheses")
        versioned_arxiv = re.fullmatch(
            r"https://arxiv\.org/abs/(?:[a-z-]+/)?[0-9.]+v[1-9][0-9]*", self.url
        ) is not None
        doi = self.url.startswith("https://doi.org/") \
            and len(self.url) > len("https://doi.org/")
        if not (versioned_arxiv or doi):
            raise ValueError("source URL must be a DOI or version-qualified arXiv pin")


@dataclass(frozen=True)
class AdapterObligation:
    identifier: str
    kind: AdapterObligationKind
    source_hypothesis_index: int
    local_predicate_id: str
    required_evidence: AdapterEvidenceKind

    def __post_init__(self) -> None:
        for field in ("identifier", "local_predicate_id"):
            _nonempty(getattr(self, field), field)
        if type(self.kind) is not AdapterObligationKind:
            raise TypeError("adapter obligation kind must be typed")
        if type(self.source_hypothesis_index) is not int \
                or self.source_hypothesis_index < 0:
            raise TypeError("source hypothesis index must be a nonnegative integer")
        if type(self.required_evidence) is not AdapterEvidenceKind:
            raise TypeError("required adapter evidence must be typed")


@dataclass(frozen=True)
class SourceAdapter:
    identifier: str
    source_identifier: str
    theorem_key: str
    obligations: tuple[AdapterObligation, ...]
    imported_conclusion_type: str

    def __post_init__(self) -> None:
        for field in (
            "identifier", "source_identifier", "theorem_key",
            "imported_conclusion_type",
        ):
            _nonempty(getattr(self, field), field)
        if type(self.obligations) is not tuple or not self.obligations \
                or any(type(item) is not AdapterObligation for item in self.obligations):
            raise TypeError("source adapter needs typed obligations")
        ids = tuple(item.identifier for item in self.obligations)
        if len(ids) != len(set(ids)):
            raise ValueError("adapter obligation identifiers must be unique")


@dataclass(frozen=True)
class AdapterDischarge:
    obligation_identifier: str
    evidence_kind: AdapterEvidenceKind
    artifact: str
    artifact_sha256: str
    assertion_identifier: str

    def __post_init__(self) -> None:
        for field in ("obligation_identifier", "artifact", "assertion_identifier"):
            _nonempty(getattr(self, field), field)
        if type(self.evidence_kind) is not AdapterEvidenceKind:
            raise TypeError("discharge evidence kind must be typed")
        if re.fullmatch(r"[0-9a-f]{64}", self.artifact_sha256) is None:
            raise ValueError("adapter evidence digest must be lowercase SHA-256")


@dataclass(frozen=True)
class AdapterAudit:
    source_identifier: str
    adapter_identifier: str
    evidence_indexed: tuple[str, ...]
    remaining: tuple[str, ...]
    verification_debt: tuple[str, ...]
    errors: tuple[str, ...]

    @property
    def ready(self) -> bool:
        # Work 79 validates immutable evidence pointers only.  A later Work
        # must add and replay a source-specific allowlisted verifier before an
        # indexed pointer can become a checked hypothesis discharge.
        return not self.errors and not self.remaining and not self.verification_debt


@dataclass(frozen=True)
class AccountableOwner:
    """A planned accountability role, never an assertion about actor identity."""

    owner_id: str
    work: int
    duty: OwnerDuty
    accountability_scope: str
    runtime_assignee_required: bool
    attestation_artifact: str

    def __post_init__(self) -> None:
        if re.fullmatch(r"audit4\.w(?:[7-9][0-9])\.(?:impl|review)", self.owner_id) is None:
            raise ValueError("owner ID must use the stable audit4.wNN.impl/review form")
        if type(self.work) is not int or not 79 <= self.work <= 98:
            raise TypeError("owner Work must lie in 79..98")
        if type(self.duty) is not OwnerDuty:
            raise TypeError("owner duty must be typed")
        expected_suffix = ".impl" if self.duty is OwnerDuty.IMPLEMENTER else ".review"
        if not self.owner_id.endswith(expected_suffix):
            raise ValueError("owner ID suffix must agree with its duty")
        if f".w{self.work}." not in self.owner_id:
            raise ValueError("owner ID Work must agree with its record")
        _nonempty(self.accountability_scope, "accountability scope")
        if self.runtime_assignee_required is not True:
            raise ValueError("every accountability role needs a runtime assignee")
        if self.attestation_artifact != f"work-{self.work}.md":
            raise ValueError("runtime assignment must be attested in the exact Work log")


@dataclass(frozen=True)
class LedgerAction:
    stable_identifier: str
    kind: LedgerActionKind
    initial_status: MachineStatus | None
    scope_guard: str

    def __post_init__(self) -> None:
        _nonempty(self.stable_identifier, "stable identifier")
        if type(self.kind) is not LedgerActionKind:
            raise TypeError("ledger action kind must be a LedgerActionKind")
        _nonempty(self.scope_guard, "ledger scope guard")
        if self.kind is LedgerActionKind.NEW_RECORD:
            if type(self.initial_status) is not MachineStatus:
                raise TypeError("a new record needs an initial machine status")
        elif self.initial_status is not None:
            raise ValueError("a guarded update preserves its inherited status initially")


@dataclass(frozen=True)
class Audit4Stage:
    work: int
    title: str
    experiment: str
    log: str
    lane: EffortLane
    required_artifacts: tuple[str, ...]
    ledger_actions: tuple[LedgerAction, ...]

    def __post_init__(self) -> None:
        if type(self.work) is not int or not 79 <= self.work <= 98:
            raise TypeError("Audit-4 Work number must lie in 79..98")
        _nonempty(self.title, "stage title")
        _nonempty(self.experiment, "stage experiment")
        _nonempty(self.log, "stage log")
        if type(self.lane) is not EffortLane:
            raise TypeError("stage lane must be an EffortLane")
        _strings(self.required_artifacts, "stage artifacts")
        if type(self.ledger_actions) is not tuple or not self.ledger_actions \
                or any(type(item) is not LedgerAction for item in self.ledger_actions):
            raise TypeError("stage actions must be a nonempty tuple of LedgerAction")
        expected_prefix = f"experiments/exp{self.work + 15}_"
        if not self.experiment.startswith(expected_prefix) or not self.experiment.endswith(".py"):
            raise ValueError("experiment number must be Work+15")
        if self.log != f"work-{self.work}.md":
            raise ValueError("stage log must match its Work number")
        if self.experiment not in self.required_artifacts or self.log not in self.required_artifacts:
            raise ValueError("experiment and Work log must be required artifacts")


@dataclass(frozen=True)
class ResearchUnit:
    identifier: str
    work: int
    objective_id: str
    objective: str
    implementer_owner_id: str
    reviewer_owner_id: str
    task_role: str
    review_role: str
    lane: EffortLane
    candidate_relation: str | None
    maximum_work: str
    required_attack: str

    def __post_init__(self) -> None:
        _nonempty(self.identifier, "research-unit identifier")
        if re.fullmatch(r"w(?:[7-9][0-9])\.[a-z0-9][a-z0-9-]*", self.objective_id) is None:
            raise ValueError("research objective ID must use wNN.concrete-focus form")
        _nonempty(self.objective, "research-unit objective")
        if type(self.work) is not int or not 79 <= self.work <= 98:
            raise TypeError("research-unit Work must lie in 79..98")
        for field in (
            "implementer_owner_id", "reviewer_owner_id", "task_role", "review_role",
        ):
            _nonempty(getattr(self, field), field)
        if self.implementer_owner_id == self.reviewer_owner_id:
            raise ValueError("implementation and independent-review owners must be disjoint")
        if type(self.lane) is not EffortLane:
            raise TypeError("research-unit lane must be an EffortLane")
        if self.candidate_relation is not None:
            _nonempty(self.candidate_relation, "candidate relation")
        _nonempty(self.maximum_work, "maximum work")
        _nonempty(self.required_attack, "required attack")
        if self.lane is EffortLane.DETECTOR_RESCUE:
            if self.work != 96 or self.candidate_relation is None:
                raise ValueError("detector units belong to Work 96 and name a relation")
        elif self.work == 96 or self.candidate_relation is not None:
            raise ValueError("only detector units carry candidate relations")


@dataclass(frozen=True)
class HistoricalPrefix:
    identifier: str
    coverage_file: str
    completed_after_work: int
    record_count: int
    parent_identifier: str | None

    def __post_init__(self) -> None:
        for field in ("identifier", "coverage_file"):
            _nonempty(getattr(self, field), field)
        _positive_int(self.completed_after_work, "completed Work")
        _positive_int(self.record_count, "record count")
        if self.parent_identifier is not None:
            _nonempty(self.parent_identifier, "parent identifier")


@dataclass(frozen=True)
class ContractManifest:
    vocabulary: VocabularyContract
    kernel_object: KernelObjectContract
    distinctions: tuple[TypeDistinction, ...]
    locality: LocalityContract
    forward_schema_registry: ForwardSchemaRegistry
    move_typings: tuple[MoveTyping, ...]
    sources: tuple[SourcePin, ...]
    source_adapters: tuple[SourceAdapter, ...]
    owners: tuple[AccountableOwner, ...]
    stages: tuple[Audit4Stage, ...]
    research_units: tuple[ResearchUnit, ...]
    historical_prefixes: tuple[HistoricalPrefix, ...]
    planned_new_record_count: int
    planned_total_record_count: int
    audit4_started_after_work: int
    nonclaim: str

    def __post_init__(self) -> None:
        if type(self.vocabulary) is not VocabularyContract:
            raise TypeError("vocabulary must be a VocabularyContract")
        if type(self.kernel_object) is not KernelObjectContract:
            raise TypeError("kernel object must be a KernelObjectContract")
        for value, name, kind in (
            (self.distinctions, "distinctions", TypeDistinction),
            (self.move_typings, "move typings", MoveTyping),
            (self.sources, "sources", SourcePin),
            (self.source_adapters, "source adapters", SourceAdapter),
            (self.owners, "owners", AccountableOwner),
            (self.stages, "stages", Audit4Stage),
            (self.research_units, "research units", ResearchUnit),
            (self.historical_prefixes, "historical prefixes", HistoricalPrefix),
        ):
            if type(value) is not tuple or any(type(item) is not kind for item in value):
                raise TypeError(f"{name} must be a tuple of exact {kind.__name__} records")
        if type(self.locality) is not LocalityContract:
            raise TypeError("locality must be an exact LocalityContract")
        if type(self.forward_schema_registry) is not ForwardSchemaRegistry:
            raise TypeError("forward schema registry must be exact and frozen")
        for field in (
            "planned_new_record_count", "planned_total_record_count",
            "audit4_started_after_work",
        ):
            _positive_int(getattr(self, field), field)
        _nonempty(self.nonclaim, "manifest nonclaim")


@dataclass(frozen=True)
class ContractAudit:
    source_count: int
    stage_count: int
    new_record_count: int
    guarded_update_count: int
    research_unit_count: int
    lane_counts: tuple[tuple[str, int], ...]
    digest: str
    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors

    def verify(self) -> bool:
        return self == audit_contract_manifest() and self.valid


@dataclass(frozen=True)
class RepositorySurfaceAudit:
    ledger_record_count: int
    audit3_row_count: int
    detour_row_count: int
    audit4_row_count: int
    audit4_stage_mentions: int
    errors: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.errors


def vocabulary_contract() -> VocabularyContract:
    return VocabularyContract(_MACHINE_STATUSES, _MARKDOWN_DISPOSITIONS, _STATUS_MAPPING)


def kernel_object_contract() -> KernelObjectContract:
    return KernelObjectContract(
        "Z[X], the commutative integer polynomial ring on a countable set of atoms",
        ("0", "1", "-1", "x_i (i a positive integer atom)"),
        "finite oriented regular semantic S^2 cell complex with cyclic face attachments",
        "one connected finite triangulated PL 3-ball with boundary literally tau(S)",
        "label-preserving oriented cellular isomorphism at the semantic level",
        "the canonical connected zero macroball; never an empty disconnected carrier",
        PhiLevel.SEMANTIC_MACROFACE,
        PhiLevel.FINE_MESH_DIAGNOSTIC,
        "only semantic vertex labels contribute; mesh-only centres and interior vertices are inert",
        "This contract defines the quantified syntax but proves no carrier recognition or kernel generation.",
    )


def type_distinction_manifest() -> tuple[TypeDistinction, ...]:
    return (
        TypeDistinction(
            "semantic-versus-mesh-phi", "Phi_semantic", "Phi_mesh",
            "GK is stated only for the macroface vertex-product sum",
            "a triangulation sum cannot be substituted for semantic Phi",
        ),
        TypeDistinction(
            "recognized-versus-certified", "RecognizedBall", "CertifiedBall",
            "CertifiedBall contains a locally replayable positive carrier certificate",
            "an opaque backend Boolean cannot be coerced into a local proof object",
        ),
        TypeDistinction(
            "exact-versus-quotient", "M_exact", "M_quotient(I)",
            "only M_exact preserves Phi as an equality in Z[X] on each edge",
            "quotient soundness cannot enter the geometric kernel presentation",
        ),
        TypeDistinction(
            "exact-versus-debt", "M_exact", "M_debt",
            "only M_exact is edgewise sound; M_debt is balanced only over a path",
            "a debt-balanced path cannot relabel its edges exact",
        ),
        TypeDistinction(
            "schema-versus-occurrence", "finite local schema", "ground occurrence",
            "finite generation counts effective bounded schemata modulo declared contexts and substitutions",
            "a finite list of instantiated edges is not a finite schematic presentation",
        ),
    )


def locality_contract() -> LocalityContract:
    return LocalityContract(
        BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
        MatcherCapability.LOCAL_PATCH_AND_INTERFACE,
        ContextCapability.INTERFACE_PRESERVING_WHISKERING,
        SubstitutionCapability.LABEL_ATOMS_IN_CHANGED_PATCH,
        DirectionCapability.DECLARED_FORWARD_RULE,
        "an arbitrary unchanged context may pass only through a fixed finite outer interface",
        "No campaign-wide numeric maximum is imposed; every admitted schema family supplies and justifies its own two finite bounds.",
    )


def make_contract_schema_fixture(
    identifier: str = "audit4.local-schema-constructor-fixture",
) -> LocalSchema:
    """Build a closed one-edge fixture; it is not a campaign generator."""

    atom = LabelTerm(LabelTermKind.ATOM_VARIABLE, "x")
    zero = LabelTerm(LabelTermKind.CONSTANT, "0")
    before = FinitePatchPattern(
        (
            PatchNode("port", PatchNodeSort.SEMANTIC_VERTEX, atom),
            PatchNode("oldzero", PatchNodeSort.SEMANTIC_VERTEX, zero),
            PatchNode("oldedge", PatchNodeSort.EDGE, None),
        ),
        (PatchIncidence("port", "oldedge"),
         PatchIncidence("oldzero", "oldedge")),
        ("port",),
    )
    after = FinitePatchPattern(
        (
            PatchNode("port", PatchNodeSort.SEMANTIC_VERTEX, atom),
            PatchNode("newzero", PatchNodeSort.SEMANTIC_VERTEX, zero),
            PatchNode("newedge", PatchNodeSort.EDGE, None),
        ),
        (PatchIncidence("port", "newedge"),
         PatchIncidence("newzero", "newedge")),
        ("port",),
    )
    return LocalSchema(
        identifier, "audit4.contract-fixture-family", GeneratorLevel.SCHEMA,
        before, after, BoundPolicy.PER_SCHEMA_UNIFORM_FINITE,
    )


def make_contract_schema_registry() -> ForwardSchemaRegistry:
    """Freeze endpoint order for the Work-79 constructor fixture only.

    Work 84 must replace this fixture with the reviewed semantic-presentation
    registry.  Reverse path traversal will still reference those primary
    declarations rather than manufacture reversed forward schemata.
    """

    declaration = ForwardSchemaDeclaration(
        "audit4.forward.contract-fixture", 79,
        "primary Work-79 constructor fixture; not a geometric generator",
        make_contract_schema_fixture(),
    )
    return ForwardSchemaRegistry(
        "audit4.forward-registry.contract-fixture", "work79-contract-v1",
        (declaration,),
    )


def move_typing_manifest() -> tuple[MoveTyping, ...]:
    return (
        MoveTyping(MoveClass.EXACT, True, False, False, True,
                   "Exact typing alone does not prove finite generation."),
        MoveTyping(MoveClass.QUOTIENT, False, True, False, False,
                   "Equality modulo an ideal is not equality in Z[X]."),
        MoveTyping(MoveClass.DEBT, False, False, True, False,
                   "A path-balanced debt edge is not an exact kernel edge."),
    )


def source_manifest() -> tuple[SourcePin, ...]:
    return (
        SourcePin(
            "casali-fixed-boundary-1995", ("Maria Rita Casali",),
            "A note about bistellar operations on PL-manifolds with boundary",
            "https://doi.org/10.1007/BF01263566", "main fixed-boundary result",
            "Triangulations of the same compact PL manifold that agree on the boundary are related by bistellar operations leaving that boundary fixed.",
            ("finite triangulations of one compact PL manifold", "the boundary triangulations agree", "the PL category and the source's move convention are used"),
            "adapter.casali-fixed-boundary",
            "The source is not a theorem about decorated macrofaces or semantic-boundary changes.",
        ),
        SourcePin(
            "pachner-shellings-1991", ("Udo Pachner",),
            "P.L. homeomorphic manifolds are equivalent by elementary shellings",
            "https://doi.org/10.1016/S0195-6698(13)80080-7", "main PL-equivalence theorem",
            "PL-homeomorphic triangulated manifolds are related by the source's elementary shelling/bistellar move calculus under its stated boundary conventions.",
            ("finite triangulated PL manifolds", "PL homeomorphism", "the appropriate closed/boundary move convention is selected"),
            "adapter.pachner-shellings",
            "This ambient theorem does not itself prove semantic horizontal generation or path bounds.",
        ),
        SourcePin(
            "squier-otto-kobayashi-1994", ("Craig Squier", "Friedrich Otto", "Yuji Kobayashi"),
            "A finiteness condition for rewriting systems",
            "https://doi.org/10.1016/0304-3975(94)90175-9", "finite derivation type results for monoid/string rewriting",
            "The paper relates finite complete string-rewriting presentations and finite derivation type for the exact finitely presented monoid setting it defines.",
            ("a finite string-rewriting presentation", "termination and confluence are established at raw path level", "FDT is interpreted for the source's derivation graph and homotopy relation"),
            "adapter.squier-fdt",
            "The theorem does not turn 814 endpoint joins or a finite Python schema list into a homotopy basis.",
        ),
        SourcePin(
            "guiraud-malbos-fdt-v2", ("Yves Guiraud", "Philippe Malbos"),
            "Higher-dimensional categories with finite derivation type",
            "https://arxiv.org/abs/0810.1442v2", "critical-branching and finite-derivation-type results",
            "The source gives sufficient finite-derivation-type criteria for convergent higher-dimensional presentations and records the finiteness conditions needed in translations from term rewriting.",
            ("the declared polygraph is finite in the source's computadic sense", "convergence and critical-branching hypotheses are proved", "any transfer uses the source's finite Tietze-equivalence hypotheses"),
            "adapter.guiraud-malbos-fdt",
            "A finite collection of Python schema constructors is not automatically a finite polygraph or FDT proof.",
        ),
        SourcePin(
            "dupont-malbos-modulo-v3", ("Benjamin Dupont", "Philippe Malbos"),
            "Coherent confluence modulo relations and double groupoids",
            "https://arxiv.org/abs/1810.08184v3", "coherent completion modulo and double-groupoid hypotheses",
            "The source constructs coherent presentations for rewriting modulo axioms from terminating/confluent modulo data and the required critical confluence squares in its double-groupoid framework.",
            ("horizontal rewriting and vertical equation paths are explicit", "termination and confluence modulo satisfy the source's hypotheses", "critical, equation-action, and coherence squares are supplied at raw path level"),
            "adapter.dupont-malbos-modulo",
            "Coherent completion modulo does not follow from endpoint joinability alone.",
        ),
        SourcePin(
            "mijatovic-s3-bounds-v1", ("Aleksandar Mijatovic",),
            "Simplifying triangulations of S^3",
            "https://arxiv.org/abs/math/0008107v1", "explicit Pachner-move simplification bound",
            "The source gives an explicit bound for simplifying a triangulation of S^3 by Pachner moves.",
            ("the carrier is S^3", "the source's triangulation size and move conventions are used"),
            "adapter.mijatovic-s3-bound",
            "An S^3 simplification bound is not directly a bound for arbitrary decorated 3-balls with fixed boundary.",
        ),
    )


def _obligation(
    identifier: str,
    kind: AdapterObligationKind,
    hypothesis_index: int,
    predicate: str,
    evidence: AdapterEvidenceKind = AdapterEvidenceKind.LOCAL_REPLAY,
) -> AdapterObligation:
    return AdapterObligation(identifier, kind, hypothesis_index, predicate, evidence)


def source_adapter_manifest() -> tuple[SourceAdapter, ...]:
    return (
        SourceAdapter(
            "adapter.casali-fixed-boundary", "casali-fixed-boundary-1995",
            "casali.fixed_boundary_bistellar_connectivity",
            (
                _obligation("casali.same-pl-ball", AdapterObligationKind.OBJECT_HYPOTHESIS, 0,
                            "boundary_fibration.same_pl_ball"),
                _obligation("casali.literal-boundary", AdapterObligationKind.BOUNDARY_HYPOTHESIS, 1,
                            "boundary_fibration.boundary_literal_tau"),
                _obligation("casali.move-translation", AdapterObligationKind.MOVE_TRANSLATION, 2,
                            "boundary_fibration.replay_relative_bistellar"),
                _obligation("casali.decoration", AdapterObligationKind.DECORATION_TRANSPORT, 2,
                            "boundary_fibration.inert_decoration_transport"),
                _obligation("casali.import", AdapterObligationKind.TRUST_IMPORT, 0,
                            "source_trust.casali_pin",
                            AdapterEvidenceKind.PINNED_EXTERNAL_IMPORT),
            ),
            "Conditional[VerticalConnectivity(T,C(S),M_v)]",
        ),
        SourceAdapter(
            "adapter.pachner-shellings", "pachner-shellings-1991",
            "pachner.pl_equivalence_by_shellings",
            (
                _obligation("pachner.finite-pl", AdapterObligationKind.OBJECT_HYPOTHESIS, 0,
                            "boundary_fibration.finite_pl_triangulation"),
                _obligation("pachner.homeomorphism", AdapterObligationKind.OBJECT_HYPOTHESIS, 1,
                            "boundary_fibration.explicit_pl_homeomorphism"),
                _obligation("pachner.move-convention", AdapterObligationKind.MOVE_TRANSLATION, 2,
                            "boundary_fibration.pachner_move_translation"),
                _obligation("pachner.import", AdapterObligationKind.TRUST_IMPORT, 0,
                            "source_trust.pachner_pin",
                            AdapterEvidenceKind.PINNED_EXTERNAL_IMPORT),
            ),
            "Conditional[AmbientPLMoveEquivalence]",
        ),
        SourceAdapter(
            "adapter.squier-fdt", "squier-otto-kobayashi-1994",
            "squier_otto_kobayashi.finite_complete_implies_fdt",
            (
                _obligation("squier.finite-presentation", AdapterObligationKind.FINITE_COMPUTAD, 0,
                            "squier_modulo.finite_string_presentation"),
                _obligation("squier.raw-convergence", AdapterObligationKind.CONVERGENCE, 1,
                            "squier_modulo.raw_termination_confluence"),
                _obligation("squier.raw-path-data", AdapterObligationKind.RAW_PATH_DATA, 2,
                            "squier_modulo.derivation_graph_homotopy"),
                _obligation("squier.import", AdapterObligationKind.TRUST_IMPORT, 0,
                            "source_trust.squier_pin",
                            AdapterEvidenceKind.PINNED_EXTERNAL_IMPORT),
            ),
            "Conditional[FiniteDerivationType(P_AC)]",
        ),
        SourceAdapter(
            "adapter.guiraud-malbos-fdt", "guiraud-malbos-fdt-v2",
            "guiraud_malbos.critical_branching_fdt",
            (
                _obligation("gm.finite-computad", AdapterObligationKind.FINITE_COMPUTAD, 0,
                            "higher_rewrite.finite_computad_encoding"),
                _obligation("gm.convergence", AdapterObligationKind.CONVERGENCE, 1,
                            "higher_rewrite.complete_critical_branchings"),
                _obligation("gm.tietze", AdapterObligationKind.TIETZE_TRANSFER, 2,
                            "higher_rewrite.finite_tietze_comparison"),
                _obligation("gm.import", AdapterObligationKind.TRUST_IMPORT, 0,
                            "source_trust.guiraud_malbos_pin",
                            AdapterEvidenceKind.PINNED_EXTERNAL_IMPORT),
            ),
            "Conditional[PolygraphicFiniteDerivationType]",
        ),
        SourceAdapter(
            "adapter.dupont-malbos-modulo", "dupont-malbos-modulo-v3",
            "dupont_malbos.coherent_completion_modulo",
            (
                _obligation("dm.raw-horizontal-vertical", AdapterObligationKind.RAW_PATH_DATA, 0,
                            "ac_modulo.raw_horizontal_vertical_paths"),
                _obligation("dm.convergence-modulo", AdapterObligationKind.CONVERGENCE, 1,
                            "ac_modulo.termination_confluence_modulo"),
                _obligation("dm.equation-actions", AdapterObligationKind.EQUATION_ACTION, 2,
                            "ac_modulo.complete_equation_action_squares"),
                _obligation("dm.import", AdapterObligationKind.TRUST_IMPORT, 0,
                            "source_trust.dupont_malbos_pin",
                            AdapterEvidenceKind.PINNED_EXTERNAL_IMPORT),
            ),
            "Conditional[DoubleGroupoidCoherentCompletion]",
        ),
        SourceAdapter(
            "adapter.mijatovic-s3-bound", "mijatovic-s3-bounds-v1",
            "mijatovic.s3_pachner_simplification_bound",
            (
                _obligation("mijatovic.s3-scope", AdapterObligationKind.DIMENSION_SCOPE, 0,
                            "kernel_bounds.capped_carrier_is_s3"),
                _obligation("mijatovic.size-convention", AdapterObligationKind.SIZE_MEASURE, 1,
                            "kernel_bounds.source_size_translation"),
                _obligation("mijatovic.cap-moves", AdapterObligationKind.MOVE_TRANSLATION, 1,
                            "kernel_bounds.cap_relative_move_translation"),
                _obligation("mijatovic.import", AdapterObligationKind.TRUST_IMPORT, 0,
                            "source_trust.mijatovic_pin",
                            AdapterEvidenceKind.PINNED_EXTERNAL_IMPORT),
            ),
            "Conditional[DecoratedBallPathBound]",
        ),
    )


def audit_source_adapter(
    source: SourcePin,
    adapter: SourceAdapter,
    discharges: tuple[AdapterDischarge, ...] = (),
    *,
    workspace_root: str | Path | None = None,
) -> AdapterAudit:
    """Audit typed evidence *pointers* without promoting them to proofs.

    Hash and predicate-name checks detect stale or mismatched repository
    evidence.  They cannot establish a mathematical hypothesis: a text file
    can contain any requested identifier.  Consequently every indexed
    obligation remains in ``verification_debt`` until a later Work supplies
    and actually runs its source-specific allowlisted verifier.
    """
    if type(source) is not SourcePin or type(adapter) is not SourceAdapter:
        raise TypeError("adapter audit needs exact SourcePin and SourceAdapter records")
    if type(discharges) is not tuple or any(
        type(item) is not AdapterDischarge for item in discharges
    ):
        raise TypeError("adapter discharges must be a tuple of exact records")
    errors: list[str] = []
    if adapter.source_identifier != source.identifier \
            or source.adapter_identifier != adapter.identifier:
        errors.append("source and adapter identifiers do not match")
    obligation_map = {item.identifier: item for item in adapter.obligations}
    for obligation in adapter.obligations:
        if obligation.source_hypothesis_index >= len(source.hypotheses):
            errors.append(f"{obligation.identifier} indexes a missing source hypothesis")
    discharge_ids = tuple(item.obligation_identifier for item in discharges)
    if len(discharge_ids) != len(set(discharge_ids)):
        errors.append("adapter discharges contain a duplicate obligation")
    root = Path(workspace_root).resolve() if workspace_root is not None else None
    for discharge in discharges:
        obligation = obligation_map.get(discharge.obligation_identifier)
        if obligation is None:
            errors.append(f"unknown adapter obligation {discharge.obligation_identifier}")
            continue
        if discharge.evidence_kind is not obligation.required_evidence:
            errors.append(f"wrong evidence kind for {discharge.obligation_identifier}")
        if discharge.assertion_identifier != obligation.local_predicate_id:
            errors.append(f"wrong predicate assertion for {discharge.obligation_identifier}")
        if root is None:
            errors.append("workspace root is required to replay adapter evidence")
            continue
        artifact = Path(discharge.artifact)
        if artifact.is_absolute() or ".." in artifact.parts:
            errors.append(f"unsafe adapter artifact path {discharge.artifact}")
            continue
        path = (root / artifact).resolve()
        if root not in path.parents:
            errors.append(f"adapter artifact escapes workspace: {discharge.artifact}")
            continue
        if not path.is_file():
            errors.append(f"missing adapter artifact {discharge.artifact}")
            continue
        payload = path.read_bytes()
        if hashlib.sha256(payload).hexdigest() != discharge.artifact_sha256:
            errors.append(f"adapter artifact digest mismatch for {discharge.artifact}")
        if discharge.assertion_identifier.encode("utf-8") not in payload:
            errors.append(f"adapter assertion is absent from {discharge.artifact}")
    indexed = tuple(item for item in discharge_ids if item in obligation_map)
    remaining = tuple(item for item in obligation_map if item not in indexed)
    return AdapterAudit(
        source.identifier, adapter.identifier, indexed, remaining,
        tuple(obligation_map), tuple(sorted(errors)),
    )


def require_discharged_adapter(
    source: SourcePin,
    adapter: SourceAdapter,
    discharges: tuple[AdapterDischarge, ...],
    *,
    workspace_root: str | Path,
) -> AdapterAudit:
    """Fail closed: Work 79 deliberately has no proof-producing verifier.

    This compatibility entry point is intentionally not exported.  Later
    Works must define a source-specific replay API rather than treating a
    file hash or an identifier substring as a proof receipt.
    """

    result = audit_source_adapter(
        source, adapter, discharges, workspace_root=workspace_root,
    )
    raise RuntimeError(
        f"source adapter {adapter.identifier} has indexed evidence only; "
        f"verification_debt={result.verification_debt!r}, "
        f"remaining={result.remaining!r}, errors={result.errors!r}"
    )


def owner_manifest() -> tuple[AccountableOwner, ...]:
    return tuple(
        owner
        for work in range(79, 99)
        for owner in (
            AccountableOwner(
                f"audit4.w{work}.impl", work, OwnerDuty.IMPLEMENTER,
                f"accountable for Work {work} implementation evidence and repairs",
                True, f"work-{work}.md",
            ),
            AccountableOwner(
                f"audit4.w{work}.review", work, OwnerDuty.INDEPENDENT_REVIEWER,
                f"accountable for Work {work} read-only adversarial replay",
                True, f"work-{work}.md",
            ),
        )
    )


_STAGE_ROWS = (
    (79, "contracts, source adapters, and theorem-ledger gate", "audit4_contracts", EffortLane.CENTRAL_KERNEL,
     ("apoly/audit4_contracts.py", "env-lean/EnvLean/GeometricKernelContracts.lean"),
     (("audit4.contracts", "new", "definition"),)),
    (80, "immutable arithmetic macroballs and the occurrence section", "arithmetic_macroball", EffortLane.CENTRAL_KERNEL,
     ("apoly/arithmetic_macroball.py", "env-lean/EnvLean/ArithmeticMacroball.lean"),
     (("geometry.macroball-contract", "new", "open"),)),
    (81, "locally replayable carrier certificates", "proof_recognition", EffortLane.CENTRAL_KERNEL,
     ("apoly/proof_recognition.py", "env-lean/EnvLean/CarrierProofCertificates.lean"),
     (("carrier.local-proof-recognition", "new", "open"),)),
    (82, "boundary fibration and relative Pachner reduction", "boundary_fibration", EffortLane.CENTRAL_KERNEL,
     ("apoly/boundary_fibration.py", "env-lean/EnvLean/BoundaryFibration.lean"),
     (("geometry.boundary-fibration", "new", "open"),)),
    (83, "integral local-kernel gap and functorial tower", "kernel_gap", EffortLane.CENTRAL_KERNEL,
     ("apoly/kernel_gap.py", "apoly/kernel_gap_functor.py"),
     (("geometry.kernel-gap", "new", "open"),)),
    (84, "finite schematic geometric presentation", "geometric_polygraph", EffortLane.CENTRAL_KERNEL,
     ("apoly/geometric_polygraph.py", "env-lean/EnvLean/GeometricPresentation.lean"),
     (("geometry.semantic-move-presentation", "new", "open"),)),
    (85, "geometric lifts, collars, and correction wallets", "kernel_gadgets", EffortLane.CENTRAL_KERNEL,
     ("apoly/kernel_gadgets.py", "env-lean/EnvLean/GeometricKernelGadgets.lean"),
     (("geometry.finite-move-presentation", "new", "open"), ("geometry.kernel-gadgets", "new", "open"))),
    (86, "structural normalization and algebraic lifting", "geometric_normalization", EffortLane.CENTRAL_KERNEL,
     ("apoly/geometric_normalization.py", "env-lean/EnvLean/GeometricKernelReduction.lean"),
     (("geometry.kernel-reduction", "new", "open"),)),
    (87, "independent escalating falsifier and invariant discovery", "kernel_falsifier", EffortLane.CENTRAL_KERNEL,
     ("apoly/kernel_falsifier.py",), (("geometry.kernel-falsifier", "new", "open"),)),
    (88, "finite-generation and `pi0` classification fork", "geometric_kernel_classification", EffortLane.CENTRAL_KERNEL,
     ("apoly/geometric_kernel_classification.py", "env-lean/EnvLean/GeometricKernel.lean"),
     (("geometry.kernel-finite-generation", "new", "open"), ("rewrite.unrestricted-evaluation-connectivity", "update", None))),
    (89, "proof-producing paths and obstruction certificates", "kernel_paths", EffortLane.CENTRAL_KERNEL,
     ("apoly/kernel_paths.py",), (("geometry.kernel-paths", "new", "open"),)),
    (90, "path length, intermediate size, and lower potentials", "kernel_bounds", EffortLane.CENTRAL_KERNEL,
     ("apoly/kernel_bounds.py", "env-lean/EnvLean/GeometricPathComplexity.lean"),
     (("geometry.kernel-path-complexity", "new", "open"),)),
    (91, "circuit-to-geometry boundary and the PIT shadow", "circuit_geometry", EffortLane.CENTRAL_KERNEL,
     ("apoly/circuit_geometry.py", "env-lean/EnvLean/CircuitGeometryBoundary.lean"),
     (("geometry.circuit-encoder", "new", "open"),)),
    (92, "proof-producing AC-modulo presentation", "ac_equation_proofs", EffortLane.COHERENCE,
     ("apoly/ac_equation_proofs.py", "env-lean/EnvLean/ACProofPresentation.lean"),
     (("rewrite.ac-proof-presentation", "new", "open"),)),
    (93, "mixed completion and the rewrite/equation square atlas", "ac_modulo_squares", EffortLane.COHERENCE,
     ("apoly/ac_modulo_squares.py", "apoly/geometric_interchange.py", "env-lean/EnvLean/ACModuloSquares.lean", "env-lean/EnvLean/GeometricInterchange.lean"),
     (("rewrite.ac-mixed-completion", "new", "open"), ("rewrite.geometric-mixed-completion", "new", "open"))),
    (94, "scoped coherent completion and finite derivation type", "squier_modulo", EffortLane.COHERENCE,
     ("apoly/squier_modulo.py", "apoly/geometric_fdt.py", "env-lean/EnvLean/SquierModulo.lean", "env-lean/EnvLean/GeometricFDT.lean"),
     (("rewrite.four-rule-ac-convergence", "update", None), ("rewrite.four-rule-fdt", "update", None), ("rewrite.geometric-fdt", "new", "open"), ("rewrite.fdt", "update", None))),
    (95, "higher identities, defect linearization, and honest labels", "higher_rewrite_maps", EffortLane.COHERENCE,
     ("apoly/polygraphic_resolution.py", "apoly/labelled_rewrite_functor.py", "env-lean/EnvLean/HigherRewriteComparison.lean"),
     (("rewrite.higher-linearization", "new", "open"),)),
    (96, "typed detector and rescue sieve", "fiber_detector_sieve", EffortLane.DETECTOR_RESCUE,
     ("apoly/fiber_detector_sieve.py",), (("geometry.detector-sieve", "new", "open"),)),
    (97, "geometric `UAPoly` disposition", "geometric_uapoly", EffortLane.CENTRAL_KERNEL,
     ("apoly/geometric_uapoly.py", "env-lean/EnvLean/GeometricUAPoly.lean"),
     (("category.uapoly-universality", "update", None), ("category.geometric-uapoly", "new", "open"))),
    (98, "Audit-4 capstone, theory integration, and independent replay", "audit4_capstone", EffortLane.CENTRAL_KERNEL,
     ("apoly/audit4_capstone.py",), (("audit4.capstone", "new", "open"),)),
)


def _ledger_action(identifier: str, kind: str, status: str | None) -> LedgerAction:
    if kind == "new":
        return LedgerAction(
            identifier, LedgerActionKind.NEW_RECORD, MachineStatus(status),
            "new scoped record; it may not overwrite an inherited broader identifier",
        )
    return LedgerAction(
        identifier, LedgerActionKind.GUARDED_UPDATE, None,
        "update only when the earned result has identical quantifiers; otherwise retain the old status",
    )


def stage_manifest() -> tuple[Audit4Stage, ...]:
    result = []
    for work, title, stem, lane, artifacts, actions in _STAGE_ROWS:
        experiment = f"experiments/exp{work + 15}_{stem}.py"
        log = f"work-{work}.md"
        result.append(Audit4Stage(
            work, title, experiment, log, lane,
            artifacts + (experiment, log),
            tuple(_ledger_action(*action) for action in actions),
        ))
    return tuple(result)


_DETECTOR_UNITS = (
    ("assoc-1", "associahedron / defect syzygies"),
    ("assoc-2", "associahedron / defect syzygies"),
    ("share-1", "sharing / extension formulations"),
    ("pit-1", "PIT shadow"),
    ("pit-2", "PIT shadow"),
    ("squier-1", "Squier pi1 obstruction"),
    ("squier-2", "Squier pi1 obstruction"),
    ("fi-1", "FI_* stability"),
    ("mono-1", "fibre monodromy"),
    ("mono-2", "fibre monodromy"),
    ("spatial-1", "spatial refinement"),
    ("kz-1", "rank-two KZ/hypergeometric"),
    ("hh-1", "Hochschild/Poisson"),
    ("matroid-1", "matroid-Hodge rigidity"),
    ("matroid-2", "matroid-Hodge rigidity"),
)

_DETECTOR_UNIT_OBJECTIVES = {
    "assoc-1": ("assoc-cell-map", "test the bounded associahedral-cell to defect-syzygy map"),
    "assoc-2": ("assoc-family-variant", "modify the map across polygon size and test a higher-gap rescue"),
    "share-1": ("sharing-dictionary", "test one typed sharing/extended-formulation dictionary arrow"),
    "pit-1": ("pit-flat-encoder", "test PIT transfer through the flat active-face encoder"),
    "pit-2": ("pit-succinct-variant", "test a distinct succinct circuit-decorated encoder variant"),
    "squier-1": ("squier-primitive-loop", "test the primitive missing-square class at its source bound"),
    "squier-2": ("squier-tower-variant", "test persistence of that obstruction under a tower transition"),
    "fi-1": ("fi-generic-map", "test one generic finite-injection functor law or typed failure"),
    "mono-1": ("monodromy-local-system", "test a typed local system on a fixed Phi fibre"),
    "mono-2": ("monodromy-fibre-variant", "test a distinct fibre-homotopy or braid-action modification"),
    "spatial-1": ("spatial-refinement", "test one finite spatial refinement datum and separator"),
    "kz-1": ("kz-rank-two-map", "test a rank-two KZ/hypergeometric typed comparison"),
    "hh-1": ("hh-poisson-map", "test a Hochschild/Poisson comparison at the declared grading"),
    "matroid-1": ("matroid-rigidity-map", "test the primary incidence-to-syzygy rigidity map"),
    "matroid-2": ("matroid-fixture-variant", "test a distinct represented-fixture modification of that map"),
}


_CENTRAL_UNIT_OBJECTIVES: dict[int, tuple[tuple[str, str], ...]] = {
    79: (("object-vocabulary", "freeze coefficient, label, equality, and evidence vocabularies"),
         ("locality-ast", "freeze the finite structural locality and forward-registry contract"),
         ("source-adapters", "pin six source statements and fail-closed adapter debts"),
         ("ledger-prefix", "migrate the immutable 81-record ledger and human prefix"),
         ("formal-trust", "audit Lean type separation, axioms, and explicit completeness")),
    80: (("macrocell-syntax", "implement immutable semantic macrofaces and tagged mesh sorts"),
         ("tau-equivariance", "construct tau and test isomorphism/context naturality"),
         ("semantic-phi", "implement original vertex-product Phi and mesh diagnostic separation"),
         ("occurrence-section", "prove and replay U/G collection and section identities"),
         ("pack-erase", "disposition pack/erase coverage and malformed macroballs")),
    81: (("history-certificates", "replay shelling and bistellar construction histories"),
         ("homology-boundary", "certify integral homology and connected boundary sphere"),
         ("pi1-certificates", "replay positive and finite-quotient fundamental-group certificates"),
         ("backend-separation", "keep trusted recognition distinct from local certification"),
         ("recognizer-totality", "disposition dovetailed certificate-search coverage and termination")),
    82: (("carrier-fibre", "define literal fixed-boundary certified carrier fibres"),
         ("vertical-schemata", "freeze and replay the finite interior move family"),
         ("relative-adapter", "discharge or serialize every relative Pachner hypothesis"),
         ("path-enumerator", "return replayable vertical paths without false bounds"),
         ("boundary-automorphisms", "test reindexing, terminal isomorphism, and failure records")),
    83: (("interface-matrices", "build exact interface-graded evaluation and move matrices"),
         ("integral-gap", "compute saturated Smith/Hermite gap certificates"),
         ("all-exact-comparison", "separate seed, final, and all-exact bounded quotients"),
         ("tower-maps", "verify every transition matrix and functorial square"),
         ("koszul-fixture", "replay the hexagon missed-Koszul regression without extrapolation")),
    84: (("schema-registry", "freeze every semantic forward schema and occurrence matcher"),
         ("semantic-typing", "separate exact, quotient, and debt semantic relations"),
         ("defect-replay", "replay every declared before/after defect and interface"),
         ("presentation-attacks", "reject oracle, target, inverse, and unbounded schema forgeries")),
    85: (("generator-lifts", "construct or reject certified lifts for every semantic schema"),
         ("collars-wallets", "verify collars, correction wallets, and carrier locality"),
         ("overlap-coverage", "disposition all declared overlapping-context families"),
         ("final-move-digest", "freeze and independently replay the final M_total registry")),
    86: (("occurrence-normalizer", "normalize signed occurrence lists without semantic cancellation leaks"),
         ("structural-normalization", "prove the declared symbolic structural reduction"),
         ("geometric-lifting", "compose certified occurrence lifts into geometric paths"),
         ("missing-lemma-package", "minimize and serialize any exact unclosed reduction lemma")),
    87: (("independent-enumerator", "enumerate bounded objects independently of construction code"),
         ("invariant-suite", "run preregistered component and gap invariants"),
         ("bound-escalation", "escalate frozen bounds without treating timeout as evidence"),
         ("counterwitness-replay", "minimize and replay every discovered separating witness")),
    88: (("vertical-premise", "audit the exact vertical theorem and retained hypotheses"),
         ("horizontal-premise", "audit horizontal generation at its exact quantifier"),
         ("lift-premise", "audit certified lift coverage for the final presentation"),
         ("branch-verdict", "issue exactly one allowed geometric-kernel verdict branch")),
    89: (("path-compiler", "compile positive-branch paths or negative-branch obstructions"),
         ("path-replay", "replay every intermediate carrier and move occurrence"),
         ("fail-closed-domain", "reject inputs outside proved compiler coverage"),
         ("certificate-size", "serialize path or obstruction certificate size honestly")),
    90: (("size-convention", "freeze input, intermediate, path, and certificate measures"),
         ("upper-bounds", "derive only source-adapted effective upper bounds"),
         ("lower-potentials", "construct replayable path-length or size lower potentials"),
         ("branch-complexity", "report negative/open branch complexity without promotion")),
    91: (("flat-encoder", "implement and size the flat active-face encoder"),
         ("flat-lower-bound", "prove the all-n flat face-count boundary"),
         ("succinct-interface", "type and disposition any enriched circuit encoder"),
         ("pit-transfer", "state PIT transfer only with both encoder and kernel hypotheses")),
    97: (("component-map", "construct the set-level geometric UAPoly component map"),
         ("branch-propagation", "propagate the Work-88 verdict without added strength"),
         ("injectivity-witness", "replay injectivity proof or noninjective witness"),
         ("scalar-boundary", "preserve the inherited scalar universality scope")),
    98: (("artifact-parity", "audit all Work, experiment, ledger, and coverage artifacts"),
         ("clean-cache-replay", "replay every required child gate in fresh caches"),
         ("theory-synthesis", "write only branch-earned theory conclusions"),
         ("capstone-review", "obtain independent structural and computational sign-off")),
}


_COHERENCE_UNIT_OBJECTIVES: dict[int, tuple[tuple[str, str], ...]] = {
    92: (("raw-presentation", "construct raw R/E/S proof objects"),
         ("occurrence-transport", "transport all legacy occurrences with provenance"),
         ("equation-paths", "replace endpoint AC equality by explicit equation paths"),
         ("tietze-comparison", "build both directions and homotopies of the presentation comparison"),
         ("inventory-audit", "replay the exact 814 and 190 inventories")),
    93: (("strict-critical", "enumerate and fill strict critical families"),
         ("mixed-critical", "enumerate and fill rewrite/equation mixed families"),
         ("equation-actions", "construct every required equation-action square"),
         ("geometric-interchange", "construct vertical-horizontal geometric interchange cells"),
         ("primitive-loop", "replay and disposition the Work-72 primitive loop")),
    94: (("ac-double-coherence", "issue the exact double-groupoid AC verdict"),
         ("ac-globular-coherence", "issue the exact globular AC verdict"),
         ("geometric-double-coherence", "issue the exact geometric double-coherence verdict"),
         ("geometric-globular-coherence", "issue the exact geometric globular verdict"),
         ("fdt-scope", "prove or reject FDT only for the identical frozen presentation")),
    95: (("cell-comparison", "define higher cell comparison maps degree by degree"),
         ("chain-laws", "verify all chain and homotopy equations"),
         ("label-actions", "define honest finite-label actions"),
         ("fi-functor", "verify generic FI_* functor laws or retain a smaller category"),
         ("koszul-nonzero", "attack the existence of a nonzero higher Koszul comparison")),
}


def research_unit_manifest() -> tuple[ResearchUnit, ...]:
    result: list[ResearchUnit] = []
    for work, objectives in _CENTRAL_UNIT_OBJECTIVES.items():
        for index, (focus, objective) in enumerate(objectives, start=1):
            result.append(ResearchUnit(
                f"w{work}-central-{index:02d}", work,
                f"w{work}.{focus}", objective,
                f"audit4.w{work}.impl", f"audit4.w{work}.review",
                f"implement {focus}", f"independently replay and attack {focus}",
                EffortLane.CENTRAL_KERNEL, None,
                "one capped source/hypothesis check, one smallest implemented map/test or proved type failure, and one written disposition",
                "one independently specified mutation, counterfixture, or quantifier attack",
            ))
    for work, objectives in _COHERENCE_UNIT_OBJECTIVES.items():
        for index, (focus, objective) in enumerate(objectives, start=1):
            result.append(ResearchUnit(
                f"w{work}-coherence-{index:02d}", work,
                f"w{work}.{focus}", objective,
                f"audit4.w{work}.impl", f"audit4.w{work}.review",
                f"implement {focus}", f"independently replay and attack {focus}",
                EffortLane.COHERENCE, None,
                "one capped source/hypothesis check, one smallest raw-path/critical-family/map test or proved type failure, and one written disposition",
                "one endpoint-join forgery, omitted occurrence, or functor-law attack",
            ))
    for identifier, relation in _DETECTOR_UNITS:
        focus, objective = _DETECTOR_UNIT_OBJECTIVES[identifier]
        result.append(ResearchUnit(
            identifier, 96,
            f"w96.{focus}", objective,
            "audit4.w96.impl", "audit4.w96.review",
            f"typed {relation} detector", "independent map/naturality attack",
            EffortLane.DETECTOR_RESCUE, relation,
            "one capped source/hypothesis check, one smallest typed map/test or proved type failure, and one written disposition",
            "one preregistered naturality, encoder, cohomology, or type-mismatch attack",
        ))
    return tuple(result)


def historical_prefix_manifest() -> tuple[HistoricalPrefix, ...]:
    return (
        HistoricalPrefix("audit-3", "audit-3-coverage.md", 67, 70, None),
        HistoricalPrefix("detour-1", "detour-1-coverage.md", 78, 81, "audit-3"),
    )


def build_contract_manifest() -> ContractManifest:
    return ContractManifest(
        vocabulary_contract(), kernel_object_contract(), type_distinction_manifest(),
        locality_contract(), make_contract_schema_registry(), move_typing_manifest(), source_manifest(),
        source_adapter_manifest(), owner_manifest(),
        stage_manifest(), research_unit_manifest(), historical_prefix_manifest(),
        22, 103, 79,
        "Work 79 freezes definitions, imports, allocation, and ledger intent; it proves neither recognition nor geometric-kernel generation.",
    )


def _encode(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return {key: _encode(item) for key, item in asdict(value).items()}
    if isinstance(value, Mapping):
        return {str(key): _encode(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [_encode(item) for item in value]
    return value


def _digest(manifest: ContractManifest) -> str:
    return hashlib.sha256(json.dumps(
        _encode(manifest), sort_keys=True, separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _duplicates(values: Iterable[str]) -> tuple[str, ...]:
    values = tuple(values)
    return tuple(sorted({value for value in values if values.count(value) != 1}))


def audit_contract_manifest(manifest: ContractManifest | None = None) -> ContractAudit:
    manifest = build_contract_manifest() if manifest is None else manifest
    if type(manifest) is not ContractManifest:
        raise TypeError("manifest must be an exact ContractManifest")
    errors: list[str] = []
    canonical = build_contract_manifest()
    if manifest != canonical:
        errors.append("manifest differs from the frozen Work-79 contract")

    stages = manifest.stages
    actions = tuple(action for stage in stages for action in stage.ledger_actions)
    new_actions = tuple(item for item in actions if item.kind is LedgerActionKind.NEW_RECORD)
    updates = tuple(item for item in actions if item.kind is LedgerActionKind.GUARDED_UPDATE)
    units = manifest.research_units
    for label, values in (
        ("stage Work", tuple(str(item.work) for item in stages)),
        ("stage experiment", tuple(item.experiment for item in stages)),
        ("ledger action", tuple(item.stable_identifier for item in actions)),
        ("research unit", tuple(item.identifier for item in units)),
        ("research objective", tuple(item.objective_id for item in units)),
        ("source", tuple(item.identifier for item in manifest.sources)),
        ("source adapter", tuple(item.identifier for item in manifest.source_adapters)),
        ("owner", tuple(item.owner_id for item in manifest.owners)),
        ("distinction", tuple(item.identifier for item in manifest.distinctions)),
    ):
        for duplicate in _duplicates(values):
            errors.append(f"duplicate {label}: {duplicate}")
    if tuple(stage.work for stage in stages) != tuple(range(79, 99)):
        errors.append("Audit-4 stages must be the contiguous Work range 79..98")
    if len(new_actions) != manifest.planned_new_record_count:
        errors.append("planned new-record count does not match stage actions")
    if manifest.planned_total_record_count != 81 + len(new_actions):
        errors.append("planned cumulative record count must preserve the 81-record prefix")
    lane_counts = tuple(
        (lane.value, sum(item.lane is lane for item in units)) for lane in EffortLane
    )
    if lane_counts != (
        ("central-kernel", 65), ("coherence", 20), ("detector-rescue", 15),
    ):
        errors.append("research allocation must be exactly 65/20/15")
    if len(units) != 100:
        errors.append("research-unit manifest must contain exactly 100 unique rows")
    work_objectives = tuple((item.work, item.objective_id) for item in units)
    if len(work_objectives) != len(set(work_objectives)):
        errors.append("a concrete research objective is double-charged")
    detector_ids = tuple(item.identifier for item in units if item.work == 96)
    if detector_ids != tuple(item[0] for item in _DETECTOR_UNITS):
        errors.append("the fifteen Work-96 unit IDs or their order changed")
    if tuple(item.move_class for item in manifest.move_typings) != tuple(MoveClass):
        errors.append("exact/quotient/debt move types must occur once in canonical order")
    if manifest.vocabulary.machine_statuses != _MACHINE_STATUSES \
            or manifest.vocabulary.markdown_dispositions != _MARKDOWN_DISPOSITIONS \
            or manifest.vocabulary.machine_to_markdown != _STATUS_MAPPING:
        errors.append("machine/Markdown vocabulary differs from the historical contract")
    if len(manifest.sources) != 6:
        errors.append("all six Audit-4 external sources must be pinned")
    source_map = {item.identifier: item for item in manifest.sources}
    adapter_map = {item.identifier: item for item in manifest.source_adapters}
    if len(adapter_map) != 6:
        errors.append("all six sources need one typed adapter")
    for source in manifest.sources:
        adapter = adapter_map.get(source.adapter_identifier)
        if adapter is None:
            errors.append(f"source {source.identifier} has no typed adapter")
            continue
        adapter_audit = audit_source_adapter(source, adapter)
        if adapter_audit.errors:
            errors.extend(adapter_audit.errors)
        if adapter_audit.ready or not adapter_audit.remaining:
            errors.append(f"Work-79 adapter {adapter.identifier} must remain fail-closed pending evidence")
    if {item.source_identifier for item in manifest.source_adapters} != set(source_map):
        errors.append("typed adapters must cover exactly the six pinned sources")
    owner_map = {item.owner_id: item for item in manifest.owners}
    if len(owner_map) != 40:
        errors.append("Works 79--98 need disjoint implementer/reviewer owner records")
    for unit in units:
        implementer = owner_map.get(unit.implementer_owner_id)
        reviewer = owner_map.get(unit.reviewer_owner_id)
        if implementer is None or reviewer is None:
            errors.append(f"research unit {unit.identifier} cites an unknown owner")
            continue
        if implementer.work != unit.work or implementer.duty is not OwnerDuty.IMPLEMENTER:
            errors.append(f"research unit {unit.identifier} has an invalid implementer")
        if reviewer.work != unit.work or reviewer.duty is not OwnerDuty.INDEPENDENT_REVIEWER:
            errors.append(f"research unit {unit.identifier} has an invalid reviewer")
        if implementer.owner_id == reviewer.owner_id:
            errors.append(f"research unit {unit.identifier} is self-reviewed")
    return ContractAudit(
        len(manifest.sources), len(stages), len(new_actions), len(updates), len(units),
        lane_counts, _digest(manifest), tuple(sorted(errors)),
    )


def canonical_contract_digest() -> str:
    result = audit_contract_manifest()
    if not result.valid:
        raise AssertionError("canonical Audit-4 Work-79 contracts are invalid")
    return result.digest


def _strict_json(path: Path) -> dict[str, object]:
    def unique(pairs: list[tuple[str, object]]) -> dict[str, object]:
        result: dict[str, object] = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key {key!r}")
            result[key] = value
        return result
    value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if type(value) is not dict:
        raise TypeError("the theorem ledger must be one JSON object")
    return value


_PARITY_ROW = re.compile(
    r"^\| `([^`]+)` \| `([^`]+)` \| `([^`]+)` \| .+ \|$", re.MULTILINE
)


def _coverage_rows(path: Path) -> tuple[tuple[str, str, str], ...]:
    text = path.read_text(encoding="utf-8")
    if "## Machine-record parity" not in text:
        raise ValueError(f"{path.name} has no machine-record parity section")
    block = text.split("## Machine-record parity", 1)[1].split(
        "## Live headline theorem ledger", 1
    )[0]
    return tuple(_PARITY_ROW.findall(block))


def audit_repository_surfaces(workspace_root: str | Path) -> RepositorySurfaceAudit:
    root = Path(workspace_root)
    errors: list[str] = []
    ledger = _strict_json(root / "theorem-ledger.json")
    audit3_rows = _coverage_rows(root / "audit-3-coverage.md")
    detour_rows = _coverage_rows(root / "detour-1-coverage.md")
    audit4_rows = _coverage_rows(root / "audit-4-coverage.md")
    audit_text = (root / "audit-4.md").read_text(encoding="utf-8")

    records = ledger.get("records")
    artifacts = ledger.get("artifact_index")
    if type(records) is not list or any(type(item) is not dict for item in records):
        errors.append("ledger records must be a list of objects")
        records = []
    if type(artifacts) is not dict:
        errors.append("ledger artifact_index must be an object")
        artifacts = {}
    record_ids = tuple(item.get("id") for item in records)
    if any(type(item) is not str for item in record_ids):
        errors.append("every ledger record needs a string id")
    elif len(record_ids) != len(set(record_ids)):
        errors.append("ledger record identifiers must be unique")
    audit3_ids = tuple(item[0] for item in audit3_rows)
    detour_ids = tuple(item[0] for item in detour_rows)
    if len(audit3_rows) != 70 or len(set(audit3_ids)) != 70:
        errors.append("Audit-3 coverage must retain exactly 70 unique rows")
    if len(detour_rows) != 81 or len(set(detour_ids)) != 81:
        errors.append("Detour coverage must retain exactly 81 unique rows")
    if detour_ids[:70] != audit3_ids:
        errors.append("the Detour coverage does not preserve the Audit-3 prefix")
    audit4_ids = tuple(item[0] for item in audit4_rows)
    if len(audit4_rows) != 103 or len(set(audit4_ids)) != 103:
        errors.append("Audit-4 coverage must contain exactly 103 unique rows")
    if audit4_rows[:81] != detour_rows:
        errors.append("Audit-4 coverage does not preserve the complete Detour row prefix")
    if tuple(record_ids[:81]) != detour_ids:
        errors.append("the live ledger does not preserve the 81-record Detour prefix")

    canonical = build_contract_manifest()
    new_ids = tuple(
        action.stable_identifier for stage in canonical.stages
        for action in stage.ledger_actions
        if action.kind is LedgerActionKind.NEW_RECORD
    )
    if len(records) != canonical.planned_total_record_count:
        errors.append("the Work-79 ledger must contain 81 historical plus 22 Audit-4 records")
    if tuple(record_ids[81:]) != new_ids:
        errors.append("the 22 Audit-4 records are missing, reordered, or replaced")
    if audit4_ids != tuple(record_ids):
        errors.append("Audit-4 human rows do not follow exact machine-ledger order")
    if set(artifacts) != set(record_ids):
        errors.append("artifact-index identifiers must equal record identifiers")
    if tuple(artifacts) != tuple(record_ids):
        errors.append("artifact-index key order must equal machine-record order")
    if ledger.get("audit4_started_after_work") != 79:
        errors.append("audit4_started_after_work must be exactly 79")
    updated = ledger.get("updated_after_work")
    if type(updated) is not int or not 79 <= updated <= 98:
        errors.append("updated_after_work must lie in the active Audit-4 range 79..98")
    if tuple(ledger.get("status_vocabulary", ())) != canonical.vocabulary.machine_statuses:
        errors.append("ledger machine vocabulary differs from the frozen tuple")
    if tuple(ledger.get("markdown_disposition_vocabulary", ())) \
            != canonical.vocabulary.markdown_dispositions:
        errors.append("ledger Markdown vocabulary differs from the frozen tuple")
    mapping = ledger.get("markdown_disposition_mapping")
    if type(mapping) is not dict or tuple(mapping.items()) != canonical.vocabulary.machine_to_markdown:
        errors.append("ledger status/disposition mapping differs from the frozen mapping")

    if type(mapping) is dict:
        for record, row in zip(records, audit4_rows):
            status = record.get("status")
            if row[1] != status or row[2] != mapping.get(status):
                errors.append(f"machine/human status parity fails at {row[0]}")

    record_by_id = {
        item.get("id"): item for item in records if type(item.get("id")) is str
    }
    for action_id in new_ids:
        item = record_by_id.get(action_id)
        if item is None:
            continue
        status = item.get("status")
        if status not in canonical.vocabulary.machine_statuses:
            errors.append(f"Audit-4 record {action_id} uses an unknown status")
        if updated == 79:
            expected = "definition" if action_id == "audit4.contracts" else "open"
            if status != expected:
                errors.append(f"initial Work-79 status for {action_id} must be {expected}")
    if updated == 79:
        planned_docs = ["audit-4.md", "audit-4-coverage.md"]
        for action_id in new_ids:
            observed = artifacts.get(action_id)
            if action_id == "audit4.contracts":
                expected_artifacts = [
                    "apoly/audit4_contracts.py",
                    "env-lean/EnvLean/GeometricKernelContracts.lean",
                    "experiments/exp94_audit4_contracts.py",
                    "audit-4.md", "audit-4-coverage.md", "work-79.md",
                ]
            else:
                expected_artifacts = planned_docs
            if observed != expected_artifacts:
                errors.append(f"initial artifact entry for {action_id} differs from Work 79")
    inherited_updates = tuple(
        action.stable_identifier for stage in canonical.stages
        for action in stage.ledger_actions
        if action.kind is LedgerActionKind.GUARDED_UPDATE
    )
    if set(inherited_updates) != {
        "rewrite.unrestricted-evaluation-connectivity",
        "rewrite.four-rule-ac-convergence", "rewrite.four-rule-fdt",
        "rewrite.fdt", "category.uapoly-universality",
    }:
        errors.append("guarded-update set differs from the frozen five inherited records")

    stage_mentions = 0
    for stage in canonical.stages:
        heading = f"### Work {stage.work} — {stage.title}"
        if heading not in audit_text:
            errors.append(f"audit-4.md is missing exact heading for Work {stage.work}")
        if f"`{stage.experiment}`" not in audit_text:
            errors.append(f"audit-4.md is missing {stage.experiment}")
        else:
            stage_mentions += 1
    for source in canonical.sources:
        unversioned = re.sub(r"v[1-9][0-9]*$", "", source.url)
        if source.url not in audit_text and unversioned not in audit_text:
            errors.append(f"audit-4.md is missing source pin {source.identifier}")
    if "65/20/15" not in audit_text:
        errors.append("audit-4.md is missing the 65/20/15 allocation")
    for identifier, _ in _DETECTOR_UNITS:
        if identifier not in audit_text:
            errors.append(f"audit-4.md is missing detector unit {identifier}")
    return RepositorySurfaceAudit(
        len(records), len(audit3_rows), len(detour_rows), len(audit4_rows), stage_mentions,
        tuple(sorted(errors)),
    )
