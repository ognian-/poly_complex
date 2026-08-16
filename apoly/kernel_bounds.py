"""Work-90 geometric path costs and bounded-change lower potentials.

The selected Work-88 branch is ``negative_for_M_total``.  Consequently there
is no inhabitant of a *valid total finite upper-bound specification* for all
certified equal-``Phi`` pairs: such a specification includes a path witness,
while the certified ``K0``/``G(empty)`` request has no path.  This logical
nonexistence is not an infinite-distance convention, an asymptotic lower
bound, or evidence about another presentation.

For the Work-89 paths that do exist, this module freezes eight noninterchangeable
measure families and reports exact request costs.  The only promoted global
bounded-change potential is tetrahedron count, whose one-step change is at
most three for every occurrence in the frozen presentation.  Its lower-bound
lemma is conditional on a path.  The other preregistered potential candidates
are retained with exact unavailable/conserved dispositions and rescue routes.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import inspect
from pathlib import Path as FilePath

from . import arithmetic_macroball as am
from . import audit4_contracts as contracts
from . import boundary_fibration as bf
from . import complexity as work66_complexity
from . import kernel_paths as _work89
from .kernel_falsifier import (
    FROZEN_STRUCTURAL_IDS,
    FROZEN_VERTICAL_IDS,
    FROZEN_WORK85_TOTAL_DIGEST,
    SchemaProofScope,
    fixed_presentation_invariant,
)
from .geometric_kernel_classification import (
    build_geometric_kernel_classification,
)
from .kernel_paths import (
    AnswerKind,
    CertifiedEndpointBinding,
    Obstruction,
    Path,
    ProofDAGSharingCertificate,
    ScopedUnknown,
    answer_request,
    build_induced_endpoint,
    build_sharing_fixture,
    make_induced_request,
    make_request,
    replay_named_induced_universe,
    validate_answer,
    work89_source_binding,
)
from .kernel_falsifier import UniverseStage


__all__ = [
    "FROZEN_WORK89_SOURCE_SHA256",
    "FROZEN_WORK66_COMPLEXITY_SOURCE_SHA256",
    "REQUIRED_WORK89_EXPORTS",
    "MeasureName",
    "BoundQuantifier",
    "ShortestScope",
    "PotentialDisposition",
    "CandidateFamily",
    "ExternalBoundStatus",
    "Work90SourceBinding",
    "FrozenMeasureConvention",
    "SemanticCellCounts",
    "EndpointSize",
    "MaximumIntermediateSizes",
    "ProofDAGSize",
    "PathCostCertificate",
    "NoTotalUpperBoundCertificate",
    "UniformSchemaChange",
    "BoundedChangePotentialCertificate",
    "PotentialPathLowerBound",
    "PotentialCandidate",
    "ExternalBoundAudit",
    "FlatOutputNotPathCertificate",
    "SharingSizeSeparation",
    "BoundReportRow",
    "BoundSummary",
    "Work90Probe",
    "work90_source_binding",
    "frozen_measure_convention",
    "endpoint_size",
    "path_cost",
    "no_total_upper_bound",
    "tetrahedron_potential",
    "tetrahedron_path_lower_bound",
    "potential_campaign",
    "external_bound_audit",
    "flat_output_not_path_certificate",
    "sharing_size_separation",
    "build_work90_probe",
]


# This one-line pin is deliberately easy to refresh after Work-89 review.
FROZEN_WORK89_SOURCE_SHA256 = (
    "e9c02e4b8656f9c902b47be40a1b8771b8a5f82006cadba4124a0e07c0e5951b"
)
FROZEN_WORK66_COMPLEXITY_SOURCE_SHA256 = (
    "74af89693b4593e7b924ea5816938699d24a658a79f27814373a26655cb9b63a"
)

REQUIRED_WORK89_EXPORTS = (
    "AnswerKind",
    "CertifiedEndpointBinding",
    "GroundMoveOccurrence",
    "GroundProofDAG",
    "InducedBFSReplay",
    "Obstruction",
    "Path",
    "ProofDAGSharingCertificate",
    "ScopedUnknown",
    "answer_request",
    "build_induced_endpoint",
    "build_sharing_fixture",
    "make_induced_request",
    "make_request",
    "replay_named_induced_universe",
    "unroll_proof_dag",
    "validate_answer",
    "work89_source_binding",
)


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


class MeasureName(str, Enum):
    SEMANTIC_CELLS = "semantic-cells-(vertices,edges,faces)"
    MAXIMUM_FACE_VALENCE = "maximum-semantic-face-valence"
    MESH_VERTICES = "mesh-only-boundary-vertices"
    TETRAHEDRA = "carrier-tetrahedra"
    LABEL_BIT_SIZE = "semantic-label-bit-size"
    PATH_LENGTH = "unrolled-ground-move-count"
    MAXIMUM_INTERMEDIATE_SIZE = "coordinatewise-intermediate-size-maxima"
    PROOF_DAG_SIZE = "stored-proof-DAG-nodes"


class BoundQuantifier(str, Enum):
    EXACT_REQUEST = "one exact certified request"
    NAMED_INDUCED_UNIVERSE = "one complete named finite induced universe"
    ALL_CERTIFIED_EQUAL_PHI = "all certified equal-Phi pairs in frozen M_total"


class ShortestScope(str, Enum):
    GLOBAL_IDENTITY = "global identity path only"
    NAMED_INDUCED_UNIVERSE = "shortest only in the named induced universe"
    NONE = "no shortest-path claim"


class PotentialDisposition(str, Enum):
    PROMOTED_UNIFORM = "promoted-schema-uniform-bounded-change"
    CONSERVED_ONLY = "conserved-zero-change-not-a-positive-length-bound"
    UNAVAILABLE_GLOBAL_DOMAIN = "unavailable-global-endpoint-map"
    UNAVAILABLE_UNIFORM_PROOF = "unavailable-schema-uniform-proof"
    REJECTED_SCOPE_MISMATCH = "rejected-scope-mismatch"


class CandidateFamily(str, Enum):
    TORSION_GAP = "torsion-gap-coordinate"
    FACE_ISOLATION = "face-isolation-depth"
    ZERO_PORT = "zero-port-distance"
    TETRAHEDRAL = "tetrahedral-complexity"
    NEWTON_SUPPORT = "Newton-support-statistics"


class ExternalBoundStatus(str, Enum):
    QUALITATIVE_ONLY = "qualitative-existence-no-effective-bound"
    UNAVAILABLE_ADAPTER = "quantitative-source-domain-adapter-unavailable"


@dataclass(frozen=True)
class Work90SourceBinding:
    work89_source_sha256: str
    work66_complexity_source_sha256: str
    required_work89_exports: tuple[str, ...]
    work89_binding_digest: str
    work89_presentation_digest: str
    selected_branch: str
    binding_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-source-binding-v1",
            self.work89_source_sha256,
            self.work66_complexity_source_sha256,
            self.required_work89_exports,
            self.work89_binding_digest,
            self.work89_presentation_digest,
            self.selected_branch,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            self.work89_source_sha256 != FROZEN_WORK89_SOURCE_SHA256
            or _source_sha256(_work89) != self.work89_source_sha256
            or self.work66_complexity_source_sha256
            != FROZEN_WORK66_COMPLEXITY_SOURCE_SHA256
            or _source_sha256(work66_complexity)
            != self.work66_complexity_source_sha256
            or self.required_work89_exports != REQUIRED_WORK89_EXPORTS
            or len(set(self.required_work89_exports))
            != len(self.required_work89_exports)
            or any(name not in _work89.__all__ or not hasattr(_work89, name)
                   for name in self.required_work89_exports)
            or self.work89_presentation_digest != FROZEN_WORK85_TOTAL_DIGEST
            or self.selected_branch != "negative_for_M_total"
            or self.binding_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            binding = work89_source_binding()
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            binding.verifies()
            and binding.binding_digest == self.work89_binding_digest
            and binding.presentation_digest == self.work89_presentation_digest
            and binding.selected_verdict.value == self.selected_branch
        )


@lru_cache(maxsize=1)
def work90_source_binding() -> Work90SourceBinding:
    inherited = work89_source_binding()
    provisional = Work90SourceBinding(
        FROZEN_WORK89_SOURCE_SHA256,
        FROZEN_WORK66_COMPLEXITY_SOURCE_SHA256,
        REQUIRED_WORK89_EXPORTS,
        inherited.binding_digest,
        inherited.presentation_digest,
        inherited.selected_verdict.value,
        "",
    )
    result = Work90SourceBinding(
        provisional.work89_source_sha256,
        provisional.work66_complexity_source_sha256,
        provisional.required_work89_exports,
        provisional.work89_binding_digest,
        provisional.work89_presentation_digest,
        provisional.selected_branch,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("Work-90 source binding failed frozen Work-89 replay")
    return result


@dataclass(frozen=True)
class FrozenMeasureConvention:
    names: tuple[MeasureName, ...]
    semantic_cells_definition: str
    maximum_face_valence_definition: str
    mesh_vertices_definition: str
    tetrahedra_definition: str
    label_bit_size_definition: str
    path_length_definition: str
    maximum_intermediate_definition: str
    proof_dag_size_definition: str
    incomparable_coordinates_not_summed: bool
    convention_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-frozen-measure-convention-v1",
            tuple(row.value for row in self.names),
            self.semantic_cells_definition,
            self.maximum_face_valence_definition,
            self.mesh_vertices_definition,
            self.tetrahedra_definition,
            self.label_bit_size_definition,
            self.path_length_definition,
            self.maximum_intermediate_definition,
            self.proof_dag_size_definition,
            self.incomparable_coordinates_not_summed,
        )

    def verifies(self) -> bool:
        return (
            self.names == tuple(MeasureName)
            and len(self.names) == 8
            and len(set(self.names)) == 8
            and self.semantic_cells_definition
            == "ordered triple (#semantic vertices,#semantic undirected edges,#semantic faces)"
            and self.maximum_face_valence_definition
            == "maximum length of a semantic face cycle; zero only for no faces"
            and self.mesh_vertices_definition
            == "count of boundary FibreBase codes whose sort is mesh"
            and self.tetrahedra_definition
            == "number of oriented tetrahedra in the current certified fibre state"
            and self.label_bit_size_definition
            == "sum over semantic vertices: two tag bits plus max(1,bit_length(atom_code+1)) for atoms"
            and self.path_length_definition
            == "number of occurrences in deterministic proof-DAG unrolling"
            and self.maximum_intermediate_definition
            == "coordinatewise maxima; no conversion between cell,valence,mesh,tetrahedron,label coordinates"
            and self.proof_dag_size_definition
            == "stored reachable DAG nodes, separately retaining stored step nodes and unrolled steps"
            and type(self.incomparable_coordinates_not_summed) is bool
            and self.incomparable_coordinates_not_summed is True
            and self.convention_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def frozen_measure_convention() -> FrozenMeasureConvention:
    provisional = FrozenMeasureConvention(
        tuple(MeasureName),
        "ordered triple (#semantic vertices,#semantic undirected edges,#semantic faces)",
        "maximum length of a semantic face cycle; zero only for no faces",
        "count of boundary FibreBase codes whose sort is mesh",
        "number of oriented tetrahedra in the current certified fibre state",
        "sum over semantic vertices: two tag bits plus max(1,bit_length(atom_code+1)) for atoms",
        "number of occurrences in deterministic proof-DAG unrolling",
        "coordinatewise maxima; no conversion between cell,valence,mesh,tetrahedron,label coordinates",
        "stored reachable DAG nodes, separately retaining stored step nodes and unrolled steps",
        True,
        "",
    )
    result = FrozenMeasureConvention(
        provisional.names,
        provisional.semantic_cells_definition,
        provisional.maximum_face_valence_definition,
        provisional.mesh_vertices_definition,
        provisional.tetrahedra_definition,
        provisional.label_bit_size_definition,
        provisional.path_length_definition,
        provisional.maximum_intermediate_definition,
        provisional.proof_dag_size_definition,
        provisional.incomparable_coordinates_not_summed,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("frozen Work-90 measure convention failed replay")
    return result


@dataclass(frozen=True, order=True)
class SemanticCellCounts:
    vertices: int
    edges: int
    faces: int

    def verifies(self) -> bool:
        return all(type(value) is int and value >= 0
                   for value in (self.vertices, self.edges, self.faces))


def _semantic_cell_counts(sphere: am.SemanticSphere) -> SemanticCellCounts:
    edges = {
        tuple(sorted((face.cycle[index],
                      face.cycle[(index + 1) % len(face.cycle)])))
        for face in sphere.faces for index in range(len(face.cycle))
    }
    result = SemanticCellCounts(len(sphere.vertices), len(edges), len(sphere.faces))
    if not result.verifies():  # pragma: no cover - exact constructor
        raise AssertionError("semantic cell census is malformed")
    return result


def _label_bits(label: am.AtomicLabel) -> int:
    if type(label) is not am.AtomicLabel:
        raise TypeError("label bit size needs one AtomicLabel")
    if label.kind is not am.LabelKind.ATOM:
        return 2
    if type(label.atom_code) is not int or label.atom_code < 0:
        raise ValueError("atom code must be exact and nonnegative")
    return 2 + max(1, (label.atom_code + 1).bit_length())


@dataclass(frozen=True)
class EndpointSize:
    endpoint_binding_digest: str
    convention_digest: str
    semantic_cells: SemanticCellCounts
    maximum_face_valence: int
    mesh_vertices: int
    tetrahedra: int
    label_bit_size: int
    size_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-endpoint-size-v1",
            self.endpoint_binding_digest,
            self.convention_digest,
            self.semantic_cells,
            self.maximum_face_valence,
            self.mesh_vertices,
            self.tetrahedra,
            self.label_bit_size,
        )

    def verifies(self, endpoint: CertifiedEndpointBinding) -> bool:
        if (
            type(endpoint) is not CertifiedEndpointBinding
            or not endpoint.verifies()
            or self.endpoint_binding_digest != endpoint.binding_digest
            or self.convention_digest != frozen_measure_convention().convention_digest
            or not self.semantic_cells.verifies()
            or any(type(value) is not int or value < 0 for value in (
                self.maximum_face_valence,
                self.mesh_vertices,
                self.tetrahedra,
                self.label_bit_size,
            ))
            or self.size_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            sphere = endpoint.endpoint.semantic_macroball.rebuild().semantic
            base = endpoint.endpoint.certified_fibre.base
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            self.semantic_cells == _semantic_cell_counts(sphere)
            and self.maximum_face_valence
            == max((len(face.cycle) for face in sphere.faces), default=0)
            and self.mesh_vertices
            == sum(record.sort == "mesh" for record in base.boundary_codes)
            and self.tetrahedra
            == len(endpoint.endpoint.certified_fibre.current.oriented_tetrahedra)
            and self.label_bit_size
            == sum(_label_bits(vertex.label) for vertex in sphere.vertices)
        )


def endpoint_size(endpoint: CertifiedEndpointBinding) -> EndpointSize:
    if type(endpoint) is not CertifiedEndpointBinding or not endpoint.verifies():
        raise TypeError("endpoint sizing needs one certified Work-89 binding")
    sphere = endpoint.endpoint.semantic_macroball.rebuild().semantic
    base = endpoint.endpoint.certified_fibre.base
    provisional = EndpointSize(
        endpoint.binding_digest,
        frozen_measure_convention().convention_digest,
        _semantic_cell_counts(sphere),
        max((len(face.cycle) for face in sphere.faces), default=0),
        sum(record.sort == "mesh" for record in base.boundary_codes),
        len(endpoint.endpoint.certified_fibre.current.oriented_tetrahedra),
        sum(_label_bits(vertex.label) for vertex in sphere.vertices),
        "",
    )
    result = EndpointSize(
        provisional.endpoint_binding_digest,
        provisional.convention_digest,
        provisional.semantic_cells,
        provisional.maximum_face_valence,
        provisional.mesh_vertices,
        provisional.tetrahedra,
        provisional.label_bit_size,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(endpoint):
        raise AssertionError("endpoint size failed independent replay")
    return result


@dataclass(frozen=True)
class MaximumIntermediateSizes:
    semantic_cells: SemanticCellCounts
    maximum_face_valence: int
    mesh_vertices: int
    tetrahedra: int
    label_bit_size: int
    coordinatewise_only: bool
    maxima_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-coordinatewise-intermediate-maxima-v1",
            self.semantic_cells,
            self.maximum_face_valence,
            self.mesh_vertices,
            self.tetrahedra,
            self.label_bit_size,
            self.coordinatewise_only,
        )

    def verifies_shape(self) -> bool:
        return (
            self.semantic_cells.verifies()
            and all(type(value) is int and value >= 0 for value in (
                self.maximum_face_valence,
                self.mesh_vertices,
                self.tetrahedra,
                self.label_bit_size,
            ))
            and type(self.coordinatewise_only) is bool
            and self.coordinatewise_only is True
            and self.maxima_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class ProofDAGSize:
    stored_reachable_nodes: int
    stored_ground_step_nodes: int
    unrolled_ground_steps: int
    sharing_savings_in_step_occurrences: int
    stored_nodes_not_equated_with_unrolled_steps: bool
    size_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-proof-DAG-size-v1",
            self.stored_reachable_nodes,
            self.stored_ground_step_nodes,
            self.unrolled_ground_steps,
            self.sharing_savings_in_step_occurrences,
            self.stored_nodes_not_equated_with_unrolled_steps,
        )

    def verifies_shape(self) -> bool:
        return (
            all(type(value) is int and value >= 0 for value in (
                self.stored_reachable_nodes,
                self.stored_ground_step_nodes,
                self.unrolled_ground_steps,
                self.sharing_savings_in_step_occurrences,
            ))
            and self.stored_ground_step_nodes <= self.stored_reachable_nodes
            and self.sharing_savings_in_step_occurrences
            == max(0, self.unrolled_ground_steps - self.stored_ground_step_nodes)
            and type(self.stored_nodes_not_equated_with_unrolled_steps) is bool
            and self.stored_nodes_not_equated_with_unrolled_steps is True
            and self.size_digest == _sha256(self.canonical_payload)
        )


def _proof_dag_size(path: Path) -> ProofDAGSize:
    dag = path.proof_dag
    provisional = ProofDAGSize(
        len(dag.nodes),
        dag.unique_ground_step_nodes,
        dag.unrolled_length,
        max(0, dag.unrolled_length - dag.unique_ground_step_nodes),
        True,
        "",
    )
    result = ProofDAGSize(
        provisional.stored_reachable_nodes,
        provisional.stored_ground_step_nodes,
        provisional.unrolled_ground_steps,
        provisional.sharing_savings_in_step_occurrences,
        provisional.stored_nodes_not_equated_with_unrolled_steps,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies_shape():
        raise AssertionError("proof-DAG size convention failed replay")
    return result


def _coordinate_maximum(left: SemanticCellCounts, right: SemanticCellCounts) \
        -> SemanticCellCounts:
    return SemanticCellCounts(
        max(left.vertices, right.vertices),
        max(left.edges, right.edges),
        max(left.faces, right.faces),
    )


def _intermediate_maxima(path: Path, source: EndpointSize,
                         target: EndpointSize) -> MaximumIntermediateSizes:
    tetrahedra = max(
        (len(key[1]) for key in path.intermediate_canonical_keys
         if type(key) is tuple and len(key) == 2 and type(key[1]) is tuple),
        default=max(source.tetrahedra, target.tetrahedra),
    )
    provisional = MaximumIntermediateSizes(
        _coordinate_maximum(source.semantic_cells, target.semantic_cells),
        max(source.maximum_face_valence, target.maximum_face_valence),
        max(source.mesh_vertices, target.mesh_vertices),
        tetrahedra,
        max(source.label_bit_size, target.label_bit_size),
        True,
        "",
    )
    return MaximumIntermediateSizes(
        provisional.semantic_cells,
        provisional.maximum_face_valence,
        provisional.mesh_vertices,
        provisional.tetrahedra,
        provisional.label_bit_size,
        provisional.coordinatewise_only,
        _sha256(provisional.canonical_payload),
    )


@dataclass(frozen=True)
class PathCostCertificate:
    path_answer_digest: str
    source: EndpointSize
    target: EndpointSize
    path_length: int
    maximum_intermediate_sizes: MaximumIntermediateSizes
    proof_dag_size: ProofDAGSize
    quantifier: BoundQuantifier
    shortest_scope: ShortestScope
    exact_shortest_lower_bound: int | None
    exact_upper_for_this_request: int
    global_bound_claim: bool
    asymptotic_claim: bool
    cost_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-exact-path-cost-v1",
            self.path_answer_digest,
            self.source.size_digest,
            self.target.size_digest,
            self.path_length,
            self.maximum_intermediate_sizes.maxima_digest,
            self.proof_dag_size.size_digest,
            self.quantifier.value,
            self.shortest_scope.value,
            self.exact_shortest_lower_bound,
            self.exact_upper_for_this_request,
            self.global_bound_claim,
            self.asymptotic_claim,
        )

    def verifies(self, path: Path) -> bool:
        if (
            type(path) is not Path
            or not path.verifies()
            or self.path_answer_digest != path.answer_digest
            or not self.source.verifies(path.request.source)
            or not self.target.verifies(path.request.target)
            or type(self.path_length) is not int
            or self.path_length < 0
            or not self.maximum_intermediate_sizes.verifies_shape()
            or not self.proof_dag_size.verifies_shape()
            or type(self.quantifier) is not BoundQuantifier
            or self.quantifier is not BoundQuantifier.EXACT_REQUEST
            or type(self.shortest_scope) is not ShortestScope
            or type(self.exact_upper_for_this_request) is not int
            or self.exact_upper_for_this_request != self.path_length
            or type(self.global_bound_claim) is not bool
            or self.global_bound_claim is not False
            or type(self.asymptotic_claim) is not bool
            or self.asymptotic_claim is not False
            or self.cost_digest != _sha256(self.canonical_payload)
        ):
            return False
        expected_maxima = _intermediate_maxima(path, self.source, self.target)
        expected_dag = _proof_dag_size(path)
        if path.bfs is None:
            shortest_ok = (
                self.shortest_scope is ShortestScope.GLOBAL_IDENTITY
                and self.exact_shortest_lower_bound == 0
                and path.global_shortest_claim
            )
        else:
            shortest_ok = (
                self.shortest_scope is ShortestScope.NAMED_INDUCED_UNIVERSE
                and self.exact_shortest_lower_bound == path.bfs.shortest_distance
                and path.shortest_in_named_induced_universe
                and not path.global_shortest_claim
            )
        return (
            self.path_length == path.proof_dag.unrolled_length
            and self.path_length == len(path.frozen_step_digests)
            and self.maximum_intermediate_sizes == expected_maxima
            and self.proof_dag_size == expected_dag
            and shortest_ok
            and self.exact_shortest_lower_bound <= self.path_length
        )


def path_cost(path: Path) -> PathCostCertificate:
    if type(path) is not Path or not path.verifies():
        raise TypeError("exact cost needs one replaying Work-89 Path answer")
    source = endpoint_size(path.request.source)
    target = endpoint_size(path.request.target)
    shortest_scope = (
        ShortestScope.GLOBAL_IDENTITY if path.bfs is None
        else ShortestScope.NAMED_INDUCED_UNIVERSE
    )
    lower = 0 if path.bfs is None else path.bfs.shortest_distance
    if type(lower) is not int:
        raise AssertionError("a verified path lost its shortest distance")
    provisional = PathCostCertificate(
        path.answer_digest,
        source,
        target,
        path.proof_dag.unrolled_length,
        _intermediate_maxima(path, source, target),
        _proof_dag_size(path),
        BoundQuantifier.EXACT_REQUEST,
        shortest_scope,
        lower,
        path.proof_dag.unrolled_length,
        False,
        False,
        "",
    )
    result = PathCostCertificate(
        provisional.path_answer_digest,
        provisional.source,
        provisional.target,
        provisional.path_length,
        provisional.maximum_intermediate_sizes,
        provisional.proof_dag_size,
        provisional.quantifier,
        provisional.shortest_scope,
        provisional.exact_shortest_lower_bound,
        provisional.exact_upper_for_this_request,
        provisional.global_bound_claim,
        provisional.asymptotic_claim,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(path):
        raise AssertionError("exact path-cost certificate failed replay")
    return result


def _seal(record_type, provisional, digest_field: str):
    """Seal one frozen record using its declared canonical payload."""

    values = {
        field: getattr(provisional, field)
        for field in provisional.__dataclass_fields__
    }
    values[digest_field] = _sha256(provisional.canonical_payload)
    return record_type(**values)


@dataclass(frozen=True)
class NoTotalUpperBoundCertificate:
    source_binding_digest: str
    classification_digest: str
    obstruction: Obstruction
    quantifier: BoundQuantifier
    valid_specification_requires_path_witness: bool
    path_length_upper_function: None
    maximum_intermediate_upper_function: None
    proof_dag_upper_function: None
    no_valid_total_path_length_upper_specification: bool
    no_valid_total_intermediate_upper_specification: bool
    no_valid_total_proof_dag_upper_specification: bool
    reason: str
    infinite_distance_convention_used: bool
    connected_distances_unbounded_claim: bool
    complexity_lower_bound_claim: bool
    asymptotic_claim: bool
    polynomial_bound_claim: bool
    all_presentations_claim: bool
    inherited_connectivity_settled: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-no-total-upper-bound-specification-v1",
            self.source_binding_digest,
            self.classification_digest,
            self.obstruction.answer_digest,
            self.quantifier.value,
            self.valid_specification_requires_path_witness,
            self.path_length_upper_function,
            self.maximum_intermediate_upper_function,
            self.proof_dag_upper_function,
            self.no_valid_total_path_length_upper_specification,
            self.no_valid_total_intermediate_upper_specification,
            self.no_valid_total_proof_dag_upper_specification,
            self.reason,
            self.infinite_distance_convention_used,
            self.connected_distances_unbounded_claim,
            self.complexity_lower_bound_claim,
            self.asymptotic_claim,
            self.polynomial_bound_claim,
            self.all_presentations_claim,
            self.inherited_connectivity_settled,
        )

    def verifies(self) -> bool:
        if (
            self.source_binding_digest != work90_source_binding().binding_digest
            or type(self.obstruction) is not Obstruction
            or not self.obstruction.verifies()
            or self.quantifier is not BoundQuantifier.ALL_CERTIFIED_EQUAL_PHI
            or self.valid_specification_requires_path_witness is not True
            or any(value is not None for value in (
                self.path_length_upper_function,
                self.maximum_intermediate_upper_function,
                self.proof_dag_upper_function,
            ))
            or any(value is not True for value in (
                self.no_valid_total_path_length_upper_specification,
                self.no_valid_total_intermediate_upper_specification,
                self.no_valid_total_proof_dag_upper_specification,
            ))
            or self.reason
            != "the certified equal-Phi K0/G(empty) pair has no path in the exact frozen M_total"
            or any(value is not False for value in (
                self.infinite_distance_convention_used,
                self.connected_distances_unbounded_claim,
                self.complexity_lower_bound_claim,
                self.asymptotic_claim,
                self.polynomial_bound_claim,
                self.all_presentations_claim,
                self.inherited_connectivity_settled,
            ))
            or self.certificate_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            classification = build_geometric_kernel_classification()
            negative = classification.decision.negative_for_m_total
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        if negative is None:
            return False
        witness = negative.decisive_witness
        return (
            self.classification_digest == classification.classification_digest
            and self.obstruction.request.source.endpoint == witness.source.gball
            and self.obstruction.request.target.endpoint == witness.target.gball
            and self.obstruction.request.equality.equality_replayed is True
            and self.obstruction.no_frozen_mtotal_path is True
            and self.obstruction.search_trace is None
        )


@lru_cache(maxsize=1)
def no_total_upper_bound() -> NoTotalUpperBoundCertificate:
    classification = build_geometric_kernel_classification()
    negative = classification.decision.negative_for_m_total
    if negative is None:
        raise AssertionError("Work 90 is specified for the selected negative branch")
    witness = negative.decisive_witness
    answer = answer_request(make_request(witness.source.gball, witness.target.gball))
    if type(answer) is not Obstruction or not validate_answer(answer):
        raise AssertionError("decisive Work-89 request lost its obstruction")
    provisional = NoTotalUpperBoundCertificate(
        work90_source_binding().binding_digest,
        classification.classification_digest,
        answer,
        BoundQuantifier.ALL_CERTIFIED_EQUAL_PHI,
        True,
        None,
        None,
        None,
        True,
        True,
        True,
        "the certified equal-Phi K0/G(empty) pair has no path in the exact frozen M_total",
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        "",
    )
    result = _seal(NoTotalUpperBoundCertificate, provisional,
                   "certificate_digest")
    if not result.verifies():
        raise AssertionError("no-total-upper-bound consequence failed replay")
    return result


@dataclass(frozen=True)
class UniformSchemaChange:
    schema_identifier: str
    family: str
    before_value: int
    after_value: int
    signed_change: int
    absolute_change: int
    scope: SchemaProofScope
    substitutions_covered: bool
    contexts_covered: bool
    proof_basis: str
    row_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-uniform-schema-change-v1",
            self.schema_identifier,
            self.family,
            self.before_value,
            self.after_value,
            self.signed_change,
            self.absolute_change,
            self.scope.value,
            self.substitutions_covered,
            self.contexts_covered,
            self.proof_basis,
        )

    def verifies_shape(self) -> bool:
        return (
            type(self.schema_identifier) is str and bool(self.schema_identifier)
            and self.family in {"M_v", "E_geom"}
            and all(type(value) is int and value >= 0
                    for value in (self.before_value, self.after_value,
                                  self.absolute_change))
            and type(self.signed_change) is int
            and self.signed_change == self.after_value - self.before_value
            and self.absolute_change == abs(self.signed_change)
            and self.scope is SchemaProofScope.ALL_SCHEMA_OCCURRENCES
            and self.substitutions_covered is True
            and self.contexts_covered is True
            and type(self.proof_basis) is str and bool(self.proof_basis)
            and self.row_digest == _sha256(self.canonical_payload)
        )


def _schema_change(
    identifier: str,
    family: str,
    before: int,
    after: int,
    proof_basis: str,
) -> UniformSchemaChange:
    provisional = UniformSchemaChange(
        identifier,
        family,
        before,
        after,
        after - before,
        abs(after - before),
        SchemaProofScope.ALL_SCHEMA_OCCURRENCES,
        True,
        True,
        proof_basis,
        "",
    )
    return _seal(UniformSchemaChange, provisional, "row_digest")


@dataclass(frozen=True)
class BoundedChangePotentialCertificate:
    source_binding_digest: str
    potential_identifier: str
    endpoint_formula: str
    codomain: str
    vertical_rows: tuple[UniformSchemaChange, ...]
    horizontal_schema_ids: tuple[str, ...]
    structural_rows: tuple[UniformSchemaChange, ...]
    change_constant: int
    permitted_whiskering: tuple[str, ...]
    context_generators: tuple[str, ...]
    scope: SchemaProofScope
    total_on_certified_endpoints: bool
    all_substitution_instances: bool
    all_context_instances: bool
    path_inequality: str
    positive_distance_claim_requires_endpoint_difference: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-bounded-change-potential-v1",
            self.source_binding_digest,
            self.potential_identifier,
            self.endpoint_formula,
            self.codomain,
            tuple(row.row_digest for row in self.vertical_rows),
            self.horizontal_schema_ids,
            tuple(row.row_digest for row in self.structural_rows),
            self.change_constant,
            self.permitted_whiskering,
            self.context_generators,
            self.scope.value,
            self.total_on_certified_endpoints,
            self.all_substitution_instances,
            self.all_context_instances,
            self.path_inequality,
            self.positive_distance_claim_requires_endpoint_difference,
        )

    def verifies(self) -> bool:
        expected_vertical = tuple(
            _schema_change(
                row.identifier,
                "M_v",
                row.changed_tetrahedra_before,
                row.changed_tetrahedra_after,
                "local bistellar replacement count is independent of the ground site and carries no label substitution",
            )
            for row in bf.M_V
        )
        expected_structural = tuple(
            _schema_change(
                identifier,
                "E_geom",
                0,
                0,
                "orientation-preserving whole-sphere reindexing preserves carrier cardinality",
            )
            for identifier in FROZEN_STRUCTURAL_IDS
        )
        return (
            self.source_binding_digest == work90_source_binding().binding_digest
            and self.potential_identifier == "carrier-tetrahedron-count"
            and self.endpoint_formula
            == "V_T(B)=len(B.certified_fibre.current.oriented_tetrahedra)"
            and self.codomain == "nonnegative integers"
            and self.vertical_rows == expected_vertical
            and all(row.verifies_shape() for row in self.vertical_rows)
            and tuple(row.schema_identifier for row in self.vertical_rows)
            == FROZEN_VERTICAL_IDS
            and self.horizontal_schema_ids == ()
            and self.structural_rows == expected_structural
            and all(row.verifies_shape() for row in self.structural_rows)
            and tuple(row.schema_identifier for row in self.structural_rows)
            == FROZEN_STRUCTURAL_IDS
            and self.change_constant
            == max(row.absolute_change for row in expected_vertical)
            == 3
            and self.permitted_whiskering == ("identity-whisker",)
            and self.context_generators == ()
            and self.scope is SchemaProofScope.ALL_SCHEMA_OCCURRENCES
            and self.total_on_certified_endpoints is True
            and self.all_substitution_instances is True
            and self.all_context_instances is True
            and self.path_inequality
            == "for every frozen path p:s->t, abs(V_T(t)-V_T(s)) <= 3*length(p)"
            and self.positive_distance_claim_requires_endpoint_difference is True
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def tetrahedron_potential() -> BoundedChangePotentialCertificate:
    vertical = tuple(
        _schema_change(
            row.identifier,
            "M_v",
            row.changed_tetrahedra_before,
            row.changed_tetrahedra_after,
            "local bistellar replacement count is independent of the ground site and carries no label substitution",
        )
        for row in bf.M_V
    )
    structural = tuple(
        _schema_change(
            identifier,
            "E_geom",
            0,
            0,
            "orientation-preserving whole-sphere reindexing preserves carrier cardinality",
        )
        for identifier in FROZEN_STRUCTURAL_IDS
    )
    provisional = BoundedChangePotentialCertificate(
        work90_source_binding().binding_digest,
        "carrier-tetrahedron-count",
        "V_T(B)=len(B.certified_fibre.current.oriented_tetrahedra)",
        "nonnegative integers",
        vertical,
        (),
        structural,
        3,
        ("identity-whisker",),
        (),
        SchemaProofScope.ALL_SCHEMA_OCCURRENCES,
        True,
        True,
        True,
        "for every frozen path p:s->t, abs(V_T(t)-V_T(s)) <= 3*length(p)",
        True,
        "",
    )
    result = _seal(BoundedChangePotentialCertificate, provisional,
                   "certificate_digest")
    if not result.verifies():
        raise AssertionError("tetrahedron bounded-change theorem failed replay")
    return result


@dataclass(frozen=True)
class PotentialPathLowerBound:
    potential_digest: str
    path_answer_digest: str
    quantifier: BoundQuantifier
    shortest_scope: ShortestScope
    source_value: int
    target_value: int
    endpoint_variation: int
    one_step_change_constant: int
    lower_bound: int
    witnessed_path_length: int
    all_bound_path_steps_checked: bool
    conditional_on_path_existence: bool
    global_shortest_claim: bool
    asymptotic_claim: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-potential-path-lower-bound-v1",
            self.potential_digest,
            self.path_answer_digest,
            self.quantifier.value,
            self.shortest_scope.value,
            self.source_value,
            self.target_value,
            self.endpoint_variation,
            self.one_step_change_constant,
            self.lower_bound,
            self.witnessed_path_length,
            self.all_bound_path_steps_checked,
            self.conditional_on_path_existence,
            self.global_shortest_claim,
            self.asymptotic_claim,
        )

    def verifies(self, path: Path) -> bool:
        if (
            type(path) is not Path or not path.verifies()
            or self.potential_digest != tetrahedron_potential().certificate_digest
            or self.path_answer_digest != path.answer_digest
            or self.quantifier is not BoundQuantifier.EXACT_REQUEST
            or self.shortest_scope is not ShortestScope.NONE
            or any(type(value) is not int or value < 0 for value in (
                self.source_value,
                self.target_value,
                self.endpoint_variation,
                self.one_step_change_constant,
                self.lower_bound,
                self.witnessed_path_length,
            ))
            or self.one_step_change_constant != 3
            or self.all_bound_path_steps_checked is not True
            or self.conditional_on_path_existence is not True
            or self.global_shortest_claim is not False
            or self.asymptotic_claim is not False
            or self.certificate_digest != _sha256(self.canonical_payload)
        ):
            return False
        source = endpoint_size(path.request.source).tetrahedra
        target = endpoint_size(path.request.target).tetrahedra
        if path.bfs is None:
            step_changes: tuple[int, ...] = ()
        else:
            try:
                occurrences = _work89.unroll_proof_dag(
                    path.proof_dag, path.bfs.stage
                )
            except (TypeError, ValueError, AssertionError, AttributeError):
                return False
            step_changes = tuple(
                abs(len(row.target_key[1]) - len(row.source_key[1]))
                for row in occurrences
            )
        variation = abs(target - source)
        return (
            self.source_value == source
            and self.target_value == target
            and self.endpoint_variation == variation
            and self.lower_bound == (variation + 2) // 3
            and self.witnessed_path_length == path.proof_dag.unrolled_length
            and all(change <= 3 for change in step_changes)
            and variation <= 3 * self.witnessed_path_length
            and self.lower_bound <= self.witnessed_path_length
        )


def tetrahedron_path_lower_bound(path: Path) -> PotentialPathLowerBound:
    if type(path) is not Path or not path.verifies():
        raise TypeError("potential lower bound needs one replaying Work-89 path")
    source = endpoint_size(path.request.source).tetrahedra
    target = endpoint_size(path.request.target).tetrahedra
    variation = abs(target - source)
    provisional = PotentialPathLowerBound(
        tetrahedron_potential().certificate_digest,
        path.answer_digest,
        BoundQuantifier.EXACT_REQUEST,
        ShortestScope.NONE,
        source,
        target,
        variation,
        3,
        (variation + 2) // 3,
        path.proof_dag.unrolled_length,
        True,
        True,
        False,
        False,
        "",
    )
    result = _seal(PotentialPathLowerBound, provisional, "certificate_digest")
    if not result.verifies(path):
        raise AssertionError("tetrahedron path lower bound failed replay")
    return result


@dataclass(frozen=True)
class PotentialCandidate:
    family: CandidateFamily
    disposition: PotentialDisposition
    endpoint_map: str
    endpoint_map_implemented_on_all_certified_balls: bool
    uniform_change_constant: int | None
    all_schema_occurrences_covered: bool
    all_substitution_instances_covered: bool
    all_context_instances_covered: bool
    promoted_to_path_length_bound: bool
    evidence: str
    rescue_route: str
    candidate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-potential-candidate-v1",
            self.family.value,
            self.disposition.value,
            self.endpoint_map,
            self.endpoint_map_implemented_on_all_certified_balls,
            self.uniform_change_constant,
            self.all_schema_occurrences_covered,
            self.all_substitution_instances_covered,
            self.all_context_instances_covered,
            self.promoted_to_path_length_bound,
            self.evidence,
            self.rescue_route,
        )

    def verifies_shape(self) -> bool:
        return (
            type(self.family) is CandidateFamily
            and type(self.disposition) is PotentialDisposition
            and type(self.endpoint_map) is str and bool(self.endpoint_map)
            and type(self.endpoint_map_implemented_on_all_certified_balls) is bool
            and (self.uniform_change_constant is None or
                 type(self.uniform_change_constant) is int and
                 self.uniform_change_constant >= 0)
            and all(type(value) is bool for value in (
                self.all_schema_occurrences_covered,
                self.all_substitution_instances_covered,
                self.all_context_instances_covered,
                self.promoted_to_path_length_bound,
            ))
            and type(self.evidence) is str and bool(self.evidence)
            and type(self.rescue_route) is str and bool(self.rescue_route)
            and self.promoted_to_path_length_bound
            == (self.disposition is PotentialDisposition.PROMOTED_UNIFORM)
            and (
                self.disposition is not PotentialDisposition.PROMOTED_UNIFORM
                or self.endpoint_map_implemented_on_all_certified_balls
                and type(self.uniform_change_constant) is int
                and self.uniform_change_constant > 0
                and self.all_schema_occurrences_covered
                and self.all_substitution_instances_covered
                and self.all_context_instances_covered
            )
            and (
                self.disposition is not PotentialDisposition.CONSERVED_ONLY
                or self.uniform_change_constant == 0
                and not self.promoted_to_path_length_bound
            )
            and self.candidate_digest == _sha256(self.canonical_payload)
        )


def _candidate(
    family: CandidateFamily,
    disposition: PotentialDisposition,
    endpoint_map: str,
    implemented: bool,
    constant: int | None,
    schema: bool,
    substitutions: bool,
    contexts: bool,
    promoted: bool,
    evidence: str,
    rescue: str,
) -> PotentialCandidate:
    provisional = PotentialCandidate(
        family, disposition, endpoint_map, implemented, constant, schema,
        substitutions, contexts, promoted, evidence, rescue, "",
    )
    return _seal(PotentialCandidate, provisional, "candidate_digest")


@lru_cache(maxsize=1)
def potential_campaign() -> tuple[PotentialCandidate, ...]:
    rows = (
        _candidate(
            CandidateFamily.TORSION_GAP,
            PotentialDisposition.UNAVAILABLE_GLOBAL_DOMAIN,
            "Work-83 occurrence/interface lattice gap coordinate",
            False, None, False, False, False, False,
            "the bounded Work-83 quotient is not a natural total integer-valued map on every Work-79 certified ball",
            "construct an endpoint cochain natural under every structural and vertical occurrence, then prove a uniform coboundary bound",
        ),
        _candidate(
            CandidateFamily.FACE_ISOLATION,
            PotentialDisposition.UNAVAILABLE_UNIFORM_PROOF,
            "minimum dual-carrier depth of a distinguished semantic face",
            False, None, False, False, False, False,
            "no canonical distinguished face and no locality-independent update theorem are available on the full endpoint class",
            "fix a radius and a natural face marking, then prove a bound independent of sites, labels, and carrier size",
        ),
        _candidate(
            CandidateFamily.ZERO_PORT,
            PotentialDisposition.REJECTED_SCOPE_MISMATCH,
            "constructor-relative separation among zero-labelled port gadgets",
            False, None, False, False, False, False,
            "zero ports belong to the G constructor presentation and are not canonically marked on arbitrary certified balls",
            "define a canonical zero-port marking natural under E_geom and all M_v occurrences before measuring its carrier distance",
        ),
        _candidate(
            CandidateFamily.TETRAHEDRAL,
            PotentialDisposition.PROMOTED_UNIFORM,
            "number of current oriented carrier tetrahedra",
            True, 3, True, True, True, True,
            "the four frozen bistellar schemas change the count by +3,-3,+1,-1 and structural reindexing changes it by zero",
            "already promoted; stronger constants require a different potential or a restricted move family",
        ),
        _candidate(
            CandidateFamily.NEWTON_SUPPORT,
            PotentialDisposition.CONSERVED_ONLY,
            "Newton support statistics of the exact expanded Phi polynomial, with empty support for zero",
            True, 0, True, True, True, False,
            "exact M_total steps preserve Phi, so every Phi-derived Newton/support statistic has zero endpoint variation along a path",
            "for a repaired horizontal family, test a local support symmetric-difference statistic that is not already a function of conserved Phi",
        ),
    )
    if (
        tuple(row.family for row in rows) != tuple(CandidateFamily)
        or len({row.family for row in rows}) != 5
        or any(not row.verifies_shape() for row in rows)
        or tuple(row.disposition for row in rows) != (
            PotentialDisposition.UNAVAILABLE_GLOBAL_DOMAIN,
            PotentialDisposition.UNAVAILABLE_UNIFORM_PROOF,
            PotentialDisposition.REJECTED_SCOPE_MISMATCH,
            PotentialDisposition.PROMOTED_UNIFORM,
            PotentialDisposition.CONSERVED_ONLY,
        )
        or sum(row.promoted_to_path_length_bound for row in rows) != 1
        or rows[3].uniform_change_constant != tetrahedron_potential().change_constant
    ):
        raise AssertionError("potential campaign lost its preregistered dispositions")
    return rows


@dataclass(frozen=True)
class ExternalBoundAudit:
    source_identifier: str
    source_digest: str
    adapter_identifier: str
    adapter_digest: str
    status: ExternalBoundStatus
    source_domain: str
    target_domain: str
    hypotheses: tuple[str, ...]
    bound_formula: None
    adapter_available_for_quantitative_bound: bool
    applied_to_frozen_presentation: bool
    no_bound_reason: str
    quantifier: str
    audit_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-external-bound-audit-v1",
            self.source_identifier,
            self.source_digest,
            self.adapter_identifier,
            self.adapter_digest,
            self.status.value,
            self.source_domain,
            self.target_domain,
            self.hypotheses,
            self.bound_formula,
            self.adapter_available_for_quantitative_bound,
            self.applied_to_frozen_presentation,
            self.no_bound_reason,
            self.quantifier,
        )

    def verifies(self) -> bool:
        source_matches = tuple(
            row for row in contracts.source_manifest()
            if row.identifier == self.source_identifier
        )
        adapter_matches = tuple(
            row for row in contracts.source_adapter_manifest()
            if row.identifier == self.adapter_identifier
        )
        if (
            len(source_matches) != 1 or len(adapter_matches) != 1
            or _sha256(source_matches[0]) != self.source_digest
            or _sha256(adapter_matches[0]) != self.adapter_digest
            or source_matches[0].adapter_identifier != self.adapter_identifier
            or adapter_matches[0].source_identifier != self.source_identifier
            or self.hypotheses != source_matches[0].hypotheses
            or self.bound_formula is not None
            or self.adapter_available_for_quantitative_bound is not False
            or self.applied_to_frozen_presentation is not False
            or type(self.no_bound_reason) is not str or not self.no_bound_reason
            or type(self.quantifier) is not str or not self.quantifier
            or self.audit_digest != _sha256(self.canonical_payload)
        ):
            return False
        if self.source_identifier == "casali-fixed-boundary-1995":
            return (
                self.status is ExternalBoundStatus.QUALITATIVE_ONLY
                and self.source_domain
                == "finite triangulations of one compact PL manifold agreeing literally on the boundary"
                and self.target_domain
                == "decorated Work-79 certified 3-balls under frozen M_total"
                and self.no_bound_reason
                == "the imported result supplies qualitative fixed-boundary connectivity, not an effective search radius, path length, or intermediate-size function"
                and self.quantifier == "source-hypothesis-qualified existence only"
            )
        return (
            self.source_identifier == "mijatovic-s3-bounds-v1"
            and self.status is ExternalBoundStatus.UNAVAILABLE_ADAPTER
            and self.source_domain == "triangulations of the closed carrier S^3"
            and self.target_domain
            == "decorated Work-79 certified 3-balls with literal fixed boundary"
            and self.no_bound_reason
            == "the S^3 size/move bound has no discharged capping, decoration, fixed-boundary, or move-translation adapter here"
            and self.quantifier == "not instantiated"
        )


def _manifest_row(identifier: str):
    matches = tuple(row for row in contracts.source_manifest()
                    if row.identifier == identifier)
    if len(matches) != 1:
        raise AssertionError(f"source manifest lost {identifier}")
    return matches[0]


def _adapter_row(identifier: str):
    matches = tuple(row for row in contracts.source_adapter_manifest()
                    if row.identifier == identifier)
    if len(matches) != 1:
        raise AssertionError(f"adapter manifest lost {identifier}")
    return matches[0]


@lru_cache(maxsize=1)
def external_bound_audit() -> tuple[ExternalBoundAudit, ...]:
    casali = _manifest_row("casali-fixed-boundary-1995")
    casali_adapter = _adapter_row(casali.adapter_identifier)
    mijatovic = _manifest_row("mijatovic-s3-bounds-v1")
    mijatovic_adapter = _adapter_row(mijatovic.adapter_identifier)
    provisional = (
        ExternalBoundAudit(
            casali.identifier, _sha256(casali), casali_adapter.identifier,
            _sha256(casali_adapter), ExternalBoundStatus.QUALITATIVE_ONLY,
            "finite triangulations of one compact PL manifold agreeing literally on the boundary",
            "decorated Work-79 certified 3-balls under frozen M_total",
            casali.hypotheses, None, False, False,
            "the imported result supplies qualitative fixed-boundary connectivity, not an effective search radius, path length, or intermediate-size function",
            "source-hypothesis-qualified existence only", "",
        ),
        ExternalBoundAudit(
            mijatovic.identifier, _sha256(mijatovic),
            mijatovic_adapter.identifier, _sha256(mijatovic_adapter),
            ExternalBoundStatus.UNAVAILABLE_ADAPTER,
            "triangulations of the closed carrier S^3",
            "decorated Work-79 certified 3-balls with literal fixed boundary",
            mijatovic.hypotheses, None, False, False,
            "the S^3 size/move bound has no discharged capping, decoration, fixed-boundary, or move-translation adapter here",
            "not instantiated", "",
        ),
    )
    rows = tuple(_seal(ExternalBoundAudit, row, "audit_digest")
                 for row in provisional)
    if any(not row.verifies() for row in rows):
        raise AssertionError("external path-bound audit failed source replay")
    return rows


@dataclass(frozen=True)
class FlatOutputNotPathCertificate:
    work66_source_sha256: str
    family: str
    parameter_domain: str
    flat_active_face_formula: str
    factored_operation_formula: str
    sample_rows: tuple[tuple[int, int, int], ...]
    output_measure: str
    path_measure: str
    polynomial_size_geometry_encoder_available: bool
    move_compatibility_available: bool
    path_length_lower_bound_claim: bool
    intermediate_size_lower_bound_claim: bool
    uses_work91_result: bool
    dag_size_kept_separate: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-flat-output-not-path-v1",
            self.work66_source_sha256,
            self.family,
            self.parameter_domain,
            self.flat_active_face_formula,
            self.factored_operation_formula,
            self.sample_rows,
            self.output_measure,
            self.path_measure,
            self.polynomial_size_geometry_encoder_available,
            self.move_compatibility_available,
            self.path_length_lower_bound_claim,
            self.intermediate_size_lower_bound_claim,
            self.uses_work91_result,
            self.dag_size_kept_separate,
        )

    def verifies(self) -> bool:
        if (
            self.work66_source_sha256 != FROZEN_WORK66_COMPLEXITY_SOURCE_SHA256
            or _source_sha256(work66_complexity) != self.work66_source_sha256
            or self.family != "p_n=product_{i=0}^{n-1}(1+x_i)"
            or self.parameter_domain != "all exact integers n>=0"
            or self.flat_active_face_formula != "2^n"
            or self.factored_operation_formula != "0 if n=0, otherwise 2n-1"
            or self.output_measure != "flat active-face output size"
            or self.path_measure != "frozen-M_total ground-move distance"
            or any(value is not False for value in (
                self.polynomial_size_geometry_encoder_available,
                self.move_compatibility_available,
                self.path_length_lower_bound_claim,
                self.intermediate_size_lower_bound_claim,
                self.uses_work91_result,
            ))
            or self.dag_size_kept_separate is not True
            or self.certificate_digest != _sha256(self.canonical_payload)
        ):
            return False
        return self.sample_rows == _work66_cube_sample_rows() == tuple(
            (n, 2 ** n, 0 if n == 0 else 2 * n - 1)
            for n in range(7)
        )


@lru_cache(maxsize=1)
def _work66_cube_sample_rows() -> tuple[tuple[int, int, int], ...]:
    return tuple(
        (n, report.flat_active_face_lower_bound,
         report.factored_circuit.operation_size)
        for n in range(7)
        for report in (work66_complexity.cube_family_report(n),)
    )


@lru_cache(maxsize=1)
def flat_output_not_path_certificate() -> FlatOutputNotPathCertificate:
    provisional = FlatOutputNotPathCertificate(
        FROZEN_WORK66_COMPLEXITY_SOURCE_SHA256,
        "p_n=product_{i=0}^{n-1}(1+x_i)",
        "all exact integers n>=0",
        "2^n",
        "0 if n=0, otherwise 2n-1",
        _work66_cube_sample_rows(),
        "flat active-face output size",
        "frozen-M_total ground-move distance",
        False,
        False,
        False,
        False,
        False,
        True,
        "",
    )
    result = _seal(FlatOutputNotPathCertificate, provisional,
                   "certificate_digest")
    if not result.verifies():
        raise AssertionError("flat-output/non-path boundary failed replay")
    return result


@dataclass(frozen=True)
class SharingSizeSeparation:
    fixture_digest: str
    stored_reachable_nodes: int
    stored_ground_step_nodes: int
    unrolled_ground_steps: int
    sharing_savings: int
    repeated_subpath_shared: bool
    stored_size_equals_unrolled_size_claim: bool
    shortest_path_claim: bool
    arithmetic_circuit_claim: bool
    extension_complexity_claim: bool
    path_bound_claim: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-sharing-size-separation-v1",
            self.fixture_digest,
            self.stored_reachable_nodes,
            self.stored_ground_step_nodes,
            self.unrolled_ground_steps,
            self.sharing_savings,
            self.repeated_subpath_shared,
            self.stored_size_equals_unrolled_size_claim,
            self.shortest_path_claim,
            self.arithmetic_circuit_claim,
            self.extension_complexity_claim,
            self.path_bound_claim,
        )

    def verifies(self) -> bool:
        try:
            fixture = build_sharing_fixture()
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            fixture.verifies()
            and self.fixture_digest == fixture.certificate_digest
            and self.stored_reachable_nodes == len(fixture.dag.nodes) == 3
            and self.stored_ground_step_nodes == fixture.unique_step_nodes == 2
            and self.unrolled_ground_steps == fixture.unrolled_step_count == 3
            and self.sharing_savings == 1
            and self.repeated_subpath_shared is True
            and fixture.repeated_subpath_shared is True
            and all(value is False for value in (
                self.stored_size_equals_unrolled_size_claim,
                self.shortest_path_claim,
                self.arithmetic_circuit_claim,
                self.extension_complexity_claim,
                self.path_bound_claim,
            ))
            and self.certificate_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def sharing_size_separation() -> SharingSizeSeparation:
    fixture = build_sharing_fixture()
    provisional = SharingSizeSeparation(
        fixture.certificate_digest,
        len(fixture.dag.nodes),
        fixture.unique_step_nodes,
        fixture.unrolled_step_count,
        fixture.unrolled_step_count - fixture.unique_step_nodes,
        True,
        False,
        False,
        False,
        False,
        False,
        "",
    )
    result = _seal(SharingSizeSeparation, provisional, "certificate_digest")
    if not result.verifies():
        raise AssertionError("proof-DAG/path-size separation failed replay")
    return result


@dataclass(frozen=True)
class BoundReportRow:
    identifier: str
    direction: str
    measure: str
    quantifier_class: str
    function: str | None
    one_step_constant: int | None
    no_bound_reason: str | None
    effective: bool
    global_claim: bool
    row_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-bound-report-row-v1",
            self.identifier,
            self.direction,
            self.measure,
            self.quantifier_class,
            self.function,
            self.one_step_constant,
            self.no_bound_reason,
            self.effective,
            self.global_claim,
        )

    def verifies_shape(self) -> bool:
        return (
            type(self.identifier) is str and bool(self.identifier)
            and self.direction in {"upper", "lower", "non-path"}
            and type(self.measure) is str and bool(self.measure)
            and type(self.quantifier_class) is str and bool(self.quantifier_class)
            and (self.function is None or type(self.function) is str and
                 bool(self.function))
            and (self.one_step_constant is None or
                 type(self.one_step_constant) is int and
                 self.one_step_constant >= 0)
            and (self.no_bound_reason is None or
                 type(self.no_bound_reason) is str and bool(self.no_bound_reason))
            and ((self.function is None) == (self.no_bound_reason is not None))
            and type(self.effective) is bool
            and type(self.global_claim) is bool
            and self.row_digest == _sha256(self.canonical_payload)
        )


def _bound_row(
    identifier: str,
    direction: str,
    measure: str,
    quantifier: str,
    function: str | None,
    constant: int | None,
    reason: str | None,
    effective: bool,
    global_claim: bool,
) -> BoundReportRow:
    provisional = BoundReportRow(
        identifier, direction, measure, quantifier, function, constant,
        reason, effective, global_claim, "",
    )
    result = _seal(BoundReportRow, provisional, "row_digest")
    if not result.verifies_shape():
        raise AssertionError("bound summary row is malformed")
    return result


@dataclass(frozen=True)
class BoundSummary:
    source_binding_digest: str
    upper_rows: tuple[BoundReportRow, ...]
    lower_rows: tuple[BoundReportRow, ...]
    incomparable_measures_kept_separate: bool
    breadth_first_radius_derived_from_inputs: bool
    regression_fit_used_as_theorem: bool
    polynomial_path_bound_claim: bool
    polynomial_intermediate_bound_claim: bool
    summary_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-upper-lower-summary-v1",
            self.source_binding_digest,
            tuple(row.row_digest for row in self.upper_rows),
            tuple(row.row_digest for row in self.lower_rows),
            self.incomparable_measures_kept_separate,
            self.breadth_first_radius_derived_from_inputs,
            self.regression_fit_used_as_theorem,
            self.polynomial_path_bound_claim,
            self.polynomial_intermediate_bound_claim,
        )

    def verifies(self) -> bool:
        return (
            self.source_binding_digest == work90_source_binding().binding_digest
            and len(self.upper_rows) == 5
            and len(self.lower_rows) == 4
            and all(row.verifies_shape()
                    for row in self.upper_rows + self.lower_rows)
            and tuple(row.identifier for row in self.upper_rows) == (
                "all-equal-Phi-frozen-Mtotal",
                "global-identity-request",
                "ONE_FOUR-forward-request",
                "Casali-fixed-boundary-import",
                "Mijatovic-S3-import",
            )
            and tuple(row.identifier for row in self.lower_rows) == (
                "tetrahedron-Lipschitz",
                "ONE_FOUR-forward-induced-shortest",
                "ONE_FOUR-reverse-induced-shortest",
                "Work66-flat-output-not-move-distance",
            )
            and self.upper_rows[0].function is None
            and self.upper_rows[0].global_claim is True
            and self.upper_rows[1].function == "0"
            and self.upper_rows[2].function == "1"
            and self.upper_rows[3].function is None
            and self.upper_rows[4].function is None
            and self.lower_rows[0].function == "ceil(abs(Delta tetrahedra)/3)"
            and self.lower_rows[0].one_step_constant == 3
            and self.lower_rows[0].global_claim is True
            and self.lower_rows[1].function == "1"
            and self.lower_rows[2].function == "1"
            and self.lower_rows[3].direction == "non-path"
            and self.lower_rows[3].function is None
            and self.incomparable_measures_kept_separate is True
            and self.breadth_first_radius_derived_from_inputs is False
            and self.regression_fit_used_as_theorem is False
            and self.polynomial_path_bound_claim is False
            and self.polynomial_intermediate_bound_claim is False
            and self.summary_digest == _sha256(self.canonical_payload)
        )


def _bound_summary(
    identity_cost: PathCostCertificate,
    forward_cost: PathCostCertificate,
    reverse_cost: PathCostCertificate,
) -> BoundSummary:
    no_total = no_total_upper_bound()
    external = external_bound_audit()
    potential = tetrahedron_potential()
    flat = flat_output_not_path_certificate()
    upper = (
        _bound_row(
            "all-equal-Phi-frozen-Mtotal", "upper",
            "path length, intermediate size, and proof-DAG size",
            no_total.quantifier.value, None, None, no_total.reason,
            False, True,
        ),
        _bound_row(
            "global-identity-request", "upper", "path length",
            identity_cost.quantifier.value, str(identity_cost.path_length),
            None, None, True, False,
        ),
        _bound_row(
            "ONE_FOUR-forward-request", "upper", "path length",
            forward_cost.quantifier.value, str(forward_cost.path_length),
            None, None, True, False,
        ),
        _bound_row(
            "Casali-fixed-boundary-import", "upper", "path/intermediate size",
            external[0].quantifier, None, None, external[0].no_bound_reason,
            False, False,
        ),
        _bound_row(
            "Mijatovic-S3-import", "upper", "path/intermediate size",
            external[1].quantifier, None, None, external[1].no_bound_reason,
            False, False,
        ),
    )
    lower = (
        _bound_row(
            "tetrahedron-Lipschitz", "lower", "length of every existing path",
            "every frozen-M_total path between one bound endpoint pair",
            "ceil(abs(Delta tetrahedra)/3)", potential.change_constant,
            None, True, True,
        ),
        _bound_row(
            "ONE_FOUR-forward-induced-shortest", "lower", "path length",
            forward_cost.shortest_scope.value,
            str(forward_cost.exact_shortest_lower_bound), None, None,
            True, False,
        ),
        _bound_row(
            "ONE_FOUR-reverse-induced-shortest", "lower", "path length",
            reverse_cost.shortest_scope.value,
            str(reverse_cost.exact_shortest_lower_bound), None, None,
            True, False,
        ),
        _bound_row(
            "Work66-flat-output-not-move-distance", "non-path",
            flat.output_measure, flat.parameter_domain, None, None,
            "2^n is a flat output-size lower bound; no geometry encoder or move-compatibility theorem turns it into move distance",
            False, False,
        ),
    )
    provisional = BoundSummary(
        work90_source_binding().binding_digest,
        upper,
        lower,
        True,
        False,
        False,
        False,
        False,
        "",
    )
    result = _seal(BoundSummary, provisional, "summary_digest")
    if not result.verifies():
        raise AssertionError("upper/lower bound summary failed replay")
    return result


@dataclass(frozen=True)
class Work90Probe:
    source_binding: Work90SourceBinding
    measure_convention: FrozenMeasureConvention
    no_total_upper: NoTotalUpperBoundCertificate
    identity_path: Path
    forward_path: Path
    reverse_path: Path
    identity_cost: PathCostCertificate
    forward_cost: PathCostCertificate
    reverse_cost: PathCostCertificate
    identity_potential_lower: PotentialPathLowerBound
    forward_potential_lower: PotentialPathLowerBound
    reverse_potential_lower: PotentialPathLowerBound
    potential: BoundedChangePotentialCertificate
    candidate_rows: tuple[PotentialCandidate, ...]
    external_rows: tuple[ExternalBoundAudit, ...]
    flat_output_boundary: FlatOutputNotPathCertificate
    sharing_boundary: SharingSizeSeparation
    summary: BoundSummary
    selected_branch: str
    universal_path_compiler_claim: bool
    global_bfs_bound_claim: bool
    unrestricted_connected_distance_bound_claim: bool
    inherited_connectivity_settled: bool
    probe_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work90-probe-v1",
            self.source_binding.binding_digest,
            self.measure_convention.convention_digest,
            self.no_total_upper.certificate_digest,
            self.identity_path.answer_digest,
            self.forward_path.answer_digest,
            self.reverse_path.answer_digest,
            self.identity_cost.cost_digest,
            self.forward_cost.cost_digest,
            self.reverse_cost.cost_digest,
            self.identity_potential_lower.certificate_digest,
            self.forward_potential_lower.certificate_digest,
            self.reverse_potential_lower.certificate_digest,
            self.potential.certificate_digest,
            tuple(row.candidate_digest for row in self.candidate_rows),
            tuple(row.audit_digest for row in self.external_rows),
            self.flat_output_boundary.certificate_digest,
            self.sharing_boundary.certificate_digest,
            self.summary.summary_digest,
            self.selected_branch,
            self.universal_path_compiler_claim,
            self.global_bfs_bound_claim,
            self.unrestricted_connected_distance_bound_claim,
            self.inherited_connectivity_settled,
        )

    def verifies(self) -> bool:
        return (
            self.source_binding.verifies()
            and self.measure_convention.verifies()
            and self.no_total_upper.verifies()
            and all(type(path) is Path and path.verifies() for path in (
                self.identity_path, self.forward_path, self.reverse_path,
            ))
            and self.identity_cost.verifies(self.identity_path)
            and self.forward_cost.verifies(self.forward_path)
            and self.reverse_cost.verifies(self.reverse_path)
            and self.identity_cost.path_length == 0
            and self.identity_cost.shortest_scope is ShortestScope.GLOBAL_IDENTITY
            and self.forward_cost.path_length == 1
            and self.reverse_cost.path_length == 1
            and self.forward_cost.exact_shortest_lower_bound == 1
            and self.reverse_cost.exact_shortest_lower_bound == 1
            and self.forward_cost.shortest_scope
            is ShortestScope.NAMED_INDUCED_UNIVERSE
            and self.reverse_cost.shortest_scope
            is ShortestScope.NAMED_INDUCED_UNIVERSE
            and self.identity_potential_lower.verifies(self.identity_path)
            and self.forward_potential_lower.verifies(self.forward_path)
            and self.reverse_potential_lower.verifies(self.reverse_path)
            and self.identity_potential_lower.lower_bound == 0
            and self.forward_potential_lower.lower_bound == 1
            and self.reverse_potential_lower.lower_bound == 1
            and self.potential.verifies()
            and self.candidate_rows == potential_campaign()
            and self.external_rows == external_bound_audit()
            and self.flat_output_boundary.verifies()
            and self.sharing_boundary.verifies()
            and self.summary.verifies()
            and self.selected_branch == "negative_for_M_total"
            and all(value is False for value in (
                self.universal_path_compiler_claim,
                self.global_bfs_bound_claim,
                self.unrestricted_connected_distance_bound_claim,
                self.inherited_connectivity_settled,
            ))
            and self.forward_path.request.source == self.reverse_path.request.target
            and self.forward_path.request.target == self.reverse_path.request.source
            and self.probe_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_work90_probe() -> Work90Probe:
    no_total = no_total_upper_bound()
    identity_answer = answer_request(make_request(
        no_total.obstruction.request.source.endpoint,
        no_total.obstruction.request.source.endpoint,
    ))
    universe = replay_named_induced_universe(UniverseStage.ONE_FOUR)
    if not universe.edges:
        raise AssertionError("ONE_FOUR universe unexpectedly lost all edges")
    edge = universe.edges[0]
    source = build_induced_endpoint(UniverseStage.ONE_FOUR, edge.source_key)
    target = build_induced_endpoint(UniverseStage.ONE_FOUR, edge.target_key)
    forward_answer = answer_request(make_induced_request(source, target))
    reverse_answer = answer_request(make_induced_request(target, source))
    if any(type(answer) is not Path or not validate_answer(answer) for answer in (
        identity_answer, forward_answer, reverse_answer,
    )):
        raise AssertionError("supported Work-89 paths lost their exact answer type")
    identity = identity_answer
    forward = forward_answer
    reverse = reverse_answer
    identity_cost = path_cost(identity)
    forward_cost = path_cost(forward)
    reverse_cost = path_cost(reverse)
    provisional = Work90Probe(
        work90_source_binding(),
        frozen_measure_convention(),
        no_total,
        identity,
        forward,
        reverse,
        identity_cost,
        forward_cost,
        reverse_cost,
        tetrahedron_path_lower_bound(identity),
        tetrahedron_path_lower_bound(forward),
        tetrahedron_path_lower_bound(reverse),
        tetrahedron_potential(),
        potential_campaign(),
        external_bound_audit(),
        flat_output_not_path_certificate(),
        sharing_size_separation(),
        _bound_summary(identity_cost, forward_cost, reverse_cost),
        "negative_for_M_total",
        False,
        False,
        False,
        False,
        "",
    )
    result = _seal(Work90Probe, provisional, "probe_digest")
    if not result.verifies():
        raise AssertionError("Work-90 probe failed full deterministic replay")
    return result
