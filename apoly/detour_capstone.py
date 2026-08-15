"""Fail-closed integration contracts for Detour 1, Work 78.

This module is deliberately a *classification* layer.  It does not rerun the
experiment subprocesses and it does not turn resemblance between two lanes
into a theorem.  Every proposed bridge has exactly one of the six dispositions
required by :mod:`detour-1.md`; actual maps and analogy edges are represented
by different types, and analogy edges cannot enter map composition.

The capstone is two phase.  ``implementation_ready`` means that the canonical
classification, map, artifact, stage, review, payload, and return-scope
manifests agree.  ``campaign_complete`` additionally requires an explicit
repository-recorded independent-review attestation covering every Work from
68 through 78 and the canonical structural digest.  The recorded state is
initially pending, so the pre-review ``exp93`` gate cannot certify itself by
passing a caller-supplied tuple.

Deep payload replay is opt-in.  Stable no-argument builders from Works 68--72
and 74--77 have executable assertions.  Work 73 still needs its explicit
Work-50 tower argument.  The self-referential Work-78 adapter remains
path-only so replay cannot recurse; its direct gate remains mandatory in
``exp93``.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
import hashlib
import importlib
import json
from pathlib import Path
from typing import Iterable, Sequence

from . import detour_dictionary as _dictionary


__all__ = [
    "DETOUR_WORKS",
    "BridgeClass",
    "ObjectType",
    "MapKind",
    "MapEvidence",
    "ArtifactKind",
    "PayloadStability",
    "PayloadAssertionKind",
    "IndependentReviewStatus",
    "BridgeJudgment",
    "TypedNode",
    "ActualMap",
    "ActualMapGraph",
    "MapComposition",
    "AnalogyEdge",
    "AnalogyGraph",
    "ArtifactRecord",
    "StageRequirement",
    "ReviewRequirement",
    "PayloadAssertion",
    "PayloadContract",
    "PayloadReplayResult",
    "PayloadAudit",
    "ArtifactAudit",
    "PostDetourReturnScope",
    "IndependentReviewAttestation",
    "RECORDED_INDEPENDENT_REVIEW",
    "DetourCapstone",
    "classification_manifest",
    "actual_map_graph",
    "analogy_graph",
    "artifact_manifest",
    "stage_manifest",
    "review_manifest",
    "payload_contract_manifest",
    "post_detour_return_scope",
    "recorded_independent_review",
    "build_detour_capstone",
    "verify_detour_capstone",
    "replay_stable_payloads",
    "audit_artifact_files",
    "compose_actual_maps",
    "compose_analogy_edges",
    "canonical_capstone_digest",
    "forge_promoted_conditional",
    "forge_noncomposable_map_route",
    "forge_wrong_work_payload_ownership",
    "forge_relation_local_source_swap",
    "forge_deleted_negative_result",
    "forge_analogy_as_actual_map",
    "forge_stage_artifact_omission",
    "forge_premature_campaign_completion",
    "adversarial_forgery_panel",
    "verify_adversarial_forgeries",
]


DETOUR_WORKS = tuple(range(68, 79))


class BridgeClass(str, Enum):
    """The exact six-way Work-78 classification vocabulary."""

    PROVED_ISOMORPHISM_OR_EQUIVALENCE = (
        "proved-isomorphism-or-equivalence"
    )
    COMPUTED_EXPLICIT_MAP_WITH_INVARIANT = (
        "computed-explicit-map-with-invariant"
    )
    FINITE_EVIDENCE_SUPPORTING_NAMED_CONJECTURE = (
        "finite-evidence-supporting-named-conjecture"
    )
    CONDITIONAL_BRIDGE_WITH_NAMED_MISSING_HYPOTHESIS = (
        "conditional-bridge-with-named-missing-hypothesis"
    )
    EXACT_OBSTRUCTION_OR_COUNTEREXAMPLE = (
        "exact-obstruction-or-counterexample"
    )
    REJECTED_TYPE_OR_INDEX_MISMATCH = (
        "rejected-type-or-index-mismatch"
    )


class ObjectType(str, Enum):
    FINITE_SET = "finite-set"
    GRAPH = "graph"
    FACE_POSET = "face-poset"
    FAN = "fan"
    MODULI_SPACE = "moduli-space"
    LOCAL_SYSTEM = "local-system"
    CELLULAR_CHAIN_COMPLEX = "cellular-chain-complex"
    INTEGRAL_LATTICE = "integral-lattice"
    POLYNOMIAL_MODULE = "polynomial-module"
    PROOF_COMPLEX = "proof-complex"
    FINITE_CATEGORY = "finite-category"
    ARITHMETIC_CIRCUIT = "arithmetic-circuit"
    NEWTON_POLYTOPE = "newton-polytope"
    EXTENDED_FORMULATION = "extended-formulation"
    DECISION_PROBLEM = "decision-problem"
    SCALAR_CATEGORY = "scalar-category"
    ALGEBRAIC_SCHEME = "algebraic-scheme"
    BOUNDARY_DATA = "boundary-data"
    FRAMED_SPATIAL_DATA = "framed-spatial-data"
    BRAIDED_PACKAGE = "braided-package"
    DEFORMATION_COMPLEX = "deformation-complex"
    POISSON_TORUS = "poisson-torus"
    REPRESENTED_MATROID = "represented-matroid"
    IDEAL = "ideal"
    RECIPROCAL_VARIETY = "reciprocal-variety"
    RIGIDITY_MODULE = "rigidity-module"
    GEOMETRIC_MOVE_SYSTEM = "geometric-move-system"


class MapKind(str, Enum):
    BIJECTION = "bijection"
    GRAPH_ISOMORPHISM = "graph-isomorphism"
    FACE_POSET_ISOMORPHISM = "face-poset-isomorphism"
    FACE_POSET_ANTI_ISOMORPHISM = "face-poset-anti-isomorphism"
    COMBINATORIAL_FAN_EQUIVALENCE = "combinatorial-fan-equivalence"
    INCLUSION = "inclusion"
    LINEAR_MAP = "linear-map"
    CHAIN_MAP = "chain-map"
    CELLULAR_INCLUSION = "cellular-inclusion"
    RATIONAL_MORPHISM = "rational-morphism"
    ALGEBRAIC_ISOMORPHISM = "algebraic-isomorphism"
    FUNCTOR = "functor"
    SYNTACTIC_REDUCTION = "syntactic-reduction"
    SEMILINEAR_MAP = "semilinear-map"
    POISSON_ISOMORPHISM = "poisson-isomorphism"
    QUOTIENT_OR_FORGETFUL_MAP = "quotient-or-forgetful-map"
    EXPLICIT_CONSTRUCTION = "explicit-construction"


class MapEvidence(str, Enum):
    PROJECT_CONSTRUCTION = "project-construction"
    IMPORTED_THEOREM_WITH_TYPED_ENDPOINTS = (
        "imported-theorem-with-typed-endpoints"
    )
    COMPOSITE_IMPORTED_AND_PROJECT = "composite-imported-and-project"


class ArtifactKind(str, Enum):
    SPECIFICATION = "specification"
    MODULE = "module"
    EXPERIMENT = "experiment"
    WORK_LOG = "work-log"
    FORMALIZATION = "formalization"
    COVERAGE = "coverage"
    LEDGER = "ledger"
    THEORY = "theory"


class PayloadStability(str, Enum):
    REPLAYABLE = "replayable"
    PATH_CONTRACT_ONLY = "path-contract-only"


class PayloadAssertionKind(str, Enum):
    EQUALS = "equals"
    TRUE = "true"
    LENGTH_EQUALS = "length-equals"
    CONTAINS = "contains"


class IndependentReviewStatus(str, Enum):
    PENDING = "pending"
    SIGNED_OFF = "signed-off"


def _nonempty(value: object, label: str) -> str:
    if type(value) is not str or not value.strip():
        raise TypeError(f"{label} must be nonempty text")
    return value


def _strict_work(value: object, label: str = "Work") -> int:
    if type(value) is not int or value not in DETOUR_WORKS:
        raise TypeError(f"{label} must be an exact Work number in 68..78")
    return value


def _text_tuple(
    value: object,
    label: str,
    *,
    allow_empty: bool = False,
    unique: bool = True,
) -> tuple[str, ...]:
    if type(value) is not tuple or any(
        type(item) is not str or not item.strip() for item in value
    ):
        raise TypeError(f"{label} must be a tuple of nonempty text")
    if not allow_empty and not value:
        raise ValueError(f"{label} must be nonempty")
    if unique and len(value) != len(set(value)):
        raise ValueError(f"{label} must not contain duplicates")
    return value


def _work_tuple(
    value: object, label: str, *, allow_empty: bool = False
) -> tuple[int, ...]:
    if type(value) is not tuple or any(type(item) is not int for item in value):
        raise TypeError(f"{label} must be a tuple of literal Work numbers")
    if not allow_empty and not value:
        raise ValueError(f"{label} must be nonempty")
    if tuple(sorted(set(value))) != value or any(item not in DETOUR_WORKS for item in value):
        raise ValueError(f"{label} must be a sorted duplicate-free subset of Works 68..78")
    return value


@dataclass(frozen=True)
class BridgeJudgment:
    """Exactly one disposition for one proposed bridge."""

    identifier: str
    resolution_work: int
    source: str
    source_type: ObjectType
    target: str
    target_type: ObjectType
    classification: BridgeClass
    statement: str
    invariant_or_scope: str
    evidence_artifact_ids: tuple[str, ...]
    actual_map_ids: tuple[str, ...] = ()
    actual_map_routes: tuple[tuple[str, ...], ...] = ()
    imported_source_ids: tuple[str, ...] = ()
    origin_work68_relation_ids: tuple[str, ...] = ()
    named_conjecture: str | None = None
    bounded_scope: str | None = None
    missing_hypotheses: tuple[str, ...] = ()
    obstruction_witness: str | None = None
    mismatch_reason: str | None = None
    stronger_nonclaim: str = "no stronger bridge is claimed"

    def __post_init__(self) -> None:
        for field_name in (
            "identifier", "source", "target", "statement",
            "invariant_or_scope", "stronger_nonclaim",
        ):
            _nonempty(getattr(self, field_name), field_name)
        _strict_work(self.resolution_work, "resolution Work")
        if type(self.source_type) is not ObjectType \
                or type(self.target_type) is not ObjectType:
            raise TypeError("bridge endpoints must use ObjectType")
        if type(self.classification) is not BridgeClass:
            raise TypeError("a bridge must have exactly one BridgeClass")
        _text_tuple(self.evidence_artifact_ids, "bridge evidence artifacts")
        _text_tuple(self.actual_map_ids, "bridge actual maps", allow_empty=True)
        if type(self.actual_map_routes) is not tuple or any(
            type(route) is not tuple or not route
            for route in self.actual_map_routes
        ):
            raise TypeError("bridge map routes must be a tuple of nonempty tuples")
        for route in self.actual_map_routes:
            _text_tuple(route, "bridge map route")
        flattened_routes = tuple(
            map_id for route in self.actual_map_routes for map_id in route
        )
        if flattened_routes != self.actual_map_ids:
            raise ValueError("bridge map routes must partition actual_map_ids in order")
        _text_tuple(self.imported_source_ids, "bridge source pins", allow_empty=True)
        _text_tuple(
            self.origin_work68_relation_ids,
            "Work-68 origin relations",
            allow_empty=True,
        )
        _text_tuple(
            self.missing_hypotheses,
            "missing hypotheses",
            allow_empty=True,
        )
        optional_text = (
            ("named conjecture", self.named_conjecture),
            ("bounded scope", self.bounded_scope),
            ("obstruction witness", self.obstruction_witness),
            ("mismatch reason", self.mismatch_reason),
        )
        for label, value in optional_text:
            if value is not None:
                _nonempty(value, label)

        finite = (
            self.classification
            is BridgeClass.FINITE_EVIDENCE_SUPPORTING_NAMED_CONJECTURE
        )
        conditional = (
            self.classification
            is BridgeClass.CONDITIONAL_BRIDGE_WITH_NAMED_MISSING_HYPOTHESIS
        )
        obstructed = (
            self.classification
            is BridgeClass.EXACT_OBSTRUCTION_OR_COUNTEREXAMPLE
        )
        rejected = (
            self.classification
            is BridgeClass.REJECTED_TYPE_OR_INDEX_MISMATCH
        )
        mapped = self.classification in {
            BridgeClass.PROVED_ISOMORPHISM_OR_EQUIVALENCE,
            BridgeClass.COMPUTED_EXPLICIT_MAP_WITH_INVARIANT,
        }
        if mapped and not self.actual_map_routes:
            raise ValueError("proved/computed bridge needs a witnessed map route")
        if finite != (self.named_conjecture is not None and self.bounded_scope is not None):
            raise ValueError("finite evidence alone needs a named conjecture and bound")
        if conditional != bool(self.missing_hypotheses):
            raise ValueError("conditional bridge alone needs named missing hypotheses")
        if obstructed != (self.obstruction_witness is not None):
            raise ValueError("obstruction class alone needs an exact witness")
        if rejected != (self.mismatch_reason is not None):
            raise ValueError("rejected class alone needs a type/index mismatch")
        if rejected and self.actual_map_ids:
            raise ValueError("a rejected endpoint bridge cannot cite an actual map")


@dataclass(frozen=True)
class TypedNode:
    identifier: str
    label: str
    object_type: ObjectType
    owning_work: int
    payload_contract_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        _nonempty(self.identifier, "node identifier")
        _nonempty(self.label, "node label")
        if type(self.object_type) is not ObjectType:
            raise TypeError("node type must be ObjectType")
        _strict_work(self.owning_work, "node Work")
        _text_tuple(self.payload_contract_ids, "node payload contracts")


@dataclass(frozen=True)
class ActualMap:
    identifier: str
    work: int
    source: str
    target: str
    kind: MapKind
    evidence: MapEvidence
    payload_contract_ids: tuple[str, ...]
    description: str
    invariant: str
    supports_equivalence: bool
    composable: bool = True

    def __post_init__(self) -> None:
        for field_name in (
            "identifier", "source", "target", "description", "invariant",
        ):
            _nonempty(getattr(self, field_name), field_name)
        _strict_work(self.work, "map Work")
        if type(self.kind) is not MapKind or type(self.evidence) is not MapEvidence:
            raise TypeError("actual maps need exact kind and evidence enums")
        _text_tuple(self.payload_contract_ids, "map payload contracts")
        if type(self.supports_equivalence) is not bool \
                or type(self.composable) is not bool:
            raise TypeError("map equivalence/composition flags must be Boolean")
        equivalence_kinds = {
            MapKind.BIJECTION,
            MapKind.GRAPH_ISOMORPHISM,
            MapKind.FACE_POSET_ISOMORPHISM,
            MapKind.FACE_POSET_ANTI_ISOMORPHISM,
            MapKind.COMBINATORIAL_FAN_EQUIVALENCE,
            MapKind.ALGEBRAIC_ISOMORPHISM,
            MapKind.POISSON_ISOMORPHISM,
        }
        if self.supports_equivalence and self.kind not in equivalence_kinds:
            raise ValueError("only an isomorphism/equivalence map may support equivalence")


@dataclass(frozen=True)
class ActualMapGraph:
    nodes: tuple[TypedNode, ...]
    maps: tuple[ActualMap, ...]

    def verifies(self, payload_contract_ids: Iterable[str]) -> bool:
        try:
            node_ids = tuple(item.identifier for item in self.nodes)
            map_ids = tuple(item.identifier for item in self.maps)
            payload_ids = set(payload_contract_ids)
            if len(node_ids) != len(set(node_ids)) \
                    or len(map_ids) != len(set(map_ids)):
                return False
            node_map = {item.identifier: item for item in self.nodes}
            signatures: dict[MapKind, set[tuple[ObjectType, ObjectType]]] = {
                MapKind.BIJECTION: {
                    (ObjectType.FINITE_SET, ObjectType.FINITE_SET),
                },
                MapKind.GRAPH_ISOMORPHISM: {
                    (ObjectType.GRAPH, ObjectType.GRAPH),
                },
                MapKind.FACE_POSET_ISOMORPHISM: {
                    (ObjectType.FACE_POSET, ObjectType.FACE_POSET),
                },
                MapKind.FACE_POSET_ANTI_ISOMORPHISM: {
                    (ObjectType.FACE_POSET, ObjectType.FACE_POSET),
                },
                MapKind.COMBINATORIAL_FAN_EQUIVALENCE: {
                    (ObjectType.FAN, ObjectType.FAN),
                },
                MapKind.INCLUSION: {
                    (ObjectType.FAN, ObjectType.FAN),
                    (ObjectType.PROOF_COMPLEX, ObjectType.PROOF_COMPLEX),
                },
                MapKind.LINEAR_MAP: {
                    (ObjectType.INTEGRAL_LATTICE, ObjectType.INTEGRAL_LATTICE),
                },
                MapKind.CHAIN_MAP: {
                    (ObjectType.CELLULAR_CHAIN_COMPLEX,
                     ObjectType.CELLULAR_CHAIN_COMPLEX),
                },
                MapKind.CELLULAR_INCLUSION: {
                    (ObjectType.FACE_POSET, ObjectType.FACE_POSET),
                    (ObjectType.PROOF_COMPLEX, ObjectType.PROOF_COMPLEX),
                    (ObjectType.CELLULAR_CHAIN_COMPLEX,
                     ObjectType.CELLULAR_CHAIN_COMPLEX),
                },
                MapKind.RATIONAL_MORPHISM: {
                    (ObjectType.MODULI_SPACE, ObjectType.MODULI_SPACE),
                },
                MapKind.ALGEBRAIC_ISOMORPHISM: {
                    (ObjectType.MODULI_SPACE, ObjectType.MODULI_SPACE),
                    (ObjectType.LOCAL_SYSTEM, ObjectType.LOCAL_SYSTEM),
                },
                MapKind.FUNCTOR: {
                    (ObjectType.FINITE_CATEGORY,
                     ObjectType.CELLULAR_CHAIN_COMPLEX),
                    (ObjectType.FINITE_CATEGORY, ObjectType.SCALAR_CATEGORY),
                },
                MapKind.SYNTACTIC_REDUCTION: {
                    (ObjectType.DECISION_PROBLEM, ObjectType.DECISION_PROBLEM),
                },
                MapKind.SEMILINEAR_MAP: {
                    (ObjectType.BRAIDED_PACKAGE, ObjectType.BRAIDED_PACKAGE),
                },
                MapKind.POISSON_ISOMORPHISM: {
                    (ObjectType.POISSON_TORUS, ObjectType.POISSON_TORUS),
                },
                MapKind.QUOTIENT_OR_FORGETFUL_MAP: {
                    (ObjectType.PROOF_COMPLEX, ObjectType.PROOF_COMPLEX),
                },
                MapKind.EXPLICIT_CONSTRUCTION: {
                    (ObjectType.ARITHMETIC_CIRCUIT, ObjectType.NEWTON_POLYTOPE),
                    (ObjectType.ARITHMETIC_CIRCUIT,
                     ObjectType.EXTENDED_FORMULATION),
                    (ObjectType.BRAIDED_PACKAGE, ObjectType.FINITE_SET),
                    (ObjectType.REPRESENTED_MATROID, ObjectType.IDEAL),
                    (ObjectType.IDEAL, ObjectType.RECIPROCAL_VARIETY),
                    (ObjectType.REPRESENTED_MATROID, ObjectType.FINITE_SET),
                    (ObjectType.IDEAL, ObjectType.POLYNOMIAL_MODULE),
                },
            }
            return all(
                item.source in node_map
                and item.target in node_map
                and set(node_map[item.source].payload_contract_ids) <= payload_ids
                and set(node_map[item.target].payload_contract_ids) <= payload_ids
                and set(item.payload_contract_ids) <= payload_ids
                and item.composable
                and (
                    node_map[item.source].object_type,
                    node_map[item.target].object_type,
                ) in signatures[item.kind]
                for item in self.maps
            )
        except Exception:
            return False


@dataclass(frozen=True)
class MapComposition:
    map_ids: tuple[str, ...]
    source: str
    target: str
    intermediate_nodes: tuple[str, ...]

    def __post_init__(self) -> None:
        _text_tuple(self.map_ids, "composition map IDs", unique=False)
        _nonempty(self.source, "composition source")
        _nonempty(self.target, "composition target")
        _text_tuple(
            self.intermediate_nodes,
            "composition intermediate nodes",
            allow_empty=True,
            unique=False,
        )


@dataclass(frozen=True)
class AnalogyEdge:
    identifier: str
    source: str
    source_type: ObjectType
    target: str
    target_type: ObjectType
    resemblance: str
    forbidden_promotion: str
    composable: bool = False

    def __post_init__(self) -> None:
        for field_name in (
            "identifier", "source", "target", "resemblance",
            "forbidden_promotion",
        ):
            _nonempty(getattr(self, field_name), field_name)
        if type(self.source_type) is not ObjectType \
                or type(self.target_type) is not ObjectType:
            raise TypeError("analogy endpoints must be typed")
        if type(self.composable) is not bool or self.composable:
            raise ValueError("analogy edges are never theorem-composable")


@dataclass(frozen=True)
class AnalogyGraph:
    edges: tuple[AnalogyEdge, ...]

    def verifies(self) -> bool:
        identifiers = tuple(item.identifier for item in self.edges)
        return (
            len(identifiers) == len(set(identifiers))
            and all(not item.composable for item in self.edges)
        )


@dataclass(frozen=True)
class ArtifactRecord:
    identifier: str
    path: str
    kind: ArtifactKind
    required_by_works: tuple[int, ...]

    def __post_init__(self) -> None:
        _nonempty(self.identifier, "artifact identifier")
        path = _nonempty(self.path, "artifact path")
        if Path(path).is_absolute() or ".." in Path(path).parts:
            raise ValueError("artifact paths must be workspace-relative and nonescaping")
        if type(self.kind) is not ArtifactKind:
            raise TypeError("artifact kind must be ArtifactKind")
        _work_tuple(self.required_by_works, "artifact Works")


@dataclass(frozen=True)
class StageRequirement:
    work: int
    title: str
    claim_id: str
    experiment_artifact_id: str
    log_artifact_id: str
    artifact_ids: tuple[str, ...]
    bridge_judgment_ids: tuple[str, ...]
    final_status_requirement: str

    def __post_init__(self) -> None:
        _strict_work(self.work)
        for field_name in (
            "title", "claim_id", "experiment_artifact_id",
            "log_artifact_id", "final_status_requirement",
        ):
            _nonempty(getattr(self, field_name), field_name)
        _text_tuple(self.artifact_ids, "stage artifacts")
        _text_tuple(
            self.bridge_judgment_ids,
            "stage bridge judgments",
            allow_empty=self.work == 68,
        )


@dataclass(frozen=True)
class ReviewRequirement:
    work: int
    principal_independent_check: str
    mandatory_adversarial_control: str
    read_only_until_findings: bool
    repair_then_replay: bool

    def __post_init__(self) -> None:
        _strict_work(self.work, "review Work")
        _nonempty(self.principal_independent_check, "principal review check")
        _nonempty(self.mandatory_adversarial_control, "adversarial control")
        if type(self.read_only_until_findings) is not bool \
                or type(self.repair_then_replay) is not bool:
            raise TypeError("review protocol flags must be Boolean")


@dataclass(frozen=True)
class PayloadAssertion:
    path: str
    kind: PayloadAssertionKind
    expected: object = None

    def __post_init__(self) -> None:
        if type(self.path) is not str:
            raise TypeError("payload assertion path must be text")
        if type(self.kind) is not PayloadAssertionKind:
            raise TypeError("payload assertion kind must be exact")
        if self.kind is PayloadAssertionKind.TRUE and self.expected is not None:
            raise ValueError("a TRUE assertion has no expected payload")


@dataclass(frozen=True)
class PayloadContract:
    identifier: str
    work: int
    module: str
    builder: str
    assertions: tuple[PayloadAssertion, ...]
    validates_bridge_ids: tuple[str, ...]
    stability: PayloadStability
    deferred_reason: str | None = None

    def __post_init__(self) -> None:
        for field_name in ("identifier", "module", "builder"):
            _nonempty(getattr(self, field_name), field_name)
        _strict_work(self.work, "payload Work")
        if type(self.assertions) is not tuple or not self.assertions \
                or any(not isinstance(item, PayloadAssertion)
                       for item in self.assertions):
            raise TypeError("payload assertions must be a nonempty exact tuple")
        _text_tuple(self.validates_bridge_ids, "payload bridge IDs")
        if type(self.stability) is not PayloadStability:
            raise TypeError("payload stability must be exact")
        if self.stability is PayloadStability.REPLAYABLE:
            if self.deferred_reason is not None:
                raise ValueError("a replayable payload cannot carry a deferral")
        else:
            _nonempty(self.deferred_reason, "payload deferral reason")


@dataclass(frozen=True)
class PayloadReplayResult:
    contract_id: str
    work: int
    replayed: bool
    passed: bool
    detail: str

    def __post_init__(self) -> None:
        _nonempty(self.contract_id, "replay contract ID")
        _strict_work(self.work, "replay Work")
        if type(self.replayed) is not bool or type(self.passed) is not bool:
            raise TypeError("replay flags must be Boolean")
        _nonempty(self.detail, "replay detail")


@dataclass(frozen=True)
class PayloadAudit:
    results: tuple[PayloadReplayResult, ...]

    def __post_init__(self) -> None:
        if type(self.results) is not tuple or any(
            not isinstance(item, PayloadReplayResult) for item in self.results
        ):
            raise TypeError("payload audit results must be an exact tuple")

    @property
    def valid(self) -> bool:
        return all((not item.replayed) or item.passed for item in self.results)

    @property
    def replayed_count(self) -> int:
        return sum(item.replayed for item in self.results)

    @property
    def skipped_contract_ids(self) -> tuple[str, ...]:
        return tuple(item.contract_id for item in self.results if not item.replayed)


@dataclass(frozen=True)
class ArtifactAudit:
    checked_paths: tuple[str, ...]
    missing_paths: tuple[str, ...]

    def __post_init__(self) -> None:
        _text_tuple(self.checked_paths, "checked artifact paths", allow_empty=True)
        _text_tuple(self.missing_paths, "missing artifact paths", allow_empty=True)
        if not set(self.missing_paths) <= set(self.checked_paths):
            raise ValueError("missing artifacts must be among checked paths")

    @property
    def valid(self) -> bool:
        return not self.missing_paths


@dataclass(frozen=True)
class PostDetourReturnScope:
    campaign_name: str
    primary_object: str
    move_family: str
    evaluator: str
    unresolved_implication: str
    intermediate_size_policy: str
    ordered_priorities: tuple[str, ...]
    diagnostic_inputs: tuple[str, ...]
    central_nonclaim: str
    no_further_transversal_detour_before_return: bool

    def __post_init__(self) -> None:
        for field_name in (
            "campaign_name", "primary_object", "move_family", "evaluator",
            "unresolved_implication", "intermediate_size_policy",
            "central_nonclaim",
        ):
            _nonempty(getattr(self, field_name), field_name)
        _text_tuple(self.ordered_priorities, "return priorities")
        _text_tuple(self.diagnostic_inputs, "return diagnostics")
        if type(self.no_further_transversal_detour_before_return) is not bool:
            raise TypeError("return-scope detour flag must be Boolean")


@dataclass(frozen=True)
class IndependentReviewAttestation:
    """Repository-recorded state written only after independent sign-off."""

    status: IndependentReviewStatus
    reviewed_works: tuple[int, ...]
    reviewer: str | None
    attested_structural_digest: str | None
    attestation: str | None

    def __post_init__(self) -> None:
        if type(self.status) is not IndependentReviewStatus:
            raise TypeError("independent review status must be exact")
        _work_tuple(
            self.reviewed_works,
            "independently reviewed Works",
            allow_empty=True,
        )
        optional = (
            ("independent reviewer", self.reviewer),
            ("attested structural digest", self.attested_structural_digest),
            ("independent review attestation", self.attestation),
        )
        for label, value in optional:
            if value is not None:
                _nonempty(value, label)
        if self.status is IndependentReviewStatus.PENDING:
            if self.reviewed_works or any(value is not None for _, value in optional):
                raise ValueError("pending independent review must remain empty")
            return
        if self.reviewed_works != DETOUR_WORKS:
            raise ValueError("signed review must cover every Work from 68 through 78")
        if self.reviewer is None or self.attestation is None \
                or self.attested_structural_digest is None:
            raise ValueError("signed review needs reviewer, digest, and attestation")
        digest = self.attested_structural_digest
        if len(digest) != 64 or any(
            character not in "0123456789abcdef" for character in digest
        ):
            raise ValueError("attested structural digest must be lowercase SHA-256")


# Repository-recorded independent sign-off.  No builder argument can override
# this literal, and the attested digest must match the canonical structure.
RECORDED_INDEPENDENT_REVIEW = IndependentReviewAttestation(
    IndependentReviewStatus.SIGNED_OFF,
    DETOUR_WORKS,
    "independent subagent /root/review_work78",
    "798519487f4f26f3a10458781c78d6b69f7aa5d260eaf086e60a0d113ec15fb0",
    "Independent read-only audit and full exp93 replay passed 109/109 with "
    "all 24 clean-cache child gates, ledger/coverage/theory parity, and all "
    "eight negative-forgery attacks.",
)


def recorded_independent_review() -> IndependentReviewAttestation:
    """Return the sole repository-recorded Work-78 review attestation."""

    return RECORDED_INDEPENDENT_REVIEW


@dataclass(frozen=True)
class DetourCapstone:
    classifications: tuple[BridgeJudgment, ...]
    actual_maps: ActualMapGraph
    analogies: AnalogyGraph
    artifacts: tuple[ArtifactRecord, ...]
    stages: tuple[StageRequirement, ...]
    reviews: tuple[ReviewRequirement, ...]
    payload_contracts: tuple[PayloadContract, ...]
    return_scope: PostDetourReturnScope
    independent_review: IndependentReviewAttestation
    implementation_ready: bool
    campaign_complete: bool
    structural_digest: str

    def __post_init__(self) -> None:
        if type(self.independent_review) is not IndependentReviewAttestation:
            raise TypeError("capstone needs an exact independent-review record")
        if type(self.implementation_ready) is not bool \
                or type(self.campaign_complete) is not bool:
            raise TypeError("capstone status flags must be Boolean")
        _nonempty(self.structural_digest, "capstone structural digest")

    @property
    def reviewed_works(self) -> tuple[int, ...]:
        return self.independent_review.reviewed_works

    def verifies(self) -> bool:
        return verify_detour_capstone(self)


def _artifact(
    identifier: str,
    path: str,
    kind: ArtifactKind,
    *works: int,
) -> ArtifactRecord:
    return ArtifactRecord(identifier, path, kind, tuple(sorted(works)))


def artifact_manifest() -> tuple[ArtifactRecord, ...]:
    """Return every required Work-68--78 artifact exactly once."""

    return (
        _artifact("spec.detour1", "detour-1.md", ArtifactKind.SPECIFICATION, 68, 78),
        _artifact("module.w68", "apoly/detour_dictionary.py", ArtifactKind.MODULE, 68),
        _artifact("experiment.w68", "experiments/exp83_detour_contracts.py", ArtifactKind.EXPERIMENT, 68),
        _artifact("log.w68", "work-68.md", ArtifactKind.WORK_LOG, 68),
        _artifact("coverage.detour1", "detour-1-coverage.md", ArtifactKind.COVERAGE, 68, 78),
        _artifact("ledger.theorems", "theorem-ledger.json", ArtifactKind.LEDGER, 68, 78),
        _artifact("module.w69", "apoly/associahedral_gap.py", ArtifactKind.MODULE, 69),
        _artifact("experiment.w69", "experiments/exp84_associahedral_gap.py", ArtifactKind.EXPERIMENT, 69),
        _artifact("formal.w69", "env-lean/EnvLean/AssociahedralGap.lean", ArtifactKind.FORMALIZATION, 69),
        _artifact("log.w69", "work-69.md", ArtifactKind.WORK_LOG, 69),
        _artifact("module.w70", "apoly/polygon_gap.py", ArtifactKind.MODULE, 70),
        _artifact("experiment.w70", "experiments/exp85_polygon_gap.py", ArtifactKind.EXPERIMENT, 70),
        _artifact("log.w70", "work-70.md", ArtifactKind.WORK_LOG, 70),
        _artifact("module.w71", "apoly/cluster_moduli_bridge.py", ArtifactKind.MODULE, 71),
        _artifact("experiment.w71", "experiments/exp86_cluster_moduli.py", ArtifactKind.EXPERIMENT, 71),
        _artifact("log.w71", "work-71.md", ArtifactKind.WORK_LOG, 71),
        _artifact("module.w72", "apoly/coherence_modulo.py", ArtifactKind.MODULE, 72),
        _artifact("experiment.w72", "experiments/exp87_coherence_modulo.py", ArtifactKind.EXPERIMENT, 72),
        _artifact("formal.w72", "env-lean/EnvLean/ACCompletion.lean", ArtifactKind.FORMALIZATION, 72),
        _artifact("log.w72", "work-72.md", ArtifactKind.WORK_LOG, 72),
        _artifact("module.w73.topology", "apoly/cellular_topology.py", ArtifactKind.MODULE, 73),
        _artifact("module.w73.functor", "apoly/rewrite_functoriality.py", ArtifactKind.MODULE, 73),
        _artifact("experiment.w73", "experiments/exp88_cellular_fi.py", ArtifactKind.EXPERIMENT, 73),
        _artifact("log.w73", "work-73.md", ArtifactKind.WORK_LOG, 73),
        _artifact("module.w74", "apoly/circuit_polyhedra.py", ArtifactKind.MODULE, 74),
        _artifact("experiment.w74", "experiments/exp89_sharing_ef_pit.py", ArtifactKind.EXPERIMENT, 74),
        _artifact("log.w74", "work-74.md", ArtifactKind.WORK_LOG, 74),
        _artifact("module.w75.fibers", "apoly/phi_fiber_types.py", ArtifactKind.MODULE, 75),
        _artifact("module.w75.boundary", "apoly/boundary_moduli.py", ArtifactKind.MODULE, 75),
        _artifact("experiment.w75", "experiments/exp90_phi_fibers.py", ArtifactKind.EXPERIMENT, 75),
        _artifact("log.w75", "work-75.md", ArtifactKind.WORK_LOG, 75),
        _artifact("module.w76", "apoly/rank2_bridge.py", ArtifactKind.MODULE, 76),
        _artifact("experiment.w76", "experiments/exp91_rank2_bridge.py", ArtifactKind.EXPERIMENT, 76),
        _artifact("log.w76", "work-76.md", ArtifactKind.WORK_LOG, 76),
        _artifact("module.w77", "apoly/matroid_hodge_bridge.py", ArtifactKind.MODULE, 77),
        _artifact("experiment.w77", "experiments/exp92_matroid_hodge.py", ArtifactKind.EXPERIMENT, 77),
        _artifact("log.w77", "work-77.md", ArtifactKind.WORK_LOG, 77),
        _artifact("module.w78", "apoly/detour_capstone.py", ArtifactKind.MODULE, 78),
        _artifact("experiment.w78", "experiments/exp93_detour_capstone.py", ArtifactKind.EXPERIMENT, 78),
        _artifact("log.w78", "work-78.md", ArtifactKind.WORK_LOG, 78),
        _artifact("theory.return", "theory-1.md", ArtifactKind.THEORY, 78),
    )


def _payload_assertion(
    path: str,
    kind: PayloadAssertionKind,
    expected: object = None,
) -> PayloadAssertion:
    return PayloadAssertion(path, kind, expected)


def payload_contract_manifest() -> tuple[PayloadContract, ...]:
    """Stable payload adapters plus explicit argument/recursion boundaries."""

    eq = PayloadAssertionKind.EQUALS
    true = PayloadAssertionKind.TRUE
    return (
        PayloadContract(
            "payload.w68.dictionary", 68, "apoly.detour_dictionary",
            "audit_dictionary", (_payload_assertion("verify", true),),
            (
                "w68.triangulations-gkz-vertices",
                "w68.flips-gkz-one-skeleton",
                "w68.cluster-polar-duality",
                "w68.flip-exchange",
                "w68.positive-secondary-combinatorics",
                "w68.positive-grobner-inclusion",
                "w68.full-tropical-grobner-inclusion",
                "w68.positive-full-tropical-inclusion",
                "w68.positive-versus-full-tropical",
                "w68.chamber-associahedron",
                "w68.chamber-versus-whole",
                "w68.kapranov-index-six",
                "w68.work65-cross-ratio",
                "w68.m04-versus-surface-x",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w69.gap", 69, "apoly.associahedral_gap",
            "build_associahedral_gap",
            (
                _payload_assertion("face_to_cycles.smith.profile.rank", eq, 8),
                _payload_assertion("cycles_to_raw.smith.profile.rank", eq, 8),
                _payload_assertion("cycles_to_six.smith.profile.rank", eq, 3),
                _payload_assertion("cycles_to_minimal.smith.profile.rank", eq, 0),
                _payload_assertion("cycles_to_minimal.smith.profile.kernel_rank", eq, 8),
                _payload_assertion("cycles_to_minimal.smith.profile.cokernel_free_rank", eq, 1),
            ),
            (
                "w69.face-cycle-lattice", "w69.cycle-raw-syzygy",
                "w69.cycle-six-syzygy", "w69.cycle-minimal-koszul",
                "w69.full-chain-comparisons", "w69.plucker-resolution-identification",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w70.panel", 70, "apoly.polygon_gap", "build_bounded_panel",
            (_payload_assertion("", PayloadAssertionKind.LENGTH_EQUALS, 9),),
            (
                "w70.bounded-polygon-gap", "w70.chosen-ear-embeddings",
                "w70.choice-free-adjacent-map", "w70.rooted-compression-invariance",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w71.bridge", 71, "apoly.cluster_moduli_bridge",
            "work71_bridge_certificate", (_payload_assertion("verifies", true),),
            (
                "w71.triangulation-cluster-tree", "w71.positive-full-tropical",
                "w71.chamber-associahedron", "w71.retain-four-morphisms",
                "w71.work55-cross-ratio-factorization",
                "w71.chamber-global-monodromy", "w71.full-pullback-intertwiner",
                "w71.full-grobner-associahedron",
                "w68.forget-six-four-open", "w68.forget-six-four-compact",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w72.coherence", 72, "apoly.coherence_modulo",
            "build_coherence_modulo_data",
            (
                _payload_assertion("current_homology.h1_rank", eq, 1),
                _payload_assertion("repaired_homology.h1_rank", eq, 0),
                _payload_assertion("ground_repair.unrestricted", eq, False),
            ),
            (
                "w72.selected-square-class", "w72.primitive-cell-repair",
                "w72.ground-coherence", "w72.ground-unrestricted-ac",
                "w72.unrestricted-coherent-completion",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w73.topology-functor", 73, "apoly.rewrite_functoriality",
            "build_rewrite_functoriality_campaign",
            (_payload_assertion("verifies", true),),
            (
                "w73.regular-cell-ball", "w73.bound-poset-functor",
                "w73.naive-occurrence-transposition", "w73.fi-module",
            ),
            PayloadStability.PATH_CONTRACT_ONLY,
            "the stable builder requires the Work-50 NaturalThreeTower argument",
        ),
        PayloadContract(
            "payload.w74.sharing", 74, "apoly.circuit_polyhedra",
            "fanout_sharing_control", (_payload_assertion("verify", true),),
            (
                "w74.positive-circuit-newton", "w74.circuit-unrolled-ef",
                "w74.general-shared-lift", "w74.circuit-size-extension-complexity",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w74.connectivity", 74, "apoly.circuit_polyhedra",
            "connectivity_reduction_contract", (_payload_assertion("verify", true),),
            (
                "w74.pit-scalar-kernel", "w74.scalar-kernel-geometric-connectivity",
                "w74.circuit-geometry-encoding",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w75.fibers", 75, "apoly.boundary_moduli",
            "build_cross_fiber_comparison", (_payload_assertion("verifies", true),),
            (
                "w75.typed-scalar-forgetting", "w75.common-source-fiber-equivalence",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w75.spatial", 75, "apoly.phi_fiber_types",
            "build_spatial_refinement_screen",
            (_payload_assertion("verifies", true),),
            ("w75.chain-data-spatial-refinement", "w75.framed-phi-spectrum"),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w75.boundary", 75, "apoly.boundary_moduli",
            "build_boundary_moduli_certificate",
            (_payload_assertion("verifies", true),),
            ("w75.weighted-boundary-moduli", "w75.negative-root-category"),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w76.bridge", 76, "apoly.rank2_bridge",
            "build_rank2_bridge_certificate", (_payload_assertion("verifies", true),),
            (
                "w76.legendre-work65", "w76.primary-package-screen",
                "w76.fibonacci-yang-lee-semilinear", "w76.fibonacci-yang-lee-linear",
                "w76.kz-ek-sv", "w76.relative-hh2-box", "w76.nonzero-hh3",
                "w76.log-poisson-cluster-chart", "w76.work65-surface-x",
                "w68.work65-rank-two-fiber",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w77.panel", 77, "apoly.matroid_hodge_bridge",
            "build_matroid_hodge_panel", (_payload_assertion("verifies", true),),
            (
                "w77.circuit-reciprocal-closure", "w77.same-matroid-abstract-data",
                "w77.coefficient-independent-embedding", "w77.chow-hodge-controls",
                "w77.complete-minimal-resolution", "w77.rigidity-koszul",
            ),
            PayloadStability.REPLAYABLE,
        ),
        PayloadContract(
            "payload.w78.capstone", 78, "apoly.detour_capstone",
            "build_detour_capstone", (_payload_assertion("implementation_ready", eq, True),),
            ("w78.global-geometric-kernel-return",),
            PayloadStability.PATH_CONTRACT_ONLY,
            "self-replay is performed directly by exp93 to avoid recursive payload audit",
        ),
    )


def _node(
    identifier: str,
    label: str,
    object_type: ObjectType,
    work: int,
    *payload_ids: str,
) -> TypedNode:
    return TypedNode(identifier, label, object_type, work, tuple(payload_ids))


def _map(
    identifier: str,
    work: int,
    source: str,
    target: str,
    kind: MapKind,
    evidence: MapEvidence,
    payload_id: str,
    description: str,
    invariant: str,
    *,
    equivalence: bool = False,
) -> ActualMap:
    return ActualMap(
        identifier,
        work,
        source,
        target,
        kind,
        evidence,
        (payload_id,),
        description,
        invariant,
        equivalence,
    )


def actual_map_graph() -> ActualMapGraph:
    """Return the theorem-composable graph of constructed/imported maps.

    Nodes used only by failed comparisons are deliberately absent.  Such
    comparisons live in :func:`classification_manifest` and
    :func:`analogy_graph`, not in this graph.
    """

    n = _node
    nodes = (
        n("hex-triangulations", "labelled hexagon triangulations", ObjectType.FINITE_SET, 68, "payload.w68.dictionary"),
        n("gkz-vertices", "vertices of the Work-55 GKZ associahedron", ObjectType.FINITE_SET, 68, "payload.w68.dictionary"),
        n("hex-flip-graph", "labelled hexagon flip graph", ObjectType.GRAPH, 68, "payload.w68.dictionary"),
        n("gkz-one-skeleton", "GKZ associahedron one-skeleton", ObjectType.GRAPH, 68, "payload.w68.dictionary"),
        n("cluster-face-poset", "type-A3 cluster face poset", ObjectType.FACE_POSET, 68, "payload.w68.dictionary"),
        n("gkz-boundary-poset", "GKZ boundary face poset", ObjectType.FACE_POSET, 68, "payload.w68.dictionary"),
        n("a3-exchange-graph", "type-A3 exchange graph", ObjectType.GRAPH, 68, "payload.w68.dictionary"),
        n("positive-trop-fan", "reduced positive tropical Gr(2,6) fan", ObjectType.FAN, 68, "payload.w68.dictionary", "payload.w71.bridge"),
        n("secondary-fan", "Work-55 secondary normal fan", ObjectType.FAN, 68, "payload.w68.dictionary"),
        n("full-trop-fan", "reduced full tropical Gr(2,6) fan", ObjectType.FAN, 68, "payload.w68.dictionary", "payload.w71.bridge"),
        n("plucker-grobner-fan", "full Pluecker Groebner fan", ObjectType.FAN, 68, "payload.w68.dictionary"),
        n("mbar06-chamber-poset", "one real Mbar(0,6) chamber face poset", ObjectType.FACE_POSET, 68, "payload.w68.dictionary", "payload.w71.bridge"),
        n("gkz-face-poset", "GKZ associahedron face poset", ObjectType.FACE_POSET, 68, "payload.w68.dictionary"),
        n("chow-gr26", "Kapranov Chow quotient Gr(2,6)//H", ObjectType.MODULI_SPACE, 68, "payload.w68.dictionary"),
        n("mbar06", "complex Mbar(0,6)", ObjectType.MODULI_SPACE, 68, "payload.w68.dictionary", "payload.w71.bridge"),
        n("work65-u24-quotient", "Work-65 represented U(2,4)/PGL2 quotient", ObjectType.MODULI_SPACE, 68, "payload.w68.dictionary"),
        n("m04", "complex M(0,4)", ObjectType.MODULI_SPACE, 68, "payload.w68.dictionary", "payload.w71.bridge", "payload.w76.bridge"),
        n("m06", "complex M(0,6)", ObjectType.MODULI_SPACE, 71, "payload.w71.bridge"),
        n("mbar04", "complex Mbar(0,4)", ObjectType.MODULI_SPACE, 71, "payload.w71.bridge"),
        n("legendre-h1", "Work-65 Legendre rank-two local system", ObjectType.LOCAL_SYSTEM, 76, "payload.w76.bridge"),
        n("hypergeometric-h1", "rank-two hypergeometric local system over M(0,4)", ObjectType.LOCAL_SYSTEM, 76, "payload.w76.bridge"),
        n("assoc-facets", "oriented associahedron facets", ObjectType.INTEGRAL_LATTICE, 69, "payload.w69.gap"),
        n("assoc-cycles", "integral cellular two-cycle lattice", ObjectType.INTEGRAL_LATTICE, 69, "payload.w69.gap"),
        n("raw-syzygies", "raw constant-relation syzygies", ObjectType.INTEGRAL_LATTICE, 69, "payload.w69.gap"),
        n("six-syzygies", "six-generator relation syzygies", ObjectType.INTEGRAL_LATTICE, 69, "payload.w69.gap"),
        n("minimal-koszul", "integral coordinate lattice underlying the minimal R-syzygy", ObjectType.INTEGRAL_LATTICE, 69, "payload.w69.gap"),
        n("assoc-cellular-chain", "associahedron cellular chain complex", ObjectType.CELLULAR_CHAIN_COMPLEX, 69, "payload.w69.gap"),
        n("raw-affine-chain", "raw affine comparison complex", ObjectType.CELLULAR_CHAIN_COMPLEX, 69, "payload.w69.gap"),
        n("six-affine-chain", "six-relation affine comparison complex", ObjectType.CELLULAR_CHAIN_COMPLEX, 69, "payload.w69.gap"),
        n("minimal-affine-chain", "minimal affine comparison complex", ObjectType.CELLULAR_CHAIN_COMPLEX, 69, "payload.w69.gap"),
        n("polygon5-panel", "chosen rooted pentagon face poset", ObjectType.FACE_POSET, 70, "payload.w70.panel"),
        n("polygon6-panel", "chosen rooted hexagon face poset", ObjectType.FACE_POSET, 70, "payload.w70.panel"),
        n("polygon7-panel", "chosen rooted heptagon face poset", ObjectType.FACE_POSET, 70, "payload.w70.panel"),
        n("cluster-seeds", "fourteen type-A3 cluster seeds", ObjectType.FINITE_SET, 71, "payload.w71.bridge"),
        n("planar-tree-cones", "fourteen cyclic planar tree cones", ObjectType.FINITE_SET, 71, "payload.w71.bridge"),
        n("raw-proof-complex", "selected raw proof-path complex", ObjectType.PROOF_COMPLEX, 72, "payload.w72.coherence"),
        n("square-repaired-complex", "proof complex with the missing square attached", ObjectType.PROOF_COMPLEX, 72, "payload.w72.coherence"),
        n("ground-coherent-quotient", "selected ground coherent quotient", ObjectType.PROOF_COMPLEX, 72, "payload.w72.coherence"),
        n("finite-bound-poset", "three-object coordinatewise bound poset", ObjectType.FINITE_CATEGORY, 73, "payload.w73.topology-functor"),
        n("work50-chain-tower", "Work-50 cellular chain-complex tower", ObjectType.CELLULAR_CHAIN_COMPLEX, 73, "payload.w73.topology-functor"),
        n("positive-circuits", "strictly positive arithmetic circuits", ObjectType.ARITHMETIC_CIRCUIT, 74, "payload.w74.sharing"),
        n("newton-polytopes", "Newton polytopes with exact support", ObjectType.NEWTON_POLYTOPE, 74, "payload.w74.sharing"),
        n("unrolled-circuits", "unrolled arithmetic formulas", ObjectType.ARITHMETIC_CIRCUIT, 74, "payload.w74.sharing"),
        n("newton-efs", "literal Newton extended formulations", ObjectType.EXTENDED_FORMULATION, 74, "payload.w74.sharing"),
        n("pit", "polynomial identity testing instances", ObjectType.DECISION_PROBLEM, 74, "payload.w74.connectivity"),
        n("scalar-kernel", "typed scalar-kernel equality instances", ObjectType.DECISION_PROBLEM, 74, "payload.w74.connectivity"),
        n("work59-m0-groupoid", "finite Work-59 zero-defect thin groupoid M0", ObjectType.FINITE_CATEGORY, 75, "payload.w75.fibers"),
        n("work65-loop-groupoid", "Work-65 based presented realization loop groupoid", ObjectType.FINITE_CATEGORY, 75, "payload.w75.fibers"),
        n("weighted-boundary-groupoid", "selected weighted-boundary-record identity subgroupoid", ObjectType.FINITE_CATEGORY, 75, "payload.w75.boundary"),
        n("typed-scalar-category", "typed discrete scalar category", ObjectType.SCALAR_CATEGORY, 75, "payload.w75.fibers", "payload.w75.boundary"),
        n("fibonacci-package", "fixed Fibonacci braided package", ObjectType.BRAIDED_PACKAGE, 76, "payload.w76.bridge"),
        n("yang-lee-package", "fixed Yang--Lee braided package", ObjectType.BRAIDED_PACKAGE, 76, "payload.w76.bridge"),
        n("four-package-panel-member", "a fixed rank-two braided package in the four-package panel", ObjectType.BRAIDED_PACKAGE, 76, "payload.w76.bridge"),
        n("package-record", "rank-two exact invariant record", ObjectType.FINITE_SET, 76, "payload.w76.bridge"),
        n("cluster-seed-torus", "abstract rank-two cluster seed torus (U,V)", ObjectType.POISSON_TORUS, 76, "payload.w76.bridge"),
        n("quantum-laurent-torus", "quantum-plane Laurent torus (x,y)", ObjectType.POISSON_TORUS, 76, "payload.w76.bridge"),
        n("represented-matroid", "exact represented matroid", ObjectType.REPRESENTED_MATROID, 77, "payload.w77.panel"),
        n("circuit-ideal", "circuit-polynomial ideal", ObjectType.IDEAL, 77, "payload.w77.panel"),
        n("reciprocal-closure", "saturated reciprocal-plane closure", ObjectType.RECIPROCAL_VARIETY, 77, "payload.w77.panel"),
        n("matroid-chow-data", "rank-two Chow/Hodge control data", ObjectType.FINITE_SET, 77, "payload.w77.panel"),
        n("minimal-resolution", "complete minimal graded resolution", ObjectType.POLYNOMIAL_MODULE, 77, "payload.w77.panel"),
    )

    p = MapEvidence.PROJECT_CONSTRUCTION
    i = MapEvidence.IMPORTED_THEOREM_WITH_TYPED_ENDPOINTS
    c = MapEvidence.COMPOSITE_IMPORTED_AND_PROJECT
    maps = (
        _map("map.w68.triangulations-gkz", 68, "hex-triangulations", "gkz-vertices", MapKind.BIJECTION, p, "payload.w68.dictionary", "GKZ vertex indexing by triangulations", "cardinality 14 and exact GKZ labels", equivalence=True),
        _map("map.w68.flips-gkz", 68, "hex-flip-graph", "gkz-one-skeleton", MapKind.GRAPH_ISOMORPHISM, p, "payload.w68.dictionary", "flip-to-polytope-edge graph map", "14 vertices and 21 labelled edges", equivalence=True),
        _map("map.w68.cluster-polar", 68, "cluster-face-poset", "gkz-boundary-poset", MapKind.FACE_POSET_ANTI_ISOMORPHISM, c, "payload.w68.dictionary", "polar face correspondence", "rank reversal and incidence", equivalence=True),
        _map("map.w68.flip-exchange", 68, "hex-flip-graph", "a3-exchange-graph", MapKind.GRAPH_ISOMORPHISM, i, "payload.w68.dictionary", "polygon flip equals cluster mutation", "labelled adjacency", equivalence=True),
        _map("map.w68.positive-secondary", 68, "positive-trop-fan", "secondary-fan", MapKind.COMBINATORIAL_FAN_EQUIVALENCE, c, "payload.w68.dictionary", "type-A3 combinatorial fan correspondence", "face incidence only, not coordinates", equivalence=True),
        _map("map.w68.positive-grobner", 68, "positive-trop-fan", "plucker-grobner-fan", MapKind.INCLUSION, i, "payload.w68.dictionary", "positive tropical subfan inclusion", "initial-ideal fan containment"),
        _map("map.w68.full-grobner", 68, "full-trop-fan", "plucker-grobner-fan", MapKind.INCLUSION, i, "payload.w68.dictionary", "full tropical subfan inclusion", "tropical initial ideals"),
        _map("map.w68.positive-full", 68, "positive-trop-fan", "full-trop-fan", MapKind.INCLUSION, i, "payload.w68.dictionary", "positive-to-full tropical inclusion", "14 planar cones inside 105 tree cones"),
        _map("map.w68.chamber-associahedron", 68, "mbar06-chamber-poset", "gkz-face-poset", MapKind.FACE_POSET_ISOMORPHISM, c, "payload.w68.dictionary", "one chamber's associahedral face map", "face ranks (14,21,9)", equivalence=True),
        _map("map.w68.kapranov", 68, "chow-gr26", "mbar06", MapKind.ALGEBRAIC_ISOMORPHISM, i, "payload.w68.dictionary", "Kapranov index-six isomorphism", "same marking index n=6", equivalence=True),
        _map("map.w68.cross-ratio", 68, "work65-u24-quotient", "m04", MapKind.ALGEBRAIC_ISOMORPHISM, p, "payload.w68.dictionary", "Work-65 cross-ratio open isomorphism", "boundary values 0,1,infinity excluded", equivalence=True),
        _map("map.w71.forget-open", 71, "m06", "m04", MapKind.RATIONAL_MORPHISM, p, "payload.w71.bridge", "retain-four open forgetful morphism", "all fifteen four-subsets and cross-ratio normalization"),
        _map("map.w71.forget-compact", 71, "mbar06", "mbar04", MapKind.RATIONAL_MORPHISM, c, "payload.w71.bridge", "stable compactified retain-four morphism", "boundary values retained"),
        _map("map.w76.legendre-intertwiner", 76, "legendre-h1", "hypergeometric-h1", MapKind.ALGEBRAIC_ISOMORPHISM, p, "payload.w76.bridge", "integral conjugacy/intertwiner of rank-two monodromy", "Picard--Fuchs equation and two generator matrices", equivalence=True),
        _map("map.w69.face-cycle", 69, "assoc-facets", "assoc-cycles", MapKind.LINEAR_MAP, p, "payload.w69.gap", "oriented face-to-cycle boundary map", "Smith rank 8 and saturated image"),
        _map("map.w69.cycle-raw", 69, "assoc-cycles", "raw-syzygies", MapKind.LINEAR_MAP, p, "payload.w69.gap", "cycle-to-raw constant syzygy map", "Smith rank 8 and zero cokernel torsion"),
        _map("map.w69.cycle-six", 69, "assoc-cycles", "six-syzygies", MapKind.LINEAR_MAP, p, "payload.w69.gap", "cycle-to-six-relation syzygy map", "Smith rank 3"),
        _map("map.w69.cycle-minimal", 69, "assoc-cycles", "minimal-koszul", MapKind.LINEAR_MAP, p, "payload.w69.gap", "cycle-to-minimal Koszul comparison", "exact zero map"),
        _map("map.w69.chain-raw", 69, "assoc-cellular-chain", "raw-affine-chain", MapKind.CHAIN_MAP, p, "payload.w69.gap", "degreewise raw affine comparison", "commutes with every differential"),
        _map("map.w69.chain-six", 69, "assoc-cellular-chain", "six-affine-chain", MapKind.CHAIN_MAP, p, "payload.w69.gap", "degreewise six-relation comparison", "commutes with every differential"),
        _map("map.w69.chain-minimal", 69, "assoc-cellular-chain", "minimal-affine-chain", MapKind.CHAIN_MAP, p, "payload.w69.gap", "degreewise minimal comparison", "commutes with every differential and vanishes in the tested direction"),
        _map("map.w70.ear-5-6", 70, "polygon5-panel", "polygon6-panel", MapKind.CELLULAR_INCLUSION, p, "payload.w70.panel", "chosen-ear facet embedding from n=5 to n=6", "triangulation labels and incidence"),
        _map("map.w70.ear-6-7", 70, "polygon6-panel", "polygon7-panel", MapKind.CELLULAR_INCLUSION, p, "payload.w70.panel", "chosen-ear facet embedding from n=6 to n=7", "triangulation labels and incidence"),
        _map("map.w71.triangulation-cluster", 71, "hex-triangulations", "cluster-seeds", MapKind.BIJECTION, p, "payload.w71.bridge", "triangulation-to-cluster-seed dictionary", "nine mutable diagonals and fourteen clusters", equivalence=True),
        _map("map.w71.cluster-tree", 71, "cluster-seeds", "planar-tree-cones", MapKind.BIJECTION, p, "payload.w71.bridge", "cluster-to-planar-tree-cone dictionary", "fourteen cyclic planar cones", equivalence=True),
        _map("map.w72.attach-square", 72, "raw-proof-complex", "square-repaired-complex", MapKind.CELLULAR_INCLUSION, p, "payload.w72.coherence", "attach the selected missing square", "boundary is the primitive selected H1 class"),
        _map("map.w72.ground-quotient", 72, "square-repaired-complex", "ground-coherent-quotient", MapKind.QUOTIENT_OR_FORGETFUL_MAP, p, "payload.w72.coherence", "selected ground presentation quotient", "H1 changes from rank one to zero"),
        _map("map.w73.bound-chain-functor", 73, "finite-bound-poset", "work50-chain-tower", MapKind.FUNCTOR, p, "payload.w73.topology-functor", "functor from B0=(4,3), B1=(5,3), B2=(5,4) to cellular chain complexes", "F0 through F3 commute with boundaries, preserve identities, and satisfy all ten composition laws"),
        _map("map.w74.circuit-newton", 74, "positive-circuits", "newton-polytopes", MapKind.EXPLICIT_CONSTRUCTION, p, "payload.w74.sharing", "cancellation-free Newton construction", "support, Minkowski sum, and convex-hull recursion"),
        _map("map.w74.unrolled-ef", 74, "unrolled-circuits", "newton-efs", MapKind.EXPLICIT_CONSTRUCTION, p, "payload.w74.sharing", "literal extended-formulation construction", "inequality count under fixed leaf/copy/constant convention"),
        _map("map.w74.pit-kernel", 74, "pit", "scalar-kernel", MapKind.SYNTACTIC_REDUCTION, p, "payload.w74.connectivity", "PIT to scalar-kernel reduction", "typed polynomial equality"),
        _map("map.w74.kernel-pit", 74, "scalar-kernel", "pit", MapKind.SYNTACTIC_REDUCTION, p, "payload.w74.connectivity", "scalar-kernel to PIT reduction", "typed polynomial difference"),
        _map("map.w75.work59-forget", 75, "work59-m0-groupoid", "typed-scalar-category", MapKind.FUNCTOR, p, "payload.w75.fibers", "Work-59 M0 scalar-forgetting functor", "complete identity, inverse, and composition law tables"),
        _map("map.w75.work65-forget", 75, "work65-loop-groupoid", "typed-scalar-category", MapKind.FUNCTOR, p, "payload.w75.fibers", "Work-65 based loop-group scalar-forgetting functor", "presentation-relator, identity, inverse, and generator-composition laws"),
        _map("map.w75.boundary-forget", 75, "weighted-boundary-groupoid", "typed-scalar-category", MapKind.FUNCTOR, p, "payload.w75.boundary", "selected weighted-boundary subgroupoid scalar-forgetting functor", "identity-only subgroupoid functor laws and exact scalar ring map"),
        _map("map.w76.fib-yang-semilinear", 76, "fibonacci-package", "yang-lee-package", MapKind.SEMILINEAR_MAP, c, "payload.w76.bridge", "Galois semilinear package comparison", "minimal-polynomial conjugation and exact package data"),
        _map("map.w76.package-screen", 76, "four-package-panel-member", "package-record", MapKind.EXPLICIT_CONSTRUCTION, p, "payload.w76.bridge", "elementwise exact primary-source package screen", "the construction is applied exhaustively to each of the four fixed packages and records package identity, dimensions, twists, S, F, and R entries"),
        _map("map.w76.poisson-chart", 76, "cluster-seed-torus", "quantum-laurent-torus", MapKind.POISSON_ISOMORPHISM, p, "payload.w76.bridge", "Poisson map U->x and V->xy", "the U,V log-canonical bracket maps to the x,y Laurent bracket with the declared orientation", equivalence=True),
        _map("map.w77.circuit-ideal", 77, "represented-matroid", "circuit-ideal", MapKind.EXPLICIT_CONSTRUCTION, p, "payload.w77.panel", "primitive represented circuits to circuit polynomials", "support and exact coefficients"),
        _map("map.w77.reciprocal-closure", 77, "circuit-ideal", "reciprocal-closure", MapKind.EXPLICIT_CONSTRUCTION, c, "payload.w77.panel", "saturation and reciprocal closure construction", "universal Groebner/NBC initial data"),
        _map("map.w77.chow-control", 77, "represented-matroid", "matroid-chow-data", MapKind.EXPLICIT_CONSTRUCTION, c, "payload.w77.panel", "rank-two Chow/Hodge control extraction", "PD, HL, and HR signs in the bounded panel"),
        _map("map.w77.complete-resolution", 77, "circuit-ideal", "minimal-resolution", MapKind.EXPLICIT_CONSTRUCTION, p, "payload.w77.panel", "complete minimal graded resolution constructor", "all differential products vanish and graded Betti shifts agree"),
    )
    return ActualMapGraph(nodes, maps)


def analogy_graph() -> AnalogyGraph:
    """Return explicitly non-composable resemblance edges."""

    edge = AnalogyEdge
    return AnalogyGraph((
        edge("analogy.associahedron-betti-plucker", "associahedral cellular Betti data", ObjectType.CELLULAR_CHAIN_COMPLEX, "Pluecker syzygy data", ObjectType.POLYNOMIAL_MODULE, "both have small integral homological profiles", "ordinary Betti-number agreement is not a chain map"),
        edge("analogy.face-cycles-polygraphic-cells", "associahedral face cycles", ObjectType.INTEGRAL_LATTICE, "polygraphic rewrite cells", ObjectType.PROOF_COMPLEX, "both encode oriented higher relations", "orientation resemblance does not define a boundary-preserving map"),
        edge("analogy.positive-full-grobner", "positive tropical fan", ObjectType.FAN, "full Groebner fan", ObjectType.FAN, "both use Pluecker initial data", "subfan inclusions cannot be promoted to equality"),
        edge("analogy.chamber-whole-moduli", "one real associahedral chamber", ObjectType.FACE_POSET, "whole real moduli space", ObjectType.MODULI_SPACE, "the whole space is tiled by such chambers", "one tile is not the tiled moduli space"),
        edge("analogy.chamber-complex-monodromy", "real chamber loops", ObjectType.GRAPH, "complex M(0,4) monodromy", ObjectType.LOCAL_SYSTEM, "both use four-mark forgetful combinatorics", "real chamber data alone does not generate complex F2 monodromy"),
        edge("analogy.dag-extension-complexity", "shared arithmetic DAG size", ObjectType.ARITHMETIC_CIRCUIT, "polytope extension complexity", ObjectType.EXTENDED_FORMULATION, "both measure compressed descriptions", "vertex/circuit cost is not FKPT inequality count"),
        edge("analogy.scalar-kernel-connectivity", "scalar kernel equality", ObjectType.DECISION_PROBLEM, "geometric evaluation-fiber connectivity", ObjectType.GEOMETRIC_MOVE_SYSTEM, "connectivity would imply equal scalar evaluation", "the reverse direction needs an encoded sound and complete move system"),
        edge("analogy.chain-spectrum", "finite Work-59 chain data", ObjectType.CELLULAR_CHAIN_COMPLEX, "framed stable-homotopy refinement", ObjectType.FRAMED_SPATIAL_DATA, "both could have the same reduced cohomology", "chain data omits framings, correspondences, and coherent faces"),
        edge("analogy.fibonacci-yang-linear", "Fibonacci package", ObjectType.BRAIDED_PACKAGE, "Yang--Lee package", ObjectType.BRAIDED_PACKAGE, "their exact data are Galois conjugate", "semilinear conjugacy is not a linear gauge equivalence"),
        edge("analogy.rank2-kz", "fixed rank-two modular packages", ObjectType.BRAIDED_PACKAGE, "KZ/EK/SV monodromy", ObjectType.LOCAL_SYSTEM, "the literature relates suitable quantum and monodromy categories", "no conformal blocks or tensor functor were constructed here"),
        edge("analogy.m04-surface-x", "Work-65 M(0,4) parameter curve", ObjectType.MODULI_SPACE, "fixed-surface cluster X-space", ObjectType.MODULI_SPACE, "both admit rank-two/cluster coordinates", "varying curves and framed local systems on one fixed surface have different types and dimensions"),
        edge("analogy.rigidity-koszul", "incidence rigidity module", ObjectType.RIGIDITY_MODULE, "Work-69 minimal Koszul direction", ObjectType.POLYNOMIAL_MODULE, "both are relation modules on finite incidence data", "the tested modules have no natural grading-compatible comparison map"),
    ))


def _bridge(
    identifier: str,
    work: int,
    source: str,
    source_type: ObjectType,
    target: str,
    target_type: ObjectType,
    classification: BridgeClass,
    statement: str,
    invariant_or_scope: str,
    evidence_artifact_ids: tuple[str, ...],
    *,
    maps: tuple[str, ...] = (),
    routes: tuple[tuple[str, ...], ...] | None = None,
    imported_sources: tuple[str, ...] = (),
    origins: tuple[str, ...] = (),
    conjecture: str | None = None,
    bound: str | None = None,
    missing: tuple[str, ...] = (),
    witness: str | None = None,
    mismatch: str | None = None,
    nonclaim: str = "no stronger bridge is claimed",
) -> BridgeJudgment:
    if routes is None:
        routes = tuple((map_id,) for map_id in maps)
    return BridgeJudgment(
        identifier=identifier,
        resolution_work=work,
        source=source,
        source_type=source_type,
        target=target,
        target_type=target_type,
        classification=classification,
        statement=statement,
        invariant_or_scope=invariant_or_scope,
        evidence_artifact_ids=evidence_artifact_ids,
        actual_map_ids=maps,
        actual_map_routes=routes,
        imported_source_ids=imported_sources,
        origin_work68_relation_ids=origins,
        named_conjecture=conjecture,
        bounded_scope=bound,
        missing_hypotheses=missing,
        obstruction_witness=witness,
        mismatch_reason=mismatch,
        stronger_nonclaim=nonclaim,
    )


def _evidence(work: int) -> tuple[str, ...]:
    special = {
        68: ("module.w68", "log.w68"),
        73: ("module.w73.topology", "module.w73.functor", "log.w73"),
        75: ("module.w75.fibers", "module.w75.boundary", "log.w75"),
        78: ("spec.detour1", "module.w78"),
    }
    return special.get(work, (f"module.w{work}", f"log.w{work}"))


def classification_manifest() -> tuple[BridgeJudgment, ...]:
    """Classify each distinct Detour proposal into exactly one required class.

    Research-outlook conjecture names below are identifiers for future work,
    not additional theorem claims.  Later Works may resolve a relation first
    introduced by Work 68; ``resolution_work`` records the resolving stage,
    while ``origin_work68_relation_ids`` preserves the unique source record.
    """

    E = BridgeClass.PROVED_ISOMORPHISM_OR_EQUIVALENCE
    M = BridgeClass.COMPUTED_EXPLICIT_MAP_WITH_INVARIANT
    F = BridgeClass.FINITE_EVIDENCE_SUPPORTING_NAMED_CONJECTURE
    C = BridgeClass.CONDITIONAL_BRIDGE_WITH_NAMED_MISSING_HYPOTHESIS
    O = BridgeClass.EXACT_OBSTRUCTION_OR_COUNTEREXAMPLE
    R = BridgeClass.REJECTED_TYPE_OR_INDEX_MISMATCH
    j = _bridge
    w68_sources = {
        item.identifier: item.source_ids for item in _dictionary.relation_manifest()
    }

    def d68(
        identifier: str,
        source: str,
        source_type: ObjectType,
        target: str,
        target_type: ObjectType,
        classification: BridgeClass,
        statement: str,
        scope: str,
        *,
        work: int = 68,
        maps: tuple[str, ...] = (),
        witness: str | None = None,
        mismatch: str | None = None,
    ) -> BridgeJudgment:
        origin = identifier.removeprefix("w68.")
        relation_id = {
            "triangulations-gkz-vertices": "triangulations-to-gkz-vertices",
            "flips-gkz-one-skeleton": "flips-to-gkz-one-skeleton",
            "cluster-polar-duality": "cluster-polar-duality",
            "flip-exchange": "flip-to-exchange",
            "positive-secondary-combinatorics": "positive-to-secondary-combinatorics",
            "positive-grobner-inclusion": "positive-in-full-grobner",
            "full-tropical-grobner-inclusion": "full-tropical-in-full-grobner",
            "positive-full-tropical-inclusion": "positive-in-full-tropical",
            "positive-versus-full-tropical": "positive-versus-full-tropical",
            "chamber-associahedron": "mbar06-chamber-associahedron",
            "chamber-versus-whole": "mbar06-chamber-versus-whole",
            "kapranov-index-six": "kapranov-index-six",
            "work65-cross-ratio": "work65-cross-ratio",
            "m04-versus-surface-x": "m04-versus-surface-x-moduli",
            "work65-rank-two-fiber": "work65-rank-two-fiber",
            "forget-six-four-open": "forget-six-to-four-open",
            "forget-six-four-compact": "forget-six-to-four-compact",
        }[origin]
        evidence = tuple(dict.fromkeys(_evidence(68) + _evidence(work)))
        return j(
            identifier, work, source, source_type, target, target_type,
            classification, statement, scope, evidence,
            maps=maps,
            imported_sources=w68_sources[relation_id],
            origins=(relation_id,),
            witness=witness,
            mismatch=mismatch,
        )

    result = (
        # Work-68 dictionary relations: every source relation occurs once.
        d68("w68.triangulations-gkz-vertices", "labelled hexagon triangulations", ObjectType.FINITE_SET, "GKZ vertices", ObjectType.FINITE_SET, E, "Triangulations index GKZ vertices bijectively.", "The labelled convex hexagon and the Work-55 GKZ realization.", maps=("map.w68.triangulations-gkz",)),
        d68("w68.flips-gkz-one-skeleton", "hexagon flip graph", ObjectType.GRAPH, "GKZ one-skeleton", ObjectType.GRAPH, E, "Flip adjacency is the GKZ edge graph.", "Fourteen vertices and twenty-one labelled edges.", maps=("map.w68.flips-gkz",)),
        d68("w68.cluster-polar-duality", "type-A3 cluster face poset", ObjectType.FACE_POSET, "GKZ boundary face poset", ObjectType.FACE_POSET, E, "Cluster faces are anti-isomorphic to primal boundary faces.", "Rank reversal is part of the map; the ordered f-vectors are not identified.", maps=("map.w68.cluster-polar",)),
        d68("w68.flip-exchange", "hexagon flip graph", ObjectType.GRAPH, "type-A3 exchange graph", ObjectType.GRAPH, E, "Polygon flips agree with cluster mutations.", "Mutable type-A3 seeds with frozen boundary labels separated.", maps=("map.w68.flip-exchange",)),
        d68("w68.positive-secondary-combinatorics", "positive tropical Gr(2,6)", ObjectType.FAN, "secondary normal fan", ObjectType.FAN, E, "The fans are combinatorially type A3.", "Face incidence only; no coordinate-linear fan map is asserted.", maps=("map.w68.positive-secondary",)),
        d68("w68.positive-grobner-inclusion", "positive tropical Gr(2,6)", ObjectType.FAN, "full Pluecker Groebner fan", ObjectType.FAN, M, "The imported positive tropical subfan inclusion is explicit at typed endpoints.", "Initial-ideal fan containment in Pluecker weight space.", maps=("map.w68.positive-grobner",)),
        d68("w68.full-tropical-grobner-inclusion", "full tropical Gr(2,6)", ObjectType.FAN, "full Pluecker Groebner fan", ObjectType.FAN, M, "The tropical variety is supported on a Groebner subfan.", "Reduced Pluecker weight space with lineality recorded.", maps=("map.w68.full-grobner",)),
        d68("w68.positive-full-tropical-inclusion", "positive tropical Gr(2,6)", ObjectType.FAN, "full tropical Gr(2,6)", ObjectType.FAN, M, "The positive fan includes into the full tropical fan.", "Fourteen cyclic planar maximal cones map into the 105-cone full fan.", maps=("map.w68.positive-full",)),
        d68("w68.positive-versus-full-tropical", "positive tropical Gr(2,6)", ObjectType.FAN, "full tropical Gr(2,6)", ObjectType.FAN, O, "The inclusion is not an equality.", "Same Pluecker index and lineality convention.", witness="14 positive maximal cones versus 105 full tropical maximal cones"),
        d68("w68.chamber-associahedron", "one real Mbar(0,6) chamber", ObjectType.FACE_POSET, "GKZ associahedron", ObjectType.FACE_POSET, E, "One chamber closure has the associahedral face poset.", "A single chamber, not the whole tiled real moduli space.", maps=("map.w68.chamber-associahedron",)),
        d68("w68.chamber-versus-whole", "one real Mbar(0,6) chamber", ObjectType.FACE_POSET, "whole real Mbar(0,6)", ObjectType.MODULI_SPACE, O, "One associahedral chamber is not the whole real moduli space.", "Devadoss chamber and marking conventions.", witness="the whole real space is tiled by 60 chamber closures"),
        d68("w68.kapranov-index-six", "Chow quotient Gr(2,6)//H", ObjectType.MODULI_SPACE, "complex Mbar(0,6)", ObjectType.MODULI_SPACE, E, "Kapranov's theorem gives the index-six algebraic isomorphism.", "The marking index remains six; the GKZ polytope is not an endpoint.", maps=("map.w68.kapranov",)),
        d68("w68.work65-cross-ratio", "Work-65 U(2,4)/PGL2 quotient", ObjectType.MODULI_SPACE, "complex M(0,4)", ObjectType.MODULI_SPACE, E, "The represented open quotient is the cross-ratio line.", "Cross-ratio values 0, 1, and infinity are excluded.", maps=("map.w68.cross-ratio",)),
        d68("w68.m04-versus-surface-x", "complex M(0,4)", ObjectType.MODULI_SPACE, "fixed four-punctured-surface X-space", ObjectType.MODULI_SPACE, R, "The proposed identification is ill typed.", "Varying marked curves versus framed local systems on a fixed surface.", mismatch="the spaces have different moduli problems and dimensions (one versus six)"),
        d68("w68.work65-rank-two-fiber", "Work-65 Legendre H1 local system", ObjectType.LOCAL_SYSTEM, "rank-two hypergeometric local system", ObjectType.LOCAL_SYSTEM, E, "Work 76 constructs an explicit integral monodromy intertwiner.", "Rank two over the same M(0,4) base; no rank-one replacement.", work=76, maps=("map.w76.legendre-intertwiner",)),
        d68("w68.forget-six-four-open", "complex M(0,6)", ObjectType.MODULI_SPACE, "complex M(0,4)", ObjectType.MODULI_SPACE, M, "Work 71 constructs all retain-four open forgetful maps.", "All fifteen four-subsets with exact cross-ratio normalization.", work=71, maps=("map.w71.forget-open",)),
        d68("w68.forget-six-four-compact", "complex Mbar(0,6)", ObjectType.MODULI_SPACE, "complex Mbar(0,4)", ObjectType.MODULI_SPACE, M, "Work 71 records the stable compactified extension.", "Boundary points 0, 1, and infinity are retained.", work=71, maps=("map.w71.forget-compact",)),

        # Work 69: exact cellular/syzygy comparison gap.
        j("w69.face-cycle-lattice", 69, "oriented associahedron facets", ObjectType.INTEGRAL_LATTICE, "cellular two-cycle lattice", ObjectType.INTEGRAL_LATTICE, M, "The oriented face boundary map is computed integrally.", "Smith rank 8 with saturated image.", _evidence(69), maps=("map.w69.face-cycle",)),
        j("w69.cycle-raw-syzygy", 69, "cellular cycle lattice", ObjectType.INTEGRAL_LATTICE, "raw constant-relation syzygies", ObjectType.INTEGRAL_LATTICE, M, "The raw comparison matrix is exact.", "Rank 8, kernel rank 0, and saturated image.", _evidence(69), maps=("map.w69.cycle-raw",)),
        j("w69.cycle-six-syzygy", 69, "cellular cycle lattice", ObjectType.INTEGRAL_LATTICE, "six-relation syzygies", ObjectType.INTEGRAL_LATTICE, M, "The six-relation comparison matrix is exact.", "Rank 3 with its full Smith certificate.", _evidence(69), maps=("map.w69.cycle-six",)),
        j("w69.cycle-minimal-koszul", 69, "cellular cycle lattice", ObjectType.INTEGRAL_LATTICE, "integral coordinate lattice underlying the minimal R-syzygy", ObjectType.INTEGRAL_LATTICE, O, "The constructed integral coordinate map is zero and therefore misses the minimal R-syzygy coordinate.", "This is exactly the Smith-data map ZZ^8 to ZZ; no scalar extension or map into a polynomial module is modeled.", _evidence(69), maps=("map.w69.cycle-minimal",), witness="rank 0, kernel rank 8, cokernel rank 1 for the integral 8-to-1 coordinate comparison"),
        j("w69.full-chain-comparisons", 69, "associahedron cellular chains", ObjectType.CELLULAR_CHAIN_COMPLEX, "three affine comparison complexes", ObjectType.CELLULAR_CHAIN_COMPLEX, M, "All three comparisons extend degreewise to genuine chain maps.", "Every differential square commutes; mapping-cone language is restricted to these maps.", _evidence(69), maps=("map.w69.chain-raw", "map.w69.chain-six", "map.w69.chain-minimal")),
        j("w69.plucker-resolution-identification", 69, "associahedron cellular resolution", ObjectType.CELLULAR_CHAIN_COMPLEX, "Pluecker minimal free resolution", ObjectType.POLYNOMIAL_MODULE, R, "No Pluecker-resolution identification is supplied.", "The constant affine target and graded polynomial module are kept distinct.", _evidence(69), mismatch="the targets have incompatible coefficient rings, gradings, and differential types"),

        # Work 70: bounded adjacent-polygon test.
        j("w70.bounded-polygon-gap", 70, "n=5,6,7 associahedral panels", ObjectType.FINITE_SET, "constant-relation comparison profiles", ObjectType.INTEGRAL_LATTICE, F, "The bounded direct and universal panels support a common tetrahedral-boundary pattern.", "Only labelled convex polygons n=5,6,7 and the three declared variants.", _evidence(70), conjecture="bounded-to-family associahedral comparison-profile conjecture", bound="exact enumeration for n in {5,6,7}"),
        j("w70.chosen-ear-embeddings", 70, "chosen rooted polygon face poset", ObjectType.FACE_POSET, "next polygon face poset", ObjectType.FACE_POSET, M, "A chosen insertion site gives exact facet embeddings.", "The root edge and insertion site are part of the input.", _evidence(70), maps=("map.w70.ear-5-6", "map.w70.ear-6-7")),
        j("w70.choice-free-adjacent-map", 70, "unrooted labelled polygon face poset", ObjectType.FACE_POSET, "next polygon face poset", ObjectType.FACE_POSET, R, "No choice-free adjacent-polygon map exists at the declared endpoint type.", "Only maps with a distinguished root/insertion edge were constructed.", _evidence(70), mismatch="the source type carries no distinguished insertion site required by the target embedding"),
        j("w70.rooted-compression-invariance", 70, "universal triangle-variable relations", ObjectType.POLYNOMIAL_MODULE, "rooted two-parameter specialization", ObjectType.POLYNOMIAL_MODULE, O, "Root specialization does not preserve the generic comparison profile.", "Exact labelled n=5,6,7 specializations.", _evidence(70), witness="the rooted specialization collapses independent directions in the stored Smith profiles"),

        # Work 71: cluster/tropical/moduli maps and exact screens.
        j("w71.triangulation-cluster-tree", 71, "hexagon triangulations", ObjectType.FINITE_SET, "cyclic planar tree cones", ObjectType.FINITE_SET, E, "Explicit bijections identify triangulations, clusters, and positive tree cones.", "Fourteen-element labelled sets; nonplanar tree cones excluded.", _evidence(71), maps=("map.w71.triangulation-cluster", "map.w71.cluster-tree"), routes=(("map.w71.triangulation-cluster", "map.w71.cluster-tree"),)),
        j("w71.positive-full-tropical", 71, "positive tropical fan", ObjectType.FAN, "full tropical fan", ObjectType.FAN, M, "The positive-to-full inclusion is replayed with a strict witness.", "The map is inclusion, not equivalence.", _evidence(71), maps=("map.w68.positive-full",)),
        j("w71.chamber-associahedron", 71, "one real chamber face poset", ObjectType.FACE_POSET, "GKZ face poset", ObjectType.FACE_POSET, E, "The chamber-to-associahedron face-poset isomorphism is enumerated.", "One real chamber only.", _evidence(71), maps=("map.w68.chamber-associahedron",)),
        j("w71.retain-four-morphisms", 71, "M(0,6) and Mbar(0,6)", ObjectType.MODULI_SPACE, "M(0,4) and Mbar(0,4)", ObjectType.MODULI_SPACE, M, "All fifteen retain-four maps and their stable extensions are explicit.", "Open and compactified codomains remain separate.", _evidence(71), maps=("map.w71.forget-open", "map.w71.forget-compact")),
        j("w71.work55-cross-ratio-factorization", 71, "Work-55 GKZ coordinate data", ObjectType.FACE_POSET, "Work-65 cross-ratio local system", ObjectType.LOCAL_SYSTEM, O, "The attempted direct factorization does not exist in the declared data.", "The tested finite coordinate dictionary.", _evidence(71), witness="GKZ height coordinates do not determine the retained-four cross ratio in the stored counterpair"),
        j("w71.chamber-global-monodromy", 71, "one real chamber", ObjectType.FACE_POSET, "complex M(0,4) monodromy", ObjectType.LOCAL_SYSTEM, O, "A single chamber cannot supply the required complex monodromy.", "The exact chamber adjacency and F2 generator target.", _evidence(71), witness="the chamber loop image omits a required free-group generator"),
        j("w71.full-pullback-intertwiner", 71, "full complex retain-four family", ObjectType.MODULI_SPACE, "Work-65 Legendre local system", ObjectType.LOCAL_SYSTEM, C, "A full pullback comparison remains conditional.", "The retain-four morphism exists, but no local-system intertwiner was constructed in Work 71.", _evidence(71), missing=("a declared local system on M(0,6)", "an explicit pullback basis", "a monodromy-intertwining map")),
        j("w71.full-grobner-associahedron", 71, "full Pluecker Groebner fan", ObjectType.FAN, "hexagon associahedron fan", ObjectType.FAN, R, "The proposed equality is rejected.", "Full versus positive tropical and ambient-dimension conventions are enforced.", _evidence(71), mismatch="the full Groebner fan is nine-dimensional after lineality and is not the 14-cone three-dimensional associahedral fan"),

        # Work 72: the selected square and its narrow repair.
        j("w72.selected-square-class", 72, "raw selected proof complex", ObjectType.PROOF_COMPLEX, "nontrivial integral H1 class", ObjectType.INTEGRAL_LATTICE, O, "The missing-square boundary is a primitive surviving H1 class.", "The one declared bounded fixture before repair.", _evidence(72), witness="H1 has rank 1 and the selected four-edge cycle is primitive"),
        j("w72.primitive-cell-repair", 72, "raw selected proof complex", ObjectType.PROOF_COMPLEX, "square-repaired proof complex", ObjectType.PROOF_COMPLEX, M, "Attaching the missing square kills the selected class.", "One explicit two-cell with the exact primitive boundary.", _evidence(72), maps=("map.w72.attach-square",)),
        j("w72.ground-coherence", 72, "square-repaired proof complex", ObjectType.PROOF_COMPLEX, "selected ground coherent quotient", ObjectType.PROOF_COMPLEX, M, "The narrow ground repair has zero H1.", "Ground terms in the selected bounded presentation only.", _evidence(72), maps=("map.w72.ground-quotient",)),
        j("w72.ground-unrestricted-ac", 72, "selected ground repair", ObjectType.PROOF_COMPLEX, "unrestricted AC rewriting", ObjectType.PROOF_COMPLEX, R, "The ground certificate does not type as an unrestricted AC completion.", "Variables, contexts, substitutions, and all critical branchings are outside the source.", _evidence(72), mismatch="a finite ground complex is not an unrestricted presentation modulo AC"),
        j("w72.unrestricted-coherent-completion", 72, "unrestricted presentation modulo equations", ObjectType.PROOF_COMPLEX, "coherent completion/FDT result", ObjectType.PROOF_COMPLEX, C, "The imported coherence theorem is applicable only conditionally.", "No global pi1 or FDT conclusion is made.", _evidence(72), imported_sources=("sok-fdt-1994", "dupont-malbos-coherence-modulo-v3"), missing=("termination or diconvergence modulo the declared equations", "all critical coherent-confluence squares", "normalization hypotheses", "a finite homotopy basis")),

        # Work 73: topology and the weaker finite-bound functor.
        j("w73.regular-cell-ball", 73, "Work-50 bounded regular cell complex", ObjectType.CELLULAR_CHAIN_COMPLEX, "regular three-ball", ObjectType.CELLULAR_CHAIN_COMPLEX, O, "The complex is regular but fails the ball/pseudomanifold screen.", "All three bounds with exhaustive local incidence.", _evidence(73), witness="a natural two-cell is contained in more than two natural three-cells"),
        j("w73.bound-poset-functor", 73, "three-object bound poset", ObjectType.FINITE_CATEGORY, "Work-50 cellular chain-complex tower", ObjectType.CELLULAR_CHAIN_COMPLEX, M, "A functor on B0=(4,3), B1=(5,3), B2=(5,4) is explicit.", "The F0 through F3 coordinate inclusions preserve identities and all ten compositions, and commute with every cellular boundary.", _evidence(73), maps=("map.w73.bound-chain-functor",)),
        j("w73.naive-occurrence-transposition", 73, "structural occurrence paths", ObjectType.FINITE_SET, "cellular degree-one chains", ObjectType.CELLULAR_CHAIN_COMPLEX, O, "The smallest naive occurrence transposition is not natural.", "The term 0+(1*x) in the declared finite syntax.", _evidence(73), witness="degree-one residual v10-v48, so d1 F1 differs from F0 d1"),
        j("w73.fi-module", 73, "unlabelled bounded syntax", ObjectType.FINITE_CATEGORY, "FI-module", ObjectType.FINITE_CATEGORY, R, "No FI-module exists on the declared source data.", "This rejects only the current endpoint type, not every future labelled family.", _evidence(73), mismatch="the source has no finite label set, symmetric-group action, or injection-induced maps"),

        # Work 74: Newton/EF maps and the scalar-kernel boundary.
        j("w74.positive-circuit-newton", 74, "strictly positive arithmetic circuits", ObjectType.ARITHMETIC_CIRCUIT, "Newton polytopes", ObjectType.NEWTON_POLYTOPE, M, "Cancellation-free Newton recursion is explicit.", "MUL maps to Minkowski sum and ADD to convex hull of exact supports.", _evidence(74), maps=("map.w74.circuit-newton",)),
        j("w74.circuit-unrolled-ef", 74, "unrolled positive circuits", ObjectType.ARITHMETIC_CIRCUIT, "Newton extended formulations", ObjectType.EXTENDED_FORMULATION, M, "The literal recursive EF construction is explicit.", "Every auxiliary variable and inequality uses the fixed cost convention.", _evidence(74), maps=("map.w74.unrolled-ef",)),
        j("w74.general-shared-lift", 74, "shared arithmetic DAG", ObjectType.ARITHMETIC_CIRCUIT, "small Newton extended formulation", ObjectType.EXTENDED_FORMULATION, O, "The naive shared-lift construction fails.", "The exact three-dimensional shared control.", _evidence(74), witness="the proposed shared H-form has seven required vertices while the shortcut retains only three"),
        j("w74.circuit-size-extension-complexity", 74, "shared-DAG operation count", ObjectType.ARITHMETIC_CIRCUIT, "extension complexity", ObjectType.EXTENDED_FORMULATION, O, "The 2n-1 versus 2n proximity is not an equality theorem.", "Leaf/copy/constant and inequality conventions fixed separately.", _evidence(74), imported_sources=("fkpt-extended-formulations-v2",), witness="the cube family has DAG count 2n-1 under the project convention but imported extension complexity exactly 2n"),
        j("w74.pit-scalar-kernel", 74, "arithmetic-circuit PIT", ObjectType.DECISION_PROBLEM, "typed scalar-kernel equality", ObjectType.DECISION_PROBLEM, E, "Two exact syntactic reductions identify the declared decision problems.", "The typed arithmetic-circuit syntax, not geometric objects.", _evidence(74), maps=("map.w74.pit-kernel", "map.w74.kernel-pit")),
        j("w74.scalar-kernel-geometric-connectivity", 74, "typed scalar-kernel equality", ObjectType.DECISION_PROBLEM, "geometric move connectivity", ObjectType.GEOMETRIC_MOVE_SYSTEM, C, "The connectivity reduction is conditional.", "Unrestricted inputs and arbitrary necessary intermediate size.", _evidence(74), missing=("a total typed circuit-to-geometry encoding", "a polynomial encoding and move-instance bound", "soundness of every encoded move", "kernel completeness for equal evaluations")),
        j("w74.circuit-geometry-encoding", 74, "arithmetic circuits", ObjectType.ARITHMETIC_CIRCUIT, "current geometric objects", ObjectType.GEOMETRIC_MOVE_SYSTEM, R, "The tested direct encoding is ill typed.", "Smallest copying, subtraction, constant, and codomain fixtures.", _evidence(74), mismatch="the current geometric codomain cannot represent every typed circuit constructor while preserving evaluation"),

        # Work 75: three fibers remain separate; boundary enrichment survives.
        j("w75.typed-scalar-forgetting", 75, "Work-59 M0, Work-65 loop, and weighted-boundary subgroupoids", ObjectType.FINITE_CATEGORY, "typed scalar category", ObjectType.SCALAR_CATEGORY, M, "Each of the three exact sources has an explicit scalar-forgetting functor.", "Source tags and scalar-ring maps remain explicit; no cross-source arrow is created.", _evidence(75), maps=("map.w75.work59-forget", "map.w75.work65-forget", "map.w75.boundary-forget")),
        j("w75.common-source-fiber-equivalence", 75, "three source groupoids", ObjectType.FINITE_CATEGORY, "one common fiber groupoid", ObjectType.FINITE_CATEGORY, R, "A common categorical fiber equivalence is rejected at the declared endpoints.", "Only functors into a typed discrete scalar category exist.", _evidence(75), mismatch="equal scalar labels do not provide cross-source morphisms or a common comparison category"),
        j("w75.chain-data-spatial-refinement", 75, "Work-59 filtered chain data", ObjectType.CELLULAR_CHAIN_COMPLEX, "framed flow/Burnside refinement", ObjectType.FRAMED_SPATIAL_DATA, O, "The stored chain package is insufficient for the proposed spatial refinement.", "The exact Work-59 payload and pinned Lipshitz--Sarkar input type.", _evidence(75), imported_sources=("lipshitz-sarkar-khovanov-spectrum-v6",), witness="seven required data classes are absent: signed moduli points, higher moduli manifolds, boundary decompositions, neat embeddings, coherent framings, Burnside correspondences, and coherent face 2-isomorphisms"),
        j("w75.framed-phi-spectrum", 75, "future framed Phi fiber", ObjectType.FRAMED_SPATIAL_DATA, "stable-homotopy spectrum", ObjectType.FRAMED_SPATIAL_DATA, C, "A Phi-spectrum remains a conditional research direction.", "An HZ realization of the chain complex is only a control.", _evidence(75), missing=("signed zero-dimensional moduli", "higher moduli and boundary decompositions", "neat embeddings with coherent framings", "Burnside correspondences and coherent face 2-isomorphisms")),
        j("w75.weighted-boundary-moduli", 75, "selected weighted-boundary-record subgroupoid", ObjectType.FINITE_CATEGORY, "typed scalar category", ObjectType.SCALAR_CATEGORY, M, "One controlled boundary enlargement retains exact formal-weight records and an explicit scalar functor.", "The selected identity-only subgroupoid with chart, ring, weight, multiplicity, and scalar tags; no ambient groupoid is claimed.", _evidence(75), maps=("map.w75.boundary-forget",)),
        j("w75.negative-root-category", 75, "negative-root arithmetic solutions", ObjectType.BOUNDARY_DATA, "categorical realization groupoid", ObjectType.FINITE_CATEGORY, C, "A categorical interpretation of the negative-root branch remains conditional.", "Arithmetic/Galois orbit data are not categorical rigidity.", _evidence(75), missing=("actual realized objects for every root", "typed morphisms between realizations", "a verified equivalence invariant")),

        # Work 76: independent rank-two exits.
        j("w76.legendre-work65", 76, "Legendre Gauss--Manin local system", ObjectType.LOCAL_SYSTEM, "Work-65 braid local system", ObjectType.LOCAL_SYSTEM, E, "An explicit integral simultaneous intertwiner is constructed.", "Rank two over M(0,4), with monodromy at 0, 1, and infinity.", _evidence(76), maps=("map.w76.legendre-intertwiner",)),
        j("w76.primary-package-screen", 76, "a fixed rank-two braided package in the four-package panel", ObjectType.BRAIDED_PACKAGE, "its exact invariant record", ObjectType.FINITE_SET, M, "The primary-source screen is an explicit elementwise construction applied exhaustively to all four fixed packages.", "The quantified panel contains exactly the four fixed packages and the pinned gauge invariants.", _evidence(76), maps=("map.w76.package-screen",), imported_sources=("rsw-rank2-modular-v4",)),
        j("w76.fibonacci-yang-lee-semilinear", 76, "Fibonacci package", ObjectType.BRAIDED_PACKAGE, "Yang--Lee package", ObjectType.BRAIDED_PACKAGE, M, "The Galois-semilinear comparison is explicit.", "Exact algebraic-number conjugation, with linearity not claimed.", _evidence(76), maps=("map.w76.fib-yang-semilinear",), imported_sources=("rsw-rank2-modular-v4",)),
        j("w76.fibonacci-yang-lee-linear", 76, "Fibonacci package", ObjectType.BRAIDED_PACKAGE, "Yang--Lee package", ObjectType.BRAIDED_PACKAGE, O, "No linear gauge equivalence exists for the fixed package data.", "Gauge-invariant quantum dimensions, twists, and R data.", _evidence(76), imported_sources=("rsw-rank2-modular-v4",), witness="the stored gauge-invariant R/twist data disagree after every allowed linear gauge"),
        j("w76.kz-ek-sv", 76, "four fixed braided packages", ObjectType.BRAIDED_PACKAGE, "KZ/EK/SV monodromy correspondence", ObjectType.LOCAL_SYSTEM, R, "The general correspondence is rejected at the constructed endpoints.", "Primary-source numeric screening alone is insufficient.", _evidence(76), mismatch="no connection, conformal-block space, or monodromy tensor functor exists in the project payload"),
        j("w76.relative-hh2-box", 76, "bounded relative deformation complex", ObjectType.DEFORMATION_COMPLEX, "parameter-base jump locus", ObjectType.ALGEBRAIC_SCHEME, F, "The enlarged exact box supports a first-order jump-locus pattern.", "The implemented Hochschild degree box and all 64 Fitting pieces only.", _evidence(76), conjecture="relative-HH2 base-change locus conjecture", bound="the declared quantum-plane box plus one justified enlargement"),
        j("w76.nonzero-hh3", 76, "first-order HH2 class", ObjectType.DEFORMATION_COMPLEX, "nonzero HH3 obstruction", ObjectType.DEFORMATION_COMPLEX, O, "The proposed nonzero obstruction vanishes.", "The exact Gerstenhaber square cochain and obstruction differential.", _evidence(76), witness="the square cochain is nonzero but its HH3 obstruction class is exactly zero"),
        j("w76.log-poisson-cluster-chart", 76, "abstract cluster seed torus (U,V)", ObjectType.POISSON_TORUS, "quantum Laurent torus (x,y)", ObjectType.POISSON_TORUS, E, "The explicit map U->x, V->xy is a unimodular Poisson isomorphism.", "The declared log-canonical bracket and orientation {x,y}=xy.", _evidence(76), maps=("map.w76.poisson-chart",)),
        j("w76.work65-surface-x", 76, "Work-65 M(0,4)", ObjectType.MODULI_SPACE, "fixed-surface X-moduli", ObjectType.MODULI_SPACE, R, "The moduli identification is rejected.", "A parameter curve is not substituted for a fixed-surface cluster variety.", _evidence(76), mismatch="the moduli functors and dimensions differ, and no coordinate morphism was constructed"),

        # Work 77: represented-matroid/Hodge/rigidity panel.
        j("w77.circuit-reciprocal-closure", 77, "represented matroid circuit data", ObjectType.REPRESENTED_MATROID, "reciprocal-plane closure", ObjectType.RECIPROCAL_VARIETY, M, "Circuit ideals, saturations, and reciprocal closures are constructed.", "Five exact rank-two representations on at most five elements.", _evidence(77), maps=("map.w77.circuit-ideal", "map.w77.reciprocal-closure"), routes=(("map.w77.circuit-ideal", "map.w77.reciprocal-closure"),), imported_sources=("proudfoot-speyer-broken-circuit-v2",)),
        j("w77.same-matroid-abstract-data", 77, "five represented rank-two fixtures", ObjectType.REPRESENTED_MATROID, "abstract support/NBC/Hilbert/Betti data", ObjectType.FINITE_SET, F, "The finite panel supports representation-independent abstract outputs.", "Two same-matroid representation pairs inside the five-fixture panel.", _evidence(77), conjecture="rank-two abstract reciprocal-data invariance conjecture", bound="exact rational rank-two representations on four or five elements in the declared panel"),
        j("w77.coefficient-independent-embedding", 77, "same abstract matroid representations", ObjectType.REPRESENTED_MATROID, "embedded circuit/syzygy data", ObjectType.POLYNOMIAL_MODULE, O, "Embedded coefficients and syzygies are not abstract-matroid invariants.", "The two exact same-matroid representation pairs.", _evidence(77), witness="changing the rational representation preserves supports and Betti data but changes primitive circuit coefficients and embedded kernels"),
        j("w77.chow-hodge-controls", 77, "represented rank-two matroids", ObjectType.REPRESENTED_MATROID, "rank-two Chow/Hodge controls", ObjectType.FINITE_SET, M, "Exact PD, HL, HR, and log-concavity controls are computed.", "Finite instances of the pinned theorem, not a new general proof.", _evidence(77), maps=("map.w77.chow-control",), imported_sources=("ahk-hodge-combinatorial-geometries-v2",)),
        j("w77.complete-minimal-resolution", 77, "circuit ideal", ObjectType.IDEAL, "complete minimal graded resolution", ObjectType.POLYNOMIAL_MODULE, M, "Every panel ideal has a serialized complete resolution.", "All differential products, exact kernels/images, degrees, and minimality checks.", _evidence(77), maps=("map.w77.complete-resolution",)),
        j("w77.rigidity-koszul", 77, "incidence-rigidity kernel", ObjectType.RIGIDITY_MODULE, "Work-69 minimal Koszul direction", ObjectType.POLYNOMIAL_MODULE, R, "The proposed rigidity-to-Koszul bridge is rejected.", "The declared endpoints and scalar extension only.", _evidence(77), mismatch="there is no ground-set-to-flip-cycle map, the ranks differ, and the module gradings do not match"),

        # Work 78: the exact return boundary, not a completion theorem.
        j("w78.global-geometric-kernel-return", 78, "typed geometric arithmetic syntax", ObjectType.GEOMETRIC_MOVE_SYSTEM, "global evaluator-kernel connectivity", ObjectType.GEOMETRIC_MOVE_SYSTEM, C, "Control returns to the global geometric-kernel campaign.", "Every typed pair, allowing arbitrary necessary intermediate size.", _evidence(78), missing=("an unrestricted typed move presentation", "a proof-producing carrier recognizer", "finite kernel generation or an explicit disproving family", "global endpoint connectivity or lower-bound obstructions", "coherent completion/FDT for the resulting presentation"), nonclaim="Detour 1 does not discharge global geometric-kernel completeness"),
    )
    return result


def stage_manifest() -> tuple[StageRequirement, ...]:
    """Return final-state stage contracts with dictionary parity.

    A bridge is assigned to the Work that supplied its final disposition.
    Thus the three planned Work-68 relations resolved by Works 71 and 76 are
    present exactly once in those resolution stages while retaining their
    Work-68 origin IDs in the judgments themselves.
    """

    artifacts = artifact_manifest()
    judgments = classification_manifest()
    artifact_by_path = {item.path: item.identifier for item in artifacts}
    statuses = {
        68: "typed dictionary valid; every relation has a final disposition and independent source/index review",
        69: "all four Smith profiles and genuine chain maps retained together with the zero-map and type-mismatch results",
        70: "bounded polygon evidence and chosen-ear maps retained without a choice-free family theorem",
        71: "cluster/tropical/moduli maps retained with strict positive/full, chamber/whole, and monodromy boundaries",
        72: "the primitive selected class and narrow ground repair retained without unrestricted coherence promotion",
        73: "regular non-ball topology and the finite bound-poset chain functor retained without FI promotion",
        74: "explicit Newton/EF constructions and PIT equivalence retained; geometric connectivity remains conditional",
        75: "three typed scalar functors, weighted subgroupoid, and missing spatial data retained without fiber equivalence",
        76: "each rank-two subtrack retains its independent computed, finite, obstructed, or rejected exit",
        77: "finite abstract invariants, coefficient counterexamples, complete resolutions, and rejected rigidity bridge all remain visible",
        78: "implementation manifest is valid; campaign completion additionally requires explicit independent review of Works 68 through 78",
    }
    result: list[StageRequirement] = []
    for source_stage in _dictionary.detour_stage_manifest():
        work = source_stage.work
        stage_artifacts = tuple(
            item.identifier for item in artifacts if work in item.required_by_works
        )
        experiment_id = artifact_by_path[source_stage.experiment]
        log_id = artifact_by_path[source_stage.log]
        required_paths = set(source_stage.required_artifacts)
        observed_paths = {
            item.path for item in artifacts if item.identifier in stage_artifacts
        }
        if not required_paths <= observed_paths:
            raise AssertionError(f"Work {work} artifact paths lost dictionary parity")
        result.append(StageRequirement(
            work,
            source_stage.title,
            source_stage.claim_id,
            experiment_id,
            log_id,
            stage_artifacts,
            tuple(item.identifier for item in judgments
                  if item.resolution_work == work),
            statuses[work],
        ))
    return tuple(result)


def review_manifest() -> tuple[ReviewRequirement, ...]:
    """Return the exact eleven-row Detour independent-review protocol."""

    rows = (
        (68, "source/index audit against primary papers", "inject a reversed f-vector and full/positive fan confusion"),
        (69, "independent matrix reconstruction and CAS module kernels", "reverse orientations and change cycle bases"),
        (70, "second implementation of polygon enumeration", "alter label specialization and root triangulation"),
        (71, "independent tree/triangulation enumeration and exact initial forms", "include a nonplanar tree cone and a wrong moduli index"),
        (72, "independent cell-boundary and group-presentation computation", "omit or add the selected square and compare H1/pi1 claims"),
        (73, "local-link/homology replay and functor-law audit", "inject malformed cell incidence and a failed injection square"),
        (74, "independent EF inequality count and symbolic circuit identity", "change leaf/copy/constant cost conventions"),
        (75, "independent nerve and moduli solve", "forge a chain complex without framing data"),
        (76, "independent monodromy conjugacy and Hochschild/base-change replay", "substitute a nonzero HH3 class or rank-one local system"),
        (77, "independent CAS saturation/resolution and matroid-rank replay", "change representation while preserving the abstract matroid"),
        (78, "full manifest/ledger parity and theorem-language audit", "delete one negative result or promote one screen"),
    )
    return tuple(ReviewRequirement(work, check, control, True, True)
                 for work, check, control in rows)


def post_detour_return_scope() -> PostDetourReturnScope:
    """Return the exact scope to resume after the Detour-1 capstone."""

    return PostDetourReturnScope(
        "global geometric-kernel and coherent-completeness campaign",
        "declared typed geometric arithmetic syntax",
        "M",
        "Phi",
        "for every typed pair in the quantified class, Phi(S)=Phi(T) implies S is connected to T by moves in M",
        "arbitrary necessary intermediate size is allowed",
        (
            "define a precise unrestricted move presentation and a proof-producing carrier recognizer",
            "either prove finite generation of the geometric kernel or construct an explicit family disproving it",
            "establish endpoint connectivity with certified path-size and intermediate-size bounds, or prove lower-bound obstructions",
            "construct coherent completion modulo the declared equations and prove a genuine FDT theorem or counterexample for the resulting presentation",
            "integrate the conditional geometric UAPoly statement, closing geometric semantic injectivity only if the full kernel hypothesis is discharged",
        ),
        (
            "surviving comparison gaps",
            "coherence classes",
            "monodromy data",
            "circuit and extended-formulation bounds",
        ),
        "Detour 1 does not discharge global geometric-kernel completeness, and its diagnostics do not replace the central completeness quantifier",
        True,
    )


def _jsonable(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return _jsonable(asdict(value))
    if isinstance(value, dict):
        return {str(key): _jsonable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [_jsonable(item) for item in value]
    return value


def canonical_capstone_digest() -> str:
    """Digest the immutable structural contract, excluding review status."""

    payload = {
        "classifications": classification_manifest(),
        "actual_maps": actual_map_graph(),
        "analogies": analogy_graph(),
        "artifacts": artifact_manifest(),
        "stages": stage_manifest(),
        "reviews": review_manifest(),
        "payload_contracts": payload_contract_manifest(),
        "return_scope": post_detour_return_scope(),
    }
    return hashlib.sha256(
        json.dumps(
            _jsonable(payload), sort_keys=True, separators=(",", ":")
        ).encode()
    ).hexdigest()


def _components_verify(
    classifications: tuple[BridgeJudgment, ...],
    maps: ActualMapGraph,
    analogies: AnalogyGraph,
    artifacts: tuple[ArtifactRecord, ...],
    stages: tuple[StageRequirement, ...],
    reviews: tuple[ReviewRequirement, ...],
    payloads: tuple[PayloadContract, ...],
) -> bool:
    """Cross-check references independently of canonical tuple equality."""

    try:
        if type(classifications) is not tuple or any(
            type(item) is not BridgeJudgment for item in classifications
        ):
            return False
        if type(maps) is not ActualMapGraph or type(analogies) is not AnalogyGraph:
            return False
        for sequence, item_type in (
            (artifacts, ArtifactRecord),
            (stages, StageRequirement),
            (reviews, ReviewRequirement),
            (payloads, PayloadContract),
        ):
            if type(sequence) is not tuple or any(
                type(item) is not item_type for item in sequence
            ):
                return False

        judgment_ids = tuple(item.identifier for item in classifications)
        map_ids = tuple(item.identifier for item in maps.maps)
        artifact_ids = tuple(item.identifier for item in artifacts)
        payload_ids = tuple(item.identifier for item in payloads)
        if any(len(values) != len(set(values)) for values in (
            judgment_ids, map_ids, artifact_ids, payload_ids,
        )):
            return False
        if set(item.classification for item in classifications) != set(BridgeClass):
            return False
        if not maps.verifies(payload_ids) or not analogies.verifies():
            return False

        known_maps = set(map_ids)
        map_by_id = {item.identifier: item for item in maps.maps}
        node_by_id = {item.identifier: item for item in maps.nodes}
        known_artifacts = set(artifact_ids)
        if any(
            not set(item.actual_map_ids) <= known_maps
            or not set(item.evidence_artifact_ids) <= known_artifacts
            for item in classifications
        ):
            return False
        cited_maps = {
            map_id for item in classifications for map_id in item.actual_map_ids
        }
        if cited_maps != known_maps:
            return False
        for judgment in classifications:
            for route_ids in judgment.actual_map_routes:
                if any(map_id not in map_by_id for map_id in route_ids):
                    return False
                route = tuple(map_by_id[map_id] for map_id in route_ids)
                if any(left.target != right.source
                       for left, right in zip(route, route[1:])):
                    return False
                source_type = node_by_id[route[0].source].object_type
                target_type = node_by_id[route[-1].target].object_type
                if source_type is not judgment.source_type \
                        or target_type is not judgment.target_type:
                    return False

        cited_source_ids = tuple(
            source_id for item in classifications
            for source_id in item.imported_source_ids
        )
        resolved_source_ids = tuple(
            item.identifier for item in _dictionary.source_manifest()
        )
        resolved_source_set = set(resolved_source_ids)
        if any(source_id not in resolved_source_set
               for source_id in cited_source_ids) \
                or set(cited_source_ids) != resolved_source_set:
            return False

        payload_bridge_ids = tuple(
            bridge_id for item in payloads for bridge_id in item.validates_bridge_ids
        )
        if len(payload_bridge_ids) != len(set(payload_bridge_ids)) \
                or set(payload_bridge_ids) != set(judgment_ids):
            return False
        payload_work_by_bridge = {
            bridge_id: contract.work
            for contract in payloads
            for bridge_id in contract.validates_bridge_ids
        }
        if any(
            payload_work_by_bridge[item.identifier] != item.resolution_work
            for item in classifications
        ):
            return False

        origin_ids = tuple(
            relation_id for item in classifications
            for relation_id in item.origin_work68_relation_ids
        )
        dictionary_relations = _dictionary.relation_manifest()
        dictionary_ids = tuple(item.identifier for item in dictionary_relations)
        if len(origin_ids) != len(set(origin_ids)) \
                or set(origin_ids) != set(dictionary_ids):
            return False
        dictionary_relation_by_id = {
            item.identifier: item for item in dictionary_relations
        }
        if any(
            judgment.imported_source_ids
            != dictionary_relation_by_id[relation_id].source_ids
            for judgment in classifications
            for relation_id in judgment.origin_work68_relation_ids
        ):
            return False

        if tuple(item.work for item in stages) != DETOUR_WORKS \
                or tuple(item.work for item in reviews) != DETOUR_WORKS:
            return False
        staged_bridge_ids = tuple(
            bridge_id for item in stages for bridge_id in item.bridge_judgment_ids
        )
        if len(staged_bridge_ids) != len(set(staged_bridge_ids)) \
                or set(staged_bridge_ids) != set(judgment_ids):
            return False
        stage_artifact_ids = {
            artifact_id for item in stages for artifact_id in item.artifact_ids
        }
        if stage_artifact_ids != known_artifacts:
            return False
        for item in stages:
            if item.experiment_artifact_id not in item.artifact_ids \
                    or item.log_artifact_id not in item.artifact_ids:
                return False

        # Frozen counts make omission from the capstone inventory fail closed.
        return (
            len(classifications) == 73
            and len(maps.nodes) == 61
            and len(maps.maps) == 42
            and len(analogies.edges) == 12
            and len(artifacts) == 41
            and len(stages) == 11
            and len(reviews) == 11
            and len(payloads) == 14
        )
    except Exception:
        return False


def _review_attestation_completes(
    review: IndependentReviewAttestation,
    structural_digest: str,
) -> bool:
    return bool(
        type(review) is IndependentReviewAttestation
        and review.status is IndependentReviewStatus.SIGNED_OFF
        and review.reviewed_works == DETOUR_WORKS
        and review.attested_structural_digest == structural_digest
        and review.reviewer is not None
        and review.attestation is not None
    )


def build_detour_capstone() -> DetourCapstone:
    """Build the canonical two-phase capstone.

    ``implementation_ready`` verifies the reusable structure and is suitable
    for the pre-review experiment gate.  ``campaign_complete`` is derived
    solely from :data:`RECORDED_INDEPENDENT_REVIEW`; callers cannot provide or
    override review state.
    """

    classifications = classification_manifest()
    maps = actual_map_graph()
    analogies = analogy_graph()
    artifacts = artifact_manifest()
    stages = stage_manifest()
    reviews = review_manifest()
    payloads = payload_contract_manifest()
    scope = post_detour_return_scope()
    ready = _components_verify(
        classifications, maps, analogies, artifacts, stages, reviews, payloads
    )
    if not ready:
        raise AssertionError("canonical Detour capstone components do not agree")
    digest = canonical_capstone_digest()
    independent_review = recorded_independent_review()
    result = DetourCapstone(
        classifications,
        maps,
        analogies,
        artifacts,
        stages,
        reviews,
        payloads,
        scope,
        independent_review,
        True,
        _review_attestation_completes(independent_review, digest),
        digest,
    )
    if not verify_detour_capstone(result):
        raise AssertionError("canonical Detour capstone failed self-verification")
    return result


def verify_detour_capstone(capstone: object) -> bool:
    """Fail closed unless every structural and two-phase field is canonical."""

    try:
        if type(capstone) is not DetourCapstone:
            return False
        canonical_review = recorded_independent_review()
        if type(canonical_review) is not IndependentReviewAttestation:
            return False
        canonical_parts = (
            classification_manifest(),
            actual_map_graph(),
            analogy_graph(),
            artifact_manifest(),
            stage_manifest(),
            review_manifest(),
            payload_contract_manifest(),
            post_detour_return_scope(),
        )
        observed_parts = (
            capstone.classifications,
            capstone.actual_maps,
            capstone.analogies,
            capstone.artifacts,
            capstone.stages,
            capstone.reviews,
            capstone.payload_contracts,
            capstone.return_scope,
        )
        return bool(
            observed_parts == canonical_parts
            and _components_verify(
                capstone.classifications,
                capstone.actual_maps,
                capstone.analogies,
                capstone.artifacts,
                capstone.stages,
                capstone.reviews,
                capstone.payload_contracts,
            )
            and type(capstone.implementation_ready) is bool
            and capstone.implementation_ready
            and capstone.independent_review == canonical_review
            and type(capstone.campaign_complete) is bool
            and capstone.campaign_complete
            == _review_attestation_completes(
                canonical_review, canonical_capstone_digest()
            )
            and capstone.structural_digest == canonical_capstone_digest()
        )
    except Exception:
        return False


def compose_actual_maps(
    map_ids: Sequence[str],
    graph: ActualMapGraph | None = None,
) -> MapComposition:
    """Compose a nonempty path in the actual-map graph by endpoint equality."""

    identifiers = tuple(map_ids)
    _text_tuple(
        identifiers, "composition map IDs", allow_empty=False, unique=False
    )
    graph = actual_map_graph() if graph is None else graph
    if type(graph) is not ActualMapGraph or not graph.verifies(
        item.identifier for item in payload_contract_manifest()
    ):
        raise ValueError("the actual-map graph does not verify")
    lookup = {item.identifier: item for item in graph.maps}
    if any(identifier not in lookup for identifier in identifiers):
        raise KeyError("composition contains an unknown actual-map ID")
    path = tuple(lookup[identifier] for identifier in identifiers)
    if any(left.target != right.source for left, right in zip(path, path[1:])):
        raise ValueError("actual maps do not have matching adjacent endpoints")
    return MapComposition(
        identifiers,
        path[0].source,
        path[-1].target,
        tuple(item.target for item in path[:-1]),
    )


def compose_analogy_edges(
    edge_ids: Sequence[str],
    graph: AnalogyGraph | None = None,
) -> MapComposition:
    """Refuse theorem composition for analogy edges, without exception."""

    identifiers = tuple(edge_ids)
    _text_tuple(identifiers, "analogy edge IDs", unique=False)
    graph = analogy_graph() if graph is None else graph
    if type(graph) is not AnalogyGraph or not graph.verifies():
        raise ValueError("the analogy graph does not verify")
    known = {item.identifier for item in graph.edges}
    if any(identifier not in known for identifier in identifiers):
        raise KeyError("unknown analogy edge ID")
    raise TypeError("analogy edges are non-composable and cannot prove a bridge")


def _resolve_payload_path(payload: object, path: str) -> object:
    current = payload
    if path:
        for part in path.split("."):
            if not part or part.startswith("_") or not hasattr(current, part):
                raise AttributeError(f"unavailable public payload path: {path}")
            current = getattr(current, part)
    return current


def _assert_payload(payload: object, assertion: PayloadAssertion) -> bool:
    observed = _resolve_payload_path(payload, assertion.path)
    if assertion.kind is PayloadAssertionKind.TRUE:
        if callable(observed):
            observed = observed()
        return type(observed) is bool and observed
    if assertion.kind is PayloadAssertionKind.EQUALS:
        expected = assertion.expected
        return type(observed) is type(expected) and observed == expected
    if assertion.kind is PayloadAssertionKind.LENGTH_EQUALS:
        expected = assertion.expected
        return type(expected) is int and len(observed) == expected
    if assertion.kind is PayloadAssertionKind.CONTAINS:
        return assertion.expected in observed
    return False


def replay_stable_payloads(
    works: Iterable[int] | None = None,
) -> PayloadAudit:
    """Replay stable no-argument certificate builders, never subprocess gates."""

    if works is None:
        selected = set(DETOUR_WORKS)
    else:
        try:
            selected_tuple = tuple(works)
        except TypeError as exc:
            raise TypeError("payload Works must be iterable") from exc
        if any(type(item) is not int or item not in DETOUR_WORKS
               for item in selected_tuple):
            raise TypeError("payload Works must be literal integers in 68..78")
        selected = set(selected_tuple)
    results: list[PayloadReplayResult] = []
    for contract in payload_contract_manifest():
        if contract.work not in selected:
            continue
        if contract.stability is PayloadStability.PATH_CONTRACT_ONLY:
            results.append(PayloadReplayResult(
                contract.identifier,
                contract.work,
                False,
                True,
                f"path contract retained: {contract.deferred_reason}",
            ))
            continue
        try:
            module = importlib.import_module(contract.module)
            builder = getattr(module, contract.builder)
            if not callable(builder):
                raise TypeError("builder path is not callable")
            payload = builder()
            passed = all(
                _assert_payload(payload, assertion)
                for assertion in contract.assertions
            )
            detail = (
                f"{len(contract.assertions)} stable assertions passed"
                if passed else "one or more stable assertions failed"
            )
        except Exception as exc:
            passed = False
            detail = f"replay raised {type(exc).__name__}: {exc}"
        results.append(PayloadReplayResult(
            contract.identifier, contract.work, True, passed, detail
        ))
    return PayloadAudit(tuple(results))


def audit_artifact_files(workspace_root: str | Path) -> ArtifactAudit:
    """Check final-state artifact paths beneath an explicit workspace root."""

    if not isinstance(workspace_root, (str, Path)):
        raise TypeError("workspace root must be a path")
    root = Path(workspace_root).resolve()
    if not root.is_dir():
        raise ValueError("workspace root must be an existing directory")
    checked: list[str] = []
    missing: list[str] = []
    for artifact in artifact_manifest():
        path = (root / artifact.path).resolve()
        if not path.is_relative_to(root):
            raise ValueError("artifact path escaped the workspace root")
        checked.append(artifact.path)
        if not path.is_file():
            missing.append(artifact.path)
    return ArtifactAudit(tuple(checked), tuple(missing))


def forge_promoted_conditional(
    capstone: DetourCapstone | None = None,
) -> DetourCapstone:
    """Adversary: promote conditional connectivity using irrelevant maps."""

    capstone = build_detour_capstone() if capstone is None else capstone
    items = list(capstone.classifications)
    index = next(i for i, item in enumerate(items)
                 if item.identifier == "w74.scalar-kernel-geometric-connectivity")
    items[index] = replace(
        items[index],
        classification=BridgeClass.PROVED_ISOMORPHISM_OR_EQUIVALENCE,
        actual_map_ids=("map.w74.pit-kernel", "map.w74.kernel-pit"),
        actual_map_routes=(
            ("map.w74.pit-kernel",),
            ("map.w74.kernel-pit",),
        ),
        missing_hypotheses=(),
    )
    return replace(capstone, classifications=tuple(items))


def forge_deleted_negative_result(
    capstone: DetourCapstone | None = None,
) -> DetourCapstone:
    """Adversary: delete the strict positive/full tropical result."""

    capstone = build_detour_capstone() if capstone is None else capstone
    return replace(
        capstone,
        classifications=tuple(
            item for item in capstone.classifications
            if item.identifier != "w68.positive-versus-full-tropical"
        ),
    )


def forge_noncomposable_map_route(
    capstone: DetourCapstone | None = None,
) -> DetourCapstone:
    """Adversary: reverse the two maps in a claimed composable route."""

    capstone = build_detour_capstone() if capstone is None else capstone
    items = list(capstone.classifications)
    index = next(
        i for i, item in enumerate(items)
        if item.identifier == "w71.triangulation-cluster-tree"
    )
    reversed_route = (
        "map.w71.cluster-tree",
        "map.w71.triangulation-cluster",
    )
    items[index] = replace(
        items[index],
        actual_map_ids=reversed_route,
        actual_map_routes=(reversed_route,),
    )
    return replace(capstone, classifications=tuple(items))


def forge_analogy_as_actual_map(
    capstone: DetourCapstone | None = None,
) -> DetourCapstone:
    """Adversary: promote strict fan resemblance to a theorem edge."""

    capstone = build_detour_capstone() if capstone is None else capstone
    forged = _map(
        "map.forged.positive-full-equivalence",
        78,
        "positive-trop-fan",
        "full-trop-fan",
        MapKind.COMBINATORIAL_FAN_EQUIVALENCE,
        MapEvidence.PROJECT_CONSTRUCTION,
        "payload.w78.capstone",
        "forged equality from resemblance",
        "none: the 14-versus-105 obstruction was ignored",
        equivalence=True,
    )
    return replace(
        capstone,
        actual_maps=replace(
            capstone.actual_maps,
            maps=capstone.actual_maps.maps + (forged,),
        ),
    )


def forge_wrong_work_payload_ownership(
    capstone: DetourCapstone | None = None,
) -> DetourCapstone:
    """Adversary: assign a stable payload to the wrong resolution Work."""

    capstone = build_detour_capstone() if capstone is None else capstone
    contracts = tuple(
        replace(item, work=70)
        if item.identifier == "payload.w69.gap" else item
        for item in capstone.payload_contracts
    )
    return replace(capstone, payload_contracts=contracts)


def forge_relation_local_source_swap(
    capstone: DetourCapstone | None = None,
) -> DetourCapstone:
    """Adversary: preserve global pin coverage but detach one relation pin."""

    capstone = build_detour_capstone() if capstone is None else capstone
    judgments: list[BridgeJudgment] = []
    for item in capstone.classifications:
        if item.identifier == "w68.positive-secondary-combinatorics":
            judgments.append(replace(
                item,
                imported_source_ids=tuple(
                    source_id for source_id in item.imported_source_ids
                    if source_id != "bfs-secondary-1990"
                ),
            ))
        elif item.identifier == "w70.bounded-polygon-gap":
            judgments.append(replace(
                item,
                imported_source_ids=("bfs-secondary-1990",),
            ))
        else:
            judgments.append(item)
    return replace(capstone, classifications=tuple(judgments))


def forge_stage_artifact_omission(
    capstone: DetourCapstone | None = None,
) -> DetourCapstone:
    """Adversary: omit the theory-return artifact from Work 78."""

    capstone = build_detour_capstone() if capstone is None else capstone
    stages = tuple(
        replace(
            item,
            artifact_ids=tuple(
                artifact_id for artifact_id in item.artifact_ids
                if artifact_id != "theory.return"
            ),
        ) if item.work == 78 else item
        for item in capstone.stages
    )
    return replace(capstone, stages=stages)


def forge_premature_campaign_completion(
    capstone: DetourCapstone | None = None,
) -> DetourCapstone:
    """Adversary: inject a caller-fabricated signed review attestation."""

    capstone = build_detour_capstone() if capstone is None else capstone
    forged_review = IndependentReviewAttestation(
        IndependentReviewStatus.SIGNED_OFF,
        DETOUR_WORKS,
        "caller pretending to be an independent reviewer",
        capstone.structural_digest,
        "forged runtime attestation not recorded in the repository",
    )
    return replace(
        capstone,
        independent_review=forged_review,
        campaign_complete=True,
    )


def adversarial_forgery_panel(
    capstone: DetourCapstone | None = None,
) -> tuple[DetourCapstone, ...]:
    """Build all canonical Work-78 adversarial capstones."""

    capstone = build_detour_capstone() if capstone is None else capstone
    return (
        forge_promoted_conditional(capstone),
        forge_noncomposable_map_route(capstone),
        forge_wrong_work_payload_ownership(capstone),
        forge_relation_local_source_swap(capstone),
        forge_deleted_negative_result(capstone),
        forge_analogy_as_actual_map(capstone),
        forge_stage_artifact_omission(capstone),
        forge_premature_campaign_completion(capstone),
    )


def verify_adversarial_forgeries() -> bool:
    """Verify that the canonical artifact passes and every forgery fails."""

    try:
        canonical = build_detour_capstone()
        return canonical.verifies() and all(
            not item.verifies() for item in adversarial_forgery_panel(canonical)
        )
    except Exception:
        return False
