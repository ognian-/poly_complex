"""Work-89 proof-producing kernel answers.

This module turns the frozen Work-88 ``negative_for_M_total`` verdict into
endpoint-level certificates.  A request is admitted only for replayable
``CertifiedGBallObject`` endpoints with an exact equality of ``Phi`` and is
answered by exactly one of three disjoint types:

``Path``
    a fully ground path in a named, exhaustively generated finite induced
    universe, together with an exact shortest-path replay;
``Obstruction``
    an all-path derivation from the Work-87 ``(U, profile)`` invariant, never
    a failed search trace; or
``ScopedUnknown``
    an explicit refusal to turn missing global coverage (or finite induced
    disconnection) into a Boolean falsehood.

The selected Work-88 branch has no universal path compiler.  Finite paths are
therefore deliberately scoped to Work 87's named induced universes.  Their
ground occurrences nevertheless retain direction, inverse payload, empty
substitution, identity context, certificate dependencies, and every
intermediate canonical key.  A typed proof DAG admits sharing and has a
deterministic cycle-checking unroller.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import inspect
from pathlib import Path as FilePath
from typing import TypeAlias

import sympy as sp

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import geometric_kernel_classification as _work88
from . import kernel_falsifier as _work87
from .geometric_kernel_classification import (
    GeometricKernelVerdict,
    build_geometric_kernel_classification,
)
from .kernel_falsifier import (
    CertifiedGBallObject,
    FROZEN_STRUCTURAL_IDS,
    FROZEN_VERTICAL_IDS,
    FROZEN_WORK85_TOTAL_DIGEST,
    FiniteUniverseCertificate,
    FixedPresentationInvariantCertificate,
    SchemaProofScope,
    UniverseEdge,
    UniverseStage,
    build_finite_universe,
    certified_gball_object,
    fixed_presentation_invariant,
    independent_boundary_profile,
    independent_occurrences,
    independent_phi,
    parametric_cancellation_certificate,
)


__all__ = [
    "FROZEN_WORK87_SOURCE_SHA256",
    "FROZEN_WORK88_SOURCE_SHA256",
    "REQUIRED_WORK87_EXPORTS",
    "REQUIRED_WORK88_EXPORTS",
    "WORK79_ENDPOINT_ISOMORPHISM_CONTRACT",
    "GROUND_CONTEXT",
    "AnswerKind",
    "GroundDirection",
    "DagNodeKind",
    "UnknownReason",
    "Work89SourceBinding",
    "CertifiedEndpointBinding",
    "InducedEndpointBinding",
    "EqualPhiEvidence",
    "KernelPathRequest",
    "GroundMoveOccurrence",
    "ProofDAGNode",
    "GroundProofDAG",
    "InducedBFSReplay",
    "LiteralEndpointMatch",
    "Path",
    "InvariantDerivation",
    "Obstruction",
    "ScopedUnknown",
    "KernelAnswer",
    "ParametricObstructionCompiler",
    "ProofDAGSharingCertificate",
    "work89_source_binding",
    "bind_certified_endpoint",
    "build_induced_endpoint",
    "replay_named_induced_universe",
    "make_request",
    "make_induced_request",
    "answer_request",
    "validate_answer",
    "unroll_proof_dag",
    "replay_induced_bfs",
    "replay_path",
    "compile_cancellation_obstruction",
    "parametric_obstruction_compiler",
    "build_sharing_fixture",
]


# These two constants are the only dependency pins that need refreshing when
# a reviewed Work-87/88 source receives a final nonsemantic freeze edit.
FROZEN_WORK87_SOURCE_SHA256 = (
    "fb4398b21cdf67d4828e2b97754c5ee24df7e1774b701994be378e5a77b174c9"
)
FROZEN_WORK88_SOURCE_SHA256 = (
    "194ae2a258ca1c1eee2367fd4a28b00dd07f2eb53b1606982a44f75974d2b110"
)

REQUIRED_WORK87_EXPORTS = (
    "CertifiedGBallObject",
    "FROZEN_STRUCTURAL_IDS",
    "FROZEN_VERTICAL_IDS",
    "FROZEN_WORK85_TOTAL_DIGEST",
    "FiniteUniverseCertificate",
    "FixedPresentationInvariantCertificate",
    "FrozenTotalPath",
    "FrozenTotalStep",
    "SchemaProofScope",
    "UniverseEdge",
    "UniverseStage",
    "build_finite_universe",
    "certified_gball_object",
    "fixed_presentation_invariant",
    "independent_boundary_profile",
    "independent_occurrences",
    "independent_phi",
    "parametric_cancellation_certificate",
)
REQUIRED_WORK88_EXPORTS = (
    "GeometricKernelVerdict",
    "GeometricKernelClassification",
    "build_geometric_kernel_classification",
    "replay_counterfamily",
)

WORK79_ENDPOINT_ISOMORPHISM_CONTRACT = (
    "literal semantic snapshot and literal oriented carrier state; only the "
    "replayable certification history may differ"
)
GROUND_CONTEXT = "identity-on-whole-certified-carrier"
GROUND_WHISKER = "identity-whisker"
EXACT_PHI_THEORY = "expanded integral polynomial srepr equality"

TETRA_FACE_CYCLES = (
    (1, 2, 3),
    (0, 3, 2),
    (0, 1, 3),
    (0, 2, 1),
)

StateKey: TypeAlias = tuple[
    tuple[int, int, int, int],
    tuple[tuple[int, int, int, int], ...],
]


def _sha256(payload: object) -> str:
    return hashlib.sha256(repr(payload).encode("utf-8")).hexdigest()


def _source_sha256(module: object) -> str:
    source = inspect.getsourcefile(module)
    if source is None:
        raise ValueError("dependency source path is unavailable")
    return hashlib.sha256(FilePath(source).read_bytes()).hexdigest()


def _is_digest(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _exact_nonnegative(value: object, noun: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{noun} must be one exact integer")
    if value < 0:
        raise ValueError(f"{noun} must be nonnegative")
    return value


@lru_cache(maxsize=None)
def _finite_universe(stage: UniverseStage) -> FiniteUniverseCertificate:
    """Replay a named Work-87 universe once per process.

    ``build_finite_universe`` intentionally performs an uncached recognition
    replay on every public call.  Work 89 has many nested immutable
    validators, so they share the single fully replayed result rather than
    silently weakening the replay or repeating a native recognition campaign
    for every field check.
    """

    if type(stage) is not UniverseStage:
        raise TypeError("finite universe cache needs one exact stage")
    return build_finite_universe(stage)


def replay_named_induced_universe(
    stage: UniverseStage,
) -> FiniteUniverseCertificate:
    """Return the once-per-process, fully replayed named Work-87 universe."""

    return _finite_universe(stage)


def _occurrence_digest(occurrence: bf.VerticalMoveOccurrence) -> str:
    if type(occurrence) is not bf.VerticalMoveOccurrence or not occurrence.verifies():
        raise TypeError("occurrence digest needs one replayable vertical occurrence")
    return _sha256((
        "work89-live-vertical-occurrence-v1",
        occurrence.kind.value,
        occurrence.source.digest,
        occurrence.target.digest,
        occurrence.site,
        occurrence.inverse_site,
        occurrence.guard.digest,
        occurrence.inverse_occurrence.source_digest,
        occurrence.inverse_occurrence.target_digest,
        occurrence.schema_digest,
        occurrence.preservation_theorem,
    ))


def _endpoint_state_key(value: CertifiedGBallObject) -> tuple[str, tuple[tuple[int, ...], ...]]:
    return (
        value.semantic_macroball.digest,
        value.certified_fibre.current.oriented_tetrahedra,
    )


class AnswerKind(str, Enum):
    PATH = "Path"
    OBSTRUCTION = "Obstruction"
    SCOPED_UNKNOWN = "ScopedUnknown"


class GroundDirection(str, Enum):
    FORWARD = "forward"
    REVERSE = "reverse"


class DagNodeKind(str, Enum):
    IDENTITY = "identity"
    STEP = "ground-step"
    CONCAT = "concatenation"


class UnknownReason(str, Enum):
    GLOBAL_COMPILER_UNAVAILABLE = "global-compiler-unavailable"
    NO_PATH_IN_NAMED_INDUCED_UNIVERSE = "no-path-in-named-induced-universe"


@dataclass(frozen=True)
class Work89SourceBinding:
    work87_source_sha256: str
    work88_source_sha256: str
    required_work87_exports: tuple[str, ...]
    required_work88_exports: tuple[str, ...]
    presentation_digest: str
    classification_digest: str
    invariant_digest: str
    selected_verdict: GeometricKernelVerdict
    binding_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-source-binding-v1",
            self.work87_source_sha256,
            self.work88_source_sha256,
            self.required_work87_exports,
            self.required_work88_exports,
            self.presentation_digest,
            self.classification_digest,
            self.invariant_digest,
            self.selected_verdict.value,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            self.work87_source_sha256 != FROZEN_WORK87_SOURCE_SHA256
            or self.work88_source_sha256 != FROZEN_WORK88_SOURCE_SHA256
            or _source_sha256(_work87) != self.work87_source_sha256
            or _source_sha256(_work88) != self.work88_source_sha256
            or self.required_work87_exports != REQUIRED_WORK87_EXPORTS
            or self.required_work88_exports != REQUIRED_WORK88_EXPORTS
            or len(set(self.required_work87_exports)) != len(self.required_work87_exports)
            or len(set(self.required_work88_exports)) != len(self.required_work88_exports)
            or any(name not in _work87.__all__ or not hasattr(_work87, name)
                   for name in self.required_work87_exports)
            or any(name not in _work88.__all__ or not hasattr(_work88, name)
                   for name in self.required_work88_exports)
            or self.presentation_digest != FROZEN_WORK85_TOTAL_DIGEST
            or self.selected_verdict is not GeometricKernelVerdict.NEGATIVE_FOR_M_TOTAL
            or self.binding_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            classification = build_geometric_kernel_classification()
            invariant = fixed_presentation_invariant()
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            classification.verifies()
            and classification.decision.verdict is self.selected_verdict
            and classification.classification_digest == self.classification_digest
            and classification.scope.presentation_digest == self.presentation_digest
            and invariant.verifies()
            and invariant.certificate_digest == self.invariant_digest
        )


@lru_cache(maxsize=1)
def work89_source_binding() -> Work89SourceBinding:
    classification = build_geometric_kernel_classification()
    invariant = fixed_presentation_invariant()
    provisional = Work89SourceBinding(
        FROZEN_WORK87_SOURCE_SHA256,
        FROZEN_WORK88_SOURCE_SHA256,
        REQUIRED_WORK87_EXPORTS,
        REQUIRED_WORK88_EXPORTS,
        FROZEN_WORK85_TOTAL_DIGEST,
        classification.classification_digest,
        invariant.certificate_digest,
        GeometricKernelVerdict.NEGATIVE_FOR_M_TOTAL,
        "",
    )
    result = Work89SourceBinding(
        provisional.work87_source_sha256,
        provisional.work88_source_sha256,
        provisional.required_work87_exports,
        provisional.required_work88_exports,
        provisional.presentation_digest,
        provisional.classification_digest,
        provisional.invariant_digest,
        provisional.selected_verdict,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-89 source binding failed final Work-87/88 replay")
    return result


@dataclass(frozen=True)
class CertifiedEndpointBinding:
    endpoint: CertifiedGBallObject
    semantic_digest: str
    semantic_snapshot_digest: str
    carrier_state_digest: str
    canonical_key: tuple[str, tuple[tuple[int, ...], ...]]
    history_occurrence_digests: tuple[str, ...]
    locally_replayable_certificate: bool
    trusted_recognition_used_as_certificate: bool
    binding_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-certified-endpoint-binding-v1",
            self.endpoint.object_digest,
            self.semantic_digest,
            self.semantic_snapshot_digest,
            self.carrier_state_digest,
            self.canonical_key,
            self.history_occurrence_digests,
            self.locally_replayable_certificate,
            self.trusted_recognition_used_as_certificate,
        )

    def verifies(self) -> bool:
        if (
            type(self.endpoint) is not CertifiedGBallObject
            or not self.endpoint.verifies()
            or not _is_digest(self.semantic_digest)
            or self.semantic_snapshot_digest != self.endpoint.semantic_macroball.digest
            or self.carrier_state_digest != self.endpoint.certified_fibre.current.digest
            or self.canonical_key != _endpoint_state_key(self.endpoint)
            or type(self.history_occurrence_digests) is not tuple
            or type(self.locally_replayable_certificate) is not bool
            or self.locally_replayable_certificate is not True
            or type(self.trusted_recognition_used_as_certificate) is not bool
            or self.trusted_recognition_used_as_certificate is not False
            or self.binding_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            sphere = self.endpoint.semantic_macroball.rebuild().semantic
            history = tuple(_occurrence_digest(row)
                            for row in self.endpoint.certified_fibre.steps)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            sphere.canonical_digest() == self.semantic_digest
            and history == self.history_occurrence_digests
            and self.endpoint.certified_fibre.verifies()
        )


def bind_certified_endpoint(endpoint: CertifiedGBallObject) -> CertifiedEndpointBinding:
    if type(endpoint) is not CertifiedGBallObject or not endpoint.verifies():
        raise TypeError("Work-89 requests need replayable CertifiedGBallObject endpoints")
    sphere = endpoint.semantic_macroball.rebuild().semantic
    provisional = CertifiedEndpointBinding(
        endpoint,
        sphere.canonical_digest(),
        endpoint.semantic_macroball.digest,
        endpoint.certified_fibre.current.digest,
        _endpoint_state_key(endpoint),
        tuple(_occurrence_digest(row) for row in endpoint.certified_fibre.steps),
        True,
        False,
        "",
    )
    result = CertifiedEndpointBinding(
        provisional.endpoint,
        provisional.semantic_digest,
        provisional.semantic_snapshot_digest,
        provisional.carrier_state_digest,
        provisional.canonical_key,
        provisional.history_occurrence_digests,
        provisional.locally_replayable_certificate,
        provisional.trusted_recognition_used_as_certificate,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("certified endpoint binding failed replay")
    return result


@dataclass(frozen=True)
class InducedEndpointBinding:
    endpoint: CertifiedEndpointBinding
    stage: UniverseStage
    universe_digest: str
    state_key: StateKey
    state_record_digest: str
    construction_certificate_digest: str
    history_depth: int
    exact_named_universe_member: bool
    binding_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-induced-endpoint-binding-v1",
            self.endpoint.binding_digest,
            self.stage.value,
            self.universe_digest,
            self.state_key,
            self.state_record_digest,
            self.construction_certificate_digest,
            self.history_depth,
            self.exact_named_universe_member,
        )

    def verifies(self) -> bool:
        if (
            not self.endpoint.verifies()
            or type(self.stage) is not UniverseStage
            or not _is_digest(self.universe_digest)
            or type(self.state_key) is not tuple
            or not _is_digest(self.state_record_digest)
            or not _is_digest(self.construction_certificate_digest)
            or type(self.history_depth) is not int
            or self.history_depth not in (0, 1)
            or type(self.exact_named_universe_member) is not bool
            or self.exact_named_universe_member is not True
            or self.binding_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            universe = _finite_universe(self.stage)
            rows = tuple(row for row in universe.states if row.state_key == self.state_key)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        if len(rows) != 1:
            return False
        row = rows[0]
        return (
            universe.certificate_digest == self.universe_digest
            and row.state_digest == self.state_record_digest
            and row.certificate_digest == self.construction_certificate_digest
            and row.history_depth == self.history_depth
            and row.production_state_digest == self.endpoint.carrier_state_digest
            and self.state_key[1]
            == self.endpoint.endpoint.certified_fibre.current.oriented_tetrahedra
            and len(self.endpoint.history_occurrence_digests) == self.history_depth
        )


def _label_from_code(code: int) -> am.AtomicLabel:
    if type(code) is not int or code not in (0, 1, 2, 3):
        raise ValueError("finite tetrahedral labels use exact codes 0,1,2,3")
    return {
        0: am.AtomicLabel.zero(),
        1: am.AtomicLabel.one(),
        2: am.AtomicLabel.neg_one(),
        3: am.AtomicLabel.atom(0),
    }[code]


def _sphere_for_seed(seed_key: tuple[int, int, int, int]) -> am.SemanticSphere:
    if (
        type(seed_key) is not tuple
        or len(seed_key) != 4
        or any(type(code) is not int for code in seed_key)
    ):
        raise TypeError("finite endpoint seed must be one exact four-label key")
    return am.SemanticSphere(
        tuple(am.SemanticVertex(index, _label_from_code(code))
              for index, code in enumerate(seed_key)),
        tuple(am.SemanticFace(index, cycle)
              for index, cycle in enumerate(TETRA_FACE_CYCLES)),
        f"work87-seed-{seed_key}",
    )


def _schema_identifier(kind: bf.VerticalMoveKind) -> str:
    matches = tuple(row.identifier for row in bf.M_V if row.kind is kind)
    if len(matches) != 1:
        raise AssertionError("frozen vertical kind lost its unique schema")
    return matches[0]


def _live_occurrence_for_edge(
    source: bf.FibreState,
    target_key: StateKey,
    edge: UniverseEdge,
    direction: GroundDirection,
) -> bf.VerticalMoveOccurrence:
    if source.oriented_tetrahedra != (
        edge.source_key[1] if direction is GroundDirection.FORWARD
        else edge.target_key[1]
    ):
        raise ValueError("ground edge is spliced onto the wrong live carrier")
    expected_schema = (
        edge.schema_identifier if direction is GroundDirection.FORWARD
        else edge.inverse_schema_identifier
    )
    expected_site = edge.site if direction is GroundDirection.FORWARD else edge.inverse_site
    expected_guard = (
        edge.guard_digest if direction is GroundDirection.FORWARD
        else edge.inverse_guard_digest
    )
    matches = tuple(
        occurrence for occurrence in bf.vertical_neighbors(source)
        if _schema_identifier(occurrence.kind) == expected_schema
        and occurrence.site == expected_site
        and occurrence.guard.digest == expected_guard
        and occurrence.target.oriented_tetrahedra == target_key[1]
    )
    if len(matches) != 1:
        raise AssertionError("finite ground edge did not replay to one live occurrence")
    return matches[0]


def build_induced_endpoint(
    stage: UniverseStage,
    state_key: StateKey,
) -> InducedEndpointBinding:
    if type(stage) is not UniverseStage:
        raise TypeError("induced endpoint needs one exact UniverseStage")
    universe = _finite_universe(stage)
    rows = tuple(row for row in universe.states if row.state_key == state_key)
    if len(rows) != 1:
        raise ValueError("state key is not in the named finite induced universe")
    record = rows[0]
    sphere = _sphere_for_seed(record.seed_key)
    root = bf.canonical_fibre_carrier(sphere)
    if record.history_depth == 0:
        fibre = root
    else:
        edges = tuple(edge for edge in universe.edges
                      if edge.target_key == record.state_key)
        if len(edges) != 1:
            raise AssertionError("one-Mv induced state lost its unique construction edge")
        occurrence = _live_occurrence_for_edge(
            root.current, record.state_key, edges[0], GroundDirection.FORWARD
        )
        fibre = bf.transport_vertical(root, occurrence)
    endpoint = bind_certified_endpoint(certified_gball_object(fibre))
    provisional = InducedEndpointBinding(
        endpoint,
        stage,
        universe.certificate_digest,
        record.state_key,
        record.state_digest,
        record.certificate_digest,
        record.history_depth,
        True,
        "",
    )
    result = InducedEndpointBinding(
        provisional.endpoint,
        provisional.stage,
        provisional.universe_digest,
        provisional.state_key,
        provisional.state_record_digest,
        provisional.construction_certificate_digest,
        provisional.history_depth,
        provisional.exact_named_universe_member,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("induced endpoint failed exact certificate replay")
    return result


@dataclass(frozen=True)
class EqualPhiEvidence:
    source_endpoint_digest: str
    target_endpoint_digest: str
    source_phi_srepr: str
    target_phi_srepr: str
    exact_theory: str
    equality_replayed: bool
    evidence_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-exact-Phi-equality-v1",
            self.source_endpoint_digest,
            self.target_endpoint_digest,
            self.source_phi_srepr,
            self.target_phi_srepr,
            self.exact_theory,
            self.equality_replayed,
        )

    def verifies(
        self,
        source: CertifiedEndpointBinding,
        target: CertifiedEndpointBinding,
    ) -> bool:
        if (
            not source.verifies()
            or not target.verifies()
            or self.source_endpoint_digest != source.binding_digest
            or self.target_endpoint_digest != target.binding_digest
            or self.exact_theory != EXACT_PHI_THEORY
            or type(self.equality_replayed) is not bool
            or self.equality_replayed is not True
            or self.evidence_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            source_sphere = source.endpoint.semantic_macroball.rebuild().semantic
            target_sphere = target.endpoint.semantic_macroball.rebuild().semantic
            source_phi = sp.srepr(sp.expand(independent_phi(source_sphere)))
            target_phi = sp.srepr(sp.expand(independent_phi(target_sphere)))
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            self.source_phi_srepr == source.endpoint.phi_srepr == source_phi
            and self.target_phi_srepr == target.endpoint.phi_srepr == target_phi
            and source_phi == target_phi
        )


def _equal_phi_evidence(
    source: CertifiedEndpointBinding,
    target: CertifiedEndpointBinding,
) -> EqualPhiEvidence:
    if not source.verifies() or not target.verifies():
        raise TypeError("Phi evidence needs two certified endpoint bindings")
    if source.endpoint.phi_srepr != target.endpoint.phi_srepr:
        raise ValueError("Work-89 path requests require exact equal-Phi endpoints")
    provisional = EqualPhiEvidence(
        source.binding_digest,
        target.binding_digest,
        source.endpoint.phi_srepr,
        target.endpoint.phi_srepr,
        EXACT_PHI_THEORY,
        True,
        "",
    )
    return EqualPhiEvidence(
        provisional.source_endpoint_digest,
        provisional.target_endpoint_digest,
        provisional.source_phi_srepr,
        provisional.target_phi_srepr,
        provisional.exact_theory,
        provisional.equality_replayed,
        _sha256(provisional.canonical_payload),
    )


@dataclass(frozen=True)
class KernelPathRequest:
    source_binding_digest: str
    source: CertifiedEndpointBinding
    target_binding_digest: str
    target: CertifiedEndpointBinding
    equality: EqualPhiEvidence
    source_dependency_digest: str
    presentation_digest: str
    induced_stage: UniverseStage | None
    induced_universe_digest: str | None
    induced_source: InducedEndpointBinding | None
    induced_target: InducedEndpointBinding | None
    requests_global_answer: bool
    request_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-kernel-path-request-v1",
            self.source_binding_digest,
            self.source.binding_digest,
            self.target_binding_digest,
            self.target.binding_digest,
            self.equality.evidence_digest,
            self.source_dependency_digest,
            self.presentation_digest,
            None if self.induced_stage is None else self.induced_stage.value,
            self.induced_universe_digest,
            None if self.induced_source is None else self.induced_source.binding_digest,
            None if self.induced_target is None else self.induced_target.binding_digest,
            self.requests_global_answer,
        )

    def verifies(self) -> bool:
        if (
            self.source_binding_digest != self.source.binding_digest
            or self.target_binding_digest != self.target.binding_digest
            or not self.source.verifies()
            or not self.target.verifies()
            or not self.equality.verifies(self.source, self.target)
            or self.source_dependency_digest != work89_source_binding().binding_digest
            or self.presentation_digest != FROZEN_WORK85_TOTAL_DIGEST
            or type(self.requests_global_answer) is not bool
            or self.requests_global_answer is not True
            or self.request_digest != _sha256(self.canonical_payload)
        ):
            return False
        induced_presence = (
            self.induced_stage is not None,
            self.induced_universe_digest is not None,
            self.induced_source is not None,
            self.induced_target is not None,
        )
        if not any(induced_presence):
            return True
        return (
            all(induced_presence)
            and type(self.induced_stage) is UniverseStage
            and _is_digest(self.induced_universe_digest)
            and type(self.induced_source) is InducedEndpointBinding
            and self.induced_source.verifies()
            and type(self.induced_target) is InducedEndpointBinding
            and self.induced_target.verifies()
            and self.induced_source.stage is self.induced_stage
            and self.induced_target.stage is self.induced_stage
            and self.induced_source.universe_digest == self.induced_universe_digest
            and self.induced_target.universe_digest == self.induced_universe_digest
            and self.induced_source.endpoint == self.source
            and self.induced_target.endpoint == self.target
        )


def _seal_request(provisional: KernelPathRequest) -> KernelPathRequest:
    return KernelPathRequest(
        provisional.source_binding_digest,
        provisional.source,
        provisional.target_binding_digest,
        provisional.target,
        provisional.equality,
        provisional.source_dependency_digest,
        provisional.presentation_digest,
        provisional.induced_stage,
        provisional.induced_universe_digest,
        provisional.induced_source,
        provisional.induced_target,
        provisional.requests_global_answer,
        _sha256(provisional.canonical_payload),
    )


def make_request(
    source: CertifiedGBallObject,
    target: CertifiedGBallObject,
) -> KernelPathRequest:
    source_binding = bind_certified_endpoint(source)
    target_binding = bind_certified_endpoint(target)
    provisional = KernelPathRequest(
        source_binding.binding_digest,
        source_binding,
        target_binding.binding_digest,
        target_binding,
        _equal_phi_evidence(source_binding, target_binding),
        work89_source_binding().binding_digest,
        FROZEN_WORK85_TOTAL_DIGEST,
        None,
        None,
        None,
        None,
        True,
        "",
    )
    result = _seal_request(provisional)
    if not result.verifies():
        raise AssertionError("global Work-89 request failed exact admission")
    return result


def make_induced_request(
    source: InducedEndpointBinding,
    target: InducedEndpointBinding,
) -> KernelPathRequest:
    if (
        type(source) is not InducedEndpointBinding
        or type(target) is not InducedEndpointBinding
        or not source.verifies()
        or not target.verifies()
        or source.stage is not target.stage
        or source.universe_digest != target.universe_digest
    ):
        raise ValueError("induced request endpoints must inhabit one named universe")
    provisional = KernelPathRequest(
        source.endpoint.binding_digest,
        source.endpoint,
        target.endpoint.binding_digest,
        target.endpoint,
        _equal_phi_evidence(source.endpoint, target.endpoint),
        work89_source_binding().binding_digest,
        FROZEN_WORK85_TOTAL_DIGEST,
        source.stage,
        source.universe_digest,
        source,
        target,
        True,
        "",
    )
    result = _seal_request(provisional)
    if not result.verifies():
        raise AssertionError("induced Work-89 request failed exact admission")
    return result


@dataclass(frozen=True)
class GroundMoveOccurrence:
    universe_digest: str
    undirected_edge_digest: str
    direction: GroundDirection
    schema_identifier: str
    inverse_schema_identifier: str
    source_key: StateKey
    target_key: StateKey
    site: tuple[int, ...]
    inverse_site: tuple[int, ...]
    guard_digest: str
    inverse_guard_digest: str
    occurrence_payload_digest: str
    inverse_payload_digest: str
    substitution: tuple[tuple[str, str], ...]
    context_embedding: str
    whisker: str
    context_generators: tuple[str, ...]
    certificate_dependencies: tuple[str, ...]
    occurrence_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-ground-Mv-occurrence-v1",
            self.universe_digest,
            self.undirected_edge_digest,
            self.direction.value,
            self.schema_identifier,
            self.inverse_schema_identifier,
            self.source_key,
            self.target_key,
            self.site,
            self.inverse_site,
            self.guard_digest,
            self.inverse_guard_digest,
            self.occurrence_payload_digest,
            self.inverse_payload_digest,
            self.substitution,
            self.context_embedding,
            self.whisker,
            self.context_generators,
            self.certificate_dependencies,
        )

    def verifies(
        self,
        universe: FiniteUniverseCertificate,
        invariant: FixedPresentationInvariantCertificate,
    ) -> bool:
        if (
            type(universe) is not FiniteUniverseCertificate
            or self.universe_digest != universe.certificate_digest
            or type(invariant) is not FixedPresentationInvariantCertificate
            or not invariant.verifies()
            or type(self.direction) is not GroundDirection
            or self.schema_identifier not in FROZEN_VERTICAL_IDS
            or self.inverse_schema_identifier not in FROZEN_VERTICAL_IDS
            or type(self.site) is not tuple
            or type(self.inverse_site) is not tuple
            or any(type(value) is not int or value < 0
                   for value in self.site + self.inverse_site)
            or not _is_digest(self.guard_digest)
            or not _is_digest(self.inverse_guard_digest)
            or not _is_digest(self.occurrence_payload_digest)
            or not _is_digest(self.inverse_payload_digest)
            or self.substitution != ()
            or self.context_embedding != GROUND_CONTEXT
            or self.whisker != GROUND_WHISKER
            or self.context_generators != ()
            or len(self.certificate_dependencies) != 5
            or any(not _is_digest(row) for row in self.certificate_dependencies)
            or self.occurrence_digest != _sha256(self.canonical_payload)
        ):
            return False
        matches = tuple(edge for edge in universe.edges
                        if edge.undirected_edge_digest == self.undirected_edge_digest)
        if len(matches) != 1:
            return False
        edge = matches[0]
        state_by_key = {row.state_key: row for row in universe.states}
        if self.source_key not in state_by_key or self.target_key not in state_by_key:
            return False
        if self.direction is GroundDirection.FORWARD:
            expected = (
                edge.schema_identifier,
                edge.inverse_schema_identifier,
                edge.source_key,
                edge.target_key,
                edge.site,
                edge.inverse_site,
                edge.guard_digest,
                edge.inverse_guard_digest,
                edge.forward_occurrence_digest,
                edge.inverse_occurrence_digest,
            )
        else:
            expected = (
                edge.inverse_schema_identifier,
                edge.schema_identifier,
                edge.target_key,
                edge.source_key,
                edge.inverse_site,
                edge.site,
                edge.inverse_guard_digest,
                edge.guard_digest,
                edge.inverse_occurrence_digest,
                edge.forward_occurrence_digest,
            )
        actual = (
            self.schema_identifier,
            self.inverse_schema_identifier,
            self.source_key,
            self.target_key,
            self.site,
            self.inverse_site,
            self.guard_digest,
            self.inverse_guard_digest,
            self.occurrence_payload_digest,
            self.inverse_payload_digest,
        )
        return (
            actual == expected
            and self.certificate_dependencies == (
                universe.certificate_digest,
                state_by_key[self.source_key].certificate_digest,
                state_by_key[self.target_key].certificate_digest,
                edge.undirected_edge_digest,
                invariant.certificate_digest,
            )
        )


def _ground_occurrence(
    universe: FiniteUniverseCertificate,
    edge: UniverseEdge,
    direction: GroundDirection,
    invariant: FixedPresentationInvariantCertificate,
) -> GroundMoveOccurrence:
    state_by_key = {row.state_key: row for row in universe.states}
    if direction is GroundDirection.FORWARD:
        data = (
            edge.schema_identifier, edge.inverse_schema_identifier,
            edge.source_key, edge.target_key, edge.site, edge.inverse_site,
            edge.guard_digest, edge.inverse_guard_digest,
            edge.forward_occurrence_digest, edge.inverse_occurrence_digest,
        )
    else:
        data = (
            edge.inverse_schema_identifier, edge.schema_identifier,
            edge.target_key, edge.source_key, edge.inverse_site, edge.site,
            edge.inverse_guard_digest, edge.guard_digest,
            edge.inverse_occurrence_digest, edge.forward_occurrence_digest,
        )
    provisional = GroundMoveOccurrence(
        universe.certificate_digest,
        edge.undirected_edge_digest,
        direction,
        *data,
        (),
        GROUND_CONTEXT,
        GROUND_WHISKER,
        (),
        (
            universe.certificate_digest,
            state_by_key[data[2]].certificate_digest,
            state_by_key[data[3]].certificate_digest,
            edge.undirected_edge_digest,
            invariant.certificate_digest,
        ),
        "",
    )
    result = GroundMoveOccurrence(
        provisional.universe_digest,
        provisional.undirected_edge_digest,
        provisional.direction,
        provisional.schema_identifier,
        provisional.inverse_schema_identifier,
        provisional.source_key,
        provisional.target_key,
        provisional.site,
        provisional.inverse_site,
        provisional.guard_digest,
        provisional.inverse_guard_digest,
        provisional.occurrence_payload_digest,
        provisional.inverse_payload_digest,
        provisional.substitution,
        provisional.context_embedding,
        provisional.whisker,
        provisional.context_generators,
        provisional.certificate_dependencies,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(universe, invariant):
        raise AssertionError("ground occurrence failed complete payload replay")
    return result


@dataclass(frozen=True)
class ProofDAGNode:
    node_id: str
    kind: DagNodeKind
    source_key: StateKey
    target_key: StateKey
    occurrence: GroundMoveOccurrence | None
    dependencies: tuple[str, ...]
    node_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-proof-DAG-node-v1",
            self.node_id,
            self.kind.value,
            self.source_key,
            self.target_key,
            None if self.occurrence is None else self.occurrence.occurrence_digest,
            self.dependencies,
        )

    def verifies_local(
        self,
        universe: FiniteUniverseCertificate,
        invariant: FixedPresentationInvariantCertificate,
    ) -> bool:
        if (
            not _is_digest(self.node_id)
            or type(self.kind) is not DagNodeKind
            or type(self.dependencies) is not tuple
            or any(not _is_digest(row) for row in self.dependencies)
            or self.node_digest != _sha256(self.canonical_payload)
        ):
            return False
        if self.kind is DagNodeKind.IDENTITY:
            return (
                self.source_key == self.target_key
                and self.occurrence is None
                and self.dependencies == ()
            )
        if self.kind is DagNodeKind.STEP:
            return (
                type(self.occurrence) is GroundMoveOccurrence
                and self.occurrence.verifies(universe, invariant)
                and self.source_key == self.occurrence.source_key
                and self.target_key == self.occurrence.target_key
                and self.dependencies == ()
            )
        return self.occurrence is None and bool(self.dependencies)


def _seal_node(provisional: ProofDAGNode) -> ProofDAGNode:
    return ProofDAGNode(
        provisional.node_id,
        provisional.kind,
        provisional.source_key,
        provisional.target_key,
        provisional.occurrence,
        provisional.dependencies,
        _sha256(provisional.canonical_payload),
    )


@dataclass(frozen=True)
class GroundProofDAG:
    universe_digest: str
    nodes: tuple[ProofDAGNode, ...]
    root_node_id: str
    source_key: StateKey
    target_key: StateKey
    unrolled_occurrence_digests: tuple[str, ...]
    unique_ground_step_nodes: int
    unrolled_length: int
    has_shared_subpath: bool
    deterministic_unrolling: bool
    dag_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-ground-proof-DAG-v1",
            self.universe_digest,
            tuple(row.node_digest for row in self.nodes),
            self.root_node_id,
            self.source_key,
            self.target_key,
            self.unrolled_occurrence_digests,
            self.unique_ground_step_nodes,
            self.unrolled_length,
            self.has_shared_subpath,
            self.deterministic_unrolling,
        )

    def verifies(
        self,
        universe: FiniteUniverseCertificate,
        invariant: FixedPresentationInvariantCertificate,
    ) -> bool:
        if (
            self.universe_digest != universe.certificate_digest
            or type(self.nodes) is not tuple
            or not self.nodes
            or any(type(row) is not ProofDAGNode
                   or not row.verifies_local(universe, invariant)
                   for row in self.nodes)
            or len({row.node_id for row in self.nodes}) != len(self.nodes)
            or self.root_node_id not in {row.node_id for row in self.nodes}
            or type(self.unique_ground_step_nodes) is not int
            or type(self.unrolled_length) is not int
            or type(self.has_shared_subpath) is not bool
            or type(self.deterministic_unrolling) is not bool
            or self.deterministic_unrolling is not True
            or self.dag_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            unrolled, shared = _unroll_nodes(self.nodes, self.root_node_id)
        except (TypeError, ValueError, KeyError):
            return False
        return (
            self.source_key == next(
                row.source_key for row in self.nodes if row.node_id == self.root_node_id
            )
            and self.target_key == next(
                row.target_key for row in self.nodes if row.node_id == self.root_node_id
            )
            and self.unrolled_occurrence_digests
            == tuple(row.occurrence_digest for row in unrolled)
            and self.unique_ground_step_nodes
            == sum(row.kind is DagNodeKind.STEP for row in self.nodes)
            and self.unrolled_length == len(unrolled)
            and self.has_shared_subpath is shared
        )


def _unroll_nodes(
    nodes: tuple[ProofDAGNode, ...],
    root_node_id: str,
) -> tuple[tuple[GroundMoveOccurrence, ...], bool]:
    by_id = {row.node_id: row for row in nodes}
    if len(by_id) != len(nodes) or root_node_id not in by_id:
        raise ValueError("proof DAG has duplicate or missing node identifiers")
    colour: dict[str, int] = {}
    memo: dict[str, tuple[GroundMoveOccurrence, ...]] = {}
    references: Counter[str] = Counter()

    def visit(identifier: str) -> tuple[GroundMoveOccurrence, ...]:
        if identifier not in by_id:
            raise KeyError("proof DAG names a missing dependency")
        if colour.get(identifier) == 1:
            raise ValueError("proof DAG contains a directed cycle")
        if colour.get(identifier) == 2:
            return memo[identifier]
        colour[identifier] = 1
        node = by_id[identifier]
        if node.kind is DagNodeKind.IDENTITY:
            result: tuple[GroundMoveOccurrence, ...] = ()
        elif node.kind is DagNodeKind.STEP:
            if type(node.occurrence) is not GroundMoveOccurrence:
                raise TypeError("ground-step DAG node lost its occurrence")
            result = (node.occurrence,)
        else:
            chunks = []
            cursor = node.source_key
            for dependency in node.dependencies:
                references[dependency] += 1
                child = by_id.get(dependency)
                if child is None or child.source_key != cursor:
                    raise ValueError("proof DAG concatenation is not endpoint composable")
                chunk = visit(dependency)
                chunks.extend(chunk)
                cursor = child.target_key
            if cursor != node.target_key:
                raise ValueError("proof DAG concatenation misses its literal target")
            result = tuple(chunks)
        colour[identifier] = 2
        memo[identifier] = result
        return result

    unrolled = visit(root_node_id)
    # A proof DAG is the rooted proof object, not a root path plus arbitrary
    # hidden certificate material.  Requiring exact reachability also forces
    # the cycle check over every stored node: an unreachable cyclic component
    # or unused leaf is rejected rather than ignored.
    if set(colour) != set(by_id):
        raise ValueError("proof DAG contains an unreachable stored node")
    return unrolled, any(count > 1 for count in references.values())


def unroll_proof_dag(
    dag: GroundProofDAG,
    stage: UniverseStage,
) -> tuple[GroundMoveOccurrence, ...]:
    if type(dag) is not GroundProofDAG or type(stage) is not UniverseStage:
        raise TypeError("DAG unrolling needs one exact proof DAG and universe stage")
    universe = _finite_universe(stage)
    invariant = fixed_presentation_invariant()
    if not dag.verifies(universe, invariant):
        raise ValueError("proof DAG failed acyclicity or typed endpoint replay")
    result, _ = _unroll_nodes(dag.nodes, dag.root_node_id)
    return result


def _build_dag(
    universe: FiniteUniverseCertificate,
    occurrences: tuple[GroundMoveOccurrence, ...],
    source_key: StateKey,
    target_key: StateKey,
    *,
    dependency_order: tuple[int, ...] | None = None,
) -> GroundProofDAG:
    invariant = fixed_presentation_invariant()
    leaves: list[ProofDAGNode] = []
    leaf_id_by_occurrence: dict[str, str] = {}
    occurrence_by_index: list[str] = []
    for occurrence in occurrences:
        existing = leaf_id_by_occurrence.get(occurrence.occurrence_digest)
        if existing is None:
            identifier = _sha256((
                "work89-proof-DAG-step-id-v1", occurrence.occurrence_digest
            ))
            node = _seal_node(ProofDAGNode(
                identifier,
                DagNodeKind.STEP,
                occurrence.source_key,
                occurrence.target_key,
                occurrence,
                (),
                "",
            ))
            leaves.append(node)
            leaf_id_by_occurrence[occurrence.occurrence_digest] = identifier
            existing = identifier
        occurrence_by_index.append(existing)
    if dependency_order is not None:
        if (
            type(dependency_order) is not tuple
            or any(type(index) is not int or not 0 <= index < len(occurrences)
                   for index in dependency_order)
        ):
            raise ValueError("proof DAG dependency order contains a foreign leaf")
        dependency_ids = tuple(occurrence_by_index[index] for index in dependency_order)
        expected_occurrences = tuple(occurrences[index] for index in dependency_order)
    else:
        dependency_ids = tuple(occurrence_by_index)
        expected_occurrences = occurrences

    if not dependency_ids:
        root_id = _sha256(("work89-proof-DAG-identity-id-v1", source_key))
        root = _seal_node(ProofDAGNode(
            root_id, DagNodeKind.IDENTITY, source_key, target_key, None, (), ""
        ))
        nodes = (root,)
    elif len(dependency_ids) == 1:
        nodes = tuple(leaves)
        root_id = dependency_ids[0]
    else:
        root_id = _sha256((
            "work89-proof-DAG-concat-id-v1",
            source_key,
            target_key,
            dependency_ids,
        ))
        root = _seal_node(ProofDAGNode(
            root_id,
            DagNodeKind.CONCAT,
            source_key,
            target_key,
            None,
            dependency_ids,
            "",
        ))
        nodes = tuple(leaves) + (root,)
    provisional = GroundProofDAG(
        universe.certificate_digest,
        nodes,
        root_id,
        source_key,
        target_key,
        tuple(row.occurrence_digest for row in expected_occurrences),
        sum(row.kind is DagNodeKind.STEP for row in nodes),
        len(expected_occurrences),
        False,
        True,
        "",
    )
    try:
        _, sharing = _unroll_nodes(nodes, root_id)
    except (TypeError, ValueError, KeyError) as error:  # pragma: no cover - builder guard
        raise AssertionError("builder emitted an invalid proof DAG") from error
    provisional = GroundProofDAG(
        provisional.universe_digest,
        provisional.nodes,
        provisional.root_node_id,
        provisional.source_key,
        provisional.target_key,
        provisional.unrolled_occurrence_digests,
        provisional.unique_ground_step_nodes,
        provisional.unrolled_length,
        sharing,
        provisional.deterministic_unrolling,
        "",
    )
    result = GroundProofDAG(
        provisional.universe_digest,
        provisional.nodes,
        provisional.root_node_id,
        provisional.source_key,
        provisional.target_key,
        provisional.unrolled_occurrence_digests,
        provisional.unique_ground_step_nodes,
        provisional.unrolled_length,
        provisional.has_shared_subpath,
        provisional.deterministic_unrolling,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(universe, invariant):
        raise AssertionError("proof DAG failed deterministic unrolling")
    return result


def _global_identity_dag(
    canonical_key: tuple[str, tuple[tuple[int, ...], ...]],
    source_dependency_digest: str,
) -> GroundProofDAG:
    node_id = _sha256(("work89-global-identity-DAG-node-v1", canonical_key))
    node = _seal_node(ProofDAGNode(
        node_id,
        DagNodeKind.IDENTITY,
        canonical_key,  # type: ignore[arg-type]
        canonical_key,  # type: ignore[arg-type]
        None,
        (),
        "",
    ))
    provisional = GroundProofDAG(
        source_dependency_digest,
        (node,),
        node_id,
        canonical_key,  # type: ignore[arg-type]
        canonical_key,  # type: ignore[arg-type]
        (),
        0,
        0,
        False,
        True,
        "",
    )
    result = GroundProofDAG(
        provisional.universe_digest,
        provisional.nodes,
        provisional.root_node_id,
        provisional.source_key,
        provisional.target_key,
        provisional.unrolled_occurrence_digests,
        provisional.unique_ground_step_nodes,
        provisional.unrolled_length,
        provisional.has_shared_subpath,
        provisional.deterministic_unrolling,
        _sha256(provisional.canonical_payload),
    )
    if not _verifies_global_identity_dag(
        result, canonical_key, source_dependency_digest
    ):
        raise AssertionError("global identity proof DAG failed literal replay")
    return result


def _verifies_global_identity_dag(
    dag: GroundProofDAG,
    canonical_key: tuple[str, tuple[tuple[int, ...], ...]],
    source_dependency_digest: str,
) -> bool:
    if (
        type(dag) is not GroundProofDAG
        or dag.universe_digest != source_dependency_digest
        or len(dag.nodes) != 1
        or dag.root_node_id != dag.nodes[0].node_id
        or dag.source_key != canonical_key
        or dag.target_key != canonical_key
        or dag.unrolled_occurrence_digests != ()
        or dag.unique_ground_step_nodes != 0
        or dag.unrolled_length != 0
        or dag.has_shared_subpath is not False
        or dag.deterministic_unrolling is not True
        or dag.dag_digest != _sha256(dag.canonical_payload)
    ):
        return False
    node = dag.nodes[0]
    return (
        node.kind is DagNodeKind.IDENTITY
        and node.source_key == canonical_key
        and node.target_key == canonical_key
        and node.occurrence is None
        and node.dependencies == ()
        and node.node_digest == _sha256(node.canonical_payload)
    )


def _directed_adjacency(
    universe: FiniteUniverseCertificate,
    invariant: FixedPresentationInvariantCertificate,
) -> dict[StateKey, tuple[GroundMoveOccurrence, ...]]:
    adjacency: dict[StateKey, list[GroundMoveOccurrence]] = {
        row.state_key: [] for row in universe.states
    }
    for edge in universe.edges:
        forward = _ground_occurrence(
            universe, edge, GroundDirection.FORWARD, invariant
        )
        reverse = _ground_occurrence(
            universe, edge, GroundDirection.REVERSE, invariant
        )
        adjacency[forward.source_key].append(forward)
        adjacency[reverse.source_key].append(reverse)
    return {
        key: tuple(sorted(rows, key=lambda row: (
            row.target_key, row.schema_identifier, row.site,
            row.occurrence_payload_digest,
        )))
        for key, rows in adjacency.items()
    }


def _bfs_data(
    universe: FiniteUniverseCertificate,
    invariant: FixedPresentationInvariantCertificate,
    source_key: StateKey,
    target_key: StateKey,
) -> tuple[
    tuple[StateKey, ...],
    tuple[tuple[StateKey, int], ...],
    tuple[tuple[StateKey, StateKey, str], ...],
    tuple[GroundMoveOccurrence, ...] | None,
    str,
]:
    adjacency = _directed_adjacency(universe, invariant)
    if source_key not in adjacency or target_key not in adjacency:
        raise ValueError("BFS endpoints must lie in the named induced universe")
    adjacency_digest = _sha256((
        "work89-full-induced-adjacency-v1",
        tuple((key, tuple(row.occurrence_digest for row in adjacency[key]))
              for key in sorted(adjacency)),
    ))
    queue = deque([source_key])
    distance: dict[StateKey, int] = {source_key: 0}
    predecessor: dict[StateKey, tuple[StateKey, GroundMoveOccurrence]] = {}
    visited_order: list[StateKey] = []
    while queue:
        current = queue.popleft()
        visited_order.append(current)
        for occurrence in adjacency[current]:
            neighbor = occurrence.target_key
            if neighbor in distance:
                continue
            distance[neighbor] = distance[current] + 1
            predecessor[neighbor] = (current, occurrence)
            queue.append(neighbor)
    path: tuple[GroundMoveOccurrence, ...] | None
    if target_key not in distance:
        path = None
    else:
        reverse_path = []
        cursor = target_key
        while cursor != source_key:
            previous, occurrence = predecessor[cursor]
            reverse_path.append(occurrence)
            cursor = previous
        path = tuple(reversed(reverse_path))
    distance_rows = tuple(sorted(distance.items(), key=lambda row: row[0]))
    predecessor_rows = tuple(sorted(
        ((child, parent, occurrence.occurrence_digest)
         for child, (parent, occurrence) in predecessor.items()),
        key=lambda row: row[0],
    ))
    return (
        tuple(visited_order), distance_rows, predecessor_rows, path,
        adjacency_digest,
    )


@dataclass(frozen=True)
class InducedBFSReplay:
    stage: UniverseStage
    universe_digest: str
    source_key: StateKey
    target_key: StateKey
    adjacency_digest: str
    visited_order: tuple[StateKey, ...]
    distance_rows: tuple[tuple[StateKey, int], ...]
    predecessor_rows: tuple[tuple[StateKey, StateKey, str], ...]
    selected_occurrence_digests: tuple[str, ...]
    shortest_distance: int | None
    reachable_in_induced_universe: bool
    all_universe_states_loaded: bool
    all_universe_edges_loaded: bool
    pruning_reasons: tuple[str, ...]
    bfs_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-exact-induced-BFS-v1",
            self.stage.value,
            self.universe_digest,
            self.source_key,
            self.target_key,
            self.adjacency_digest,
            self.visited_order,
            self.distance_rows,
            self.predecessor_rows,
            self.selected_occurrence_digests,
            self.shortest_distance,
            self.reachable_in_induced_universe,
            self.all_universe_states_loaded,
            self.all_universe_edges_loaded,
            self.pruning_reasons,
        )

    def verifies(self) -> bool:
        if (
            type(self.stage) is not UniverseStage
            or not _is_digest(self.universe_digest)
            or type(self.reachable_in_induced_universe) is not bool
            or type(self.all_universe_states_loaded) is not bool
            or self.all_universe_states_loaded is not True
            or type(self.all_universe_edges_loaded) is not bool
            or self.all_universe_edges_loaded is not True
            or self.pruning_reasons != ()
            or self.bfs_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            universe = _finite_universe(self.stage)
            invariant = fixed_presentation_invariant()
            replay = _bfs_data(
                universe, invariant, self.source_key, self.target_key
            )
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        visited, distances, predecessors, path, adjacency_digest = replay
        expected_reachable = path is not None
        expected_distance = None if path is None else len(path)
        return (
            universe.certificate_digest == self.universe_digest
            and self.adjacency_digest == adjacency_digest
            and self.visited_order == visited
            and self.distance_rows == distances
            and self.predecessor_rows == predecessors
            and self.selected_occurrence_digests
            == (() if path is None else tuple(row.occurrence_digest for row in path))
            and self.shortest_distance == expected_distance
            and self.reachable_in_induced_universe is expected_reachable
        )


def _bfs_replay(
    universe: FiniteUniverseCertificate,
    source_key: StateKey,
    target_key: StateKey,
) -> tuple[InducedBFSReplay, tuple[GroundMoveOccurrence, ...] | None]:
    invariant = fixed_presentation_invariant()
    visited, distances, predecessors, path, adjacency_digest = _bfs_data(
        universe, invariant, source_key, target_key
    )
    provisional = InducedBFSReplay(
        universe.bound.stage,
        universe.certificate_digest,
        source_key,
        target_key,
        adjacency_digest,
        visited,
        distances,
        predecessors,
        () if path is None else tuple(row.occurrence_digest for row in path),
        None if path is None else len(path),
        path is not None,
        True,
        True,
        (),
        "",
    )
    result = InducedBFSReplay(
        provisional.stage,
        provisional.universe_digest,
        provisional.source_key,
        provisional.target_key,
        provisional.adjacency_digest,
        provisional.visited_order,
        provisional.distance_rows,
        provisional.predecessor_rows,
        provisional.selected_occurrence_digests,
        provisional.shortest_distance,
        provisional.reachable_in_induced_universe,
        provisional.all_universe_states_loaded,
        provisional.all_universe_edges_loaded,
        provisional.pruning_reasons,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("induced BFS transcript failed complete replay")
    return result, path


def replay_induced_bfs(
    stage: UniverseStage,
    source_key: StateKey,
    target_key: StateKey,
) -> InducedBFSReplay:
    """Replay complete BFS data for two states in one named universe."""

    if type(stage) is not UniverseStage:
        raise TypeError("induced BFS replay needs one exact universe stage")
    result, _ = _bfs_replay(_finite_universe(stage), source_key, target_key)
    return result


@dataclass(frozen=True)
class LiteralEndpointMatch:
    computed_terminal: CertifiedEndpointBinding
    requested_target_digest: str
    requested_target_canonical_key: tuple[str, tuple[tuple[int, ...], ...]]
    semantic_snapshot_literal: bool
    oriented_carrier_state_literal: bool
    certification_history_may_differ: bool
    work79_isomorphism_contract: str
    match_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-literal-endpoint-match-v1",
            self.computed_terminal.binding_digest,
            self.requested_target_digest,
            self.requested_target_canonical_key,
            self.semantic_snapshot_literal,
            self.oriented_carrier_state_literal,
            self.certification_history_may_differ,
            self.work79_isomorphism_contract,
        )

    def verifies(self, target: CertifiedEndpointBinding) -> bool:
        if (
            not self.computed_terminal.verifies()
            or not target.verifies()
            or self.requested_target_digest != target.binding_digest
            or self.requested_target_canonical_key != target.canonical_key
            or type(self.semantic_snapshot_literal) is not bool
            or self.semantic_snapshot_literal is not True
            or type(self.oriented_carrier_state_literal) is not bool
            or self.oriented_carrier_state_literal is not True
            or type(self.certification_history_may_differ) is not bool
            or self.work79_isomorphism_contract != WORK79_ENDPOINT_ISOMORPHISM_CONTRACT
            or self.match_digest != _sha256(self.canonical_payload)
        ):
            return False
        computed = self.computed_terminal.endpoint
        requested = target.endpoint
        return (
            computed.semantic_macroball == requested.semantic_macroball
            and computed.certified_fibre.current == requested.certified_fibre.current
            and self.computed_terminal.canonical_key == target.canonical_key
            and self.certification_history_may_differ
            is (computed.certified_fibre.steps != requested.certified_fibre.steps)
        )


def _replay_ground_path(
    request: KernelPathRequest,
    occurrences: tuple[GroundMoveOccurrence, ...],
) -> tuple[_work87.FrozenTotalPath, CertifiedEndpointBinding]:
    if not request.verifies() or request.induced_stage is None:
        raise ValueError("ground replay needs one admitted induced request")
    universe = _finite_universe(request.induced_stage)
    invariant = fixed_presentation_invariant()
    cursor = request.source.endpoint
    frozen_steps = []
    for ground in occurrences:
        if not ground.verifies(universe, invariant):
            raise ValueError("path contains a malformed ground occurrence")
        if cursor.certified_fibre.current.oriented_tetrahedra != ground.source_key[1]:
            raise ValueError("ground path is not composable at the live carrier")
        matches = tuple(
            occurrence for occurrence in bf.vertical_neighbors(cursor.certified_fibre.current)
            if _schema_identifier(occurrence.kind) == ground.schema_identifier
            and occurrence.site == ground.site
            and occurrence.inverse_site == ground.inverse_site
            and occurrence.guard.digest == ground.guard_digest
            and occurrence.target.oriented_tetrahedra == ground.target_key[1]
        )
        if len(matches) != 1:
            raise ValueError("ground path occurrence does not replay uniquely")
        frozen_step = invariant.step_coverage.dispatch(
            invariant,
            cursor,
            matches[0],
            whisker=ground.whisker,
            contexts=ground.context_generators,
        )
        frozen_steps.append(frozen_step)
        cursor = frozen_step.target
    frozen_path = invariant.certify_path(
        request.source.endpoint, tuple(frozen_steps)
    )
    return frozen_path, bind_certified_endpoint(cursor)


def replay_path(path: "Path") -> bool:
    if type(path) is not Path:
        return False
    if path.bfs is None:
        try:
            invariant = fixed_presentation_invariant()
            frozen = invariant.certify_path(path.request.source.endpoint, ())
            terminal = bind_certified_endpoint(frozen.target)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            _verifies_global_identity_dag(
                path.proof_dag,
                path.request.source.canonical_key,
                path.request.source_dependency_digest,
            )
            and path.frozen_step_digests == ()
            and frozen.path_digest == path.frozen_path_digest
            and terminal == path.terminal_match.computed_terminal
            and path.terminal_match.verifies(path.request.target)
        )
    try:
        occurrences = unroll_proof_dag(path.proof_dag, path.bfs.stage)
        frozen, terminal = _replay_ground_path(path.request, occurrences)
    except (TypeError, ValueError, AssertionError, AttributeError):
        return False
    return (
        tuple(row.occurrence_digest for row in occurrences)
        == path.proof_dag.unrolled_occurrence_digests
        and tuple(row.step_digest for row in frozen.steps) == path.frozen_step_digests
        and frozen.path_digest == path.frozen_path_digest
        and terminal == path.terminal_match.computed_terminal
        and path.terminal_match.verifies(path.request.target)
    )


@dataclass(frozen=True)
class Path:
    kind: AnswerKind
    request: KernelPathRequest
    proof_dag: GroundProofDAG
    bfs: InducedBFSReplay | None
    intermediate_canonical_keys: tuple[object, ...]
    frozen_step_digests: tuple[str, ...]
    frozen_path_digest: str
    terminal_match: LiteralEndpointMatch
    shortest_in_named_induced_universe: bool
    global_shortest_claim: bool
    universal_path_compiler_claim: bool
    answer_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-Path-answer-v1",
            self.kind.value,
            self.request.request_digest,
            self.proof_dag.dag_digest,
            None if self.bfs is None else self.bfs.bfs_digest,
            self.intermediate_canonical_keys,
            self.frozen_step_digests,
            self.frozen_path_digest,
            self.terminal_match.match_digest,
            self.shortest_in_named_induced_universe,
            self.global_shortest_claim,
            self.universal_path_compiler_claim,
        )

    def verifies(self) -> bool:
        if (
            self.kind is not AnswerKind.PATH
            or not self.request.verifies()
            or type(self.shortest_in_named_induced_universe) is not bool
            or type(self.global_shortest_claim) is not bool
            or type(self.universal_path_compiler_claim) is not bool
            or self.universal_path_compiler_claim is not False
            or self.answer_digest != _sha256(self.canonical_payload)
        ):
            return False
        if self.bfs is None:
            return (
                self.request.induced_stage is None
                and self.request.induced_source is None
                and self.request.induced_target is None
                and self.request.source.canonical_key
                == self.request.target.canonical_key
                and _verifies_global_identity_dag(
                    self.proof_dag, self.request.source.canonical_key,
                    self.request.source_dependency_digest,
                )
                and self.intermediate_canonical_keys
                == (self.request.source.canonical_key,)
                and self.frozen_step_digests == ()
                and self.shortest_in_named_induced_universe is False
                and self.global_shortest_claim is True
                and replay_path(self)
            )
        if (
            self.request.induced_stage is None
            or type(self.request.induced_source) is not InducedEndpointBinding
            or type(self.request.induced_target) is not InducedEndpointBinding
            or not self.bfs.verifies()
            or self.bfs.stage is not self.request.induced_stage
            or self.bfs.universe_digest != self.request.induced_universe_digest
            or self.bfs.source_key != self.request.induced_source.state_key
            or self.bfs.target_key != self.request.induced_target.state_key
            or self.bfs.reachable_in_induced_universe is not True
            or self.shortest_in_named_induced_universe is not True
            or self.global_shortest_claim is not False
        ):
            return False
        universe = _finite_universe(self.bfs.stage)
        invariant = fixed_presentation_invariant()
        if not self.proof_dag.verifies(universe, invariant):
            return False
        try:
            occurrences = unroll_proof_dag(self.proof_dag, self.bfs.stage)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        keys = [self.bfs.source_key]
        cursor = self.bfs.source_key
        for occurrence in occurrences:
            if occurrence.source_key != cursor:
                return False
            cursor = occurrence.target_key
            keys.append(cursor)
        return (
            cursor == self.bfs.target_key
            and self.intermediate_canonical_keys == tuple(keys)
            and len(occurrences) == self.bfs.shortest_distance
            and tuple(row.occurrence_digest for row in occurrences)
            == self.bfs.selected_occurrence_digests
            and replay_path(self)
        )


@dataclass(frozen=True)
class InvariantDerivation:
    invariant_digest: str
    presentation_digest: str
    scope: SchemaProofScope
    vertical_schema_rows: tuple[tuple[str, str], ...]
    horizontal_schema_rows: tuple[str, ...]
    structural_equation_rows: tuple[tuple[str, str], ...]
    permitted_whiskering: tuple[str, ...]
    context_generators: tuple[str, ...]
    step_coverage_digest: str
    path_induction_digest: str
    arbitrary_finite_path_length: bool
    arbitrary_intermediate_size: bool
    search_invoked: bool
    derivation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-conserved-invariant-derivation-v1",
            self.invariant_digest,
            self.presentation_digest,
            self.scope.value,
            self.vertical_schema_rows,
            self.horizontal_schema_rows,
            self.structural_equation_rows,
            self.permitted_whiskering,
            self.context_generators,
            self.step_coverage_digest,
            self.path_induction_digest,
            self.arbitrary_finite_path_length,
            self.arbitrary_intermediate_size,
            self.search_invoked,
        )

    def verifies(self, invariant: FixedPresentationInvariantCertificate) -> bool:
        return (
            type(invariant) is FixedPresentationInvariantCertificate
            and invariant.verifies()
            and self.invariant_digest == invariant.certificate_digest
            and self.presentation_digest == invariant.guard.accepted_digest
            == FROZEN_WORK85_TOTAL_DIGEST
            and self.scope is SchemaProofScope.ALL_SCHEMA_OCCURRENCES
            and self.scope is invariant.scope
            and self.vertical_schema_rows == tuple(
                (row.schema_identifier, _sha256(row))
                for row in invariant.vertical_proofs
            )
            and tuple(row[0] for row in self.vertical_schema_rows)
            == FROZEN_VERTICAL_IDS
            and self.horizontal_schema_rows == invariant.horizontal_schema_ids == ()
            and self.structural_equation_rows == tuple(
                (row.equation_identifier, _sha256(row))
                for row in invariant.structural_proofs
            )
            and tuple(row[0] for row in self.structural_equation_rows)
            == FROZEN_STRUCTURAL_IDS
            and self.permitted_whiskering == invariant.vertical_whiskering
            == (GROUND_WHISKER,)
            and self.context_generators == invariant.vertical_context_generators == ()
            and self.step_coverage_digest == invariant.step_coverage.coverage_digest
            and self.path_induction_digest == _sha256(invariant.path_induction)
            and type(self.arbitrary_finite_path_length) is bool
            and self.arbitrary_finite_path_length is True
            and invariant.path_induction.arbitrary_finite_length is True
            and type(self.arbitrary_intermediate_size) is bool
            and self.arbitrary_intermediate_size is True
            and type(self.search_invoked) is bool
            and self.search_invoked is False
            and self.derivation_digest == _sha256(self.canonical_payload)
        )


def _invariant_derivation(
    invariant: FixedPresentationInvariantCertificate,
) -> InvariantDerivation:
    provisional = InvariantDerivation(
        invariant.certificate_digest,
        invariant.guard.accepted_digest,
        invariant.scope,
        tuple((row.schema_identifier, _sha256(row))
              for row in invariant.vertical_proofs),
        invariant.horizontal_schema_ids,
        tuple((row.equation_identifier, _sha256(row))
              for row in invariant.structural_proofs),
        invariant.vertical_whiskering,
        invariant.vertical_context_generators,
        invariant.step_coverage.coverage_digest,
        _sha256(invariant.path_induction),
        True,
        True,
        False,
        "",
    )
    result = InvariantDerivation(
        provisional.invariant_digest,
        provisional.presentation_digest,
        provisional.scope,
        provisional.vertical_schema_rows,
        provisional.horizontal_schema_rows,
        provisional.structural_equation_rows,
        provisional.permitted_whiskering,
        provisional.context_generators,
        provisional.step_coverage_digest,
        provisional.path_induction_digest,
        provisional.arbitrary_finite_path_length,
        provisional.arbitrary_intermediate_size,
        provisional.search_invoked,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(invariant):
        raise AssertionError("all-path invariant derivation failed replay")
    return result


def _detector_payload(endpoint: CertifiedEndpointBinding) -> tuple[object, ...]:
    return (
        endpoint.endpoint.occurrence_tokens,
        endpoint.endpoint.profile.canonical_payload,
    )


@dataclass(frozen=True)
class Obstruction:
    kind: AnswerKind
    request: KernelPathRequest
    derivation: InvariantDerivation
    detector_name: str
    source_detector: tuple[object, ...]
    target_detector: tuple[object, ...]
    detector_values_distinct: bool
    no_frozen_mtotal_path: bool
    search_trace: None
    supporting_family_degree: int | None
    supporting_family_member_digest: str | None
    conclusion_scope: str
    negative_for_all_finite_locality: bool
    inherited_connectivity_settled: bool
    answer_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-Obstruction-answer-v1",
            self.kind.value,
            self.request.request_digest,
            self.derivation.derivation_digest,
            self.detector_name,
            self.source_detector,
            self.target_detector,
            self.detector_values_distinct,
            self.no_frozen_mtotal_path,
            self.search_trace,
            self.supporting_family_degree,
            self.supporting_family_member_digest,
            self.conclusion_scope,
            self.negative_for_all_finite_locality,
            self.inherited_connectivity_settled,
        )

    def verifies(self) -> bool:
        if (
            self.kind is not AnswerKind.OBSTRUCTION
            or not self.request.verifies()
            or not self.derivation.verifies(fixed_presentation_invariant())
            or self.detector_name != "(raw signed occurrence bag U, full label/face-incidence profile)"
            or self.source_detector != _detector_payload(self.request.source)
            or self.target_detector != _detector_payload(self.request.target)
            or type(self.detector_values_distinct) is not bool
            or self.detector_values_distinct is not True
            or self.source_detector == self.target_detector
            or type(self.no_frozen_mtotal_path) is not bool
            or self.no_frozen_mtotal_path is not True
            or self.search_trace is not None
            or self.conclusion_scope
            != "no path in the exact frozen Work-85 M_total on Work-79 certified macroballs"
            or type(self.negative_for_all_finite_locality) is not bool
            or self.negative_for_all_finite_locality is not False
            or type(self.inherited_connectivity_settled) is not bool
            or self.inherited_connectivity_settled is not False
            or self.answer_digest != _sha256(self.canonical_payload)
        ):
            return False
        if self.supporting_family_degree is None:
            return self.supporting_family_member_digest is None
        if (
            type(self.supporting_family_degree) is not int
            or self.supporting_family_degree < 0
            or not _is_digest(self.supporting_family_member_digest)
        ):
            return False
        try:
            member = parametric_cancellation_certificate().instantiate(
                self.supporting_family_degree
            )
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            member.member_digest == self.supporting_family_member_digest
            and member.source.gball == self.request.source.endpoint
            and member.target.gball == self.request.target.endpoint
        )


@dataclass(frozen=True)
class ScopedUnknown:
    kind: AnswerKind
    request: KernelPathRequest
    reason: UnknownReason
    bfs: InducedBFSReplay | None
    missing_obligations: tuple[str, ...]
    induced_universe_exhausted: bool
    induced_no_path: bool
    global_no_path_claim: bool
    serialized_as_false: bool
    all_finite_locality_claim: bool
    answer_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-ScopedUnknown-answer-v1",
            self.kind.value,
            self.request.request_digest,
            self.reason.value,
            None if self.bfs is None else self.bfs.bfs_digest,
            self.missing_obligations,
            self.induced_universe_exhausted,
            self.induced_no_path,
            self.global_no_path_claim,
            self.serialized_as_false,
            self.all_finite_locality_claim,
        )

    def verifies(self) -> bool:
        if (
            self.kind is not AnswerKind.SCOPED_UNKNOWN
            or not self.request.verifies()
            or _detector_payload(self.request.source)
            != _detector_payload(self.request.target)
            or type(self.reason) is not UnknownReason
            or not self.missing_obligations
            or any(type(row) is not str or not row for row in self.missing_obligations)
            or type(self.induced_universe_exhausted) is not bool
            or type(self.induced_no_path) is not bool
            or type(self.global_no_path_claim) is not bool
            or self.global_no_path_claim is not False
            or type(self.serialized_as_false) is not bool
            or self.serialized_as_false is not False
            or type(self.all_finite_locality_claim) is not bool
            or self.all_finite_locality_claim is not False
            or self.answer_digest != _sha256(self.canonical_payload)
        ):
            return False
        if self.reason is UnknownReason.GLOBAL_COMPILER_UNAVAILABLE:
            return (
                self.bfs is None
                and self.request.induced_stage is None
                and self.request.induced_universe_digest is None
                and self.request.induced_source is None
                and self.request.induced_target is None
                and self.induced_universe_exhausted is False
                and self.induced_no_path is False
                and self.missing_obligations == (
                    "a universal path compiler for equal detector values",
                    "effective termination and carrier-size bounds outside named induced universes",
                )
            )
        return (
            type(self.request.induced_stage) is UniverseStage
            and type(self.request.induced_source) is InducedEndpointBinding
            and type(self.request.induced_target) is InducedEndpointBinding
            and type(self.bfs) is InducedBFSReplay
            and self.bfs.verifies()
            and self.bfs.stage is self.request.induced_stage
            and self.bfs.universe_digest == self.request.induced_universe_digest
            and self.bfs.source_key == self.request.induced_source.state_key
            and self.bfs.target_key == self.request.induced_target.state_key
            and self.bfs.reachable_in_induced_universe is False
            and self.bfs.shortest_distance is None
            and self.induced_universe_exhausted is True
            and self.induced_no_path is True
            and self.missing_obligations == (
                "coverage of paths whose intermediates leave the named induced universe",
            )
        )


KernelAnswer: TypeAlias = Path | Obstruction | ScopedUnknown


def validate_answer(answer: KernelAnswer) -> bool:
    """Validate the exact disjoint answer union; subclasses and wrappers fail."""

    if type(answer) is Path:
        return answer.kind is AnswerKind.PATH and answer.verifies()
    if type(answer) is Obstruction:
        return answer.kind is AnswerKind.OBSTRUCTION and answer.verifies()
    if type(answer) is ScopedUnknown:
        return answer.kind is AnswerKind.SCOPED_UNKNOWN and answer.verifies()
    return False


def _literal_match(
    terminal: CertifiedEndpointBinding,
    target: CertifiedEndpointBinding,
) -> LiteralEndpointMatch:
    semantic_literal = (
        terminal.endpoint.semantic_macroball == target.endpoint.semantic_macroball
    )
    carrier_literal = (
        terminal.endpoint.certified_fibre.current
        == target.endpoint.certified_fibre.current
    )
    provisional = LiteralEndpointMatch(
        terminal,
        target.binding_digest,
        target.canonical_key,
        semantic_literal,
        carrier_literal,
        terminal.endpoint.certified_fibre.steps
        != target.endpoint.certified_fibre.steps,
        WORK79_ENDPOINT_ISOMORPHISM_CONTRACT,
        "",
    )
    result = LiteralEndpointMatch(
        provisional.computed_terminal,
        provisional.requested_target_digest,
        provisional.requested_target_canonical_key,
        provisional.semantic_snapshot_literal,
        provisional.oriented_carrier_state_literal,
        provisional.certification_history_may_differ,
        provisional.work79_isomorphism_contract,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(target):
        raise ValueError("computed path misses the requested literal Work-79 endpoint")
    return result


def _path_answer(
    request: KernelPathRequest,
    universe: FiniteUniverseCertificate,
    bfs: InducedBFSReplay,
    occurrences: tuple[GroundMoveOccurrence, ...],
) -> Path:
    assert request.induced_source is not None and request.induced_target is not None
    dag = _build_dag(
        universe,
        occurrences,
        request.induced_source.state_key,
        request.induced_target.state_key,
    )
    frozen, terminal = _replay_ground_path(request, occurrences)
    keys = [request.induced_source.state_key]
    keys.extend(row.target_key for row in occurrences)
    provisional = Path(
        AnswerKind.PATH,
        request,
        dag,
        bfs,
        tuple(keys),
        tuple(row.step_digest for row in frozen.steps),
        frozen.path_digest,
        _literal_match(terminal, request.target),
        True,
        False,
        False,
        "",
    )
    result = Path(
        provisional.kind,
        provisional.request,
        provisional.proof_dag,
        provisional.bfs,
        provisional.intermediate_canonical_keys,
        provisional.frozen_step_digests,
        provisional.frozen_path_digest,
        provisional.terminal_match,
        provisional.shortest_in_named_induced_universe,
        provisional.global_shortest_claim,
        provisional.universal_path_compiler_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("finite induced path answer failed complete replay")
    return result


def _identity_path_answer(request: KernelPathRequest) -> Path:
    if (
        request.induced_stage is not None
        or request.source.canonical_key != request.target.canonical_key
    ):
        raise ValueError("global identity answer needs literal equal endpoint keys")
    invariant = fixed_presentation_invariant()
    frozen = invariant.certify_path(request.source.endpoint, ())
    terminal = bind_certified_endpoint(frozen.target)
    provisional = Path(
        AnswerKind.PATH,
        request,
        _global_identity_dag(
            request.source.canonical_key, request.source_dependency_digest
        ),
        None,
        (request.source.canonical_key,),
        (),
        frozen.path_digest,
        _literal_match(terminal, request.target),
        False,
        True,
        False,
        "",
    )
    result = Path(
        provisional.kind,
        provisional.request,
        provisional.proof_dag,
        provisional.bfs,
        provisional.intermediate_canonical_keys,
        provisional.frozen_step_digests,
        provisional.frozen_path_digest,
        provisional.terminal_match,
        provisional.shortest_in_named_induced_universe,
        provisional.global_shortest_claim,
        provisional.universal_path_compiler_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("global empty path failed exact literal replay")
    return result


def _obstruction_answer(
    request: KernelPathRequest,
    *,
    family_degree: int | None = None,
    family_member_digest: str | None = None,
) -> Obstruction:
    invariant = fixed_presentation_invariant()
    provisional = Obstruction(
        AnswerKind.OBSTRUCTION,
        request,
        _invariant_derivation(invariant),
        "(raw signed occurrence bag U, full label/face-incidence profile)",
        _detector_payload(request.source),
        _detector_payload(request.target),
        True,
        True,
        None,
        family_degree,
        family_member_digest,
        "no path in the exact frozen Work-85 M_total on Work-79 certified macroballs",
        False,
        False,
        "",
    )
    result = Obstruction(
        provisional.kind,
        provisional.request,
        provisional.derivation,
        provisional.detector_name,
        provisional.source_detector,
        provisional.target_detector,
        provisional.detector_values_distinct,
        provisional.no_frozen_mtotal_path,
        provisional.search_trace,
        provisional.supporting_family_degree,
        provisional.supporting_family_member_digest,
        provisional.conclusion_scope,
        provisional.negative_for_all_finite_locality,
        provisional.inherited_connectivity_settled,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("invariant obstruction failed search-free replay")
    return result


def _unknown_answer(
    request: KernelPathRequest,
    reason: UnknownReason,
    bfs: InducedBFSReplay | None,
) -> ScopedUnknown:
    induced = reason is UnknownReason.NO_PATH_IN_NAMED_INDUCED_UNIVERSE
    missing = (
        ("coverage of paths whose intermediates leave the named induced universe",)
        if induced else
        (
            "a universal path compiler for equal detector values",
            "effective termination and carrier-size bounds outside named induced universes",
        )
    )
    provisional = ScopedUnknown(
        AnswerKind.SCOPED_UNKNOWN,
        request,
        reason,
        bfs,
        missing,
        induced,
        induced,
        False,
        False,
        False,
        "",
    )
    result = ScopedUnknown(
        provisional.kind,
        provisional.request,
        provisional.reason,
        provisional.bfs,
        provisional.missing_obligations,
        provisional.induced_universe_exhausted,
        provisional.induced_no_path,
        provisional.global_no_path_claim,
        provisional.serialized_as_false,
        provisional.all_finite_locality_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("scoped unknown failed three-valued replay")
    return result


def answer_request(request: KernelPathRequest) -> KernelAnswer:
    if type(request) is not KernelPathRequest or not request.verifies():
        raise TypeError("answer compiler needs one exact certified equal-Phi request")
    classification = build_geometric_kernel_classification()
    if classification.decision.verdict is not GeometricKernelVerdict.NEGATIVE_FOR_M_TOTAL:
        raise AssertionError("Work-89 is bound to the selected Work-88 negative branch")

    # This is a theorem lookup and detector comparison, not a bounded search.
    if _detector_payload(request.source) != _detector_payload(request.target):
        return _obstruction_answer(request)

    if request.induced_stage is None:
        # Literal endpoint equality already supplies the empty path.  Any other
        # equal-detector global request remains honestly unknown.
        if request.source.canonical_key == request.target.canonical_key:
            return _identity_path_answer(request)
        return _unknown_answer(
            request, UnknownReason.GLOBAL_COMPILER_UNAVAILABLE, None
        )

    assert request.induced_source is not None and request.induced_target is not None
    universe = _finite_universe(request.induced_stage)
    bfs, occurrences = _bfs_replay(
        universe,
        request.induced_source.state_key,
        request.induced_target.state_key,
    )
    if occurrences is None:
        return _unknown_answer(
            request, UnknownReason.NO_PATH_IN_NAMED_INDUCED_UNIVERSE, bfs
        )
    return _path_answer(request, universe, bfs, occurrences)


@dataclass(frozen=True)
class ParametricObstructionCompiler:
    source_dependency_digest: str
    family_theorem_digest: str
    accepts_every_exact_nonnegative_degree: bool
    conclusion_presentation_digest: str
    all_finite_locality_claim: bool
    inherited_connectivity_claim: bool
    compiler_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-parametric-obstruction-compiler-v1",
            self.source_dependency_digest,
            self.family_theorem_digest,
            self.accepts_every_exact_nonnegative_degree,
            self.conclusion_presentation_digest,
            self.all_finite_locality_claim,
            self.inherited_connectivity_claim,
        )

    def verifies(self) -> bool:
        try:
            family = parametric_cancellation_certificate()
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            self.source_dependency_digest == work89_source_binding().binding_digest
            and family.verifies()
            and self.family_theorem_digest == family.certificate_digest
            and type(self.accepts_every_exact_nonnegative_degree) is bool
            and self.accepts_every_exact_nonnegative_degree is True
            and self.conclusion_presentation_digest == FROZEN_WORK85_TOTAL_DIGEST
            and type(self.all_finite_locality_claim) is bool
            and self.all_finite_locality_claim is False
            and type(self.inherited_connectivity_claim) is bool
            and self.inherited_connectivity_claim is False
            and self.compiler_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def parametric_obstruction_compiler() -> ParametricObstructionCompiler:
    family = parametric_cancellation_certificate()
    provisional = ParametricObstructionCompiler(
        work89_source_binding().binding_digest,
        family.certificate_digest,
        True,
        FROZEN_WORK85_TOTAL_DIGEST,
        False,
        False,
        "",
    )
    result = ParametricObstructionCompiler(
        provisional.source_dependency_digest,
        provisional.family_theorem_digest,
        provisional.accepts_every_exact_nonnegative_degree,
        provisional.conclusion_presentation_digest,
        provisional.all_finite_locality_claim,
        provisional.inherited_connectivity_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("all-degree obstruction compiler failed theorem binding")
    return result


def compile_cancellation_obstruction(degree: int) -> Obstruction:
    _exact_nonnegative(degree, "cancellation-family degree")
    compiler = parametric_obstruction_compiler()
    if not compiler.verifies():
        raise AssertionError("parametric obstruction compiler is stale")
    member = parametric_cancellation_certificate().instantiate(degree)
    request = make_request(member.source.gball, member.target.gball)
    result = _obstruction_answer(
        request,
        family_degree=degree,
        family_member_digest=member.member_digest,
    )
    if not result.verifies():
        raise AssertionError("all-degree obstruction instance failed exact replay")
    return result


@dataclass(frozen=True)
class ProofDAGSharingCertificate:
    stage: UniverseStage
    universe_digest: str
    source: InducedEndpointBinding
    target: InducedEndpointBinding
    dag: GroundProofDAG
    unrolled_occurrence_digests: tuple[str, ...]
    unique_step_nodes: int
    unrolled_step_count: int
    repeated_subpath_shared: bool
    endpoint_match: LiteralEndpointMatch
    shortest_path_claim: bool
    circuit_or_extension_complexity_claim: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work89-proof-DAG-sharing-fixture-v1",
            self.stage.value,
            self.universe_digest,
            self.source.binding_digest,
            self.target.binding_digest,
            self.dag.dag_digest,
            self.unrolled_occurrence_digests,
            self.unique_step_nodes,
            self.unrolled_step_count,
            self.repeated_subpath_shared,
            self.endpoint_match.match_digest,
            self.shortest_path_claim,
            self.circuit_or_extension_complexity_claim,
        )

    def verifies(self) -> bool:
        if (
            type(self.stage) is not UniverseStage
            or not self.source.verifies()
            or not self.target.verifies()
            or self.source.stage is not self.stage
            or self.target.stage is not self.stage
            or self.source.universe_digest != self.universe_digest
            or self.target.universe_digest != self.universe_digest
            or type(self.dag) is not GroundProofDAG
            or type(self.unique_step_nodes) is not int
            or type(self.unrolled_step_count) is not int
            or type(self.repeated_subpath_shared) is not bool
            or self.repeated_subpath_shared is not True
            or type(self.shortest_path_claim) is not bool
            or self.shortest_path_claim is not False
            or type(self.circuit_or_extension_complexity_claim) is not bool
            or self.circuit_or_extension_complexity_claim is not False
            or self.certificate_digest != _sha256(self.canonical_payload)
        ):
            return False
        universe = _finite_universe(self.stage)
        invariant = fixed_presentation_invariant()
        if not self.dag.verifies(universe, invariant):
            return False
        try:
            occurrences = unroll_proof_dag(self.dag, self.stage)
            request = make_induced_request(self.source, self.target)
            _, terminal = _replay_ground_path(request, occurrences)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            self.dag.has_shared_subpath is True
            and self.unrolled_occurrence_digests
            == tuple(row.occurrence_digest for row in occurrences)
            and self.unique_step_nodes == self.dag.unique_ground_step_nodes == 2
            and self.unrolled_step_count == self.dag.unrolled_length == 3
            and self.unique_step_nodes < self.unrolled_step_count
            and self.endpoint_match.computed_terminal == terminal
            and self.endpoint_match.verifies(self.target.endpoint)
        )


@lru_cache(maxsize=1)
def build_sharing_fixture() -> ProofDAGSharingCertificate:
    universe = _finite_universe(UniverseStage.ONE_FOUR)
    if not universe.edges:
        raise AssertionError("one-four universe unexpectedly has no ground edge")
    edge = universe.edges[0]
    source = build_induced_endpoint(UniverseStage.ONE_FOUR, edge.source_key)
    target = build_induced_endpoint(UniverseStage.ONE_FOUR, edge.target_key)
    invariant = fixed_presentation_invariant()
    forward = _ground_occurrence(
        universe, edge, GroundDirection.FORWARD, invariant
    )
    reverse = _ground_occurrence(
        universe, edge, GroundDirection.REVERSE, invariant
    )
    # The forward leaf is referenced twice: root -> child -> root -> child.
    dag = _build_dag(
        universe,
        (forward, reverse),
        edge.source_key,
        edge.target_key,
        dependency_order=(0, 1, 0),
    )
    request = make_induced_request(source, target)
    occurrences = unroll_proof_dag(dag, UniverseStage.ONE_FOUR)
    _, terminal = _replay_ground_path(request, occurrences)
    provisional = ProofDAGSharingCertificate(
        UniverseStage.ONE_FOUR,
        universe.certificate_digest,
        source,
        target,
        dag,
        tuple(row.occurrence_digest for row in occurrences),
        dag.unique_ground_step_nodes,
        dag.unrolled_length,
        True,
        _literal_match(terminal, target.endpoint),
        False,
        False,
        "",
    )
    result = ProofDAGSharingCertificate(
        provisional.stage,
        provisional.universe_digest,
        provisional.source,
        provisional.target,
        provisional.dag,
        provisional.unrolled_occurrence_digests,
        provisional.unique_step_nodes,
        provisional.unrolled_step_count,
        provisional.repeated_subpath_shared,
        provisional.endpoint_match,
        provisional.shortest_path_claim,
        provisional.circuit_or_extension_complexity_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("proof-DAG sharing fixture failed deterministic replay")
    return result
