"""Independent Work-87 falsifier for the frozen geometric presentation.

Finite component searches in this module are deliberately separated from
schema-universal invariant certificates.  Every bounded exit has global
verdict ``UNKNOWN``; only an invariant checked against the complete frozen
``M_total`` may separate an all-parameter family.

The implementation does not import Work 86's normalizer or its verifiers.
"""

from __future__ import annotations

from collections import Counter, deque
import ast
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import inspect
import itertools
import math
import textwrap
from typing import Iterable, Sequence

import sympy as sp

from . import arithmetic_macroball as am
from . import boundary_fibration as bf
from . import geometric_polygraph as gp
from . import kernel_gadgets as kg
from . import kernel_gap as kgo
from . import proof_recognition as pr
from .proof_recognition import MacroballSnapshot


FROZEN_WORK85_TOTAL_DIGEST = (
    "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8"
)
FROZEN_WORK84_CANDIDATE_DIGEST = (
    "3d303ba9ac4120c63d3aed3f9f33902147dbda2c834a55d0c96ac872e965f481"
)
FROZEN_WORK85_HORIZONTAL_DIGEST = (
    "321c8f59cce8f0b7821d79a3f61868e813235aea83efc069c7d9b4bcc7d95b5d"
)
FROZEN_VERTICAL_IDS = (
    "Mv/v1/dim3/1->4/interior/literal-tau/inert",
    "Mv/v1/dim3/4->1/interior/literal-tau/inert",
    "Mv/v1/dim3/2->3/interior/literal-tau/inert",
    "Mv/v1/dim3/3->2/interior/literal-tau/inert",
)
FROZEN_STRUCTURAL_IDS = (
    "struct.orientation-preserving-reindex.forward",
    "struct.orientation-preserving-reindex.reverse",
)
FROZEN_CONSTRUCTOR_AST_DIGESTS = (
    ("monomial_semantic_sphere", "fd95a289c4e1629b2564f4bfea3f287af384d8c84daaa3b9a2fe71caffafe888"),
    ("semantic_zero_port_sum", "6e7fb382d4f1c52cea476699615593d5ad0e8210c4fe4db36db0c24b1e48e376"),
    ("G", "c6d59af96f4a932592a3e607236c01f41c9397f10ac1d0e27c39e5ada96bdf09"),
    ("degree_n_shape", "22952c217c24460f24d8a2b6d76d9846f28cab7995719ed74a69188b0267cced"),
    ("_canonical_zero_semantic_sphere", "9036dbe32e1dd41559653faaae1eba126eabca2733034aa3033b1c79c8c1e8a7"),
    ("tau", "6f792adb661b1b0713f1cd5ff2e969c3bcc252745328ea0ee82636d22cf090da"),
    ("canonical_carrier", "50db63ddc94a80826fd3a659d76083d6f584b1678ab82b814112a97c548f090a"),
)
FROZEN_ARITHMETIC_MACROBALL_SOURCE_DIGEST = (
    "cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12"
)
FROZEN_KERNEL_GAP_SOURCE_DIGEST = (
    "073700c359cc93e23780b83018fcb59cf7d6e4cf073d7029e7127df4ae233edc"
)
FROZEN_WORK83_STRUCTURAL_DIGESTS = (
    (
        "0fa7d2db792b684290486f4969d61344143d7f5ea4261b354c899df326604b9b",
        "1ed100c618cc489d5cc13d23d2cad8f9e4fdd4cd2c7a897863f61fa0fd44f4d2",
        "6484e33f642543d50792abd9ce58631a0d4f624edf0674ebcbcc843de05e7928",
    ),
    (
        "980182171412d42e351703ec326b48d2e390a91d552ee9fb5f0ec7bbcb3ddd80",
        "c9babbda500fefd262d02eee4ba01140685fddd2fa7f58cf0aac2ab30846f238",
        "78e3c938446ddd0b0c7149fa454e7168f0d31d89c8af39b697f45de6924dca6a",
    ),
    (
        "db12656a15ed5b325b54d09b52da53fc490f473e6c1fed90af080f7fa59b812c",
        "fee854265f8e9250bf39416827c439b2dff0c8e783fd212a43aa32cf40bdf8e5",
        "18c579ea56d95aaf56fb81a5b3fe9e9e394a2f5087d50635ece50a9d0a20a8ac",
    ),
)
FROZEN_U_TO_PHI_AST_DIGEST = (
    "9068e6d5d9e46911e26f19936166489954cb75e020044ca61f9efc3bce73600f"
)
TETRA_FACE_CYCLES = (
    (1, 2, 3),
    (0, 3, 2),
    (0, 1, 3),
    (0, 2, 1),
)


__all__ = [
    "FROZEN_WORK85_TOTAL_DIGEST",
    "FROZEN_WORK84_CANDIDATE_DIGEST",
    "FROZEN_WORK85_HORIZONTAL_DIGEST",
    "FROZEN_VERTICAL_IDS",
    "FROZEN_STRUCTURAL_IDS",
    "FROZEN_CONSTRUCTOR_AST_DIGESTS",
    "FROZEN_ARITHMETIC_MACROBALL_SOURCE_DIGEST",
    "FROZEN_KERNEL_GAP_SOURCE_DIGEST",
    "FROZEN_WORK83_STRUCTURAL_DIGESTS",
    "GlobalVerdict",
    "SearchExit",
    "FrozenPresentationGuard",
    "LabelToken",
    "RecognitionTrustClass",
    "UniverseStage",
    "FalsifierBound",
    "TetraSeed",
    "IndependentBoundaryProfile",
    "CarrierStateRecord",
    "UniverseEdge",
    "FiniteUniverseCertificate",
    "SearchBudget",
    "FiniteSearchCertificate",
    "SchemaProofScope",
    "VerticalSchemaInvariantProof",
    "StructuralInvariantProof",
    "CertifiedGBallObject",
    "GroundPatchEmbedding",
    "WholeSphereStructuralOccurrence",
    "FrozenTotalStepKind",
    "FrozenTotalStep",
    "FrozenTotalPath",
    "StructuralExtensionPolicy",
    "CertificationLiftPolicy",
    "TotalStepCoverageCertificate",
    "FixedPresentationInvariantCertificate",
    "IndependentEndpoint",
    "K0G0SeparationCertificate",
    "AffineCount",
    "ConstructorRecipe",
    "ConstructorSourceBinding",
    "AffineLabelInduction",
    "AffineShapeInduction",
    "MonomialSphereBlueprint",
    "ZeroPortGluingBlueprint",
    "CanonicalZeroBlueprint",
    "AffineConstructorInductionCertificate",
    "CancellationConstructorRecurrence",
    "ParametricCancellationMember",
    "ParametricCancellationCertificate",
    "GapLayer",
    "GapSignature",
    "GapLayerCertificate",
    "GapBoundComparison",
    "FinalGapTowerCertificate",
    "DetectorFamily",
    "DetectorOutcome",
    "DetectorEvidenceKind",
    "DetectorEvidence",
    "DetectorAttempt",
    "FactorizationStage",
    "FactorizationArrowKind",
    "FactorizationArrowCertificate",
    "ArrowPropertyStatus",
    "FactorizationPropertyAudit",
    "BoundaryDetectorStrictnessWitness",
    "FibreFactorizationCertificate",
    "Work87Probe",
    "require_frozen_presentation",
    "orientation_preserving_tetra_permutations",
    "canonical_tetra_labeling",
    "preregistered_bounds",
    "build_finite_universe",
    "run_finite_search",
    "independent_boundary_profile",
    "independent_phi",
    "independent_occurrences",
    "certified_gball_object",
    "verify_vertical_occurrence_invariant",
    "verify_structural_equation_invariant",
    "verify_whole_structural_invariant",
    "construct_whole_sphere_structural_occurrence",
    "fixed_presentation_invariant",
    "k0_g0_separation",
    "parametric_cancellation_certificate",
    "recompute_final_gap_tower",
    "detector_campaign",
    "boundary_detector_strictness_witness",
    "fibre_factorization_certificate",
    "build_work87_probe",
]


def _sha256(payload: object) -> str:
    return hashlib.sha256(repr(payload).encode("utf-8")).hexdigest()


def _is_digest(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _exact_nonnegative(value: object, noun: str) -> int:
    if type(value) is not int or value < 0:
        raise TypeError(f"{noun} must be one exact nonnegative integer")
    return value


def _minimal_rotation(values: tuple) -> tuple:
    if not values:
        return ()
    return min(values[index:] + values[:index] for index in range(len(values)))


def _permutation_sign(permutation: tuple[int, ...]) -> int:
    inversions = sum(
        permutation[left] > permutation[right]
        for left in range(len(permutation))
        for right in range(left + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


class GlobalVerdict(str, Enum):
    """A bounded computation never decides unrestricted connectivity."""

    UNKNOWN = "UNKNOWN"


class SearchExit(str, Enum):
    EXHAUSTED_DECLARED_UNIVERSE = "exhausted-declared-universe"
    DEPTH_LIMIT = "depth-limit"
    QUEUE_LIMIT = "queue-limit"
    STATE_LIMIT = "state-limit"
    BOUNDARY_LIMIT = "boundary-limit"


@dataclass(frozen=True)
class SearchExitWitness:
    exit: SearchExit
    required: tuple[int, ...]
    supplied: tuple[int, ...]
    explanation: str

    def verifies_shape(self) -> bool:
        return (
            type(self.exit) is SearchExit
            and type(self.required) is tuple
            and type(self.supplied) is tuple
            and len(self.required) == len(self.supplied)
            and all(type(item) is int and item >= 0
                    for item in self.required + self.supplied)
            and type(self.explanation) is str
            and bool(self.explanation)
        )


@dataclass(frozen=True)
class FrozenPresentationGuard:
    """Fail-closed handoff from Work 85; candidate digests are rejected."""

    accepted_digest: str = FROZEN_WORK85_TOTAL_DIGEST
    rejected_candidate_digest: str = FROZEN_WORK84_CANDIDATE_DIGEST

    horizontal_digest: str = FROZEN_WORK85_HORIZONTAL_DIGEST
    vertical_schema_ids: tuple[str, ...] = FROZEN_VERTICAL_IDS
    horizontal_schema_ids: tuple[str, ...] = ()
    structural_equation_ids: tuple[str, ...] = FROZEN_STRUCTURAL_IDS
    census: tuple[int, int, int, int, int, int, int] = (18, 16, 2, 4, 2, 0, 4)

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            self.accepted_digest != FROZEN_WORK85_TOTAL_DIGEST
            or self.rejected_candidate_digest != FROZEN_WORK84_CANDIDATE_DIGEST
            or self.horizontal_digest != FROZEN_WORK85_HORIZONTAL_DIGEST
            or self.accepted_digest == self.rejected_candidate_digest
            or self.vertical_schema_ids != FROZEN_VERTICAL_IDS
            or self.horizontal_schema_ids != ()
            or self.structural_equation_ids != FROZEN_STRUCTURAL_IDS
            or self.census != (18, 16, 2, 4, 2, 0, 4)
        ):
            return False
        try:
            probe = kg.build_kernel_gadget_probe()
            total = probe.total
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            probe.verifies()
            and total.verifies()
            and total.total_digest == self.accepted_digest
            and total.horizontal.candidate_digest == self.rejected_candidate_digest
            and total.horizontal.mh_digest == self.horizontal_digest
            and tuple(row.identifier for row in total.vertical_selection.selected_schemas)
            == self.vertical_schema_ids
            and tuple(row.identifier for row in total.horizontal.selected_schemas)
            == self.horizontal_schema_ids
            and tuple(row.identifier for row in total.structural_theory.equations)
            == self.structural_equation_ids
            and (
                probe.candidate_count,
                probe.obstructed_count,
                probe.conditional_structural_template_count,
                probe.syntactic_reindexing_count,
                probe.orientation_refuted_reindexing_count,
                probe.horizontal_generator_count,
                probe.vertical_schema_count,
            )
            == self.census
        )

    def accepts(self, digest: object) -> bool:
        return type(digest) is str and digest == self.accepted_digest


def require_frozen_presentation(digest: object) -> FrozenPresentationGuard:
    guard = FrozenPresentationGuard()
    if not guard.verifies() or not guard.accepts(digest):
        raise ValueError("Work 87 accepts only the final Work-85 M_total digest")
    return guard


class LabelToken(int, Enum):
    ZERO = 0
    ONE = 1
    NEG_ONE = 2
    X0 = 3


FALSIFIER_LABEL_ALPHABET = (
    LabelToken.ZERO,
    LabelToken.ONE,
    LabelToken.NEG_ONE,
    LabelToken.X0,
)


def _atomic_label(token: LabelToken) -> am.AtomicLabel:
    if type(token) is not LabelToken:
        raise TypeError("tetrahedral labels use the exact Work-87 alphabet")
    return {
        LabelToken.ZERO: am.AtomicLabel.zero(),
        LabelToken.ONE: am.AtomicLabel.one(),
        LabelToken.NEG_ONE: am.AtomicLabel.neg_one(),
        LabelToken.X0: am.AtomicLabel.atom(0),
    }[token]


def _label_token(label: am.AtomicLabel) -> LabelToken:
    if type(label) is not am.AtomicLabel:
        raise TypeError("independent label extraction needs one AtomicLabel")
    if label.kind is am.LabelKind.ZERO:
        return LabelToken.ZERO
    if label.kind is am.LabelKind.ONE:
        return LabelToken.ONE
    if label.kind is am.LabelKind.NEG_ONE:
        return LabelToken.NEG_ONE
    if label.kind is am.LabelKind.ATOM and label.atom_code == 0:
        return LabelToken.X0
    raise ValueError("the preregistered falsifier alphabet is {0,1,-1,x0}")


@lru_cache(maxsize=1)
def orientation_preserving_tetra_permutations() -> tuple[tuple[int, ...], ...]:
    """Derive ``A4`` from parity; no stored orbit table is trusted."""

    result = tuple(
        permutation
        for permutation in itertools.permutations(range(4))
        if _permutation_sign(permutation) == 1
    )
    if len(result) != 12 or (0, 1, 2, 3) not in result:
        raise AssertionError("independent parity derivation did not produce A4")
    closure = {
        tuple(left[right[index]] for index in range(4))
        for left in result
        for right in result
    }
    if closure != set(result):
        raise AssertionError("derived orientation-preserving permutations are not closed")
    return result


def _reindex_labeling(
    labeling: tuple[LabelToken, LabelToken, LabelToken, LabelToken],
    permutation: tuple[int, ...],
) -> tuple[LabelToken, LabelToken, LabelToken, LabelToken]:
    if (
        type(labeling) is not tuple
        or len(labeling) != 4
        or any(type(item) is not LabelToken for item in labeling)
        or permutation not in orientation_preserving_tetra_permutations()
    ):
        raise TypeError("A4 reindexing needs one exact oriented tetra labeling")
    target: list[LabelToken | None] = [None, None, None, None]
    for source, destination in enumerate(permutation):
        target[destination] = labeling[source]
    if any(item is None for item in target):  # pragma: no cover - permutation shape
        raise AssertionError("permutation failed to cover the tetrahedron")
    return tuple(target)  # type: ignore[return-value]


def canonical_tetra_labeling(
    labeling: tuple[LabelToken, LabelToken, LabelToken, LabelToken],
) -> tuple[LabelToken, LabelToken, LabelToken, LabelToken]:
    return min(
        (_reindex_labeling(labeling, permutation)
         for permutation in orientation_preserving_tetra_permutations()),
        key=lambda row: tuple(item.value for item in row),
    )


def _tetra_semantic_sphere(
    labeling: tuple[LabelToken, LabelToken, LabelToken, LabelToken],
    name: str,
) -> am.SemanticSphere:
    if canonical_tetra_labeling(labeling) != labeling:
        raise ValueError("falsifier tetrahedra use canonical A4 representatives")
    return am.SemanticSphere(
        tuple(am.SemanticVertex(index, _atomic_label(label))
              for index, label in enumerate(labeling)),
        tuple(am.SemanticFace(index, cycle)
              for index, cycle in enumerate(TETRA_FACE_CYCLES)),
        name,
    )


def _label_signature(label: am.AtomicLabel) -> tuple[str, int | None]:
    if type(label) is not am.AtomicLabel:
        raise TypeError("generic profile labels are exact AtomicLabel values")
    return label.kind.value, label.atom_code


def _token_signature(token: LabelToken) -> tuple[str, int | None]:
    if type(token) is not LabelToken:
        raise TypeError("finite-panel lookup needs one exact LabelToken")
    return _label_signature(_atomic_label(token))


def _label_polynomial(label: am.AtomicLabel) -> sp.Expr:
    if type(label) is not am.AtomicLabel:
        raise TypeError("independent label evaluation needs one AtomicLabel")
    if label.kind is am.LabelKind.ZERO:
        return sp.Integer(0)
    if label.kind is am.LabelKind.ONE:
        return sp.Integer(1)
    if label.kind is am.LabelKind.NEG_ONE:
        return sp.Integer(-1)
    if label.kind is am.LabelKind.ATOM and type(label.atom_code) is int \
            and label.atom_code >= 0:
        return sp.Symbol(f"x_{label.atom_code + 1}", integer=True)
    raise ValueError("malformed generic atomic label")


def independent_phi(value: am.SemanticSphere | am.Macroball) -> sp.Expr:
    sphere = value.semantic if type(value) is am.Macroball else value
    if type(sphere) is not am.SemanticSphere:
        raise TypeError("independent Phi needs one exact semantic sphere or macroball")
    labels = sphere.label_map
    total: sp.Expr = sp.Integer(0)
    for face in sphere.faces:
        product_value: sp.Expr = sp.Integer(1)
        for vertex in face.cycle:
            product_value *= _label_polynomial(labels[vertex])
        total += product_value
    return sp.expand(total)


def independent_occurrences(
    value: am.SemanticSphere | am.Macroball,
) -> tuple[tuple[int, tuple[int, ...]], ...]:
    sphere = value.semantic if type(value) is am.Macroball else value
    if type(sphere) is not am.SemanticSphere:
        raise TypeError("independent occurrence extraction needs one exact semantic object")
    labels = sphere.label_map
    rows: list[tuple[int, tuple[int, ...]]] = []
    for face in sphere.faces:
        face_labels = tuple(labels[vertex] for vertex in face.cycle)
        if any(label.kind is am.LabelKind.ZERO for label in face_labels):
            continue
        sign = -1 if sum(label.kind is am.LabelKind.NEG_ONE for label in face_labels) % 2 else 1
        atoms = tuple(sorted(
            int(label.atom_code) for label in face_labels
            if label.kind is am.LabelKind.ATOM and label.atom_code is not None
        ))
        rows.append((sign, atoms))
    return tuple(sorted(rows))


@dataclass(frozen=True)
class IndependentBoundaryProfile:
    vertex_labels: tuple[tuple[str, int | None, int], ...]
    face_incidences: tuple[tuple[str, int | None, int], ...]
    oriented_face_label_cycles: tuple[tuple[tuple[str, int | None], ...], ...]
    face_valences: tuple[int, ...]
    vertices: int
    edges: int
    faces: int

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.vertex_labels,
            self.face_incidences,
            self.oriented_face_label_cycles,
            self.face_valences,
            self.vertices,
            self.edges,
            self.faces,
        )

    def count_vertices(self, token: LabelToken) -> int:
        if type(token) is not LabelToken:
            raise TypeError("profile lookup needs one exact label token")
        kind, atom = _token_signature(token)
        return {(row_kind, row_atom): count
                for row_kind, row_atom, count in self.vertex_labels}.get((kind, atom), 0)

    def count_incidences(self, token: LabelToken) -> int:
        if type(token) is not LabelToken:
            raise TypeError("profile lookup needs one exact label token")
        kind, atom = _token_signature(token)
        return {(row_kind, row_atom): count
                for row_kind, row_atom, count in self.face_incidences}.get((kind, atom), 0)

    def count_label_vertices(self, kind: am.LabelKind, atom_code: int | None) -> int:
        if type(kind) is not am.LabelKind:
            raise TypeError("generic vertex-profile lookup needs one LabelKind")
        return {(row_kind, row_atom): count
                for row_kind, row_atom, count in self.vertex_labels}.get(
                    (kind.value, atom_code), 0
                )

    def count_label_incidences(self, kind: am.LabelKind, atom_code: int | None) -> int:
        if type(kind) is not am.LabelKind:
            raise TypeError("generic incidence-profile lookup needs one LabelKind")
        return {(row_kind, row_atom): count
                for row_kind, row_atom, count in self.face_incidences}.get(
                    (kind.value, atom_code), 0
                )


def independent_boundary_profile(
    value: am.SemanticSphere | am.Macroball,
) -> IndependentBoundaryProfile:
    sphere = value.semantic if type(value) is am.Macroball else value
    if type(sphere) is not am.SemanticSphere:
        raise TypeError("independent profiles need one exact semantic object")
    labels = sphere.label_map
    vertex_counts = Counter(_label_signature(vertex.label) for vertex in sphere.vertices)
    incidence_counts = Counter(
        _label_signature(labels[vertex])
        for face in sphere.faces
        for vertex in face.cycle
    )
    cycles = tuple(sorted(
        _minimal_rotation(tuple(_label_signature(labels[vertex]) for vertex in face.cycle))
        for face in sphere.faces
    ))
    edges = {
        tuple(sorted((face.cycle[index], face.cycle[(index + 1) % len(face.cycle)])))
        for face in sphere.faces
        for index in range(len(face.cycle))
    }
    return IndependentBoundaryProfile(
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in vertex_counts.items())),
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in incidence_counts.items())),
        cycles,
        tuple(sorted(len(face.cycle) for face in sphere.faces)),
        len(sphere.vertices),
        len(edges),
        len(sphere.faces),
    )


@dataclass(frozen=True)
class TetraSeed:
    labeling: tuple[LabelToken, LabelToken, LabelToken, LabelToken]
    orbit: tuple[tuple[LabelToken, LabelToken, LabelToken, LabelToken], ...]
    stabilizer: tuple[tuple[int, ...], ...]
    phi_srepr: str
    occurrence_tokens: tuple[tuple[int, tuple[int, ...]], ...]
    profile: IndependentBoundaryProfile
    semantic_digest: str

    @property
    def key(self) -> tuple[int, int, int, int]:
        return tuple(item.value for item in self.labeling)

    def verifies(self) -> bool:
        if (
            type(self.labeling) is not tuple
            or len(self.labeling) != 4
            or any(type(item) is not LabelToken for item in self.labeling)
            or canonical_tetra_labeling(self.labeling) != self.labeling
        ):
            return False
        expected_orbit = tuple(sorted(
            {_reindex_labeling(self.labeling, permutation)
             for permutation in orientation_preserving_tetra_permutations()},
            key=lambda row: tuple(item.value for item in row),
        ))
        expected_stabilizer = tuple(
            permutation for permutation in orientation_preserving_tetra_permutations()
            if _reindex_labeling(self.labeling, permutation) == self.labeling
        )
        try:
            sphere = _tetra_semantic_sphere(self.labeling, f"work87-seed-{self.key}")
        except (TypeError, ValueError, AssertionError):
            return False
        return (
            self.orbit == expected_orbit
            and self.stabilizer == expected_stabilizer
            and len(self.orbit) * len(self.stabilizer) == 12
            and self.phi_srepr == sp.srepr(independent_phi(sphere))
            and self.occurrence_tokens == independent_occurrences(sphere)
            and self.profile == independent_boundary_profile(sphere)
            and self.semantic_digest == sphere.canonical_digest()
        )


@lru_cache(maxsize=1)
def _tetra_seeds() -> tuple[TetraSeed, ...]:
    representatives = sorted({
        canonical_tetra_labeling(tuple(labeling))
        for labeling in itertools.product(FALSIFIER_LABEL_ALPHABET, repeat=4)
    }, key=lambda row: tuple(item.value for item in row))
    rows = []
    for labeling in representatives:
        sphere = _tetra_semantic_sphere(labeling, f"work87-seed-{tuple(x.value for x in labeling)}")
        orbit = tuple(sorted(
            {_reindex_labeling(labeling, permutation)
             for permutation in orientation_preserving_tetra_permutations()},
            key=lambda row: tuple(item.value for item in row),
        ))
        stabilizer = tuple(
            permutation for permutation in orientation_preserving_tetra_permutations()
            if _reindex_labeling(labeling, permutation) == labeling
        )
        rows.append(TetraSeed(
            labeling,
            orbit,
            stabilizer,
            sp.srepr(independent_phi(sphere)),
            independent_occurrences(sphere),
            independent_boundary_profile(sphere),
            sphere.canonical_digest(),
        ))
    result = tuple(rows)
    if (
        len(result) != 36
        or sum(len(row.orbit) for row in result) != 256
        or any(not row.verifies() for row in result)
    ):
        raise AssertionError("A4 tetrahedral seed quotient failed exhaustive replay")
    flattened = {labeling for row in result for labeling in row.orbit}
    if flattened != set(itertools.product(FALSIFIER_LABEL_ALPHABET, repeat=4)):
        raise AssertionError("A4 seed orbits do not partition all 4^4 labelings")
    return result


class RecognitionTrustClass(str, Enum):
    CANONICAL_CONE_CERTIFICATE = "canonical-cone-certificate"
    ONE_MV_CONSTRUCTION_CERTIFICATE = "one-Mv-construction-certificate"


class UniverseStage(str, Enum):
    CANONICAL_CONES = "tetra-canonical-cones"
    ONE_FOUR = "tetra-cones-plus-all-canonical-1-4"
    ALL_ONE_MV = "tetra-cones-plus-all-canonical-one-Mv"


@dataclass(frozen=True)
class FalsifierBound:
    stage: UniverseStage
    outer_interface: str
    semantic_vertices: int
    semantic_faces: int
    semantic_incidences: int
    maximum_face_valence: int
    fine_boundary_vertices: int
    fine_boundary_triangles: int
    minimum_carrier_tetrahedra: int
    maximum_carrier_tetrahedra: int
    maximum_intermediate_tetrahedra: int
    label_alphabet: tuple[LabelToken, ...]
    coefficient_convention: tuple[int, ...]
    maximum_certificate_history_depth: int
    root_seeded_forward_kinds: tuple[bf.VerticalMoveKind, ...]
    allowed_directed_kinds: tuple[bf.VerticalMoveKind, ...]
    expected_seed_count: int
    expected_state_count: int
    expected_edge_count: int

    def verifies(self) -> bool:
        if type(self.stage) is not UniverseStage:
            return False
        expected = {row.stage: row for row in _preregistered_bounds_raw()}[self.stage]
        return self == expected


def _preregistered_bounds_raw() -> tuple[FalsifierBound, ...]:
    common = dict(
        outer_interface="oriented tetrahedral semantic boundary modulo independently-derived A4",
        semantic_vertices=4,
        semantic_faces=4,
        semantic_incidences=12,
        maximum_face_valence=3,
        fine_boundary_vertices=8,
        fine_boundary_triangles=12,
        label_alphabet=FALSIFIER_LABEL_ALPHABET,
        coefficient_convention=(-1, 0, 1),
        expected_seed_count=36,
    )
    return (
        FalsifierBound(
            UniverseStage.CANONICAL_CONES,
            minimum_carrier_tetrahedra=12,
            maximum_carrier_tetrahedra=12,
            maximum_intermediate_tetrahedra=12,
            maximum_certificate_history_depth=0,
            root_seeded_forward_kinds=(),
            allowed_directed_kinds=(),
            expected_state_count=36,
            expected_edge_count=0,
            **common,
        ),
        FalsifierBound(
            UniverseStage.ONE_FOUR,
            minimum_carrier_tetrahedra=12,
            maximum_carrier_tetrahedra=15,
            maximum_intermediate_tetrahedra=15,
            maximum_certificate_history_depth=1,
            root_seeded_forward_kinds=(bf.VerticalMoveKind.ONE_FOUR,),
            allowed_directed_kinds=(
                bf.VerticalMoveKind.ONE_FOUR,
                bf.VerticalMoveKind.FOUR_ONE,
            ),
            expected_state_count=468,
            expected_edge_count=432,
            **common,
        ),
        FalsifierBound(
            UniverseStage.ALL_ONE_MV,
            minimum_carrier_tetrahedra=11,
            maximum_carrier_tetrahedra=15,
            maximum_intermediate_tetrahedra=15,
            maximum_certificate_history_depth=1,
            root_seeded_forward_kinds=(
                bf.VerticalMoveKind.ONE_FOUR,
                bf.VerticalMoveKind.TWO_THREE,
                bf.VerticalMoveKind.THREE_TWO,
            ),
            allowed_directed_kinds=tuple(bf.VerticalMoveKind),
            expected_state_count=828,
            expected_edge_count=792,
            **common,
        ),
    )


@lru_cache(maxsize=1)
def preregistered_bounds() -> tuple[FalsifierBound, ...]:
    """Return the sequence frozen independently of all component data."""

    result = _preregistered_bounds_raw()
    if tuple(row.stage for row in result) != tuple(UniverseStage):
        raise AssertionError("preregistered bounds lost their strict escalation order")
    return result


StateKey = tuple[
    tuple[int, int, int, int],
    tuple[tuple[int, int, int, int], ...],
]


def _schema_identifier(kind: bf.VerticalMoveKind) -> str:
    matches = tuple(row.identifier for row in bf.M_V if row.kind is kind)
    if len(matches) != 1:
        raise AssertionError("frozen M_v kind is absent or duplicated")
    return matches[0]


def _signed_support(simplex: Sequence[int]) -> tuple[tuple[int, ...], int]:
    values = tuple(simplex)
    if len(values) != len(set(values)):
        raise ValueError("an independently checked simplex cannot repeat a vertex")
    support = tuple(sorted(values))
    position = {vertex: index for index, vertex in enumerate(support)}
    return support, _permutation_sign(tuple(position[vertex] for vertex in values))


def _independent_oriented_boundary(
    tetrahedra: tuple[tuple[int, int, int, int], ...],
) -> tuple[tuple[tuple[int, int, int], int], ...]:
    chain: Counter[tuple[int, int, int]] = Counter()
    for tetrahedron in tetrahedra:
        if type(tetrahedron) is not tuple or len(tetrahedron) != 4:
            raise TypeError("independent carrier checker needs oriented tetrahedra")
        for index in range(4):
            face = tetrahedron[:index] + tetrahedron[index + 1:]
            support, sign = _signed_support(face)
            chain[support] += (1 if index % 2 == 0 else -1) * sign
    return tuple(sorted((face, value) for face, value in chain.items() if value))


def _graph_connected(vertices: set[object], adjacency: dict[object, set[object]]) -> bool:
    if not vertices:
        return False
    start = min(vertices, key=repr)
    seen = {start}
    queue = deque([start])
    while queue:
        current = queue.popleft()
        for target in adjacency.get(current, set()):
            if target not in seen:
                seen.add(target)
                queue.append(target)
    return seen == vertices


@dataclass(frozen=True)
class VertexLinkAudit:
    vertex: int
    boundary_vertex: bool
    link_vertices: int
    link_edges: int
    link_triangles: int
    euler_characteristic: int
    link_boundary_edges: int
    connected: bool
    manifold_edge_incidence: bool

    def verifies_shape(self) -> bool:
        expected_euler = 1 if self.boundary_vertex else 2
        return (
            type(self.vertex) is int
            and self.vertex >= 0
            and type(self.boundary_vertex) is bool
            and all(type(value) is int and value >= 0 for value in (
                self.link_vertices,
                self.link_edges,
                self.link_triangles,
                self.link_boundary_edges,
            ))
            and type(self.euler_characteristic) is int
            and self.euler_characteristic == expected_euler
            and type(self.connected) is bool
            and self.connected is True
            and type(self.manifold_edge_incidence) is bool
            and self.manifold_edge_incidence is True
            and ((self.boundary_vertex and self.link_boundary_edges > 0)
                 or (not self.boundary_vertex and self.link_boundary_edges == 0))
        )


@dataclass(frozen=True)
class IndependentCarrierAudit:
    oriented_tetrahedra: tuple[tuple[int, int, int, int], ...]
    boundary_chain: tuple[tuple[tuple[int, int, int], int], ...]
    boundary_vertices: tuple[int, ...]
    interior_vertices: tuple[int, ...]
    face_owner_profile: tuple[tuple[int, int], ...]
    dual_connected: bool
    vertex_links: tuple[VertexLinkAudit, ...]
    audit_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-independent-carrier-audit-v1",
            self.oriented_tetrahedra,
            self.boundary_chain,
            self.boundary_vertices,
            self.interior_vertices,
            self.face_owner_profile,
            self.dual_connected,
            self.vertex_links,
        )

    def verifies(self) -> bool:
        if (
            type(self.oriented_tetrahedra) is not tuple
            or type(self.boundary_chain) is not tuple
            or type(self.boundary_vertices) is not tuple
            or type(self.interior_vertices) is not tuple
            or type(self.face_owner_profile) is not tuple
            or type(self.dual_connected) is not bool
            or type(self.vertex_links) is not tuple
            or any(type(row) is not VertexLinkAudit or not row.verifies_shape()
                   for row in self.vertex_links)
            or self.audit_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            return self == _independent_carrier_audit(self.oriented_tetrahedra)
        except (TypeError, ValueError, AssertionError):
            return False


@lru_cache(maxsize=None)
def _independent_carrier_audit(
    tetrahedra: tuple[tuple[int, int, int, int], ...],
) -> IndependentCarrierAudit:
    if type(tetrahedra) is not tuple or not tetrahedra:
        raise TypeError("independent carrier audit needs a nonempty tetrahedron tuple")
    supports = tuple(tuple(sorted(tetrahedron)) for tetrahedron in tetrahedra)
    if (
        any(type(tetrahedron) is not tuple or len(tetrahedron) != 4
            or len(set(tetrahedron)) != 4
            or any(type(vertex) is not int or vertex < 0 for vertex in tetrahedron)
            for tetrahedron in tetrahedra)
        or len(set(supports)) != len(supports)
    ):
        raise ValueError("independent carrier audit rejects malformed tetrahedron supports")
    boundary = _independent_oriented_boundary(tetrahedra)
    face_owners: Counter[tuple[int, int, int]] = Counter(
        tuple(face)
        for tetrahedron in supports
        for face in itertools.combinations(tetrahedron, 3)
    )
    if any(value not in (1, 2) for value in face_owners.values()):
        raise ValueError("independent carrier audit found nonmanifold face incidence")
    boundary_faces = {face for face, _ in boundary}
    if boundary_faces != {face for face, owners in face_owners.items() if owners == 1}:
        raise ValueError("signed boundary disagrees with face-owner boundary")
    boundary_vertices = tuple(sorted({vertex for face in boundary_faces for vertex in face}))
    all_vertices = tuple(sorted({vertex for tetrahedron in supports for vertex in tetrahedron}))
    interior_vertices = tuple(vertex for vertex in all_vertices if vertex not in boundary_vertices)

    owners: dict[tuple[int, int, int], list[int]] = {}
    for index, tetrahedron in enumerate(supports):
        for face in itertools.combinations(tetrahedron, 3):
            owners.setdefault(tuple(face), []).append(index)
    dual_adjacency: dict[object, set[object]] = {index: set() for index in range(len(supports))}
    for indices in owners.values():
        if len(indices) == 2:
            left, right = indices
            dual_adjacency[left].add(right)
            dual_adjacency[right].add(left)
    dual_connected = _graph_connected(set(range(len(supports))), dual_adjacency)
    if not dual_connected:
        raise ValueError("independent carrier audit found disconnected tetrahedron dual")

    link_rows = []
    for vertex in all_vertices:
        triangles = tuple(sorted({
            tuple(item for item in tetrahedron if item != vertex)
            for tetrahedron in supports if vertex in tetrahedron
        }))
        link_vertices = {item for triangle in triangles for item in triangle}
        link_edges: Counter[tuple[int, int]] = Counter(
            tuple(edge) for triangle in triangles for edge in itertools.combinations(triangle, 2)
        )
        if any(value not in (1, 2) for value in link_edges.values()):
            manifold = False
        else:
            manifold = True
        adjacency: dict[object, set[object]] = {item: set() for item in link_vertices}
        for edge in link_edges:
            left, right = edge
            adjacency[left].add(right)
            adjacency[right].add(left)
        connected = _graph_connected(set(link_vertices), adjacency)
        boundary_edges = sum(value == 1 for value in link_edges.values())
        row = VertexLinkAudit(
            vertex,
            vertex in boundary_vertices,
            len(link_vertices),
            len(link_edges),
            len(triangles),
            len(link_vertices) - len(link_edges) + len(triangles),
            boundary_edges,
            connected,
            manifold,
        )
        if not row.verifies_shape():
            raise ValueError("independent carrier audit found a non-ball vertex link")
        link_rows.append(row)
    profile = tuple(sorted(Counter(face_owners.values()).items()))
    provisional = IndependentCarrierAudit(
        tetrahedra,
        boundary,
        boundary_vertices,
        interior_vertices,
        profile,
        dual_connected,
        tuple(link_rows),
        "",
    )
    return IndependentCarrierAudit(
        provisional.oriented_tetrahedra,
        provisional.boundary_chain,
        provisional.boundary_vertices,
        provisional.interior_vertices,
        provisional.face_owner_profile,
        provisional.dual_connected,
        provisional.vertex_links,
        _sha256(provisional.canonical_payload),
    )


@dataclass(frozen=True)
class IndependentMoveAudit:
    schema_identifier: str
    inverse_schema_identifier: str
    site: tuple[int, ...]
    inverse_site: tuple[int, ...]
    removed_supports: tuple[tuple[int, int, int, int], ...]
    added_supports: tuple[tuple[int, int, int, int], ...]
    unchanged_support_count: int
    source_carrier_audit_digest: str
    target_carrier_audit_digest: str
    common_boundary_chain: tuple[tuple[tuple[int, int, int], int], ...]
    audit_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-independent-Mv-site-audit-v1",
            self.schema_identifier,
            self.inverse_schema_identifier,
            self.site,
            self.inverse_site,
            self.removed_supports,
            self.added_supports,
            self.unchanged_support_count,
            self.source_carrier_audit_digest,
            self.target_carrier_audit_digest,
            self.common_boundary_chain,
        )

    def verifies_for(
        self,
        source: IndependentCarrierAudit,
        target: IndependentCarrierAudit,
    ) -> bool:
        if (
            type(source) is not IndependentCarrierAudit
            or type(target) is not IndependentCarrierAudit
            or not source.verifies()
            or not target.verifies()
            or self.audit_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            return self == _independent_move_audit(
                self.schema_identifier,
                self.inverse_schema_identifier,
                self.site,
                self.inverse_site,
                source,
                target,
            )
        except (TypeError, ValueError, AssertionError):
            return False


@lru_cache(maxsize=None)
def _independent_move_audit(
    schema_identifier: str,
    inverse_schema_identifier: str,
    site: tuple[int, ...],
    inverse_site: tuple[int, ...],
    source: IndependentCarrierAudit,
    target: IndependentCarrierAudit,
) -> IndependentMoveAudit:
    if not source.verifies() or not target.verifies():
        raise TypeError("independent move audit needs two independently checked carriers")
    source_supports = {tuple(sorted(row)) for row in source.oriented_tetrahedra}
    target_supports = {tuple(sorted(row)) for row in target.oriented_tetrahedra}
    removed = tuple(sorted(source_supports - target_supports))
    added = tuple(sorted(target_supports - source_supports))
    unchanged = source_supports & target_supports
    schema = next((row for row in bf.M_V if row.identifier == schema_identifier), None)
    inverse_schema = next(
        (row for row in bf.M_V if row.identifier == inverse_schema_identifier), None
    )
    if schema is None or inverse_schema is None:
        raise ValueError("independent move audit found a foreign M_v identifier")
    if (
        schema.kind.inverse is not inverse_schema.kind
        or len(removed) != schema.changed_tetrahedra_before
        or len(added) != schema.changed_tetrahedra_after
        or tuple(sorted(set.intersection(*(set(row) for row in removed)))) != site
        or tuple(sorted(set.intersection(*(set(row) for row in added)))) != inverse_site
        or any(not set(site) <= set(row) for row in removed)
        or any(not set(inverse_site) <= set(row) for row in added)
        or source.boundary_chain != target.boundary_chain
    ):
        raise ValueError("independent support/site audit rejects the proposed bistellar edge")
    provisional = IndependentMoveAudit(
        schema_identifier,
        inverse_schema_identifier,
        site,
        inverse_site,
        removed,
        added,
        len(unchanged),
        source.audit_digest,
        target.audit_digest,
        source.boundary_chain,
        "",
    )
    return IndependentMoveAudit(
        provisional.schema_identifier,
        provisional.inverse_schema_identifier,
        provisional.site,
        provisional.inverse_site,
        provisional.removed_supports,
        provisional.added_supports,
        provisional.unchanged_support_count,
        provisional.source_carrier_audit_digest,
        provisional.target_carrier_audit_digest,
        provisional.common_boundary_chain,
        _sha256(provisional.canonical_payload),
    )


@dataclass(frozen=True)
class CarrierStateRecord:
    seed_key: tuple[int, int, int, int]
    state_key: StateKey
    state_digest: str
    production_state_digest: str
    trust_class: RecognitionTrustClass
    history_depth: int
    carrier_tetrahedra: int
    interior_vertices: int
    certificate_found: bool
    trusted_backend_invoked: bool
    recognized_carrier_digest: str
    recognized_backend: tuple[str, str, str, str]
    recognized_adapter_digest: str
    certificate_digest: str
    semantic_phi_srepr: str
    semantic_profile: IndependentBoundaryProfile
    carrier_audit: IndependentCarrierAudit

    def verifies_shape(self) -> bool:
        return (
            type(self.seed_key) is tuple
            and len(self.seed_key) == 4
            and all(type(item) is int and 0 <= item <= 3 for item in self.seed_key)
            and type(self.state_key) is tuple
            and len(self.state_key) == 2
            and self.state_key[0] == self.seed_key
            and type(self.state_key[1]) is tuple
            and all(
                type(tetrahedron) is tuple
                and len(tetrahedron) == 4
                and all(type(vertex) is int and vertex >= 0 for vertex in tetrahedron)
                for tetrahedron in self.state_key[1]
            )
            and self.state_digest == _sha256(("work87-full-state-key-v1", self.state_key))
            and _is_digest(self.production_state_digest)
            and type(self.trust_class) is RecognitionTrustClass
            and type(self.history_depth) is int
            and self.history_depth in (0, 1)
            and type(self.carrier_tetrahedra) is int
            and self.carrier_tetrahedra == len(self.state_key[1])
            and type(self.interior_vertices) is int
            and self.interior_vertices >= 1
            and type(self.certificate_found) is bool
            and self.certificate_found is True
            and type(self.trusted_backend_invoked) is bool
            and self.trusted_backend_invoked is True
            and _is_digest(self.recognized_carrier_digest)
            and type(self.recognized_backend) is tuple
            and len(self.recognized_backend) == 4
            and all(type(item) is str and item for item in self.recognized_backend)
            and _is_digest(self.recognized_adapter_digest)
            and _is_digest(self.certificate_digest)
            and type(self.semantic_phi_srepr) is str
            and type(self.semantic_profile) is IndependentBoundaryProfile
            and type(self.carrier_audit) is IndependentCarrierAudit
            and self.carrier_audit.verifies()
            and self.carrier_audit.oriented_tetrahedra == self.state_key[1]
            and len(self.carrier_audit.interior_vertices) == self.interior_vertices
            and (
                (self.history_depth == 0
                 and self.trust_class is RecognitionTrustClass.CANONICAL_CONE_CERTIFICATE)
                or
                (self.history_depth == 1
                 and self.trust_class is RecognitionTrustClass.ONE_MV_CONSTRUCTION_CERTIFICATE)
            )
        )


@dataclass(frozen=True)
class UniverseEdge:
    seed_key: tuple[int, int, int, int]
    source_key: StateKey
    target_key: StateKey
    schema_identifier: str
    inverse_schema_identifier: str
    site: tuple[int, ...]
    inverse_site: tuple[int, ...]
    guard_digest: str
    inverse_guard_digest: str
    forward_occurrence_digest: str
    inverse_occurrence_digest: str
    undirected_edge_digest: str
    independent_move_audit: IndependentMoveAudit

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.seed_key,
            self.source_key,
            self.target_key,
            self.schema_identifier,
            self.inverse_schema_identifier,
            self.site,
            self.inverse_site,
            self.guard_digest,
            self.inverse_guard_digest,
            self.forward_occurrence_digest,
            self.inverse_occurrence_digest,
            self.independent_move_audit.audit_digest,
        )

    def verifies_shape(self) -> bool:
        return (
            self.source_key[0] == self.seed_key == self.target_key[0]
            and self.source_key != self.target_key
            and self.schema_identifier in FROZEN_VERTICAL_IDS
            and self.inverse_schema_identifier in FROZEN_VERTICAL_IDS
            and type(self.site) is tuple
            and type(self.inverse_site) is tuple
            and all(type(value) is int and value >= 0 for value in self.site + self.inverse_site)
            and _is_digest(self.guard_digest)
            and _is_digest(self.inverse_guard_digest)
            and self.forward_occurrence_digest == _sha256((
                "work87-directed-Mv-occurrence-v1",
                self.schema_identifier,
                self.source_key,
                self.target_key,
                self.site,
                self.inverse_site,
                self.guard_digest,
            ))
            and self.inverse_occurrence_digest == _sha256((
                "work87-directed-Mv-occurrence-v1",
                self.inverse_schema_identifier,
                self.target_key,
                self.source_key,
                self.inverse_site,
                self.site,
                self.inverse_guard_digest,
            ))
            and self.undirected_edge_digest == _sha256(self.canonical_payload)
            and type(self.independent_move_audit) is IndependentMoveAudit
        )


@dataclass(frozen=True)
class FiniteUniverseCertificate:
    guard: FrozenPresentationGuard
    bound: FalsifierBound
    a4_permutations: tuple[tuple[int, ...], ...]
    seeds: tuple[TetraSeed, ...]
    states: tuple[CarrierStateRecord, ...]
    edges: tuple[UniverseEdge, ...]
    recognized_state_keys: tuple[StateKey, ...]
    certificate_found_state_keys: tuple[StateKey, ...]
    component_seed_keys: tuple[tuple[int, int, int, int], ...]
    canonical_digest_collision_count: int
    declared_universe: str
    certificate_scope: str
    exhausts_declared_universe: bool
    exhausts_all_certified_balls: bool
    global_verdict: GlobalVerdict
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-finite-universe-v1",
            self.guard.accepted_digest,
            self.bound.stage.value,
            self.a4_permutations,
            tuple((row.key, row.semantic_digest) for row in self.seeds),
            tuple((row.state_key, row.state_digest, row.production_state_digest,
                   row.trust_class.value, row.certificate_digest,
                   row.recognized_adapter_digest, row.carrier_audit.audit_digest)
                  for row in self.states),
            tuple(row.undirected_edge_digest for row in self.edges),
            self.recognized_state_keys,
            self.certificate_found_state_keys,
            self.component_seed_keys,
            self.canonical_digest_collision_count,
            self.declared_universe,
            self.certificate_scope,
            self.exhausts_declared_universe,
            self.exhausts_all_certified_balls,
            self.global_verdict.value,
        )

    def verifies(self) -> bool:
        if not _universe_certificate_shape(self):
            return False
        try:
            return _uncached_replay_universe(self)
        except (ImportError, TypeError, ValueError, AssertionError, AttributeError):
            return False


def _universe_certificate_shape(value: FiniteUniverseCertificate) -> bool:
    if (
        type(value.guard) is not FrozenPresentationGuard
        or not value.guard.verifies()
        or type(value.bound) is not FalsifierBound
        or not value.bound.verifies()
        or value.a4_permutations != orientation_preserving_tetra_permutations()
        or type(value.seeds) is not tuple
        or len(value.seeds) != value.bound.expected_seed_count
        or any(type(row) is not TetraSeed or not row.verifies() for row in value.seeds)
        or type(value.states) is not tuple
        or len(value.states) != value.bound.expected_state_count
        or any(type(row) is not CarrierStateRecord or not row.verifies_shape()
               for row in value.states)
        or type(value.edges) is not tuple
        or len(value.edges) != value.bound.expected_edge_count
        or any(type(row) is not UniverseEdge or not row.verifies_shape() for row in value.edges)
    ):
        return False
    state_keys = tuple(row.state_key for row in value.states)
    independent_state_digests = tuple(row.state_digest for row in value.states)
    production_state_digests = tuple(row.production_state_digest for row in value.states)
    key_set = set(state_keys)
    if (
        len(key_set) != len(state_keys)
        or value.canonical_digest_collision_count
        != len(production_state_digests) - len(set(production_state_digests))
        or value.canonical_digest_collision_count != 0
        or len(independent_state_digests) != len(set(independent_state_digests))
        or any(
            left.state_key != right.state_key
            and left.production_state_digest == right.production_state_digest
            for index, left in enumerate(value.states)
            for right in value.states[index + 1:]
        )
        or any(edge.source_key not in key_set or edge.target_key not in key_set
               for edge in value.edges)
        or value.recognized_state_keys != state_keys
        or value.certificate_found_state_keys != tuple(
            row.state_key for row in value.states if row.certificate_found
        )
        or not set(value.certificate_found_state_keys) <= set(value.recognized_state_keys)
        or value.component_seed_keys != tuple(row.key for row in value.seeds)
        or value.declared_universe
        != "all A4-orbit tetrahedral canonical cones and the preregistered canonical one-Mv successors"
        or value.certificate_scope
        != "certificate-found subset of this declared recognized/canonical-cone universe; no history saturation"
        or type(value.exhausts_declared_universe) is not bool
        or value.exhausts_declared_universe is not True
        or type(value.exhausts_all_certified_balls) is not bool
        or value.exhausts_all_certified_balls is not False
        or value.global_verdict is not GlobalVerdict.UNKNOWN
        or value.certificate_digest != _sha256(value.canonical_payload)
    ):
        return False
    kinds = {_schema_identifier(kind) for kind in value.bound.root_seeded_forward_kinds}
    if {row.schema_identifier for row in value.edges} != kinds and kinds:
        return False
    if not kinds and value.edges:
        return False
    # Every retained directed edge stores and checks its literal inverse kind.
    kind_by_identifier = {row.identifier: row.kind for row in bf.M_V}
    state_by_key = {row.state_key: row for row in value.states}
    return all(
        kind_by_identifier[edge.inverse_schema_identifier]
        is kind_by_identifier[edge.schema_identifier].inverse
        and {
            kind_by_identifier[edge.schema_identifier],
            kind_by_identifier[edge.inverse_schema_identifier],
        } <= set(value.bound.allowed_directed_kinds)
        and edge.independent_move_audit.verifies_for(
            state_by_key[edge.source_key].carrier_audit,
            state_by_key[edge.target_key].carrier_audit,
        )
        for edge in value.edges
    )


def _state_record(
    seed: TetraSeed,
    state: bf.FibreState,
    *,
    depth: int,
    certificate_digest: str,
    recognized: pr.RecognizedBall,
) -> CarrierStateRecord:
    if (
        type(recognized) is not pr.RecognizedBall
        or recognized.carrier != state.carrier
        or recognized.carrier.digest != state.carrier.digest
    ):
        raise ValueError("recognized carrier must be the exact fibre-state carrier")
    state_key: StateKey = (seed.key, state.oriented_tetrahedra)
    carrier_audit = _independent_carrier_audit(state.oriented_tetrahedra)
    if carrier_audit.boundary_chain != state.boundary_chain:
        raise ValueError("independent signed boundary disagrees with Work-82 state")
    return CarrierStateRecord(
        seed.key,
        state_key,
        _sha256(("work87-full-state-key-v1", state_key)),
        state.digest,
        (RecognitionTrustClass.CANONICAL_CONE_CERTIFICATE if depth == 0
         else RecognitionTrustClass.ONE_MV_CONSTRUCTION_CERTIFICATE),
        depth,
        len(state.oriented_tetrahedra),
        len(state.interior_vertices),
        True,
        True,
        recognized.carrier.digest,
        (
            recognized.backend_distribution,
            recognized.backend_distribution_version,
            recognized.backend_engine_version,
            recognized.backend_iso_sig,
        ),
        _sha256((
            recognized.carrier.digest,
            recognized.backend_distribution,
            recognized.backend_distribution_version,
            recognized.backend_engine_version,
            recognized.backend_iso_sig,
            recognized.trust_kind,
            recognized.locally_replayable,
        )),
        certificate_digest,
        seed.phi_srepr,
        seed.profile,
        carrier_audit,
    )


def _recognized_ball(
    state: bf.FibreState,
    cache: dict[str, pr.RecognizedBall],
) -> pr.RecognizedBall:
    result = cache.get(state.carrier.digest)
    if result is None:
        result = pr.recognize_trusted(state.carrier)
        if not result.verifies_trusted_adapter():
            raise AssertionError("recognized-ball adapter failed exact independent replay")
        cache[state.carrier.digest] = result
    if (
        result.carrier != state.carrier
        or result.carrier.digest != state.carrier.digest
        or result.locally_replayable is not False
    ):
        raise AssertionError("recognized-ball adapter failed exact independent replay")
    return result


def _edge_record(
    seed: TetraSeed,
    source_record: CarrierStateRecord,
    target_record: CarrierStateRecord,
    occurrence: bf.VerticalMoveOccurrence,
    inverse: bf.VerticalMoveOccurrence,
) -> UniverseEdge:
    independent_audit = _independent_move_audit(
        _schema_identifier(occurrence.kind),
        _schema_identifier(inverse.kind),
        occurrence.site,
        occurrence.inverse_site,
        source_record.carrier_audit,
        target_record.carrier_audit,
    )
    forward_digest = _sha256((
        "work87-directed-Mv-occurrence-v1",
        _schema_identifier(occurrence.kind),
        source_record.state_key,
        target_record.state_key,
        occurrence.site,
        occurrence.inverse_site,
        occurrence.guard.digest,
    ))
    inverse_digest = _sha256((
        "work87-directed-Mv-occurrence-v1",
        _schema_identifier(inverse.kind),
        target_record.state_key,
        source_record.state_key,
        occurrence.inverse_site,
        occurrence.site,
        inverse.guard.digest,
    ))
    provisional = UniverseEdge(
        seed.key,
        source_record.state_key,
        target_record.state_key,
        _schema_identifier(occurrence.kind),
        _schema_identifier(inverse.kind),
        occurrence.site,
        occurrence.inverse_site,
        occurrence.guard.digest,
        inverse.guard.digest,
        forward_digest,
        inverse_digest,
        "",
        independent_audit,
    )
    return UniverseEdge(
        provisional.seed_key,
        provisional.source_key,
        provisional.target_key,
        provisional.schema_identifier,
        provisional.inverse_schema_identifier,
        provisional.site,
        provisional.inverse_site,
        provisional.guard_digest,
        provisional.inverse_guard_digest,
        provisional.forward_occurrence_digest,
        provisional.inverse_occurrence_digest,
        _sha256(provisional.canonical_payload),
        provisional.independent_move_audit,
    )


def _uncached_replay_universe(certificate: FiniteUniverseCertificate) -> bool:
    """Rebuild every primitive root/edge without consulting universe caches."""

    if type(certificate) is not FiniteUniverseCertificate:
        return False
    if certificate.seeds != _tetra_seeds():
        return False
    bound = certificate.bound
    recognition_cache: dict[str, pr.RecognizedBall] = {}
    expected_states: list[CarrierStateRecord] = []
    expected_edges: list[UniverseEdge] = []
    for seed in certificate.seeds:
        sphere = _tetra_semantic_sphere(seed.labeling, f"work87-seed-{seed.key}")
        root = bf.canonical_fibre_carrier(sphere)
        if not root.verifies():
            return False
        root_certificate_digest = _sha256((
            root.root_ball.carrier.digest,
            root.root_ball.proof_kind,
            root.root_ball.named_topological_implication,
        ))
        root_record = _state_record(
            seed,
            root.current,
            depth=0,
            certificate_digest=root_certificate_digest,
            recognized=_recognized_ball(root.current, recognition_cache),
        )
        expected_states.append(root_record)
        all_neighbors = bf.vertical_neighbors(root.current)
        expected_forward_kinds = set(bound.root_seeded_forward_kinds)
        retained = tuple(row for row in all_neighbors if row.kind in expected_forward_kinds)
        # Completeness is against the independently regenerated occurrence list,
        # while the allowed directed set includes every stored inverse kind.
        if {row.kind for row in retained} != expected_forward_kinds and expected_forward_kinds:
            return False
        for occurrence in retained:
            inverse = occurrence.inverse()
            if (
                not occurrence.verifies()
                or not inverse.verifies()
                or inverse.source != occurrence.target
                or inverse.target != occurrence.source == root.current
                or inverse.kind is not occurrence.kind.inverse
                or occurrence.site != inverse.inverse_site
                or occurrence.inverse_site != inverse.site
                or occurrence.kind not in bound.allowed_directed_kinds
                or inverse.kind not in bound.allowed_directed_kinds
            ):
                return False
            certified = bf.transport_vertical(root, occurrence)
            if not certified.verifies() or certified.current != occurrence.target:
                return False
            target_certificate_digest = _sha256((
                root_certificate_digest,
                occurrence.guard.digest,
                occurrence.source.digest,
                occurrence.target.digest,
                inverse.guard.digest,
            ))
            target_record = _state_record(
                seed,
                occurrence.target,
                depth=1,
                certificate_digest=target_certificate_digest,
                recognized=_recognized_ball(occurrence.target, recognition_cache),
            )
            expected_states.append(target_record)
            expected_edges.append(_edge_record(
                seed, root_record, target_record, occurrence, inverse
            ))
    expected_states_tuple = tuple(sorted(expected_states, key=lambda row: row.state_key))
    expected_edges_tuple = tuple(sorted(expected_edges, key=lambda row: (
        row.seed_key, row.schema_identifier, row.site, row.inverse_site, row.target_key
    )))
    return (
        certificate.states == expected_states_tuple
        and certificate.edges == expected_edges_tuple
        and certificate.recognized_state_keys
        == tuple(row.state_key for row in expected_states_tuple)
        and certificate.certificate_found_state_keys
        == tuple(row.state_key for row in expected_states_tuple if row.certificate_found)
    )


@lru_cache(maxsize=None)
def _build_finite_universe_cached(stage: UniverseStage) -> FiniteUniverseCertificate:
    if type(stage) is not UniverseStage:
        raise TypeError("finite-universe stages are exact preregistered values")
    guard = require_frozen_presentation(FROZEN_WORK85_TOTAL_DIGEST)
    bound = {row.stage: row for row in preregistered_bounds()}[stage]
    seeds = _tetra_seeds()
    states: list[CarrierStateRecord] = []
    edges: list[UniverseEdge] = []
    recognition_cache: dict[str, pr.RecognizedBall] = {}
    for seed in seeds:
        sphere = _tetra_semantic_sphere(seed.labeling, f"work87-seed-{seed.key}")
        root = bf.canonical_fibre_carrier(sphere)
        if not root.verifies():
            raise AssertionError("canonical falsifier root lacks its local certificate")
        root_certificate_digest = _sha256((
            root.root_ball.carrier.digest,
            root.root_ball.proof_kind,
            root.root_ball.named_topological_implication,
        ))
        recognized_root = _recognized_ball(root.current, recognition_cache)
        root_record = _state_record(
            seed, root.current, depth=0, certificate_digest=root_certificate_digest,
            recognized=recognized_root,
        )
        states.append(root_record)
        if not bound.root_seeded_forward_kinds:
            continue
        for occurrence in bf.vertical_neighbors(root.current):
            if occurrence.kind not in bound.root_seeded_forward_kinds:
                continue
            inverse = occurrence.inverse()
            if (
                not occurrence.verifies()
                or not inverse.verifies()
                or inverse.source != occurrence.target
                or inverse.target != root.current
                or inverse.kind is not occurrence.kind.inverse
            ):
                raise AssertionError("one-Mv universe edge lost its literal inverse")
            certified = bf.transport_vertical(root, occurrence)
            if not certified.verifies() or certified.current != occurrence.target:
                raise AssertionError("one-Mv successor lacks construction-history evidence")
            certificate_digest = _sha256((
                root_certificate_digest,
                occurrence.guard.digest,
                occurrence.source.digest,
                occurrence.target.digest,
                inverse.guard.digest,
            ))
            recognized_target = _recognized_ball(occurrence.target, recognition_cache)
            target_record = _state_record(
                seed, occurrence.target, depth=1, certificate_digest=certificate_digest,
                recognized=recognized_target,
            )
            states.append(target_record)
            edges.append(_edge_record(
                seed, root_record, target_record, occurrence, inverse
            ))
    states_tuple = tuple(sorted(states, key=lambda row: row.state_key))
    edges_tuple = tuple(sorted(edges, key=lambda row: (
        row.seed_key, row.schema_identifier, row.site, row.inverse_site, row.target_key
    )))
    state_keys = tuple(row.state_key for row in states_tuple)
    production_digests = tuple(row.production_state_digest for row in states_tuple)
    provisional = FiniteUniverseCertificate(
        guard,
        bound,
        orientation_preserving_tetra_permutations(),
        seeds,
        states_tuple,
        edges_tuple,
        state_keys,
        tuple(row.state_key for row in states_tuple if row.certificate_found),
        tuple(row.key for row in seeds),
        len(production_digests) - len(set(production_digests)),
        "all A4-orbit tetrahedral canonical cones and the preregistered canonical one-Mv successors",
        "certificate-found subset of this declared recognized/canonical-cone universe; no history saturation",
        True,
        False,
        GlobalVerdict.UNKNOWN,
        "",
    )
    result = FiniteUniverseCertificate(
        provisional.guard,
        provisional.bound,
        provisional.a4_permutations,
        provisional.seeds,
        provisional.states,
        provisional.edges,
        provisional.recognized_state_keys,
        provisional.certificate_found_state_keys,
        provisional.component_seed_keys,
        provisional.canonical_digest_collision_count,
        provisional.declared_universe,
        provisional.certificate_scope,
        provisional.exhausts_declared_universe,
        provisional.exhausts_all_certified_balls,
        provisional.global_verdict,
        _sha256(provisional.canonical_payload),
    )
    if not _universe_certificate_shape(result):
        raise AssertionError("finite universe failed its exact exhaustion certificate")
    return result


def build_finite_universe(
    stage: UniverseStage = UniverseStage.ALL_ONE_MV,
    *,
    total_digest: str = FROZEN_WORK85_TOTAL_DIGEST,
) -> FiniteUniverseCertificate:
    guard = require_frozen_presentation(total_digest)
    result = _build_finite_universe_cached(stage)
    if result.guard != guard or not result.verifies():
        raise AssertionError("frozen universe handoff failed exact replay")
    return result


@dataclass(frozen=True)
class SearchBudget:
    maximum_depth: int
    maximum_queue: int
    maximum_states: int
    maximum_semantic_vertices: int
    maximum_carrier_tetrahedra: int

    def __post_init__(self) -> None:
        _exact_nonnegative(self.maximum_depth, "search depth")
        _exact_nonnegative(self.maximum_queue, "search queue")
        _exact_nonnegative(self.maximum_states, "search state count")
        _exact_nonnegative(self.maximum_semantic_vertices, "semantic-vertex bound")
        _exact_nonnegative(self.maximum_carrier_tetrahedra, "tetrahedron bound")

    @classmethod
    def exhaustive_for(cls, bound: FalsifierBound) -> "SearchBudget":
        if type(bound) is not FalsifierBound or not bound.verifies():
            raise TypeError("an exhaustive budget needs one preregistered bound")
        return cls(
            bound.maximum_certificate_history_depth,
            max(bound.expected_seed_count, bound.expected_edge_count),
            bound.expected_state_count,
            bound.semantic_vertices,
            bound.maximum_intermediate_tetrahedra,
        )


@dataclass(frozen=True)
class FiniteSeparationCandidate:
    source_seed: tuple[int, int, int, int]
    target_seed: tuple[int, int, int, int]
    phi_srepr: str
    source_profile: IndependentBoundaryProfile
    target_profile: IndependentBoundaryProfile
    source_occurrences: tuple[tuple[int, tuple[int, ...]], ...]
    target_occurrences: tuple[tuple[int, tuple[int, ...]], ...]
    status: str = "induced-subgraph-separation-only"

    def verifies_shape(self) -> bool:
        return (
            self.source_seed < self.target_seed
            and type(self.phi_srepr) is str
            and type(self.source_profile) is IndependentBoundaryProfile
            and type(self.target_profile) is IndependentBoundaryProfile
            and self.source_profile != self.target_profile
            and type(self.source_occurrences) is tuple
            and type(self.target_occurrences) is tuple
            and self.status == "induced-subgraph-separation-only"
        )


@dataclass(frozen=True)
class FrontierOccurrenceWitness:
    source_key: StateKey
    target_key: StateKey
    schema_identifier: str
    inverse_schema_identifier: str
    site: tuple[int, ...]
    inverse_site: tuple[int, ...]
    guard_digest: str
    source_depth: int
    target_depth: int
    source_tetrahedra: int
    target_tetrahedra: int
    outside_declared_keys: bool
    crosses_depth_bound: bool
    crosses_tetrahedron_bound: bool
    independent_move_audit_digest: str
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-outgoing-frontier-occurrence-v1",
            self.source_key,
            self.target_key,
            self.schema_identifier,
            self.inverse_schema_identifier,
            self.site,
            self.inverse_site,
            self.guard_digest,
            self.source_depth,
            self.target_depth,
            self.source_tetrahedra,
            self.target_tetrahedra,
            self.outside_declared_keys,
            self.crosses_depth_bound,
            self.crosses_tetrahedron_bound,
            self.independent_move_audit_digest,
        )

    def verifies_shape(self) -> bool:
        return (
            self.source_key != self.target_key
            and self.source_key[0] == self.target_key[0]
            and self.schema_identifier in FROZEN_VERTICAL_IDS
            and self.inverse_schema_identifier in FROZEN_VERTICAL_IDS
            and _is_digest(self.guard_digest)
            and type(self.source_depth) is int
            and type(self.target_depth) is int
            and self.target_depth == self.source_depth + 1
            and self.source_tetrahedra == len(self.source_key[1])
            and self.target_tetrahedra == len(self.target_key[1])
            and type(self.outside_declared_keys) is bool
            and self.outside_declared_keys is True
            and type(self.crosses_depth_bound) is bool
            and self.crosses_depth_bound is True
            and type(self.crosses_tetrahedron_bound) is bool
            and _is_digest(self.independent_move_audit_digest)
            and self.witness_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class FiniteSearchCertificate:
    guard: FrozenPresentationGuard
    universe_digest: str
    bound: FalsifierBound
    budget: SearchBudget
    exits: tuple[SearchExit, ...]
    exit_witnesses: tuple[SearchExitWitness, ...]
    frontier_witnesses: tuple[FrontierOccurrenceWitness, ...]
    visited_state_keys: tuple[StateKey, ...]
    expanded_state_count: int
    maximum_observed_queue: int
    exhausted_declared_universe: bool
    component_count: int
    equal_phi_cross_component_pair_count: int
    profile_separated_pair_count: int
    minimized_candidate: FiniteSeparationCandidate | None
    normalization_target_candidate: FiniteSeparationCandidate | None
    global_verdict: GlobalVerdict
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-finite-search-v1",
            self.guard.accepted_digest,
            self.universe_digest,
            self.bound.stage.value,
            (
                self.budget.maximum_depth,
                self.budget.maximum_queue,
                self.budget.maximum_states,
                self.budget.maximum_semantic_vertices,
                self.budget.maximum_carrier_tetrahedra,
            ),
            tuple(item.value for item in self.exits),
            tuple((item.exit.value, item.required, item.supplied, item.explanation)
                  for item in self.exit_witnesses),
            tuple(item.witness_digest for item in self.frontier_witnesses),
            self.visited_state_keys,
            self.expanded_state_count,
            self.maximum_observed_queue,
            self.exhausted_declared_universe,
            self.component_count,
            self.equal_phi_cross_component_pair_count,
            self.profile_separated_pair_count,
            self.minimized_candidate,
            self.normalization_target_candidate,
            self.global_verdict.value,
        )

    def verifies(self) -> bool:
        if (
            type(self.guard) is not FrozenPresentationGuard
            or not self.guard.verifies()
            or type(self.bound) is not FalsifierBound
            or not self.bound.verifies()
            or type(self.budget) is not SearchBudget
            or type(self.exits) is not tuple
            or any(type(item) is not SearchExit for item in self.exits)
            or tuple(sorted(set(self.exits), key=lambda item: tuple(SearchExit).index(item)))
            != self.exits
            or type(self.exit_witnesses) is not tuple
            or any(type(item) is not SearchExitWitness or not item.verifies_shape()
                   for item in self.exit_witnesses)
            or tuple(item.exit for item in self.exit_witnesses) != self.exits
            or type(self.frontier_witnesses) is not tuple
            or any(type(item) is not FrontierOccurrenceWitness or not item.verifies_shape()
                   for item in self.frontier_witnesses)
            or type(self.visited_state_keys) is not tuple
            or type(self.expanded_state_count) is not int
            or type(self.maximum_observed_queue) is not int
            or type(self.exhausted_declared_universe) is not bool
            or type(self.component_count) is not int
            or type(self.equal_phi_cross_component_pair_count) is not int
            or type(self.profile_separated_pair_count) is not int
            or (self.minimized_candidate is not None
                and (type(self.minimized_candidate) is not FiniteSeparationCandidate
                     or not self.minimized_candidate.verifies_shape()))
            or (self.normalization_target_candidate is not None
                and (type(self.normalization_target_candidate) is not FiniteSeparationCandidate
                     or not self.normalization_target_candidate.verifies_shape()))
            or self.global_verdict is not GlobalVerdict.UNKNOWN
            or self.certificate_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            universe = build_finite_universe(
                self.bound.stage, total_digest=self.guard.accepted_digest
            )
            expected = _run_finite_search_primitive(universe, self.budget)
        except (ImportError, TypeError, ValueError, AssertionError, AttributeError):
            return False
        return self == expected


def _exit_witnesses(
    bound: FalsifierBound,
    budget: SearchBudget,
) -> tuple[SearchExitWitness, ...]:
    rows: list[SearchExitWitness] = []
    if (
        budget.maximum_semantic_vertices < bound.semantic_vertices
        or budget.maximum_carrier_tetrahedra < bound.maximum_intermediate_tetrahedra
    ):
        rows.append(SearchExitWitness(
            SearchExit.BOUNDARY_LIMIT,
            (bound.semantic_vertices, bound.maximum_intermediate_tetrahedra),
            (budget.maximum_semantic_vertices, budget.maximum_carrier_tetrahedra),
            "the preregistered semantic/carrier boundary lies outside the supplied box",
        ))
    if budget.maximum_depth < bound.maximum_certificate_history_depth:
        rows.append(SearchExitWitness(
            SearchExit.DEPTH_LIMIT,
            (bound.maximum_certificate_history_depth,),
            (budget.maximum_depth,),
            "a retained certificate history exceeds the supplied depth",
        ))
    required_queue = max(bound.expected_seed_count, bound.expected_edge_count)
    if budget.maximum_queue < required_queue:
        rows.append(SearchExitWitness(
            SearchExit.QUEUE_LIMIT,
            (required_queue,),
            (budget.maximum_queue,),
            "the simultaneous all-seed frontier exceeds the supplied queue cap",
        ))
    if budget.maximum_states < bound.expected_state_count:
        rows.append(SearchExitWitness(
            SearchExit.STATE_LIMIT,
            (bound.expected_state_count,),
            (budget.maximum_states,),
            "the exact underlying-complex census exceeds the supplied state cap",
        ))
    order = {item: index for index, item in enumerate(SearchExit)}
    return tuple(sorted(rows, key=lambda row: order[row.exit]))


def _finite_candidate(left: TetraSeed, right: TetraSeed) -> FiniteSeparationCandidate:
    if left.phi_srepr != right.phi_srepr or left.profile == right.profile:
        raise ValueError("finite candidate needs equal Phi and distinct profiles")
    if left.key > right.key:
        left, right = right, left
    return FiniteSeparationCandidate(
        left.key,
        right.key,
        left.phi_srepr,
        left.profile,
        right.profile,
        left.occurrence_tokens,
        right.occurrence_tokens,
    )


def _finite_candidates(
    seeds: tuple[TetraSeed, ...],
) -> tuple[
    tuple[tuple[tuple[int, int, int, int], tuple[int, int, int, int]], ...],
    tuple[FiniteSeparationCandidate, ...],
    FiniteSeparationCandidate,
]:
    all_equal_phi = tuple(sorted(
        tuple(sorted((left.key, right.key)))
        for index, left in enumerate(seeds)
        for right in seeds[index + 1:]
        if left.phi_srepr == right.phi_srepr
    ))
    candidates = tuple(sorted((
        _finite_candidate(left, right)
        for index, left in enumerate(seeds)
        for right in seeds[index + 1:]
        if left.phi_srepr == right.phi_srepr and left.profile != right.profile
    ), key=lambda row: (row.source_seed, row.target_seed)))
    k0 = next(row for row in seeds if row.key == (0, 0, 0, 0))
    g0 = next(row for row in seeds if row.key == (0, 0, 1, 1))
    target_candidate = _finite_candidate(k0, g0)
    if target_candidate.source_occurrences != () or target_candidate.target_occurrences != ():
        raise AssertionError("K0/G0 finite target did not retain empty U")
    if {pair for pair in all_equal_phi} != {
        (row.source_seed, row.target_seed) for row in candidates
    }:
        # This is an observed finite-universe fact, not part of the candidate
        # definition: all equal-Phi pairs happen to be profile-separated here.
        raise AssertionError("finite profile detector does not cover every equal-Phi seed pair")
    return all_equal_phi, candidates, target_candidate


def _outgoing_frontier_witness(
    universe: FiniteUniverseCertificate,
) -> FrontierOccurrenceWitness:
    seed = universe.seeds[0]
    sphere = _tetra_semantic_sphere(seed.labeling, f"work87-seed-{seed.key}")
    root = bf.canonical_fibre_carrier(sphere)
    if universe.bound.maximum_certificate_history_depth == 0:
        source = root.current
        source_depth = 0
    else:
        first_steps = tuple(
            row for row in bf.vertical_neighbors(root.current)
            if row.kind in universe.bound.root_seeded_forward_kinds
        )
        if not first_steps:
            raise AssertionError("depth-one universe has no retained root successor")
        source = first_steps[0].target
        source_depth = 1
    source_key: StateKey = (seed.key, source.oriented_tetrahedra)
    universe_keys = {row.state_key for row in universe.states}
    if source_key not in universe_keys:
        raise AssertionError("outgoing frontier source is absent from the declared universe")
    outside = []
    for occurrence in bf.vertical_neighbors(source):
        target_key: StateKey = (seed.key, occurrence.target.oriented_tetrahedra)
        if target_key in universe_keys:
            continue
        if len(occurrence.target.oriented_tetrahedra) <= universe.bound.maximum_carrier_tetrahedra:
            continue
        outside.append((occurrence, target_key))
    if not outside:
        raise AssertionError("declared finite universe exposed no concrete outgoing boundary edge")
    occurrence, target_key = min(outside, key=lambda row: (
        _schema_identifier(row[0].kind), row[0].site, row[1]
    ))
    inverse = occurrence.inverse()
    if (
        not occurrence.verifies()
        or not inverse.verifies()
        or inverse.target != source
        or inverse.source != occurrence.target
    ):
        raise AssertionError("frontier occurrence lacks its exact inverse")
    source_audit = _independent_carrier_audit(source.oriented_tetrahedra)
    target_audit = _independent_carrier_audit(occurrence.target.oriented_tetrahedra)
    independent_move = _independent_move_audit(
        _schema_identifier(occurrence.kind),
        _schema_identifier(inverse.kind),
        occurrence.site,
        occurrence.inverse_site,
        source_audit,
        target_audit,
    )
    provisional = FrontierOccurrenceWitness(
        source_key,
        target_key,
        _schema_identifier(occurrence.kind),
        _schema_identifier(inverse.kind),
        occurrence.site,
        occurrence.inverse_site,
        occurrence.guard.digest,
        source_depth,
        source_depth + 1,
        len(source.oriented_tetrahedra),
        len(occurrence.target.oriented_tetrahedra),
        True,
        True,
        len(occurrence.target.oriented_tetrahedra)
        > universe.bound.maximum_carrier_tetrahedra,
        independent_move.audit_digest,
        "",
    )
    return FrontierOccurrenceWitness(
        provisional.source_key,
        provisional.target_key,
        provisional.schema_identifier,
        provisional.inverse_schema_identifier,
        provisional.site,
        provisional.inverse_site,
        provisional.guard_digest,
        provisional.source_depth,
        provisional.target_depth,
        provisional.source_tetrahedra,
        provisional.target_tetrahedra,
        provisional.outside_declared_keys,
        provisional.crosses_depth_bound,
        provisional.crosses_tetrahedron_bound,
        provisional.independent_move_audit_digest,
        _sha256(provisional.canonical_payload),
    )


def _run_finite_search_primitive(
    universe: FiniteUniverseCertificate,
    budget: SearchBudget,
) -> FiniteSearchCertificate:
    if type(universe) is not FiniteUniverseCertificate or not _universe_certificate_shape(universe):
        raise TypeError("finite search needs one structurally valid exact universe")
    if type(budget) is not SearchBudget:
        raise TypeError("finite search needs one exact SearchBudget")
    blocking_witnesses = _exit_witnesses(universe.bound, budget)
    all_equal_phi, candidates, target_candidate = _finite_candidates(universe.seeds)
    if blocking_witnesses:
        witnesses = blocking_witnesses
        exits = tuple(row.exit for row in witnesses)
        frontier_witnesses: tuple[FrontierOccurrenceWitness, ...] = ()
        visited: tuple[StateKey, ...] = ()
        expanded = 0
        max_queue = 0
        exhausted = False
        component_count = 0
        minimized: FiniteSeparationCandidate | None = None
        normalization: FiniteSeparationCandidate | None = None
        pair_count = 0
        separated_pair_count = 0
    else:
        roots = tuple(
            row.state_key for row in universe.states if row.history_depth == 0
        )
        adjacency: dict[StateKey, list[StateKey]] = {row.state_key: [] for row in universe.states}
        for edge in universe.edges:
            adjacency[edge.source_key].append(edge.target_key)
            adjacency[edge.target_key].append(edge.source_key)
        queue = deque((root, 0) for root in roots)
        seen = set(roots)
        visit_order = list(roots)
        max_queue = len(queue)
        expanded = 0
        while queue:
            key, depth = queue.popleft()
            expanded += 1
            for target in sorted(adjacency[key]):
                if target in seen:
                    continue
                if depth + 1 > budget.maximum_depth:
                    raise AssertionError("prechecked depth budget failed during traversal")
                seen.add(target)
                visit_order.append(target)
                queue.append((target, depth + 1))
                max_queue = max(max_queue, len(queue))
        visited = tuple(visit_order)
        exhausted = set(visited) == {row.state_key for row in universe.states}
        if not exhausted or len(visited) != universe.bound.expected_state_count:
            raise AssertionError("all-seed traversal did not exhaust the declared universe")
        component_count = len(roots)
        minimized = min(candidates, key=lambda row: (row.source_seed, row.target_seed))
        normalization = target_candidate
        pair_count = len(all_equal_phi)
        separated_pair_count = len(candidates)
        frontier_witnesses = (_outgoing_frontier_witness(universe),)
        witnesses = (
            SearchExitWitness(
                SearchExit.EXHAUSTED_DECLARED_UNIVERSE,
                (universe.bound.expected_state_count,),
                (len(visited),),
                "every underlying key in the preregistered induced universe was visited",
            ),
            SearchExitWitness(
                SearchExit.DEPTH_LIMIT,
                (frontier_witnesses[0].target_depth,),
                (universe.bound.maximum_certificate_history_depth,),
                "a replayed outgoing M_v occurrence crosses the declared history depth",
            ),
            SearchExitWitness(
                SearchExit.BOUNDARY_LIMIT,
                (frontier_witnesses[0].target_tetrahedra,),
                (universe.bound.maximum_carrier_tetrahedra,),
                "the same outgoing occurrence crosses the declared carrier box",
            ),
        )
        order = {item: index for index, item in enumerate(SearchExit)}
        witnesses = tuple(sorted(witnesses, key=lambda row: order[row.exit]))
        exits = tuple(row.exit for row in witnesses)
    provisional = FiniteSearchCertificate(
        universe.guard,
        universe.certificate_digest,
        universe.bound,
        budget,
        exits,
        witnesses,
        frontier_witnesses,
        visited,
        expanded,
        max_queue,
        exhausted,
        component_count,
        pair_count,
        separated_pair_count,
        minimized,
        normalization,
        GlobalVerdict.UNKNOWN,
        "",
    )
    return FiniteSearchCertificate(
        provisional.guard,
        provisional.universe_digest,
        provisional.bound,
        provisional.budget,
        provisional.exits,
        provisional.exit_witnesses,
        provisional.frontier_witnesses,
        provisional.visited_state_keys,
        provisional.expanded_state_count,
        provisional.maximum_observed_queue,
        provisional.exhausted_declared_universe,
        provisional.component_count,
        provisional.equal_phi_cross_component_pair_count,
        provisional.profile_separated_pair_count,
        provisional.minimized_candidate,
        provisional.normalization_target_candidate,
        provisional.global_verdict,
        _sha256(provisional.canonical_payload),
    )


def run_finite_search(
    stage: UniverseStage = UniverseStage.ALL_ONE_MV,
    budget: SearchBudget | None = None,
    *,
    total_digest: str = FROZEN_WORK85_TOTAL_DIGEST,
) -> FiniteSearchCertificate:
    universe = build_finite_universe(stage, total_digest=total_digest)
    actual_budget = SearchBudget.exhaustive_for(universe.bound) if budget is None else budget
    result = _run_finite_search_primitive(universe, actual_budget)
    if not result.verifies():
        raise AssertionError("finite search transcript failed replay")
    return result


GroundProfile = tuple[
    tuple[tuple[str, int | None, int], ...],
    tuple[tuple[str, int | None, int], ...],
    tuple[tuple[tuple[str, int | None], ...], ...],
    tuple[int, ...],
]


def _ground_patch_profile(patch: gp.GroundSemanticPatch) -> GroundProfile:
    if type(patch) is not gp.GroundSemanticPatch:
        raise TypeError("structural profile needs one exact ground semantic patch")
    labels = patch.label_map

    def signature(label: am.AtomicLabel) -> tuple[str, int | None]:
        if type(label) is not am.AtomicLabel:
            raise TypeError("ground profile found a foreign label")
        return label.kind.value, label.atom_code

    vertices = Counter(signature(label) for _, label in patch.vertex_labels)
    incidences = Counter(
        signature(labels[vertex]) for face in patch.faces for vertex in face.cycle
    )
    cycles = tuple(sorted(
        _minimal_rotation(tuple(signature(labels[vertex]) for vertex in face.cycle))
        for face in patch.faces
    ))
    return (
        tuple(sorted((kind, atom, count) for (kind, atom), count in vertices.items())),
        tuple(sorted((kind, atom, count) for (kind, atom), count in incidences.items())),
        cycles,
        tuple(sorted(len(face.cycle) for face in patch.faces)),
    )


class SchemaProofScope(str, Enum):
    ALL_SCHEMA_OCCURRENCES = "all-schema-occurrences"


@dataclass(frozen=True)
class VerticalSchemaInvariantProof:
    schema_identifier: str
    kind: bf.VerticalMoveKind
    site_size: int
    inverse_site_size: int
    changed_before: int
    changed_after: int
    effective_guard: str
    semantic_action: str
    permitted_whiskering: tuple[str, ...]
    scope: SchemaProofScope

    def verifies(self) -> bool:
        matches = tuple(row for row in bf.M_V if row.identifier == self.schema_identifier)
        if len(matches) != 1:
            return False
        row = matches[0]
        return (
            self.kind is row.kind
            and self.site_size == row.site_size
            and self.inverse_site_size == row.inverse_site_size
            and self.changed_before == row.changed_tetrahedra_before
            and self.changed_after == row.changed_tetrahedra_after
            and self.effective_guard == row.effective_guard
            and self.semantic_action
            == "every verified occurrence has source.base = target.base; rebuild_semantic is therefore literal"
            and self.permitted_whiskering == ("identity-whisker",)
            and self.scope is SchemaProofScope.ALL_SCHEMA_OCCURRENCES
        )


@dataclass(frozen=True)
class StructuralInvariantProof:
    equation_identifier: str
    vertex_bijection: tuple[tuple[str, str], ...]
    face_bijection: tuple[tuple[str, str], ...]
    source_profile: GroundProfile
    target_profile: GroundProfile
    permitted_contexts: tuple[str, ...]
    scope: SchemaProofScope

    def verifies(self) -> bool:
        total = kg.build_total_move_presentation()
        matches = tuple(
            row for row in total.structural_theory.equations
            if row.identifier == self.equation_identifier
        )
        if len(matches) != 1:
            return False
        row = matches[0]
        return (
            row.verifies()
            and self.vertex_bijection == row.vertex_bijection
            and self.face_bijection == row.face_bijection
            and self.source_profile == _ground_patch_profile(row.source)
            and self.target_profile == _ground_patch_profile(row.target)
            and self.source_profile == self.target_profile
            and self.permitted_contexts == ()
            and self.scope is SchemaProofScope.ALL_SCHEMA_OCCURRENCES
        )


@dataclass(frozen=True)
class FinitePathInductionProof:
    empty_path_case: str
    snoc_path_case: str
    final_step_coverage_digest: str
    arbitrary_finite_length: bool

    def verifies(self, coverage: "TotalStepCoverageCertificate") -> bool:
        return (
            self.empty_path_case
            == "(U,profile)(source)=(U,profile)(source) for the empty path"
            and self.snoc_path_case
            == "if (U,profile)(a)=(U,profile)(b) and one admitted step preserves (U,profile)(b)=(U,profile)(c), then (U,profile)(a)=(U,profile)(c)"
            and type(coverage) is TotalStepCoverageCertificate
            and self.final_step_coverage_digest == coverage.coverage_digest
            and type(self.arbitrary_finite_length) is bool
            and self.arbitrary_finite_length is True
        )


@dataclass(frozen=True)
class CertifiedGBallObject:
    """One common object type for every frozen total-path constructor."""

    semantic_macroball: MacroballSnapshot
    certified_fibre: bf.CertifiedFibreCarrier
    profile: IndependentBoundaryProfile
    phi_srepr: str
    occurrence_tokens: tuple[tuple[int, tuple[int, ...]], ...]
    object_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-certified-Gball-object-v1",
            self.semantic_macroball.digest,
            self.certified_fibre.current.digest,
            self.profile.canonical_payload,
            self.phi_srepr,
            self.occurrence_tokens,
        )

    def verifies(self) -> bool:
        if (
            type(self.semantic_macroball) is not MacroballSnapshot
            or type(self.certified_fibre) is not bf.CertifiedFibreCarrier
            or not self.certified_fibre.verifies()
            or type(self.profile) is not IndependentBoundaryProfile
            or type(self.phi_srepr) is not str
            or type(self.occurrence_tokens) is not tuple
            or self.object_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            macroball = self.semantic_macroball.rebuild()
            sphere = macroball.semantic
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            self.certified_fibre.base == bf.fibre_base(macroball)
            and self.certified_fibre.base.rebuild_semantic() == sphere
            and self.profile == independent_boundary_profile(sphere)
            and self.phi_srepr == sp.srepr(independent_phi(sphere))
            and self.occurrence_tokens == independent_occurrences(sphere)
        )


def _certified_gball_object(
    fibre: bf.CertifiedFibreCarrier,
) -> CertifiedGBallObject:
    if type(fibre) is not bf.CertifiedFibreCarrier or not fibre.verifies():
        raise TypeError("certified G-ball objects need one replayable fibre carrier")
    sphere = fibre.base.rebuild_semantic()
    macroball = am.canonical_macroball(sphere)
    provisional = CertifiedGBallObject(
        MacroballSnapshot.from_macroball(macroball),
        fibre,
        independent_boundary_profile(sphere),
        sp.srepr(independent_phi(sphere)),
        independent_occurrences(sphere),
        "",
    )
    result = CertifiedGBallObject(
        provisional.semantic_macroball,
        provisional.certified_fibre,
        provisional.profile,
        provisional.phi_srepr,
        provisional.occurrence_tokens,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("unified certified G-ball object failed replay")
    return result


def certified_gball_object(
    fibre: bf.CertifiedFibreCarrier,
) -> CertifiedGBallObject:
    """Public replaying constructor for the common frozen-path object type."""

    return _certified_gball_object(fibre)


@dataclass(frozen=True)
class GroundPatchEmbedding:
    vertex_embedding: tuple[tuple[str, int], ...]
    face_embedding: tuple[tuple[str, int], ...]

    def verifies(self, patch: gp.GroundSemanticPatch, sphere: am.SemanticSphere) -> bool:
        if (
            type(patch) is not gp.GroundSemanticPatch
            or type(sphere) is not am.SemanticSphere
            or type(self.vertex_embedding) is not tuple
            or type(self.face_embedding) is not tuple
        ):
            return False
        vertices = dict(self.vertex_embedding)
        faces = dict(self.face_embedding)
        if (
            len(vertices) != len(self.vertex_embedding)
            or len(set(vertices.values())) != len(vertices)
            or set(vertices) != set(patch.label_map)
            or len(faces) != len(self.face_embedding)
            or len(set(faces.values())) != len(faces)
            or set(faces) != {row.identifier for row in patch.faces}
            or not set(vertices.values()) <= set(sphere.label_map)
            or not set(faces.values()) <= set(sphere.face_map)
        ):
            return False
        try:
            label_ok = all(
                patch.label_map[name] == sphere.label_map[identifier]
                for name, identifier in vertices.items()
            )
            face_ok = all(
                _minimal_rotation(tuple(vertices[name] for name in face.cycle))
                == sphere.face_map[faces[face.identifier]].cycle
                for face in patch.faces
            )
        except (KeyError, TypeError, ValueError):
            return False
        return label_ok and face_ok


@dataclass(frozen=True)
class WholeSphereStructuralOccurrence:
    equation: gp.StructuralIsomorphism
    source: CertifiedGBallObject
    target: CertifiedGBallObject
    source_embedding: GroundPatchEmbedding
    target_embedding: GroundPatchEmbedding
    semantic_isomorphism: am.OrientedCellularIsomorphism
    boundary_reindex: bf.BoundaryReindexCertificate
    fibre_reindex: bf.FibreReindexCertificate
    complement_policy: str
    occurrence_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-whole-sphere-Egeom-occurrence-v1",
            self.equation.identifier,
            self.source.object_digest,
            self.target.object_digest,
            self.source_embedding,
            self.target_embedding,
            self.semantic_isomorphism.vertex_map,
            self.semantic_isomorphism.face_map,
            self.boundary_reindex.digest,
            self.fibre_reindex.total_vertex_map,
            self.complement_policy,
        )

    def verifies_against_guard(self, guard: FrozenPresentationGuard) -> bool:
        if (
            type(guard) is not FrozenPresentationGuard
            or not guard.verifies()
            or type(self.equation) is not gp.StructuralIsomorphism
            or self.equation.identifier not in guard.structural_equation_ids
            or type(self.source) is not CertifiedGBallObject
            or not self.source.verifies()
            or type(self.target) is not CertifiedGBallObject
            or not self.target.verifies()
            or type(self.source_embedding) is not GroundPatchEmbedding
            or type(self.target_embedding) is not GroundPatchEmbedding
            or type(self.semantic_isomorphism) is not am.OrientedCellularIsomorphism
            or type(self.boundary_reindex) is not bf.BoundaryReindexCertificate
            or not self.boundary_reindex.verifies()
            or type(self.fibre_reindex) is not bf.FibreReindexCertificate
            or not self.fibre_reindex.verifies()
            or self.complement_policy
            != "the total cellular isomorphism covers every complement cell; frozen whiskering is identity-only"
            or self.occurrence_digest != _sha256(self.canonical_payload)
        ):
            return False
        total = kg.build_total_move_presentation()
        if self.equation not in total.structural_theory.equations:
            return False
        source_sphere = self.source.semantic_macroball.rebuild().semantic
        target_sphere = self.target.semantic_macroball.rebuild().semantic
        if (
            not self.source_embedding.verifies(self.equation.source, source_sphere)
            or not self.target_embedding.verifies(self.equation.target, target_sphere)
            or not self.semantic_isomorphism.verifies(source_sphere, target_sphere)
            or self.boundary_reindex.source != self.source.certified_fibre.base
            or self.boundary_reindex.target != self.target.certified_fibre.base
            or self.boundary_reindex.semantic_isomorphism != self.semantic_isomorphism
            or self.fibre_reindex.source != self.source.certified_fibre.current
            or self.fibre_reindex.target != self.target.certified_fibre.current
            or self.fibre_reindex.boundary_reindex != self.boundary_reindex
        ):
            return False
        source_vertices = dict(self.source_embedding.vertex_embedding)
        target_vertices = dict(self.target_embedding.vertex_embedding)
        source_faces = dict(self.source_embedding.face_embedding)
        target_faces = dict(self.target_embedding.face_embedding)
        global_vertices = dict(self.semantic_isomorphism.vertex_map)
        global_faces = dict(self.semantic_isomorphism.face_map)
        try:
            restriction_ok = all(
                global_vertices[source_vertices[left]] == target_vertices[right]
                for left, right in self.equation.vertex_bijection
            ) and all(
                global_faces[source_faces[left]] == target_faces[right]
                for left, right in self.equation.face_bijection
            )
        except KeyError:
            return False
        # This is only the occurrence-admission predicate.  Invariance is a
        # separately replayed consequence of the total cellular transport
        # below; it is deliberately not assumed here.
        return restriction_ok


def _transported_boundary_profile(
    source: am.SemanticSphere,
    target: am.SemanticSphere,
    isomorphism: am.OrientedCellularIsomorphism,
) -> IndependentBoundaryProfile:
    """Rebuild a profile by transporting every source cell through a total map."""

    if (
        type(source) is not am.SemanticSphere
        or type(target) is not am.SemanticSphere
        or type(isomorphism) is not am.OrientedCellularIsomorphism
        or not isomorphism.verifies(source, target)
    ):
        raise ValueError("profile transport needs one total oriented cellular isomorphism")
    vertex_map = dict(isomorphism.vertex_map)
    face_map = dict(isomorphism.face_map)
    if (
        len(vertex_map) != len(isomorphism.vertex_map)
        or set(vertex_map) != set(source.label_map)
        or set(vertex_map.values()) != set(target.label_map)
        or len(face_map) != len(isomorphism.face_map)
        or set(face_map) != set(source.face_map)
        or set(face_map.values()) != set(target.face_map)
    ):
        raise ValueError("cellular transport is not total and bijective")

    transported_labels = {
        vertex_map[identifier]: label
        for identifier, label in source.label_map.items()
    }
    transported_faces = tuple(
        (
            face_map[face.identifier],
            tuple(vertex_map[identifier] for identifier in face.cycle),
        )
        for face in source.faces
    )
    if (
        transported_labels != target.label_map
        or {identifier: _minimal_rotation(cycle)
            for identifier, cycle in transported_faces}
        != {face.identifier: face.cycle for face in target.faces}
    ):
        raise ValueError("cellular transport changed a label or oriented face")

    vertex_counts = Counter(_label_signature(label)
                            for label in transported_labels.values())
    incidence_counts = Counter(
        _label_signature(transported_labels[vertex])
        for _, cycle in transported_faces
        for vertex in cycle
    )
    cycles = tuple(sorted(
        _minimal_rotation(tuple(_label_signature(transported_labels[vertex])
                                for vertex in cycle))
        for _, cycle in transported_faces
    ))
    directed_edges = {
        tuple(sorted((cycle[index], cycle[(index + 1) % len(cycle)])))
        for _, cycle in transported_faces
        for index in range(len(cycle))
    }
    return IndependentBoundaryProfile(
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in vertex_counts.items())),
        tuple(sorted((kind, atom, count)
                     for (kind, atom), count in incidence_counts.items())),
        cycles,
        tuple(sorted(len(cycle) for _, cycle in transported_faces)),
        len(transported_labels),
        len(directed_edges),
        len(transported_faces),
    )


def verify_whole_structural_invariant(
    occurrence: WholeSphereStructuralOccurrence,
    guard: FrozenPresentationGuard,
) -> bool:
    """Derive, rather than assume, profile/Phi/U preservation for one occurrence."""

    if (
        type(occurrence) is not WholeSphereStructuralOccurrence
        or type(guard) is not FrozenPresentationGuard
        or not occurrence.verifies_against_guard(guard)
    ):
        return False
    try:
        source = occurrence.source.semantic_macroball.rebuild().semantic
        target = occurrence.target.semantic_macroball.rebuild().semantic
        source_profile = independent_boundary_profile(source)
        transported = _transported_boundary_profile(
            source, target, occurrence.semantic_isomorphism
        )
        target_profile = independent_boundary_profile(target)
    except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
        return False
    return (
        occurrence.source.profile == source_profile
        and occurrence.target.profile == target_profile
        and source_profile == transported == target_profile
        and occurrence.source.phi_srepr == sp.srepr(independent_phi(source))
        and occurrence.target.phi_srepr == sp.srepr(independent_phi(target))
        and occurrence.source.phi_srepr == occurrence.target.phi_srepr
        and occurrence.source.occurrence_tokens == independent_occurrences(source)
        and occurrence.target.occurrence_tokens == independent_occurrences(target)
        and occurrence.source.occurrence_tokens == occurrence.target.occurrence_tokens
    )


class FrozenTotalStepKind(str, Enum):
    VERTICAL = "vertical-Mv-occurrence"
    STRUCTURAL = "whole-sphere-Egeom-reindex"


@dataclass(frozen=True)
class FrozenTotalStep:
    kind: FrozenTotalStepKind
    source: CertifiedGBallObject
    target: CertifiedGBallObject
    vertical_occurrence: bf.VerticalMoveOccurrence | None
    structural_occurrence: WholeSphereStructuralOccurrence | None
    step_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-frozen-total-step-v1",
            self.kind.value,
            self.source.object_digest,
            self.target.object_digest,
            None if self.vertical_occurrence is None else (
                self.vertical_occurrence.source.digest,
                self.vertical_occurrence.target.digest,
                self.vertical_occurrence.guard.digest,
            ),
            None if self.structural_occurrence is None
            else self.structural_occurrence.occurrence_digest,
        )

    def verifies(self, theorem: "FixedPresentationInvariantCertificate") -> bool:
        if (
            type(theorem) is not FixedPresentationInvariantCertificate
            or not theorem.verifies()
            or type(self.kind) is not FrozenTotalStepKind
            or type(self.source) is not CertifiedGBallObject
            or not self.source.verifies()
            or type(self.target) is not CertifiedGBallObject
            or not self.target.verifies()
            or self.step_digest != _sha256(self.canonical_payload)
        ):
            return False
        if self.kind is FrozenTotalStepKind.VERTICAL:
            occurrence = self.vertical_occurrence
            if (
                type(occurrence) is not bf.VerticalMoveOccurrence
                or self.structural_occurrence is not None
                or occurrence.source != self.source.certified_fibre.current
                or not verify_vertical_occurrence_invariant(occurrence, theorem)
            ):
                return False
            try:
                expected_target = bf.transport_vertical(
                    self.source.certified_fibre, occurrence
                )
            except (TypeError, ValueError, AssertionError):
                return False
            return (
                self.target.certified_fibre == expected_target
                and self.target.semantic_macroball == self.source.semantic_macroball
                and self.source.profile == self.target.profile
                and self.source.occurrence_tokens == self.target.occurrence_tokens
            )
        return (
            self.vertical_occurrence is None
            and type(self.structural_occurrence) is WholeSphereStructuralOccurrence
            and self.structural_occurrence.source == self.source
            and self.structural_occurrence.target == self.target
            and self.structural_occurrence.verifies_against_guard(theorem.guard)
            and verify_whole_structural_invariant(
                self.structural_occurrence, theorem.guard
            )
        )


class StructuralExtensionPolicy(str, Enum):
    TOTAL_ORIENTED_CELLULAR_EXTENSION = "total-oriented-cellular-extension"


class CertificationLiftPolicy(str, Enum):
    TRANSPORT_CANONICAL_ROOTED_INTERMEDIATES = (
        "transport-canonical-cone-rooted-intermediates"
    )


@dataclass(frozen=True)
class TotalStepCoverageCertificate:
    guard_digest: str
    vertical_schema_ids: tuple[str, ...]
    horizontal_schema_ids: tuple[str, ...]
    structural_equation_ids: tuple[str, ...]
    permitted_whiskering: tuple[str, ...]
    context_generators: tuple[str, ...]
    structural_policy: StructuralExtensionPolicy
    certification_lift: CertificationLiftPolicy
    coverage_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-total-step-coverage-v1",
            self.guard_digest,
            self.vertical_schema_ids,
            self.horizontal_schema_ids,
            self.structural_equation_ids,
            self.permitted_whiskering,
            self.context_generators,
            self.structural_policy.value,
            self.certification_lift.value,
        )

    def verifies(self, guard: FrozenPresentationGuard) -> bool:
        if (
            type(guard) is not FrozenPresentationGuard
            or not guard.verifies()
            or self.guard_digest != guard.accepted_digest
            or self.vertical_schema_ids != guard.vertical_schema_ids
            or self.horizontal_schema_ids != ()
            or self.structural_equation_ids != guard.structural_equation_ids
            or self.permitted_whiskering != ("identity-whisker",)
            or self.context_generators != ()
            or self.structural_policy
            is not StructuralExtensionPolicy.TOTAL_ORIENTED_CELLULAR_EXTENSION
            or self.certification_lift
            is not CertificationLiftPolicy.TRANSPORT_CANONICAL_ROOTED_INTERMEDIATES
            or self.coverage_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            total = kg.build_total_move_presentation()
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            total.total_digest == guard.accepted_digest
            and tuple(row.identifier for row in total.g_total.vertical_schema_generators)
            == self.vertical_schema_ids
            and total.g_total.horizontal_schema_generators == ()
            and tuple(row.identifier for row in total.structural_theory.equations)
            == self.structural_equation_ids
            and total.vertical.whiskering_generators == self.permitted_whiskering
            and total.vertical.context_generators == self.context_generators
            and total.horizontal_parameter.permitted_whiskering == ()
        )

    def admits_vertical(
        self,
        guard: FrozenPresentationGuard,
        source: CertifiedGBallObject,
        occurrence: bf.VerticalMoveOccurrence,
    ) -> bool:
        return (
            self.verifies(guard)
            and type(source) is CertifiedGBallObject
            and source.verifies()
            and type(occurrence) is bf.VerticalMoveOccurrence
            and occurrence.verifies()
            and occurrence.source == source.certified_fibre.current
            and _schema_identifier(occurrence.kind) in self.vertical_schema_ids
            and occurrence.source.base == occurrence.target.base
        )

    def admits_structural(
        self,
        guard: FrozenPresentationGuard,
        occurrence: WholeSphereStructuralOccurrence,
    ) -> bool:
        return (
            self.verifies(guard)
            and type(occurrence) is WholeSphereStructuralOccurrence
            and occurrence.equation.identifier in self.structural_equation_ids
            and occurrence.verifies_against_guard(guard)
            and occurrence.fibre_reindex.source
            == occurrence.source.certified_fibre.current
            and occurrence.fibre_reindex.target
            == occurrence.target.certified_fibre.current
        )

    def dispatch(
        self,
        theorem: "FixedPresentationInvariantCertificate",
        source: CertifiedGBallObject,
        occurrence: bf.VerticalMoveOccurrence | WholeSphereStructuralOccurrence,
        *,
        whisker: str = "identity-whisker",
        contexts: tuple[str, ...] = (),
    ) -> FrozenTotalStep:
        if (
            type(theorem) is not FixedPresentationInvariantCertificate
            or theorem.step_coverage != self
            or not theorem.verifies()
            or whisker not in self.permitted_whiskering
            or contexts != self.context_generators
        ):
            raise ValueError("step lies outside the frozen identity-only grammar")
        if type(occurrence) is bf.VerticalMoveOccurrence:
            if not self.admits_vertical(theorem.guard, source, occurrence):
                raise ValueError("foreign or ill-typed vertical occurrence")
            return theorem.vertical_step(source, occurrence)
        if type(occurrence) is WholeSphereStructuralOccurrence:
            if source != occurrence.source \
                    or not self.admits_structural(theorem.guard, occurrence):
                raise ValueError("foreign or partial structural occurrence")
            return theorem.structural_step(occurrence)
        raise TypeError("frozen total-step dispatcher accepts only Mv or Egeom")


@dataclass(frozen=True)
class FrozenTotalPath:
    theorem_digest: str
    source: CertifiedGBallObject
    steps: tuple[FrozenTotalStep, ...]
    target: CertifiedGBallObject
    induction_depth: int
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-frozen-total-path-v1",
            self.theorem_digest,
            self.source.object_digest,
            tuple(row.step_digest for row in self.steps),
            self.target.object_digest,
            self.induction_depth,
        )

    def verifies(self, theorem: "FixedPresentationInvariantCertificate") -> bool:
        if (
            type(theorem) is not FixedPresentationInvariantCertificate
            or not theorem.verifies()
            or self.theorem_digest != theorem.certificate_digest
            or type(self.source) is not CertifiedGBallObject
            or not self.source.verifies()
            or type(self.steps) is not tuple
            or any(type(row) is not FrozenTotalStep or not row.verifies(theorem)
                   for row in self.steps)
            or type(self.target) is not CertifiedGBallObject
            or not self.target.verifies()
            or type(self.induction_depth) is not int
            or self.induction_depth != len(self.steps)
            or self.path_digest != _sha256(self.canonical_payload)
        ):
            return False
        if not self.steps:
            composable = self.source == self.target
        else:
            composable = (
                self.source == self.steps[0].source
                and self.target == self.steps[-1].target
                and all(left.target == right.source
                        for left, right in zip(self.steps, self.steps[1:]))
            )
        return (
            composable
            and self.source.profile == self.target.profile
            and all(row.source.profile == row.target.profile for row in self.steps)
            and self.source.occurrence_tokens == self.target.occurrence_tokens
            and all(row.source.occurrence_tokens == row.target.occurrence_tokens
                    for row in self.steps)
        )


@dataclass(frozen=True)
class FixedPresentationInvariantCertificate:
    guard: FrozenPresentationGuard
    vertical_proofs: tuple[VerticalSchemaInvariantProof, ...]
    horizontal_schema_ids: tuple[str, ...]
    structural_proofs: tuple[StructuralInvariantProof, ...]
    vertical_whiskering: tuple[str, ...]
    vertical_context_generators: tuple[str, ...]
    horizontal_whiskering: tuple[str, ...]
    step_coverage: TotalStepCoverageCertificate
    structural_realizations: tuple[WholeSphereStructuralOccurrence, ...]
    path_induction: FinitePathInductionProof
    statement: str
    scope: SchemaProofScope
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-fixed-Mtotal-profile-theorem-v1",
            self.guard,
            self.vertical_proofs,
            self.horizontal_schema_ids,
            self.structural_proofs,
            self.vertical_whiskering,
            self.vertical_context_generators,
            self.horizontal_whiskering,
            self.step_coverage.coverage_digest,
            tuple(row.occurrence_digest for row in self.structural_realizations),
            self.path_induction,
            self.statement,
            self.scope.value,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            type(self.guard) is not FrozenPresentationGuard
            or not self.guard.verifies()
            or type(self.vertical_proofs) is not tuple
            or any(type(row) is not VerticalSchemaInvariantProof or not row.verifies()
                   for row in self.vertical_proofs)
            or tuple(row.schema_identifier for row in self.vertical_proofs)
            != self.guard.vertical_schema_ids
            or self.horizontal_schema_ids != ()
            or type(self.structural_proofs) is not tuple
            or any(type(row) is not StructuralInvariantProof or not row.verifies()
                   for row in self.structural_proofs)
            or tuple(row.equation_identifier for row in self.structural_proofs)
            != self.guard.structural_equation_ids
            or self.vertical_whiskering != ("identity-whisker",)
            or self.vertical_context_generators != ()
            or self.horizontal_whiskering != ()
            or type(self.step_coverage) is not TotalStepCoverageCertificate
            or not self.step_coverage.verifies(self.guard)
            or type(self.structural_realizations) is not tuple
            or tuple(row.equation.identifier for row in self.structural_realizations)
            != self.guard.structural_equation_ids
            or any(
                type(row) is not WholeSphereStructuralOccurrence
                or not row.verifies_against_guard(self.guard)
                or not verify_whole_structural_invariant(row, self.guard)
                for row in self.structural_realizations
            )
            or type(self.path_induction) is not FinitePathInductionProof
            or not self.path_induction.verifies(self.step_coverage)
            or self.statement
            != "the independent (U occurrence bag, label/face-incidence profile) pair is preserved by every arbitrary finite path in frozen G_total"
            or self.scope is not SchemaProofScope.ALL_SCHEMA_OCCURRENCES
            or self.certificate_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            total = kg.build_total_move_presentation()
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            total.verifies()
            and total.total_digest == self.guard.accepted_digest
            and tuple(row.identifier for row in total.g_total.vertical_schema_generators)
            == self.guard.vertical_schema_ids
            and total.g_total.horizontal_schema_generators == ()
            and tuple(row.identifier for row in total.structural_theory.equations)
            == self.guard.structural_equation_ids
            and total.vertical.whiskering_generators == self.vertical_whiskering
            and total.vertical.context_generators == self.vertical_context_generators
            and total.horizontal_parameter.permitted_whiskering
            == self.horizontal_whiskering
            and total.g_total.indexing is not None
            and total.g_total.indexing.whiskering_generators == ("identity-whisker",)
            and total.g_total.indexing.context_generators == ()
        )

    def vertical_step(
        self,
        source: CertifiedGBallObject,
        occurrence: bf.VerticalMoveOccurrence,
    ) -> FrozenTotalStep:
        if (
            not self.verifies()
            or type(source) is not CertifiedGBallObject
            or not source.verifies()
            or type(occurrence) is not bf.VerticalMoveOccurrence
            or occurrence.source != source.certified_fibre.current
        ):
            raise ValueError("vertical total step needs one matching certified source")
        target = _certified_gball_object(
            bf.transport_vertical(source.certified_fibre, occurrence)
        )
        provisional = FrozenTotalStep(
            FrozenTotalStepKind.VERTICAL,
            source,
            target,
            occurrence,
            None,
            "",
        )
        result = FrozenTotalStep(
            provisional.kind,
            provisional.source,
            provisional.target,
            provisional.vertical_occurrence,
            provisional.structural_occurrence,
            _sha256(provisional.canonical_payload),
        )
        if not result.verifies(self):
            raise AssertionError("unified vertical total step failed replay")
        return result

    def structural_step(
        self,
        occurrence: WholeSphereStructuralOccurrence,
    ) -> FrozenTotalStep:
        if (
            type(occurrence) is not WholeSphereStructuralOccurrence
            or not occurrence.verifies_against_guard(self.guard)
        ):
            raise ValueError("structural step needs a verified whole-sphere E_geom occurrence")
        provisional = FrozenTotalStep(
            FrozenTotalStepKind.STRUCTURAL,
            occurrence.source,
            occurrence.target,
            None,
            occurrence,
            "",
        )
        result = FrozenTotalStep(
            provisional.kind,
            provisional.source,
            provisional.target,
            provisional.vertical_occurrence,
            provisional.structural_occurrence,
            _sha256(provisional.canonical_payload),
        )
        if not result.verifies(self):
            raise AssertionError("unified structural total step failed replay")
        return result

    def certify_path(
        self,
        source: CertifiedGBallObject,
        steps: tuple[FrozenTotalStep, ...],
    ) -> FrozenTotalPath:
        if type(source) is not CertifiedGBallObject or not source.verifies():
            raise TypeError("total path needs one certified G-ball source")
        if type(steps) is not tuple:
            raise TypeError("total path steps form one immutable tuple")
        target = source if not steps else steps[-1].target
        provisional = FrozenTotalPath(
            self.certificate_digest,
            source,
            steps,
            target,
            len(steps),
            "",
        )
        result = FrozenTotalPath(
            provisional.theorem_digest,
            provisional.source,
            provisional.steps,
            provisional.target,
            provisional.induction_depth,
            _sha256(provisional.canonical_payload),
        )
        if not result.verifies(self):
            raise ValueError("total steps do not compose at typed certified objects")
        return result

def verify_vertical_occurrence_invariant(
    occurrence: bf.VerticalMoveOccurrence,
    theorem: FixedPresentationInvariantCertificate | None = None,
) -> bool:
    actual_theorem = fixed_presentation_invariant() if theorem is None else theorem
    if (
        type(actual_theorem) is not FixedPresentationInvariantCertificate
        or not actual_theorem.verifies()
        or type(occurrence) is not bf.VerticalMoveOccurrence
        or not occurrence.verifies()
        or _schema_identifier(occurrence.kind) not in actual_theorem.guard.vertical_schema_ids
        or occurrence.source.base != occurrence.target.base
    ):
        return False
    source = occurrence.source.base.rebuild_semantic()
    target = occurrence.target.base.rebuild_semantic()
    return (
        source == target
        and independent_boundary_profile(source) == independent_boundary_profile(target)
        and sp.srepr(independent_phi(source)) == sp.srepr(independent_phi(target))
    )


def verify_structural_equation_invariant(
    equation: gp.StructuralIsomorphism,
    theorem: FixedPresentationInvariantCertificate | None = None,
) -> bool:
    actual_theorem = fixed_presentation_invariant() if theorem is None else theorem
    if (
        type(actual_theorem) is not FixedPresentationInvariantCertificate
        or not actual_theorem.verifies()
        or type(equation) is not gp.StructuralIsomorphism
        or equation not in kg.build_total_move_presentation().structural_theory.equations
        or not equation.verifies()
    ):
        return False
    mapping = dict(equation.vertex_bijection)
    face_mapping = dict(equation.face_bijection)
    transported_cycles = {
        face_mapping[face.identifier]: _minimal_rotation(
            tuple(mapping[vertex] for vertex in face.cycle)
        )
        for face in equation.source.faces
    }
    return (
        transported_cycles
        == {face.identifier: face.cycle for face in equation.target.faces}
        and _ground_patch_profile(equation.source)
        == _ground_patch_profile(equation.target)
    )


def _whole_sphere_structural_realization(
    equation: gp.StructuralIsomorphism,
    guard: FrozenPresentationGuard,
) -> WholeSphereStructuralOccurrence:
    """Realize either exact E_geom row on one certified tetrahedral G-ball."""

    if (
        type(guard) is not FrozenPresentationGuard
        or not guard.verifies()
        or type(equation) is not gp.StructuralIsomorphism
        or equation.identifier not in guard.structural_equation_ids
    ):
        raise TypeError("whole-sphere realization needs one exact frozen E_geom row")
    base = am.SemanticSphere(
        (
            am.SemanticVertex(0, am.AtomicLabel.one()),
            am.SemanticVertex(1, am.AtomicLabel.one()),
            am.SemanticVertex(2, am.AtomicLabel.atom(0)),
            am.SemanticVertex(3, am.AtomicLabel.zero()),
        ),
        tuple(am.SemanticFace(index, cycle)
              for index, cycle in enumerate(TETRA_FACE_CYCLES)),
        "work87-Egeom-envelope-source",
    )
    forward_vertices = ((0, 1), (1, 2), (2, 0), (3, 3))
    forward_faces = tuple((index, index) for index in range(4))
    reindexed = am.reindex_semantic_sphere(
        base,
        forward_vertices,
        forward_faces,
        "work87-Egeom-envelope-target",
    )
    forward = am.OrientedCellularIsomorphism(forward_vertices, forward_faces)
    reverse = am.OrientedCellularIsomorphism(
        tuple(sorted((right, left) for left, right in forward_vertices)),
        forward_faces,
    )
    if equation.identifier == FROZEN_STRUCTURAL_IDS[0]:
        source_sphere, target_sphere, isomorphism = base, reindexed, forward
        source_embedding = GroundPatchEmbedding(
            (("p", 0), ("q", 1), ("x", 2)), (("f", 3),)
        )
        target_embedding = GroundPatchEmbedding(
            (("r0", 1), ("r1", 2), ("r2", 0)), (("f", 3),)
        )
    elif equation.identifier == FROZEN_STRUCTURAL_IDS[1]:
        source_sphere, target_sphere, isomorphism = reindexed, base, reverse
        source_embedding = GroundPatchEmbedding(
            (("r0", 1), ("r1", 2), ("r2", 0)), (("f", 3),)
        )
        target_embedding = GroundPatchEmbedding(
            (("p", 0), ("q", 1), ("x", 2)), (("f", 3),)
        )
    else:  # pragma: no cover - exact guard closes the registry
        raise ValueError("unknown structural direction")
    source_object = _certified_gball_object(
        bf.canonical_fibre_carrier(source_sphere)
    )
    target_object = _certified_gball_object(
        bf.canonical_fibre_carrier(target_sphere)
    )
    boundary = bf.certify_boundary_reindex(
        source_object.certified_fibre.base,
        target_object.certified_fibre.base,
        isomorphism,
    )
    interior_map = tuple(zip(
        source_object.certified_fibre.current.interior_vertices,
        target_object.certified_fibre.current.interior_vertices,
    ))
    fibre = bf.certify_fibre_reindex(
        source_object.certified_fibre.current,
        boundary,
        interior_map,
    )
    if fibre.target != target_object.certified_fibre.current:
        raise AssertionError("whole-sphere structural map missed the canonical target carrier")
    provisional = WholeSphereStructuralOccurrence(
        equation,
        source_object,
        target_object,
        source_embedding,
        target_embedding,
        isomorphism,
        boundary,
        fibre,
        "the total cellular isomorphism covers every complement cell; frozen whiskering is identity-only",
        "",
    )
    result = WholeSphereStructuralOccurrence(
        provisional.equation,
        provisional.source,
        provisional.target,
        provisional.source_embedding,
        provisional.target_embedding,
        provisional.semantic_isomorphism,
        provisional.boundary_reindex,
        provisional.fibre_reindex,
        provisional.complement_policy,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies_against_guard(guard):
        raise AssertionError("whole-sphere E_geom realization failed exact replay")
    return result


def construct_whole_sphere_structural_occurrence(
    equation: gp.StructuralIsomorphism,
    source: CertifiedGBallObject,
    source_embedding: GroundPatchEmbedding,
    target_embedding: GroundPatchEmbedding,
    vertex_map: tuple[tuple[int, int], ...],
    face_map: tuple[tuple[int, int], ...],
    *,
    target_name: str,
    guard: FrozenPresentationGuard | None = None,
) -> WholeSphereStructuralOccurrence:
    """Lift a total reindex through a canonical-cone-rooted certified Mv history.

    Arbitrary Work-81 roots are not reconstructed here.  They remain accepted
    by the invariant only when the caller supplies a complete certified
    ``WholeSphereStructuralOccurrence``.
    """

    actual_guard = (
        require_frozen_presentation(FROZEN_WORK85_TOTAL_DIGEST)
        if guard is None else guard
    )
    if (
        type(actual_guard) is not FrozenPresentationGuard
        or not actual_guard.verifies()
        or type(equation) is not gp.StructuralIsomorphism
        or equation.identifier not in actual_guard.structural_equation_ids
        or type(source) is not CertifiedGBallObject
        or not source.verifies()
        or type(source_embedding) is not GroundPatchEmbedding
        or type(target_embedding) is not GroundPatchEmbedding
        or type(vertex_map) is not tuple
        or type(face_map) is not tuple
        or type(target_name) is not str
        or not target_name
        or source.certified_fibre.root_ball.proof_kind
        != "literal-simplicial-cone"
    ):
        raise ValueError("structural lift needs a canonical-root certified G-ball")
    source_sphere = source.semantic_macroball.rebuild().semantic
    target_sphere = am.reindex_semantic_sphere(
        source_sphere, vertex_map, face_map, target_name
    )
    isomorphism = am.OrientedCellularIsomorphism(vertex_map, face_map)
    if (
        not isomorphism.verifies(source_sphere, target_sphere)
        or not source_embedding.verifies(equation.source, source_sphere)
        or not target_embedding.verifies(equation.target, target_sphere)
    ):
        raise ValueError("total reindex does not extend the selected Egeom equation")

    target_certified = bf.canonical_fibre_carrier(target_sphere)
    boundary = bf.certify_boundary_reindex(
        source.certified_fibre.base, target_certified.base, isomorphism
    )
    source_root = source.certified_fibre.root
    root_interior_map = tuple(zip(
        source_root.interior_vertices,
        target_certified.root.interior_vertices,
    ))
    root_reindex = bf.certify_fibre_reindex(
        source_root, boundary, root_interior_map
    )
    if root_reindex.target != target_certified.root:
        raise ValueError("canonical roots do not transport along the total reindex")

    live_map = dict(boundary.boundary_vertex_map + root_interior_map)
    cursor = target_certified
    for source_step in source.certified_fibre.steps:
        if source_step.kind is bf.VerticalMoveKind.ONE_FOUR:
            new_source = tuple(
                vertex for vertex in source_step.target.interior_vertices
                if vertex not in source_step.source.interior_vertices
            )
            if len(new_source) != 1:
                raise ValueError("reindexed 1->4 step lacks one fresh source vertex")
            live_map[new_source[0]] = bf.canonical_fresh_interior_name(cursor.current)
        try:
            mapped_site = tuple(sorted(live_map[vertex] for vertex in source_step.site))
            mapped_inverse = tuple(sorted(
                live_map[vertex] for vertex in source_step.inverse_site
            ))
            target_step = bf.vertical_occurrence(
                cursor.current,
                source_step.kind,
                mapped_site,
                mapped_inverse,
            )
            cursor = bf.transport_vertical(cursor, target_step)
            live_interior = tuple(
                (vertex, live_map[vertex])
                for vertex in source_step.target.interior_vertices
            )
            step_reindex = bf.certify_fibre_reindex(
                source_step.target, boundary, live_interior
            )
        except (KeyError, TypeError, ValueError, AssertionError) as exc:
            raise ValueError("certified Mv history failed equivariant reindexing") from exc
        if step_reindex.target != cursor.current:
            raise ValueError("reindexed Mv history reached a different target state")
        live_map = dict(boundary.boundary_vertex_map + live_interior)

    final_interior = tuple(
        (vertex, live_map[vertex])
        for vertex in source.certified_fibre.current.interior_vertices
    )
    fibre_reindex = bf.certify_fibre_reindex(
        source.certified_fibre.current, boundary, final_interior
    )
    if fibre_reindex.target != cursor.current:
        raise AssertionError("final certified reindex disagrees with transported history")
    target = _certified_gball_object(cursor)
    provisional = WholeSphereStructuralOccurrence(
        equation,
        source,
        target,
        source_embedding,
        target_embedding,
        isomorphism,
        boundary,
        fibre_reindex,
        "the total cellular isomorphism covers every complement cell; frozen whiskering is identity-only",
        "",
    )
    result = WholeSphereStructuralOccurrence(
        provisional.equation,
        provisional.source,
        provisional.target,
        provisional.source_embedding,
        provisional.target_embedding,
        provisional.semantic_isomorphism,
        provisional.boundary_reindex,
        provisional.fibre_reindex,
        provisional.complement_policy,
        _sha256(provisional.canonical_payload),
    )
    if (
        not result.verifies_against_guard(actual_guard)
        or not verify_whole_structural_invariant(result, actual_guard)
    ):
        raise AssertionError("generic whole-sphere structural lift failed replay")
    return result


@lru_cache(maxsize=1)
def fixed_presentation_invariant() -> FixedPresentationInvariantCertificate:
    guard = require_frozen_presentation(FROZEN_WORK85_TOTAL_DIGEST)
    vertical = tuple(VerticalSchemaInvariantProof(
        row.identifier,
        row.kind,
        row.site_size,
        row.inverse_site_size,
        row.changed_tetrahedra_before,
        row.changed_tetrahedra_after,
        row.effective_guard,
        "every verified occurrence has source.base = target.base; rebuild_semantic is therefore literal",
        ("identity-whisker",),
        SchemaProofScope.ALL_SCHEMA_OCCURRENCES,
    ) for row in bf.M_V)
    total = kg.build_total_move_presentation()
    structural = tuple(StructuralInvariantProof(
        row.identifier,
        row.vertex_bijection,
        row.face_bijection,
        _ground_patch_profile(row.source),
        _ground_patch_profile(row.target),
        (),
        SchemaProofScope.ALL_SCHEMA_OCCURRENCES,
    ) for row in total.structural_theory.equations)
    realizations = tuple(
        _whole_sphere_structural_realization(row, guard)
        for row in total.structural_theory.equations
    )
    provisional_coverage = TotalStepCoverageCertificate(
        guard.accepted_digest,
        guard.vertical_schema_ids,
        (),
        guard.structural_equation_ids,
        ("identity-whisker",),
        (),
        StructuralExtensionPolicy.TOTAL_ORIENTED_CELLULAR_EXTENSION,
        CertificationLiftPolicy.TRANSPORT_CANONICAL_ROOTED_INTERMEDIATES,
        "",
    )
    coverage = TotalStepCoverageCertificate(
        provisional_coverage.guard_digest,
        provisional_coverage.vertical_schema_ids,
        provisional_coverage.horizontal_schema_ids,
        provisional_coverage.structural_equation_ids,
        provisional_coverage.permitted_whiskering,
        provisional_coverage.context_generators,
        provisional_coverage.structural_policy,
        provisional_coverage.certification_lift,
        _sha256(provisional_coverage.canonical_payload),
    )
    induction = FinitePathInductionProof(
        "(U,profile)(source)=(U,profile)(source) for the empty path",
        "if (U,profile)(a)=(U,profile)(b) and one admitted step preserves (U,profile)(b)=(U,profile)(c), then (U,profile)(a)=(U,profile)(c)",
        coverage.coverage_digest,
        True,
    )
    provisional = FixedPresentationInvariantCertificate(
        guard,
        vertical,
        (),
        structural,
        ("identity-whisker",),
        (),
        (),
        coverage,
        realizations,
        induction,
        "the independent (U occurrence bag, label/face-incidence profile) pair is preserved by every arbitrary finite path in frozen G_total",
        SchemaProofScope.ALL_SCHEMA_OCCURRENCES,
        "",
    )
    result = FixedPresentationInvariantCertificate(
        provisional.guard,
        provisional.vertical_proofs,
        provisional.horizontal_schema_ids,
        provisional.structural_proofs,
        provisional.vertical_whiskering,
        provisional.vertical_context_generators,
        provisional.horizontal_whiskering,
        provisional.step_coverage,
        provisional.structural_realizations,
        provisional.path_induction,
        provisional.statement,
        provisional.scope,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("universal frozen-Mtotal invariant failed schema/path replay")
    return result


@dataclass(frozen=True)
class IndependentEndpoint:
    gball: CertifiedGBallObject
    construction_origin: am.ConeOrigin
    construction_macroball_digest: str
    semantic_digest: str
    recognized_ball: pr.RecognizedBall
    carrier_audit: IndependentCarrierAudit
    endpoint_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-independent-certified-endpoint-v1",
            self.gball.object_digest,
            self.construction_origin.value,
            self.construction_macroball_digest,
            self.semantic_digest,
            self.recognized_ball.carrier.digest,
            self.recognized_ball.backend_distribution,
            self.recognized_ball.backend_distribution_version,
            self.recognized_ball.backend_engine_version,
            self.recognized_ball.backend_iso_sig,
            self.carrier_audit.audit_digest,
        )

    def verifies(self) -> bool:
        if (
            type(self.gball) is not CertifiedGBallObject
            or not self.gball.verifies()
            or type(self.construction_origin) is not am.ConeOrigin
            or not _is_digest(self.construction_macroball_digest)
            or not _is_digest(self.semantic_digest)
            or type(self.recognized_ball) is not pr.RecognizedBall
            or type(self.carrier_audit) is not IndependentCarrierAudit
            or not self.carrier_audit.verifies()
            or self.endpoint_digest != _sha256(self.canonical_payload)
        ):
            return False
        sphere = self.gball.semantic_macroball.rebuild().semantic
        construction = am.canonical_macroball(sphere, self.construction_origin)
        state = self.gball.certified_fibre.current
        return (
            self.construction_macroball_digest == construction.canonical_digest()
            and self.semantic_digest == sphere.canonical_digest()
            and self.recognized_ball.carrier == state.carrier
            and self.recognized_ball.verifies_trusted_adapter()
            and self.carrier_audit == _independent_carrier_audit(
                state.oriented_tetrahedra
            )
            and self.carrier_audit.boundary_chain == state.boundary_chain
        )


def _independent_endpoint(macroball: am.Macroball) -> IndependentEndpoint:
    if type(macroball) is not am.Macroball:
        raise TypeError("endpoint certification needs one exact macroball")
    fibre = bf.canonical_fibre_carrier(macroball)
    gball = _certified_gball_object(fibre)
    recognized = pr.recognize_trusted(fibre.carrier)
    audit = _independent_carrier_audit(fibre.current.oriented_tetrahedra)
    provisional = IndependentEndpoint(
        gball,
        macroball.evidence.origin,
        macroball.canonical_digest(),
        macroball.semantic.canonical_digest(),
        recognized,
        audit,
        "",
    )
    result = IndependentEndpoint(
        provisional.gball,
        provisional.construction_origin,
        provisional.construction_macroball_digest,
        provisional.semantic_digest,
        provisional.recognized_ball,
        provisional.carrier_audit,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("independent endpoint certificate failed replay")
    return result


def _k0_macroball() -> am.Macroball:
    sphere = am.SemanticSphere(
        tuple(am.SemanticVertex(index, am.AtomicLabel.zero()) for index in range(4)),
        tuple(am.SemanticFace(index, cycle)
              for index, cycle in enumerate(TETRA_FACE_CYCLES)),
        "work87-K0-all-zero-tetrahedron",
    )
    return am.canonical_macroball(sphere, am.ConeOrigin.DIRECT)


@dataclass(frozen=True)
class K0G0SeparationCertificate:
    invariant: FixedPresentationInvariantCertificate
    source: IndependentEndpoint
    target: IndependentEndpoint
    source_u: tuple[tuple[int, tuple[int, ...]], ...]
    target_u: tuple[tuple[int, tuple[int, ...]], ...]
    common_phi_srepr: str
    source_constant_vertex_counts: tuple[int, int, int]
    target_constant_vertex_counts: tuple[int, int, int]
    source_constant_incidence_counts: tuple[int, int, int]
    target_constant_incidence_counts: tuple[int, int, int]
    no_frozen_total_path: bool
    work88_handoff_only: bool
    classification_verdict_issued: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-K0-G0-universal-separation-v1",
            self.invariant.certificate_digest,
            self.source.endpoint_digest,
            self.target.endpoint_digest,
            self.source_u,
            self.target_u,
            self.common_phi_srepr,
            self.source_constant_vertex_counts,
            self.target_constant_vertex_counts,
            self.source_constant_incidence_counts,
            self.target_constant_incidence_counts,
            self.no_frozen_total_path,
            self.work88_handoff_only,
            self.classification_verdict_issued,
        )

    def verifies(self) -> bool:
        if (
            type(self.invariant) is not FixedPresentationInvariantCertificate
            or not self.invariant.verifies()
            or type(self.source) is not IndependentEndpoint
            or not self.source.verifies()
            or type(self.target) is not IndependentEndpoint
            or not self.target.verifies()
            or type(self.no_frozen_total_path) is not bool
            or self.no_frozen_total_path is not True
            or type(self.work88_handoff_only) is not bool
            or self.work88_handoff_only is not True
            or type(self.classification_verdict_issued) is not bool
            or self.classification_verdict_issued is not False
            or self.certificate_digest != _sha256(self.canonical_payload)
        ):
            return False
        source_sphere = self.source.gball.semantic_macroball.rebuild().semantic
        target_sphere = self.target.gball.semantic_macroball.rebuild().semantic
        source_profile = independent_boundary_profile(source_sphere)
        target_profile = independent_boundary_profile(target_sphere)
        order = (LabelToken.NEG_ONE, LabelToken.ONE, LabelToken.ZERO)
        return (
            self.source.semantic_digest
            == "ca3538022061870ab4198ecfda3ffadc52936a5e48546650aeae68f12fac3568"
            and self.target.semantic_digest
            == "aea9b57210b6e77bb4f662342fa189f76174d3e65725d88e4e9e26c9f7ff8ea1"
            and self.source_u == independent_occurrences(source_sphere) == ()
            and self.target_u == independent_occurrences(target_sphere) == ()
            and self.common_phi_srepr == sp.srepr(sp.Integer(0))
            and sp.srepr(independent_phi(source_sphere)) == self.common_phi_srepr
            and sp.srepr(independent_phi(target_sphere)) == self.common_phi_srepr
            and self.source_constant_vertex_counts
            == tuple(source_profile.count_vertices(token) for token in order)
            == (0, 0, 4)
            and self.target_constant_vertex_counts
            == tuple(target_profile.count_vertices(token) for token in order)
            == (0, 2, 2)
            and self.source_constant_incidence_counts
            == tuple(source_profile.count_incidences(token) for token in order)
            == (0, 0, 12)
            and self.target_constant_incidence_counts
            == tuple(target_profile.count_incidences(token) for token in order)
            == (0, 6, 6)
            and source_profile == self.source.gball.profile
            and target_profile == self.target.gball.profile
            and source_profile != target_profile
        )


@lru_cache(maxsize=1)
def k0_g0_separation() -> K0G0SeparationCertificate:
    invariant = fixed_presentation_invariant()
    source = _independent_endpoint(_k0_macroball())
    target = _independent_endpoint(am.G(()))
    source_profile = source.gball.profile
    target_profile = target.gball.profile
    order = (LabelToken.NEG_ONE, LabelToken.ONE, LabelToken.ZERO)
    provisional = K0G0SeparationCertificate(
        invariant,
        source,
        target,
        source.gball.occurrence_tokens,
        target.gball.occurrence_tokens,
        sp.srepr(sp.Integer(0)),
        tuple(source_profile.count_vertices(token) for token in order),
        tuple(target_profile.count_vertices(token) for token in order),
        tuple(source_profile.count_incidences(token) for token in order),
        tuple(target_profile.count_incidences(token) for token in order),
        True,
        True,
        False,
        "",
    )
    result = K0G0SeparationCertificate(
        provisional.invariant,
        provisional.source,
        provisional.target,
        provisional.source_u,
        provisional.target_u,
        provisional.common_phi_srepr,
        provisional.source_constant_vertex_counts,
        provisional.target_constant_vertex_counts,
        provisional.source_constant_incidence_counts,
        provisional.target_constant_incidence_counts,
        provisional.no_frozen_total_path,
        provisional.work88_handoff_only,
        provisional.classification_verdict_issued,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("independent K0/G0 separation failed universal replay")
    return result


@dataclass(frozen=True, order=True)
class AffineCount:
    constant: int
    slope: int

    def __post_init__(self) -> None:
        if type(self.constant) is not int or type(self.slope) is not int:
            raise TypeError("affine counts have exact integer coefficients")

    def at(self, degree: int) -> int:
        _exact_nonnegative(degree, "affine-count degree")
        return self.constant + self.slope * degree

    def __add__(self, other: "AffineCount") -> "AffineCount":
        if type(other) is not AffineCount:
            return NotImplemented
        return AffineCount(self.constant + other.constant, self.slope + other.slope)

    def __sub__(self, other: "AffineCount") -> "AffineCount":
        if type(other) is not AffineCount:
            return NotImplemented
        return AffineCount(self.constant - other.constant, self.slope - other.slope)


AffineLabelTable = tuple[tuple[LabelToken, AffineCount], ...]
AffineShapeTable = tuple[tuple[str, AffineCount], ...]
SHAPE_NAMES = (
    "vertices", "edges", "faces", "tau-triangles", "carrier-tetrahedra",
)


def _affine_label_table(
    zero: AffineCount,
    one: AffineCount,
    neg_one: AffineCount,
    x0: AffineCount,
) -> AffineLabelTable:
    return (
        (LabelToken.ZERO, zero),
        (LabelToken.ONE, one),
        (LabelToken.NEG_ONE, neg_one),
        (LabelToken.X0, x0),
    )


def _table_linear_combination(
    left: AffineLabelTable,
    right: AffineLabelTable,
    removed: AffineLabelTable,
) -> AffineLabelTable:
    left_map, right_map, removed_map = dict(left), dict(right), dict(removed)
    if set(left_map) != set(LabelToken) or set(right_map) != set(LabelToken) \
            or set(removed_map) != set(LabelToken):
        raise ValueError("affine label tables cover the complete Work-87 alphabet")
    return tuple(
        (token, left_map[token] + right_map[token] - removed_map[token])
        for token in LabelToken
    )


class ConstructorRecipe(str, Enum):
    MONOMIAL_PYRAMID = "am.monomial_semantic_sphere"
    ORIENTED_ZERO_PORT_SUM = "am.semantic_zero_port_sum"
    CANONICAL_CONNECTED_ZERO = "am.G-empty"


def _constructor_ast_digest(function: object) -> str:
    try:
        source = textwrap.dedent(inspect.getsource(function))
        tree = ast.parse(source)
    except (OSError, TypeError, SyntaxError) as exc:
        raise ValueError("constructor source is unavailable for canonical AST binding") from exc
    normalized = ast.dump(tree, annotate_fields=True, include_attributes=False)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class ConstructorSourceBinding:
    module_name: str
    module_source_digest: str
    ast_digests: tuple[tuple[str, str], ...]

    def verifies(self) -> bool:
        if (
            self.module_name != "apoly.arithmetic_macroball"
            or self.module_source_digest
            != FROZEN_ARITHMETIC_MACROBALL_SOURCE_DIGEST
            or self.ast_digests != FROZEN_CONSTRUCTOR_AST_DIGESTS
        ):
            return False
        try:
            source_path = inspect.getsourcefile(am)
            if type(source_path) is not str:
                return False
            with open(source_path, "rb") as stream:
                actual_module_digest = hashlib.sha256(stream.read()).hexdigest()
            actual = tuple(
                (name, _constructor_ast_digest(getattr(am, name)))
                for name, _ in FROZEN_CONSTRUCTOR_AST_DIGESTS
            )
        except (AttributeError, OSError, TypeError, ValueError):
            return False
        return (
            actual_module_digest == self.module_source_digest
            and actual == self.ast_digests
        )


@dataclass(frozen=True)
class AffineLabelInduction:
    base_counts: tuple[tuple[LabelToken, int], ...]
    step_deltas: tuple[tuple[LabelToken, int], ...]

    def verifies(self, formulas: AffineLabelTable) -> bool:
        return (
            self.base_counts
            == tuple((token, formula.at(0)) for token, formula in formulas)
            and self.step_deltas
            == tuple((token, formula.at(1) - formula.at(0))
                     for token, formula in formulas)
            and tuple(token for token, _ in self.base_counts) == tuple(LabelToken)
            and tuple(token for token, _ in self.step_deltas) == tuple(LabelToken)
        )


@dataclass(frozen=True)
class AffineShapeInduction:
    base_counts: tuple[tuple[str, int], ...]
    step_deltas: tuple[tuple[str, int], ...]

    def verifies(self, formulas: AffineShapeTable) -> bool:
        return (
            self.base_counts
            == tuple((name, formula.at(0)) for name, formula in formulas)
            and self.step_deltas
            == tuple((name, formula.at(1) - formula.at(0))
                     for name, formula in formulas)
            and tuple(name for name, _ in self.base_counts) == SHAPE_NAMES
            and tuple(name for name, _ in self.step_deltas) == SHAPE_NAMES
        )


@dataclass(frozen=True)
class MonomialSphereBlueprint:
    recipe: ConstructorRecipe
    sign: int
    base_cycle_length: AffineCount
    apex_count: int
    base_face_count: int
    side_faces_per_base_vertex: int
    base_vertex_face_incidence: int
    fixed_one_base_vertices: int
    fixed_neg_one_base_vertices: int
    atom_base_vertices: AffineCount

    def vertex_counts(self) -> AffineLabelTable:
        return _affine_label_table(
            AffineCount(self.apex_count, 0),
            AffineCount(self.fixed_one_base_vertices, 0),
            AffineCount(self.fixed_neg_one_base_vertices, 0),
            self.atom_base_vertices,
        )

    def incidence_counts(self) -> AffineLabelTable:
        return _affine_label_table(
            self.base_cycle_length,
            AffineCount(
                self.fixed_one_base_vertices * self.base_vertex_face_incidence, 0
            ),
            AffineCount(
                self.fixed_neg_one_base_vertices * self.base_vertex_face_incidence, 0
            ),
            AffineCount(
                self.atom_base_vertices.constant * self.base_vertex_face_incidence,
                self.atom_base_vertices.slope * self.base_vertex_face_incidence,
            ),
        )

    def shape(self) -> AffineShapeTable:
        base = self.base_cycle_length
        faces = AffineCount(self.base_face_count, 0) + AffineCount(
            base.constant * self.side_faces_per_base_vertex,
            base.slope * self.side_faces_per_base_vertex,
        )
        vertices = AffineCount(self.apex_count, 0) + base
        edges = AffineCount(2 * base.constant, 2 * base.slope)
        tau = AffineCount(4 * base.constant, 4 * base.slope)
        return (
            ("vertices", vertices),
            ("edges", edges),
            ("faces", faces),
            ("tau-triangles", tau),
            ("carrier-tetrahedra", tau),
        )

    def verifies_instance(self, degree: int) -> bool:
        _exact_nonnegative(degree, "monomial-blueprint degree")
        atoms = (0,) * degree
        try:
            sphere = am.monomial_semantic_sphere(atoms, self.sign)
            macroball = am.canonical_macroball(sphere, am.ConeOrigin.OCCURRENCE_SECTION)
            profile = independent_boundary_profile(sphere)
            backend_shape = am.degree_n_shape(degree)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        base = self.base_cycle_length.at(degree)
        base_face = sphere.face_map.get(0)
        incidences = Counter(
            vertex for face in sphere.faces for vertex in face.cycle
        )
        expected_vertices = dict(self.vertex_counts())
        expected_incidences = dict(self.incidence_counts())
        expected_shape = tuple(dict(self.shape())[name].at(degree)
                               for name in SHAPE_NAMES)
        actual_shape = (
            profile.vertices,
            profile.edges,
            profile.faces,
            len(am.tau(sphere).triangles),
            len(macroball.carrier.tetrahedra),
        )
        return (
            base_face is not None
            and len(base_face.cycle) == base
            and len(sphere.faces) == 1 + base
            and all(len(face.cycle) == 3 and 0 in face.cycle
                    for face in sphere.faces if face.identifier != 0)
            and incidences[0] == base
            and all(incidences[vertex] == self.base_vertex_face_incidence
                    for vertex in base_face.cycle)
            and all(profile.count_vertices(token) == formula.at(degree)
                    for token, formula in expected_vertices.items())
            and all(profile.count_incidences(token) == formula.at(degree)
                    for token, formula in expected_incidences.items())
            and expected_shape == actual_shape
            and (
                backend_shape.vertices,
                backend_shape.edges,
                backend_shape.faces,
                backend_shape.tau_triangles,
                backend_shape.carrier_tetrahedra,
            ) == expected_shape
        )

    def verifies(self) -> bool:
        expected_fixed = (4, 0) if self.sign == 1 else (3, 1)
        return (
            self.recipe is ConstructorRecipe.MONOMIAL_PYRAMID
            and type(self.sign) is int
            and self.sign in (-1, 1)
            and self.base_cycle_length == AffineCount(4, 1)
            and self.apex_count == 1
            and self.base_face_count == 1
            and self.side_faces_per_base_vertex == 1
            and self.base_vertex_face_incidence == 3
            and (self.fixed_one_base_vertices,
                 self.fixed_neg_one_base_vertices) == expected_fixed
            and self.atom_base_vertices == AffineCount(0, 1)
            # These are backend-binding controls.  The all-n statement itself
            # is the exact affine recurrence encoded by the fields above, and
            # arbitrary n is replayed by ``verifies_instance``/``instantiate``.
            and self.verifies_instance(0)
            and self.verifies_instance(1)
        )


@dataclass(frozen=True)
class ZeroPortGluingBlueprint:
    recipe: ConstructorRecipe
    port_vertex_labels: tuple[LabelToken, LabelToken, LabelToken]
    identified_vertices: AffineLabelTable
    removed_face_incidences: AffineLabelTable
    shape_removal: AffineShapeTable

    def verifies_instance(
        self,
        degree: int,
        positive: MonomialSphereBlueprint,
        negative: MonomialSphereBlueprint,
    ) -> bool:
        _exact_nonnegative(degree, "zero-port-blueprint degree")
        atoms = (0,) * degree
        try:
            left = am.monomial_semantic_sphere(atoms, positive.sign)
            right = am.monomial_semantic_sphere(atoms, negative.sign)
            glued = am.semantic_zero_port_sum(left, right)
            section = am.G((
                am.SignedOccurrence(positive.sign, atoms),
                am.SignedOccurrence(negative.sign, atoms),
            ))
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        left_profile = independent_boundary_profile(left)
        right_profile = independent_boundary_profile(right)
        glued_profile = independent_boundary_profile(glued)
        section_profile = independent_boundary_profile(section)
        removed_v = dict(self.identified_vertices)
        removed_i = dict(self.removed_face_incidences)
        actual_v = {
            token: left_profile.count_vertices(token)
            + right_profile.count_vertices(token)
            - glued_profile.count_vertices(token)
            for token in LabelToken
        }
        actual_i = {
            token: left_profile.count_incidences(token)
            + right_profile.count_incidences(token)
            - glued_profile.count_incidences(token)
            for token in LabelToken
        }
        left_shape = (
            left_profile.vertices, left_profile.edges, left_profile.faces,
            len(am.tau(left).triangles), len(am.canonical_macroball(left).carrier.tetrahedra),
        )
        right_shape = (
            right_profile.vertices, right_profile.edges, right_profile.faces,
            len(am.tau(right).triangles), len(am.canonical_macroball(right).carrier.tetrahedra),
        )
        glued_shape = (
            glued_profile.vertices, glued_profile.edges, glued_profile.faces,
            len(am.tau(glued).triangles),
            len(am.canonical_macroball(glued).carrier.tetrahedra),
        )
        actual_shape_removal = tuple(
            left_shape[index] + right_shape[index] - glued_shape[index]
            for index in range(len(SHAPE_NAMES))
        )
        return (
            am.zero_ports(left)
            and am.zero_ports(right)
            and glued.canonical_digest() == section.semantic.canonical_digest()
            and glued_profile == section_profile
            and all(actual_v[token] == removed_v[token].at(degree)
                    for token in LabelToken)
            and all(actual_i[token] == removed_i[token].at(degree)
                    for token in LabelToken)
            and actual_shape_removal
            == tuple(dict(self.shape_removal)[name].at(degree)
                     for name in SHAPE_NAMES)
        )

    def verifies(
        self,
        positive: MonomialSphereBlueprint,
        negative: MonomialSphereBlueprint,
    ) -> bool:
        return (
            self.recipe is ConstructorRecipe.ORIENTED_ZERO_PORT_SUM
            and self.port_vertex_labels
            == (LabelToken.ZERO, LabelToken.ONE, LabelToken.ONE)
            and self.identified_vertices == _affine_label_table(
                AffineCount(1, 0), AffineCount(2, 0),
                AffineCount(0, 0), AffineCount(0, 0),
            )
            and self.removed_face_incidences == _affine_label_table(
                AffineCount(2, 0), AffineCount(4, 0),
                AffineCount(0, 0), AffineCount(0, 0),
            )
            and self.shape_removal == (
                ("vertices", AffineCount(3, 0)),
                ("edges", AffineCount(3, 0)),
                ("faces", AffineCount(2, 0)),
                ("tau-triangles", AffineCount(6, 0)),
                ("carrier-tetrahedra", AffineCount(6, 0)),
            )
            and positive.verifies()
            and negative.verifies()
            and self.verifies_instance(0, positive, negative)
            and self.verifies_instance(1, positive, negative)
        )


@dataclass(frozen=True)
class CanonicalZeroBlueprint:
    recipe: ConstructorRecipe
    vertex_counts: AffineLabelTable
    incidence_counts: AffineLabelTable
    shape: AffineShapeTable

    def verifies(self) -> bool:
        try:
            macroball = am.G(())
            profile = independent_boundary_profile(macroball)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        return (
            self.recipe is ConstructorRecipe.CANONICAL_CONNECTED_ZERO
            and self.vertex_counts == _affine_label_table(
                AffineCount(2, 0), AffineCount(2, 0),
                AffineCount(0, 0), AffineCount(0, 0),
            )
            and self.incidence_counts == _affine_label_table(
                AffineCount(6, 0), AffineCount(6, 0),
                AffineCount(0, 0), AffineCount(0, 0),
            )
            and self.shape == (
                ("vertices", AffineCount(4, 0)),
                ("edges", AffineCount(6, 0)),
                ("faces", AffineCount(4, 0)),
                ("tau-triangles", AffineCount(12, 0)),
                ("carrier-tetrahedra", AffineCount(12, 0)),
            )
            and all(profile.count_vertices(token) == formula.constant
                    for token, formula in self.vertex_counts)
            and all(profile.count_incidences(token) == formula.constant
                    for token, formula in self.incidence_counts)
            and (
                profile.vertices, profile.edges, profile.faces,
                len(am.tau(macroball.semantic).triangles),
                len(macroball.carrier.tetrahedra),
            ) == tuple(dict(self.shape)[name].constant for name in SHAPE_NAMES)
            and independent_occurrences(macroball) == ()
            and independent_phi(macroball) == 0
        )


@dataclass(frozen=True)
class AffineConstructorInductionCertificate:
    positive_vertices: AffineLabelInduction
    negative_vertices: AffineLabelInduction
    positive_incidences: AffineLabelInduction
    negative_incidences: AffineLabelInduction
    constituent_shape: AffineShapeInduction
    source_vertices: AffineLabelInduction
    source_incidences: AffineLabelInduction
    source_shape: AffineShapeInduction
    natural_index_detector: LabelToken
    natural_index_slope: int
    cancellation_coefficients: tuple[int, int]

    def verifies(self, recurrence: "CancellationConstructorRecurrence") -> bool:
        source_vertices = recurrence.source_vertex_counts()
        return (
            self.positive_vertices.verifies(recurrence.positive.vertex_counts())
            and self.negative_vertices.verifies(recurrence.negative.vertex_counts())
            and self.positive_incidences.verifies(
                recurrence.positive.incidence_counts()
            )
            and self.negative_incidences.verifies(
                recurrence.negative.incidence_counts()
            )
            and self.constituent_shape.verifies(recurrence.positive.shape())
            and recurrence.positive.shape() == recurrence.negative.shape()
            and self.source_vertices.verifies(source_vertices)
            and self.source_incidences.verifies(
                recurrence.source_incidence_counts()
            )
            and self.source_shape.verifies(recurrence.source_shape())
            and all(formula.slope == 0
                    for _, formula in recurrence.gluing.identified_vertices)
            and all(formula.slope == 0
                    for _, formula in recurrence.gluing.removed_face_incidences)
            and all(formula.slope == 0
                    for _, formula in recurrence.gluing.shape_removal)
            and all(formula.slope == 0
                    for _, formula in recurrence.zero_target.vertex_counts)
            and all(formula.slope == 0
                    for _, formula in recurrence.zero_target.incidence_counts)
            and all(formula.slope == 0
                    for _, formula in recurrence.zero_target.shape)
            and self.natural_index_detector is LabelToken.X0
            and type(self.natural_index_slope) is int
            and self.natural_index_slope
            == dict(source_vertices)[self.natural_index_detector].slope
            == 2
            and self.cancellation_coefficients == (1, -1)
            and recurrence.occurrence_signs == self.cancellation_coefficients
        )


@dataclass(frozen=True)
class CancellationConstructorRecurrence:
    source_binding: ConstructorSourceBinding
    positive: MonomialSphereBlueprint
    negative: MonomialSphereBlueprint
    gluing: ZeroPortGluingBlueprint
    zero_target: CanonicalZeroBlueprint
    occurrence_signs: tuple[int, int]
    repeated_atom_code: int
    source_vertex_delta: AffineLabelTable
    source_incidence_delta: AffineLabelTable
    source_shape_delta: AffineShapeTable
    affine_induction: AffineConstructorInductionCertificate

    def source_vertex_counts(self) -> AffineLabelTable:
        return _table_linear_combination(
            self.positive.vertex_counts(),
            self.negative.vertex_counts(),
            self.gluing.identified_vertices,
        )

    def source_incidence_counts(self) -> AffineLabelTable:
        return _table_linear_combination(
            self.positive.incidence_counts(),
            self.negative.incidence_counts(),
            self.gluing.removed_face_incidences,
        )

    def source_shape(self) -> AffineShapeTable:
        positive = dict(self.positive.shape())
        negative = dict(self.negative.shape())
        removal = dict(self.gluing.shape_removal)
        return tuple((name, positive[name] + negative[name] - removal[name])
                     for name in SHAPE_NAMES)

    def occurrence_bag(self, degree: int) -> tuple[am.SignedOccurrence, ...]:
        _exact_nonnegative(degree, "cancellation-recurrence degree")
        atoms = (self.repeated_atom_code,) * degree
        return tuple(sorted(
            am.SignedOccurrence(sign, atoms) for sign in self.occurrence_signs
        ))

    def verifies_instance(self, degree: int) -> bool:
        _exact_nonnegative(degree, "cancellation-recurrence degree")
        if not self.positive.verifies_instance(degree) \
                or not self.negative.verifies_instance(degree):
            return False
        atoms = (self.repeated_atom_code,) * degree
        try:
            occurrences = tuple(
                am.SignedOccurrence(sign, atoms) for sign in self.occurrence_signs
            )
            bag = am.raw_occurrence_bag(occurrences)
            source = am.G(occurrences)
            profile = independent_boundary_profile(source)
        except (TypeError, ValueError, AssertionError, AttributeError):
            return False
        expected_v = dict(self.source_vertex_counts())
        expected_i = dict(self.source_incidence_counts())
        return (
            bag.occurrences == self.occurrence_bag(degree)
            and independent_occurrences(source)
            == tuple((sign, atoms) for sign in sorted(self.occurrence_signs))
            and sp.expand(sum(row.polynomial() for row in bag.occurrences)) == 0
            and independent_phi(source) == 0
            and all(profile.count_vertices(token) == formula.at(degree)
                    for token, formula in expected_v.items())
            and all(profile.count_incidences(token) == formula.at(degree)
                    for token, formula in expected_i.items())
            and (
                profile.vertices, profile.edges, profile.faces,
                len(am.tau(source.semantic).triangles),
                len(source.carrier.tetrahedra),
            ) == tuple(dict(self.source_shape())[name].at(degree)
                       for name in SHAPE_NAMES)
        )

    def verifies(self) -> bool:
        source_v = self.source_vertex_counts()
        source_i = self.source_incidence_counts()
        source_shape = self.source_shape()
        derived_vertex_delta = tuple(
            (token, AffineCount(0, formula.slope)) for token, formula in source_v
        )
        derived_incidence_delta = tuple(
            (token, AffineCount(0, formula.slope)) for token, formula in source_i
        )
        derived_shape_delta = tuple(
            (name, AffineCount(0, formula.slope)) for name, formula in source_shape
        )
        return (
            self.source_binding.verifies()
            and self.positive.sign == 1
            and self.negative.sign == -1
            and self.gluing.verifies(self.positive, self.negative)
            and self.zero_target.verifies()
            and self.occurrence_signs == (1, -1)
            and self.repeated_atom_code == 0
            and self.source_vertex_delta == derived_vertex_delta
            and self.source_incidence_delta == derived_incidence_delta
            and self.source_shape_delta == derived_shape_delta
            and self.affine_induction.verifies(self)
            and dict(source_v)[LabelToken.X0] == AffineCount(0, 2)
            and dict(source_v)[LabelToken.NEG_ONE] == AffineCount(1, 0)
            and dict(source_v)[LabelToken.ONE] == AffineCount(5, 0)
            and dict(source_i)[LabelToken.X0] == AffineCount(0, 6)
            and self.verifies_instance(0)
            and self.verifies_instance(1)
        )

    def separates_degrees(self, left: int, right: int) -> bool:
        _exact_nonnegative(left, "left recurrence degree")
        _exact_nonnegative(right, "right recurrence degree")
        slope = dict(self.source_vertex_counts())[LabelToken.X0].slope
        return left != right and slope != 0 and slope * left != slope * right

    def separates_target(self, degree: int) -> bool:
        _exact_nonnegative(degree, "recurrence target degree")
        source = dict(self.source_vertex_counts())
        target = dict(self.zero_target.vertex_counts)
        return (
            source[LabelToken.NEG_ONE].at(degree)
            != target[LabelToken.NEG_ONE].at(degree)
            or source[LabelToken.ONE].at(degree)
            != target[LabelToken.ONE].at(degree)
        )


@dataclass(frozen=True)
class ParametricCancellationMember:
    degree: int
    source: IndependentEndpoint
    target: IndependentEndpoint
    source_shape: tuple[int, int, int, int, int]
    target_shape: tuple[int, int, int, int, int]
    source_u: tuple[tuple[int, tuple[int, ...]], ...]
    target_u: tuple[tuple[int, tuple[int, ...]], ...]
    common_phi_srepr: str
    member_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-parametric-cancellation-member-v1",
            self.degree,
            self.source.endpoint_digest,
            self.target.endpoint_digest,
            self.source_shape,
            self.target_shape,
            self.source_u,
            self.target_u,
            self.common_phi_srepr,
        )

    def verifies(self, theorem: "ParametricCancellationCertificate") -> bool:
        if (
            type(theorem) is not ParametricCancellationCertificate
            or not theorem.verifies()
            or type(self.degree) is not int
            or self.degree < 0
            or type(self.source) is not IndependentEndpoint
            or not self.source.verifies()
            or type(self.target) is not IndependentEndpoint
            or not self.target.verifies()
            or self.member_digest != _sha256(self.canonical_payload)
        ):
            return False
        source_sphere = self.source.gball.semantic_macroball.rebuild().semantic
        target_sphere = self.target.gball.semantic_macroball.rebuild().semantic
        source_profile = independent_boundary_profile(source_sphere)
        target_profile = independent_boundary_profile(target_sphere)
        degree = self.degree
        expected_u = ((-1, (0,) * degree), (1, (0,) * degree))
        source_expected_vertices = dict(theorem.source_vertex_counts)
        source_expected_incidences = dict(theorem.source_incidence_counts)
        target_expected_vertices = dict(theorem.target_vertex_counts)
        target_expected_incidences = dict(theorem.target_incidence_counts)
        return (
            self.source_u == independent_occurrences(source_sphere) == expected_u
            and self.target_u == independent_occurrences(target_sphere) == ()
            and self.common_phi_srepr == sp.srepr(sp.Integer(0))
            and sp.srepr(independent_phi(source_sphere)) == self.common_phi_srepr
            and sp.srepr(independent_phi(target_sphere)) == self.common_phi_srepr
            and all(source_profile.count_vertices(token) == formula.at(degree)
                    for token, formula in source_expected_vertices.items())
            and all(source_profile.count_incidences(token) == formula.at(degree)
                    for token, formula in source_expected_incidences.items())
            and all(target_profile.count_vertices(token) == formula.at(degree)
                    for token, formula in target_expected_vertices.items())
            and all(target_profile.count_incidences(token) == formula.at(degree)
                    for token, formula in target_expected_incidences.items())
            and self.source_shape == tuple(
                dict(theorem.source_shape)[name].at(degree)
                for name in ("vertices", "edges", "faces", "tau-triangles", "carrier-tetrahedra")
            )
            and self.target_shape == tuple(
                dict(theorem.target_shape)[name].at(degree)
                for name in ("vertices", "edges", "faces", "tau-triangles", "carrier-tetrahedra")
            )
            and self.source_shape == (
                source_profile.vertices,
                source_profile.edges,
                source_profile.faces,
                len(am.tau(source_sphere).triangles),
                len(self.source.gball.certified_fibre.current.oriented_tetrahedra),
            )
            and self.target_shape == (
                target_profile.vertices,
                target_profile.edges,
                target_profile.faces,
                len(am.tau(target_sphere).triangles),
                len(self.target.gball.certified_fibre.current.oriented_tetrahedra),
            )
            and self.source.gball.profile != self.target.gball.profile
        )


@dataclass(frozen=True)
class ParametricCancellationCertificate:
    invariant: FixedPresentationInvariantCertificate
    constructor_recurrence: CancellationConstructorRecurrence
    positive_vertex_counts: AffineLabelTable
    negative_vertex_counts: AffineLabelTable
    glued_vertex_removal: AffineLabelTable
    source_vertex_counts: AffineLabelTable
    target_vertex_counts: AffineLabelTable
    positive_incidence_counts: AffineLabelTable
    negative_incidence_counts: AffineLabelTable
    glued_incidence_removal: AffineLabelTable
    source_incidence_counts: AffineLabelTable
    target_incidence_counts: AffineLabelTable
    constituent_shape: AffineShapeTable
    glued_shape_removal: AffineShapeTable
    source_shape: AffineShapeTable
    target_shape: AffineShapeTable
    syntactic_phi_terms: tuple[str, str, str]
    induction_base_degree: int
    induction_step: str
    universal_compiler: bool
    pairwise_profile_separation: str
    infinite_zero_phi_components: bool
    work88_handoff_only: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-parametric-cancellation-all-n-v1",
            self.invariant.certificate_digest,
            self.constructor_recurrence,
            self.positive_vertex_counts,
            self.negative_vertex_counts,
            self.glued_vertex_removal,
            self.source_vertex_counts,
            self.target_vertex_counts,
            self.positive_incidence_counts,
            self.negative_incidence_counts,
            self.glued_incidence_removal,
            self.source_incidence_counts,
            self.target_incidence_counts,
            self.constituent_shape,
            self.glued_shape_removal,
            self.source_shape,
            self.target_shape,
            self.syntactic_phi_terms,
            self.induction_base_degree,
            self.induction_step,
            self.universal_compiler,
            self.pairwise_profile_separation,
            self.infinite_zero_phi_components,
            self.work88_handoff_only,
        )

    @lru_cache(maxsize=None)
    def verifies(self) -> bool:
        if (
            type(self.invariant) is not FixedPresentationInvariantCertificate
            or not self.invariant.verifies()
            or type(self.constructor_recurrence)
            is not CancellationConstructorRecurrence
            or not self.constructor_recurrence.verifies()
            or self.certificate_digest != _sha256(self.canonical_payload)
        ):
            return False
        recurrence = self.constructor_recurrence
        positive_v = recurrence.positive.vertex_counts()
        negative_v = recurrence.negative.vertex_counts()
        remove_v = recurrence.gluing.identified_vertices
        positive_i = recurrence.positive.incidence_counts()
        negative_i = recurrence.negative.incidence_counts()
        remove_i = recurrence.gluing.removed_face_incidences
        source_v = recurrence.source_vertex_counts()
        target_v = recurrence.zero_target.vertex_counts
        source_i = recurrence.source_incidence_counts()
        target_i = recurrence.zero_target.incidence_counts
        constituent_shape = recurrence.positive.shape()
        removal_shape = recurrence.gluing.shape_removal
        source_shape = recurrence.source_shape()
        target_shape = recurrence.zero_target.shape
        return (
            self.positive_vertex_counts == positive_v
            and self.negative_vertex_counts == negative_v
            and self.glued_vertex_removal == remove_v
            and self.source_vertex_counts == source_v
            and self.target_vertex_counts == target_v
            and _table_linear_combination(positive_v, negative_v, remove_v) == source_v
            and self.positive_incidence_counts == positive_i
            and self.negative_incidence_counts == negative_i
            and self.glued_incidence_removal == remove_i
            and self.source_incidence_counts == source_i
            and self.target_incidence_counts == target_i
            and _table_linear_combination(positive_i, negative_i, remove_i) == source_i
            and self.constituent_shape == constituent_shape
            and self.glued_shape_removal == removal_shape
            and self.source_shape == source_shape
            and self.target_shape == target_shape
            and self.syntactic_phi_terms
            == ("+x0^n", "-x0^n", "+x0^n + (-x0^n) = 0 in Z[x0]")
            and type(self.induction_base_degree) is int
            and self.induction_base_degree == 0
            and self.induction_step
            == "n->n+1 adds two x0 vertices, six x0 face incidences, two faces, four edges, and eight tau/cone tetrahedra"
            and type(self.universal_compiler) is bool
            and self.universal_compiler is True
            and self.pairwise_profile_separation
            == "for n!=m the x0 vertex counts 2n and 2m differ; every source also differs from G(empty) by neg-one/one counts"
            and type(self.infinite_zero_phi_components) is bool
            and self.infinite_zero_phi_components is True
            and recurrence.separates_target(0)
            and recurrence.separates_degrees(0, 1)
            and type(self.work88_handoff_only) is bool
            and self.work88_handoff_only is True
        )

    def instantiate(self, degree: int) -> ParametricCancellationMember:
        _exact_nonnegative(degree, "cancellation-family degree")
        if not self.verifies():
            raise ValueError("all-n instantiation needs the verified affine theorem")
        if not self.constructor_recurrence.verifies_instance(degree):
            raise AssertionError("typed constructor recurrence rejected this degree")
        atoms = (0,) * degree
        source_macroball = am.G((
            am.SignedOccurrence(1, atoms),
            am.SignedOccurrence(-1, atoms),
        ))
        source = _independent_endpoint(source_macroball)
        target = _independent_endpoint(am.G(()))
        names = ("vertices", "edges", "faces", "tau-triangles", "carrier-tetrahedra")
        provisional = ParametricCancellationMember(
            degree,
            source,
            target,
            tuple(dict(self.source_shape)[name].at(degree) for name in names),
            tuple(dict(self.target_shape)[name].at(degree) for name in names),
            source.gball.occurrence_tokens,
            target.gball.occurrence_tokens,
            sp.srepr(sp.Integer(0)),
            "",
        )
        result = ParametricCancellationMember(
            provisional.degree,
            provisional.source,
            provisional.target,
            provisional.source_shape,
            provisional.target_shape,
            provisional.source_u,
            provisional.target_u,
            provisional.common_phi_srepr,
            _sha256(provisional.canonical_payload),
        )
        if not result.verifies(self):
            raise AssertionError("all-n compiler emitted an invalid family member")
        return result

    def profiles_distinct(self, left_degree: int, right_degree: int) -> bool:
        _exact_nonnegative(left_degree, "left family degree")
        _exact_nonnegative(right_degree, "right family degree")
        if left_degree == right_degree:
            return False
        return self.constructor_recurrence.separates_degrees(
            left_degree, right_degree
        )


@lru_cache(maxsize=1)
def parametric_cancellation_certificate() -> ParametricCancellationCertificate:
    invariant = fixed_presentation_invariant()
    positive = MonomialSphereBlueprint(
        ConstructorRecipe.MONOMIAL_PYRAMID,
        1,
        AffineCount(4, 1),
        1,
        1,
        1,
        3,
        4,
        0,
        AffineCount(0, 1),
    )
    negative = MonomialSphereBlueprint(
        ConstructorRecipe.MONOMIAL_PYRAMID,
        -1,
        AffineCount(4, 1),
        1,
        1,
        1,
        3,
        3,
        1,
        AffineCount(0, 1),
    )
    removal_v = _affine_label_table(
        AffineCount(1, 0), AffineCount(2, 0),
        AffineCount(0, 0), AffineCount(0, 0),
    )
    removal_i = _affine_label_table(
        AffineCount(2, 0), AffineCount(4, 0),
        AffineCount(0, 0), AffineCount(0, 0),
    )
    removal_shape: AffineShapeTable = (
        ("vertices", AffineCount(3, 0)),
        ("edges", AffineCount(3, 0)),
        ("faces", AffineCount(2, 0)),
        ("tau-triangles", AffineCount(6, 0)),
        ("carrier-tetrahedra", AffineCount(6, 0)),
    )
    gluing = ZeroPortGluingBlueprint(
        ConstructorRecipe.ORIENTED_ZERO_PORT_SUM,
        (LabelToken.ZERO, LabelToken.ONE, LabelToken.ONE),
        removal_v,
        removal_i,
        removal_shape,
    )
    zero_target = CanonicalZeroBlueprint(
        ConstructorRecipe.CANONICAL_CONNECTED_ZERO,
        _affine_label_table(
            AffineCount(2, 0), AffineCount(2, 0),
            AffineCount(0, 0), AffineCount(0, 0),
        ),
        _affine_label_table(
            AffineCount(6, 0), AffineCount(6, 0),
            AffineCount(0, 0), AffineCount(0, 0),
        ),
        (
            ("vertices", AffineCount(4, 0)),
            ("edges", AffineCount(6, 0)),
            ("faces", AffineCount(4, 0)),
            ("tau-triangles", AffineCount(12, 0)),
            ("carrier-tetrahedra", AffineCount(12, 0)),
        ),
    )
    positive_v = positive.vertex_counts()
    negative_v = negative.vertex_counts()
    positive_i = positive.incidence_counts()
    negative_i = negative.incidence_counts()
    source_v = _table_linear_combination(positive_v, negative_v, removal_v)
    source_i = _table_linear_combination(positive_i, negative_i, removal_i)
    constituent_shape = positive.shape()
    source_shape = tuple(
        (name, dict(positive.shape())[name] + dict(negative.shape())[name]
         - dict(removal_shape)[name])
        for name in SHAPE_NAMES
    )

    def label_induction(table: AffineLabelTable) -> AffineLabelInduction:
        return AffineLabelInduction(
            tuple((token, formula.constant) for token, formula in table),
            tuple((token, formula.slope) for token, formula in table),
        )

    def shape_induction(table: AffineShapeTable) -> AffineShapeInduction:
        return AffineShapeInduction(
            tuple((name, formula.constant) for name, formula in table),
            tuple((name, formula.slope) for name, formula in table),
        )

    affine_induction = AffineConstructorInductionCertificate(
        label_induction(positive_v),
        label_induction(negative_v),
        label_induction(positive_i),
        label_induction(negative_i),
        shape_induction(constituent_shape),
        label_induction(source_v),
        label_induction(source_i),
        shape_induction(source_shape),
        LabelToken.X0,
        2,
        (1, -1),
    )
    recurrence = CancellationConstructorRecurrence(
        ConstructorSourceBinding(
            "apoly.arithmetic_macroball",
            FROZEN_ARITHMETIC_MACROBALL_SOURCE_DIGEST,
            FROZEN_CONSTRUCTOR_AST_DIGESTS,
        ),
        positive,
        negative,
        gluing,
        zero_target,
        (1, -1),
        0,
        _affine_label_table(
            AffineCount(0, 0), AffineCount(0, 0),
            AffineCount(0, 0), AffineCount(0, 2),
        ),
        _affine_label_table(
            AffineCount(0, 2), AffineCount(0, 0),
            AffineCount(0, 0), AffineCount(0, 6),
        ),
        (
            ("vertices", AffineCount(0, 2)),
            ("edges", AffineCount(0, 4)),
            ("faces", AffineCount(0, 2)),
            ("tau-triangles", AffineCount(0, 8)),
            ("carrier-tetrahedra", AffineCount(0, 8)),
        ),
        affine_induction,
    )
    target_v = zero_target.vertex_counts
    target_i = zero_target.incidence_counts
    target_shape = zero_target.shape
    provisional = ParametricCancellationCertificate(
        invariant,
        recurrence,
        positive_v,
        negative_v,
        removal_v,
        source_v,
        target_v,
        positive_i,
        negative_i,
        removal_i,
        source_i,
        target_i,
        constituent_shape,
        removal_shape,
        source_shape,
        target_shape,
        ("+x0^n", "-x0^n", "+x0^n + (-x0^n) = 0 in Z[x0]"),
        0,
        "n->n+1 adds two x0 vertices, six x0 face incidences, two faces, four edges, and eight tau/cone tetrahedra",
        True,
        "for n!=m the x0 vertex counts 2n and 2m differ; every source also differs from G(empty) by neg-one/one counts",
        True,
        True,
        "",
    )
    result = ParametricCancellationCertificate(
        provisional.invariant,
        provisional.constructor_recurrence,
        provisional.positive_vertex_counts,
        provisional.negative_vertex_counts,
        provisional.glued_vertex_removal,
        provisional.source_vertex_counts,
        provisional.target_vertex_counts,
        provisional.positive_incidence_counts,
        provisional.negative_incidence_counts,
        provisional.glued_incidence_removal,
        provisional.source_incidence_counts,
        provisional.target_incidence_counts,
        provisional.constituent_shape,
        provisional.glued_shape_removal,
        provisional.source_shape,
        provisional.target_shape,
        provisional.syntactic_phi_terms,
        provisional.induction_base_degree,
        provisional.induction_step,
        provisional.universal_compiler,
        provisional.pairwise_profile_separation,
        provisional.infinite_zero_phi_components,
        provisional.work88_handoff_only,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("genuine all-n cancellation theorem failed affine replay")
    return result


# ---------------------------------------------------------------------------
# Final Work-83 gap recomputation under the frozen Work-85 presentation
# ---------------------------------------------------------------------------


class GapLayer(str, Enum):
    FINAL_HORIZONTAL = "final-Mh-empty"
    ALGEBRAIC_SEED = "work83-algebraic-seed"
    ALL_EXACT = "work83-all-exact-ceiling"


@dataclass(frozen=True)
class GapSignature:
    free_rank: int
    torsion_invariant_factors: tuple[int, ...]
    column_rank: int
    determinantal_divisors: tuple[int, ...]

    def verifies(self, ambient_rank: int, columns: tuple[tuple[int, ...], ...]) -> bool:
        try:
            expected = _integer_quotient_signature(ambient_rank, columns)
        except (TypeError, ValueError):
            return False
        return self == expected


def _integer_quotient_signature(
    ambient_rank: int,
    columns: tuple[tuple[int, ...], ...],
) -> GapSignature:
    """Compute ``Z^r / <columns>`` via gcds of all exact minors."""

    if type(ambient_rank) is not int or ambient_rank < 0:
        raise TypeError("integer quotient needs one exact ambient rank")
    if (
        type(columns) is not tuple
        or any(type(column) is not tuple or len(column) != ambient_rank
               or any(type(value) is not int for value in column)
               for column in columns)
    ):
        raise TypeError("integer quotient columns have one exact common basis")
    matrix = sp.Matrix(ambient_rank, len(columns), lambda row, col: columns[col][row])
    rank = int(matrix.rank())
    divisors: list[int] = []
    for size in range(1, rank + 1):
        minors = (
            abs(int(matrix.extract(rows, cols).det()))
            for rows in itertools.combinations(range(ambient_rank), size)
            for cols in itertools.combinations(range(len(columns)), size)
        )
        divisor = 0
        for value in minors:
            divisor = math.gcd(divisor, value)
        if divisor <= 0:
            raise ValueError("nonzero-rank lattice has a zero determinantal divisor")
        divisors.append(divisor)
    previous = 1
    invariant_factors: list[int] = []
    for divisor in divisors:
        if divisor % previous:
            raise ValueError("determinantal divisors do not form a divisibility chain")
        factor = divisor // previous
        if factor > 1:
            invariant_factors.append(factor)
        previous = divisor
    return GapSignature(
        ambient_rank - rank,
        tuple(invariant_factors),
        rank,
        tuple(divisors),
    )


def _work83_kernel_basis() -> tuple[tuple[int, int, int, int], ...]:
    return (
        (1, -1, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
    )


def _kernel_coordinates(column: tuple[int, int, int, int]) -> tuple[int, int, int]:
    if type(column) is not tuple or len(column) != 4 \
            or any(type(value) is not int for value in column):
        raise TypeError("gap columns use four exact occurrence coordinates")
    if -column[0] - column[1] != 0:
        raise ValueError("gap column does not lie in the literal dPhi kernel")
    return (column[0], column[2], column[3])


def _all_exact_columns() -> tuple[tuple[int, int, int, int], ...]:
    rows = []
    for column in itertools.product((-1, 0, 1), repeat=4):
        if column == (0, 0, 0, 0) or -column[0] - column[1] != 0:
            continue
        first = next(value for value in column if value)
        if first > 0:
            rows.append(column)
    result = tuple(sorted(rows))
    if len(result) != 13:
        raise AssertionError("oriented {-1,0,1} kernel enumeration is not 13")
    return result


@dataclass(frozen=True)
class GapLayerCertificate:
    layer: GapLayer
    occurrence_columns: tuple[tuple[int, int, int, int], ...]
    kernel_coordinate_columns: tuple[tuple[int, int, int], ...]
    signature: GapSignature
    exhaustive_coefficient_ceiling: bool
    layer_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-final-gap-layer-v1",
            self.layer.value,
            self.occurrence_columns,
            self.kernel_coordinate_columns,
            self.signature,
            self.exhaustive_coefficient_ceiling,
        )

    def verifies(self) -> bool:
        expected_columns = {
            GapLayer.FINAL_HORIZONTAL: (),
            GapLayer.ALGEBRAIC_SEED: (
                (-1, 1, -1, 0),
                (-1, 1, 1, 0),
            ),
            GapLayer.ALL_EXACT: _all_exact_columns(),
        }.get(self.layer)
        if expected_columns is None:
            return False
        try:
            coordinates = tuple(_kernel_coordinates(column)
                                for column in expected_columns)
            signature = _integer_quotient_signature(3, coordinates)
        except (TypeError, ValueError):
            return False
        return (
            self.occurrence_columns == expected_columns
            and self.kernel_coordinate_columns == coordinates
            and self.signature == signature
            and self.signature.verifies(3, coordinates)
            and type(self.exhaustive_coefficient_ceiling) is bool
            and self.exhaustive_coefficient_ceiling
            is (self.layer is GapLayer.ALL_EXACT)
            and self.layer_digest == _sha256(self.canonical_payload)
        )


def _gap_layer(layer: GapLayer) -> GapLayerCertificate:
    columns = {
        GapLayer.FINAL_HORIZONTAL: (),
        GapLayer.ALGEBRAIC_SEED: (
            (-1, 1, -1, 0),
            (-1, 1, 1, 0),
        ),
        GapLayer.ALL_EXACT: _all_exact_columns(),
    }[layer]
    coordinates = tuple(_kernel_coordinates(column) for column in columns)
    provisional = GapLayerCertificate(
        layer,
        columns,
        coordinates,
        _integer_quotient_signature(3, coordinates),
        layer is GapLayer.ALL_EXACT,
        "",
    )
    return GapLayerCertificate(
        provisional.layer,
        provisional.occurrence_columns,
        provisional.kernel_coordinate_columns,
        provisional.signature,
        provisional.exhaustive_coefficient_ceiling,
        _sha256(provisional.canonical_payload),
    )


Work83ProductionRow = tuple[
    tuple[int, int, int, int, int, int],
    tuple[tuple[int, ...], ...],
    tuple[tuple[int, ...], ...],
    tuple[int, tuple[int, ...]],
    tuple[int, tuple[int, ...]],
    tuple[int, tuple[int, ...]],
    str,
    str,
    str,
    str,
]


def _kernel_gap_source_binding() -> bool:
    expected_backend = (
        "SageMath ZZ smith_form/hermite_form; certificates replay both exact "
        "matrix equalities and every claimed unimodular transform"
    )
    api = (
        ("build_kernel_gap_fixture_panel", kgo.build_kernel_gap_fixture_panel),
        ("build_kernel_presentation", kgo.build_kernel_presentation),
        ("enumerate_all_exact", kgo.enumerate_all_exact),
        ("certify_integral_gap", kgo.certify_integral_gap),
    )
    try:
        source_path = inspect.getsourcefile(kgo)
        if type(source_path) is not str:
            return False
        with open(source_path, "rb") as stream:
            digest = hashlib.sha256(stream.read()).hexdigest()
    except OSError:
        return False
    return (
        digest == FROZEN_KERNEL_GAP_SOURCE_DIGEST
        and kgo.INTEGRAL_BACKEND == expected_backend
        and all(
            callable(function)
            and function.__module__ == "apoly.kernel_gap"
            and function.__name__ == name
            for name, function in api
        )
    )


def _work83_production_replay() -> tuple[Work83ProductionRow, ...]:
    """Rerun the typed Work-83 chain/Smith API for seed, final, and ceiling."""

    if not _kernel_gap_source_binding():
        raise AssertionError("frozen Work-83 source/API binding changed")
    panel = kgo.build_kernel_gap_fixture_panel()
    if not panel.verifies():
        raise AssertionError("Work-83 fixture panel failed its own typed replay")
    rows: list[Work83ProductionRow] = []
    for seed_presentation, seed_gap, all_presentation, all_gap in zip(
        panel.seed_presentations,
        panel.seed_gaps,
        panel.all_exact_presentations,
        panel.all_exact_gaps,
    ):
        final_parameter = kgo.PresentationParameter.final(
            "M_h.Work85-empty-v1", FROZEN_WORK85_HORIZONTAL_DIGEST
        )
        final_presentation = kgo.build_kernel_presentation(
            seed_presentation.bound,
            seed_presentation.interface,
            seed_presentation.occurrences,
            seed_presentation.evaluation_basis.keys,
            seed_presentation.d_phi,
            (),
            final_parameter,
        )
        final_gap = kgo.certify_integral_gap(final_presentation)
        if (
            not seed_gap.verifies()
            or not final_gap.verifies()
            or not all_gap.verifies()
            or all_presentation != kgo.enumerate_all_exact(seed_presentation)
            or final_gap.chain_condition.valid is not True
        ):
            raise AssertionError("Work-83 typed seed/final/AllExact replay failed")
        rows.append((
            seed_presentation.bound.coordinates,
            seed_presentation.d_phi.entries,
            final_presentation.d_move.entries,
            seed_gap.basis_independent_signature,
            final_gap.basis_independent_signature,
            all_gap.basis_independent_signature,
            seed_presentation.structural_digest,
            final_presentation.structural_digest,
            all_presentation.structural_digest,
            final_parameter.digest,
        ))
    return tuple(rows)


@dataclass(frozen=True)
class GapBoundComparison:
    bound_coordinates: tuple[int, int, int, int, int, int]
    final_horizontal: GapLayerCertificate
    algebraic_seed: GapLayerCertificate
    all_exact: GapLayerCertificate
    work83_dphi_entries: tuple[tuple[int, ...], ...]
    work83_final_dmove_entries: tuple[tuple[int, ...], ...]
    work83_signatures: tuple[tuple[int, tuple[int, ...]], ...]
    work83_structural_digests: tuple[str, str, str]
    final_parameter_digest: str
    comparison_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-final-gap-bound-v1",
            self.bound_coordinates,
            self.final_horizontal.layer_digest,
            self.algebraic_seed.layer_digest,
            self.all_exact.layer_digest,
            self.work83_dphi_entries,
            self.work83_final_dmove_entries,
            self.work83_signatures,
            self.work83_structural_digests,
            self.final_parameter_digest,
        )

    def verifies(self) -> bool:
        return (
            self.bound_coordinates in (
                (1, 1, 3, 3, 1, 1),
                (2, 2, 4, 6, 2, 1),
                (3, 3, 5, 9, 3, 1),
            )
            and self.final_horizontal.verifies()
            and self.final_horizontal.layer is GapLayer.FINAL_HORIZONTAL
            and self.final_horizontal.signature == GapSignature(3, (), 0, ())
            and self.algebraic_seed.verifies()
            and self.algebraic_seed.layer is GapLayer.ALGEBRAIC_SEED
            and self.algebraic_seed.signature == GapSignature(1, (2,), 2, (1, 2))
            and self.all_exact.verifies()
            and self.all_exact.layer is GapLayer.ALL_EXACT
            and self.all_exact.signature == GapSignature(0, (), 3, (1, 1, 1))
            and self.work83_dphi_entries == ((-1, -1, 0, 0),)
            and self.work83_final_dmove_entries == ((), (), (), ())
            and self.work83_signatures == ((1, (2,)), (3, ()), (0, ()))
            and len(self.work83_structural_digests) == 3
            and all(_is_digest(value) for value in self.work83_structural_digests)
            and self.final_parameter_digest == FROZEN_WORK85_HORIZONTAL_DIGEST
            and self.comparison_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class FinalGapTowerCertificate:
    guard: FrozenPresentationGuard
    dphi: tuple[int, int, int, int]
    kernel_basis: tuple[tuple[int, int, int, int], ...]
    final_horizontal_schema_ids: tuple[str, ...]
    vertical_schema_ids_excluded_from_columns: tuple[str, ...]
    comparisons: tuple[GapBoundComparison, ...]
    global_finite_generation_claim: bool
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-final-gap-tower-v1",
            self.guard.accepted_digest,
            self.dphi,
            self.kernel_basis,
            self.final_horizontal_schema_ids,
            self.vertical_schema_ids_excluded_from_columns,
            tuple(row.comparison_digest for row in self.comparisons),
            self.global_finite_generation_claim,
        )

    def verifies(self) -> bool:
        if (
            type(self.guard) is not FrozenPresentationGuard
            or not self.guard.verifies()
            or self.dphi != (-1, -1, 0, 0)
            or self.kernel_basis != _work83_kernel_basis()
            or any(sum(left * right for left, right in zip(self.dphi, vector)) != 0
                   for vector in self.kernel_basis)
            or self.final_horizontal_schema_ids != ()
            or self.vertical_schema_ids_excluded_from_columns != FROZEN_VERTICAL_IDS
            or type(self.comparisons) is not tuple
            or tuple(row.bound_coordinates for row in self.comparisons) != (
                (1, 1, 3, 3, 1, 1),
                (2, 2, 4, 6, 2, 1),
                (3, 3, 5, 9, 3, 1),
            )
            or any(type(row) is not GapBoundComparison or not row.verifies()
                   for row in self.comparisons)
            or type(self.global_finite_generation_claim) is not bool
            or self.global_finite_generation_claim is not False
            or self.certificate_digest != _sha256(self.canonical_payload)
        ):
            return False
        try:
            production = _work83_production_replay()
        except (ImportError, TypeError, ValueError, AssertionError, AttributeError):
            return False
        for comparison, row, structural_pins in zip(
            self.comparisons, production, FROZEN_WORK83_STRUCTURAL_DIGESTS
        ):
            if (
                row[0] != comparison.bound_coordinates
                or row[1] != comparison.work83_dphi_entries
                or row[2] != comparison.work83_final_dmove_entries
                or (row[3], row[4], row[5]) != comparison.work83_signatures
                or (row[6], row[7], row[8])
                != comparison.work83_structural_digests
                or (row[6], row[7], row[8]) != structural_pins
                or row[9] != comparison.final_parameter_digest
            ):
                return False
        total = kg.build_total_move_presentation()
        return (
            total.total_digest == self.guard.accepted_digest
            and total.g_total.horizontal_schema_generators == ()
            and tuple(row.identifier for row in total.g_total.vertical_schema_generators)
            == self.vertical_schema_ids_excluded_from_columns
        )


@lru_cache(maxsize=1)
def recompute_final_gap_tower() -> FinalGapTowerCertificate:
    guard = require_frozen_presentation(FROZEN_WORK85_TOTAL_DIGEST)
    production = _work83_production_replay()
    rows = []
    for production_row in production:
        coordinates = production_row[0]
        provisional = GapBoundComparison(
            coordinates,
            _gap_layer(GapLayer.FINAL_HORIZONTAL),
            _gap_layer(GapLayer.ALGEBRAIC_SEED),
            _gap_layer(GapLayer.ALL_EXACT),
            production_row[1],
            production_row[2],
            (production_row[3], production_row[4], production_row[5]),
            (production_row[6], production_row[7], production_row[8]),
            production_row[9],
            "",
        )
        rows.append(GapBoundComparison(
            provisional.bound_coordinates,
            provisional.final_horizontal,
            provisional.algebraic_seed,
            provisional.all_exact,
            provisional.work83_dphi_entries,
            provisional.work83_final_dmove_entries,
            provisional.work83_signatures,
            provisional.work83_structural_digests,
            provisional.final_parameter_digest,
            _sha256(provisional.canonical_payload),
        ))
    provisional_tower = FinalGapTowerCertificate(
        guard,
        (-1, -1, 0, 0),
        _work83_kernel_basis(),
        (),
        FROZEN_VERTICAL_IDS,
        tuple(rows),
        False,
        "",
    )
    result = FinalGapTowerCertificate(
        provisional_tower.guard,
        provisional_tower.dphi,
        provisional_tower.kernel_basis,
        provisional_tower.final_horizontal_schema_ids,
        provisional_tower.vertical_schema_ids_excluded_from_columns,
        provisional_tower.comparisons,
        provisional_tower.global_finite_generation_claim,
        _sha256(provisional_tower.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("final empty-Mh gap tower failed independent integral replay")
    return result


# ---------------------------------------------------------------------------
# Detector campaign and the non-equivalence factorization
# ---------------------------------------------------------------------------


class DetectorFamily(str, Enum):
    INTEGRAL_LINEAR = "integral-linear-counts"
    PARITY_TORSION = "parity-and-torsion"
    INCIDENCE_PROFILE = "generic-label-incidence-profile"
    LINK_DATA = "carrier-link-data"
    NORMAL_SURFACE = "carrier-normal-surface-data"
    GAP_MODULE = "presentation-relative-gap-module"
    PATH_ORDER = "path-order-history"


class DetectorOutcome(str, Enum):
    PROMOTED_UNIVERSAL = "promoted-universal-invariant"
    SUPPORTING_ONLY = "supporting-shadow-only"
    REJECTED = "rejected-as-universal-invariant"


class DetectorEvidenceKind(str, Enum):
    UNIVERSAL_STEP_PROOF = "universal-step-proof"
    SUBSUMED_REDUCTION = "subsumed-reduction"
    MV_COUNTEREXAMPLE = "typed-Mv-counterexample"
    PRESENTATION_RELATIVE_GAP = "presentation-relative-gap"
    HISTORY_TYPE_FAILURE = "history-is-not-endpoint-function"


def _detector_one_four_witness() -> bf.VerticalMoveOccurrence:
    sphere = _tetra_semantic_sphere(
        (LabelToken.ZERO,) * 4, "work87-detector-zero-tetrahedron"
    )
    root = bf.canonical_fibre_carrier(sphere)
    matches = tuple(
        row for row in bf.vertical_neighbors(root.current)
        if row.kind is bf.VerticalMoveKind.ONE_FOUR
    )
    if not matches:
        raise AssertionError("detector fixture has no canonical 1->4 occurrence")
    result = min(matches, key=lambda row: (row.site, row.inverse_site))
    if not result.verifies() or result.inverse().target != result.source:
        raise AssertionError("detector 1->4 witness lost its exact inverse")
    return result


def _coordinatewise_mod_two(values: tuple[int, ...]) -> tuple[int, ...]:
    if type(values) is not tuple or any(type(value) is not int for value in values):
        raise TypeError("mod-2 projection needs one exact integer-coordinate tuple")
    return tuple(value % 2 for value in values)


@dataclass(frozen=True)
class DetectorEvidence:
    kind: DetectorEvidenceKind
    witness_ids: tuple[str, ...]
    source_digest: str
    target_digest: str
    source_value: tuple[int, ...]
    target_value: tuple[int, ...]
    evidence_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-detector-evidence-v1",
            self.kind.value,
            self.witness_ids,
            self.source_digest,
            self.target_digest,
            self.source_value,
            self.target_value,
        )

    def verifies_for(self, family: DetectorFamily) -> bool:
        if self.evidence_digest != _sha256(self.canonical_payload):
            return False
        if family in (
            DetectorFamily.INTEGRAL_LINEAR,
            DetectorFamily.INCIDENCE_PROFILE,
        ):
            invariant = fixed_presentation_invariant()
            return (
                self.kind is DetectorEvidenceKind.UNIVERSAL_STEP_PROOF
                and self.witness_ids == invariant.guard.vertical_schema_ids \
                + invariant.guard.structural_equation_ids
                and self.source_digest == invariant.step_coverage.coverage_digest
                and self.target_digest == invariant.certificate_digest
                and self.source_value == (4, 0, 2)
                and self.target_value == (1,)
            )
        if family is DetectorFamily.PARITY_TORSION:
            invariant = fixed_presentation_invariant()
            test_coordinates = (0, 1, -1, 2, -3)
            return (
                self.kind is DetectorEvidenceKind.SUBSUMED_REDUCTION
                and self.witness_ids == (
                    DetectorFamily.INTEGRAL_LINEAR.value,
                    "modulus:2",
                    _constructor_ast_digest(_coordinatewise_mod_two),
                )
                and self.source_digest == invariant.certificate_digest
                and self.target_digest == invariant.certificate_digest
                and self.source_value == test_coordinates
                and self.target_value == (0, 1, 1, 0, 1)
                == _coordinatewise_mod_two(test_coordinates)
            )
        if family in (DetectorFamily.LINK_DATA, DetectorFamily.NORMAL_SURFACE):
            occurrence = _detector_one_four_witness()
            source_audit = _independent_carrier_audit(
                occurrence.source.oriented_tetrahedra
            )
            target_audit = _independent_carrier_audit(
                occurrence.target.oriented_tetrahedra
            )
            if family is DetectorFamily.LINK_DATA:
                source_value = tuple(sorted(
                    (row.boundary_vertex, row.link_vertices, row.link_edges,
                     row.link_triangles, row.link_boundary_edges)
                    for row in source_audit.vertex_links
                ))
                target_value = tuple(sorted(
                    (row.boundary_vertex, row.link_vertices, row.link_edges,
                     row.link_triangles, row.link_boundary_edges)
                    for row in target_audit.vertex_links
                ))
                # Hash the non-flat typed signatures into exact integer tuples.
                expected_source = (len(source_value), int(_sha256(source_value), 16))
                expected_target = (len(target_value), int(_sha256(target_value), 16))
            else:
                expected_source = (7 * len(occurrence.source.oriented_tetrahedra),)
                expected_target = (7 * len(occurrence.target.oriented_tetrahedra),)
            return (
                self.kind is DetectorEvidenceKind.MV_COUNTEREXAMPLE
                and self.witness_ids == (
                    _schema_identifier(occurrence.kind), occurrence.guard.digest
                )
                and self.source_digest == occurrence.source.digest
                and self.target_digest == occurrence.target.digest
                and self.source_value == expected_source
                and self.target_value == expected_target
                and self.source_value != self.target_value
            )
        if family is DetectorFamily.GAP_MODULE:
            gap = recompute_final_gap_tower()
            return (
                self.kind is DetectorEvidenceKind.PRESENTATION_RELATIVE_GAP
                and self.witness_ids == tuple(
                    str(row.bound_coordinates) for row in gap.comparisons
                )
                and self.source_digest == gap.certificate_digest
                and self.target_digest == gap.guard.accepted_digest
                and self.source_value == (3, 3, 3)
                and self.target_value == (0,)
            )
        if family is DetectorFamily.PATH_ORDER:
            occurrence = _detector_one_four_witness()
            inverse = occurrence.inverse()
            loop_digest = _sha256((occurrence.guard.digest, inverse.guard.digest))
            empty_digest = _sha256(())
            return (
                self.kind is DetectorEvidenceKind.HISTORY_TYPE_FAILURE
                and self.witness_ids == (
                    _schema_identifier(occurrence.kind),
                    _schema_identifier(inverse.kind),
                )
                and self.source_digest == occurrence.source.digest
                and self.target_digest == occurrence.source.digest
                and self.source_value == (int(empty_digest, 16), 0)
                and self.target_value == (int(loop_digest, 16), 2)
                and self.source_value != self.target_value
            )
        return False


@dataclass(frozen=True)
class DetectorAttempt:
    family: DetectorFamily
    outcome: DetectorOutcome
    coordinates: tuple[str, ...]
    reason: str
    applies_to_all_frozen_steps: bool
    evidence: DetectorEvidence
    attempt_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-detector-attempt-v1",
            self.family.value,
            self.outcome.value,
            self.coordinates,
            self.reason,
            self.applies_to_all_frozen_steps,
            self.evidence.evidence_digest,
        )

    def verifies(self) -> bool:
        expected = _detector_specifications().get(self.family)
        return (
            expected is not None
            and (self.outcome, self.coordinates, self.reason,
                 self.applies_to_all_frozen_steps) == expected
            and type(self.evidence) is DetectorEvidence
            and self.evidence.verifies_for(self.family)
            and self.attempt_digest == _sha256(self.canonical_payload)
        )


def _detector_specifications() -> dict[
    DetectorFamily,
    tuple[DetectorOutcome, tuple[str, ...], str, bool],
]:
    return {
        DetectorFamily.INTEGRAL_LINEAR: (
            DetectorOutcome.SUPPORTING_ONLY,
            ("generic-label-vertex-counts", "generic-label-face-incidences"),
            "integral count functionals are useful projections but omit oriented face-label cycles and U",
            True,
        ),
        DetectorFamily.PARITY_TORSION: (
            DetectorOutcome.SUPPORTING_ONLY,
            ("coordinatewise-counts-mod-2",),
            "the executable coordinatewise mod-2 projection is a preserved coarser shadow subsumed by exact preservation of the integral profile",
            True,
        ),
        DetectorFamily.INCIDENCE_PROFILE: (
            DetectorOutcome.PROMOTED_UNIVERSAL,
            (
                "independent-U-occurrence-bag",
                "all-(LabelKind,atom-code)-vertex-counts",
                "all-(LabelKind,atom-code)-face-incidences",
                "oriented-face-label-cycles",
                "face-valences-and-VEF",
            ),
            "literal-base Mv transport and total label/orientation-preserving Egeom transport prove every coordinate",
            True,
        ),
        DetectorFamily.LINK_DATA: (
            DetectorOutcome.REJECTED,
            (
                "raw-combinatorial-vertex-link-census",
                "witness:Mv/v1/dim3/1->4/interior/literal-tau/inert",
            ),
            "the canonical tetrahedral cone and its retained 1->4 successor have different raw combinatorial vertex-link censuses; transported/topological link invariants remain untested and open",
            False,
        ),
        DetectorFamily.NORMAL_SURFACE: (
            DetectorOutcome.REJECTED,
            (
                "raw-normal-coordinate-ambient-rank",
                "witness:84-to-105-equals-7-times-12-to-7-times-15",
            ),
            "the retained 1->4 edge changes raw normal-coordinate ambient rank from 84=7*12 to 105=7*15; transported/topological normal invariants remain untested and open",
            False,
        ),
        DetectorFamily.GAP_MODULE: (
            DetectorOutcome.SUPPORTING_ONLY,
            ("ker-Z-dPhi/mod-im-Z-dMh",),
            "the nonzero Z^3 result is exact but presentation- and finite-panel-relative, not an object invariant",
            False,
        ),
        DetectorFamily.PATH_ORDER: (
            DetectorOutcome.REJECTED,
            ("ordered-generator-history",),
            "path order records derivation history rather than endpoints and cannot obstruct existence of another path",
            False,
        ),
    }


def _detector_evidence(family: DetectorFamily) -> DetectorEvidence:
    if family in (
        DetectorFamily.INTEGRAL_LINEAR,
        DetectorFamily.INCIDENCE_PROFILE,
    ):
        invariant = fixed_presentation_invariant()
        values = (
            DetectorEvidenceKind.UNIVERSAL_STEP_PROOF,
            invariant.guard.vertical_schema_ids + invariant.guard.structural_equation_ids,
            invariant.step_coverage.coverage_digest,
            invariant.certificate_digest,
            (4, 0, 2),
            (1,),
        )
    elif family is DetectorFamily.PARITY_TORSION:
        invariant = fixed_presentation_invariant()
        test_coordinates = (0, 1, -1, 2, -3)
        values = (
            DetectorEvidenceKind.SUBSUMED_REDUCTION,
            (
                DetectorFamily.INTEGRAL_LINEAR.value,
                "modulus:2",
                _constructor_ast_digest(_coordinatewise_mod_two),
            ),
            invariant.certificate_digest,
            invariant.certificate_digest,
            test_coordinates,
            _coordinatewise_mod_two(test_coordinates),
        )
    elif family in (DetectorFamily.LINK_DATA, DetectorFamily.NORMAL_SURFACE):
        occurrence = _detector_one_four_witness()
        if family is DetectorFamily.LINK_DATA:
            source_audit = _independent_carrier_audit(
                occurrence.source.oriented_tetrahedra
            )
            target_audit = _independent_carrier_audit(
                occurrence.target.oriented_tetrahedra
            )
            source_signature = tuple(sorted(
                (row.boundary_vertex, row.link_vertices, row.link_edges,
                 row.link_triangles, row.link_boundary_edges)
                for row in source_audit.vertex_links
            ))
            target_signature = tuple(sorted(
                (row.boundary_vertex, row.link_vertices, row.link_edges,
                 row.link_triangles, row.link_boundary_edges)
                for row in target_audit.vertex_links
            ))
            source_value = (len(source_signature), int(_sha256(source_signature), 16))
            target_value = (len(target_signature), int(_sha256(target_signature), 16))
        else:
            source_value = (7 * len(occurrence.source.oriented_tetrahedra),)
            target_value = (7 * len(occurrence.target.oriented_tetrahedra),)
        values = (
            DetectorEvidenceKind.MV_COUNTEREXAMPLE,
            (_schema_identifier(occurrence.kind), occurrence.guard.digest),
            occurrence.source.digest,
            occurrence.target.digest,
            source_value,
            target_value,
        )
    elif family is DetectorFamily.GAP_MODULE:
        gap = recompute_final_gap_tower()
        values = (
            DetectorEvidenceKind.PRESENTATION_RELATIVE_GAP,
            tuple(str(row.bound_coordinates) for row in gap.comparisons),
            gap.certificate_digest,
            gap.guard.accepted_digest,
            tuple(row.final_horizontal.signature.free_rank for row in gap.comparisons),
            (0,),
        )
    elif family is DetectorFamily.PATH_ORDER:
        occurrence = _detector_one_four_witness()
        inverse = occurrence.inverse()
        values = (
            DetectorEvidenceKind.HISTORY_TYPE_FAILURE,
            (_schema_identifier(occurrence.kind), _schema_identifier(inverse.kind)),
            occurrence.source.digest,
            occurrence.source.digest,
            (int(_sha256(()), 16), 0),
            (int(_sha256((occurrence.guard.digest, inverse.guard.digest)), 16), 2),
        )
    else:  # pragma: no cover - exact enum exhaustiveness
        raise ValueError("unknown detector family")
    provisional = DetectorEvidence(*values, "")
    result = DetectorEvidence(
        provisional.kind,
        provisional.witness_ids,
        provisional.source_digest,
        provisional.target_digest,
        provisional.source_value,
        provisional.target_value,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies_for(family):
        raise AssertionError("detector evidence failed typed replay")
    return result


@lru_cache(maxsize=1)
def detector_campaign() -> tuple[DetectorAttempt, ...]:
    invariant = fixed_presentation_invariant()
    gap = recompute_final_gap_tower()
    if not invariant.verifies() or not gap.verifies():
        raise AssertionError("detector campaign needs the invariant and final gap replay")
    rows = []
    for family in DetectorFamily:
        outcome, coordinates, reason, applies = _detector_specifications()[family]
        provisional = DetectorAttempt(
            family, outcome, coordinates, reason, applies,
            _detector_evidence(family), ""
        )
        rows.append(DetectorAttempt(
            provisional.family,
            provisional.outcome,
            provisional.coordinates,
            provisional.reason,
            provisional.applies_to_all_frozen_steps,
            provisional.evidence,
            _sha256(provisional.canonical_payload),
        ))
    result = tuple(rows)
    if (
        any(not row.verifies() for row in result)
        or tuple(row.family for row in result) != tuple(DetectorFamily)
        or tuple(row.family for row in result
                 if row.outcome is DetectorOutcome.PROMOTED_UNIVERSAL)
        != (DetectorFamily.INCIDENCE_PROFILE,)
    ):
        raise AssertionError("detector campaign lost its exact promotion/rejection record")
    return result


class FactorizationStage(str, Enum):
    PATH_COMPONENT = "pi0-of-frozen-Mtotal"
    SEMANTIC_BOUNDARY_MOD_EGEOM = "semantic-boundary-mod-Egeom"
    U_AND_PROFILE = "independent-U-and-boundary-profile"
    PHI = "polynomial-Phi"


class FactorizationArrowKind(str, Enum):
    PATH_TO_BOUNDARY = "path-component-to-semantic-Egeom-class"
    BOUNDARY_TO_DETECTOR = "semantic-Egeom-class-to-U-profile"
    DETECTOR_TO_PHI = "U-profile-to-Phi"


class ArrowPropertyStatus(str, Enum):
    OPEN = "open"
    NOT_CLAIMED = "not-claimed"
    REFUTED = "refuted-by-witness"


def _semantic_degree_sequence(sphere: am.SemanticSphere) -> tuple[int, ...]:
    edges = {
        tuple(sorted((face.cycle[index], face.cycle[(index + 1) % len(face.cycle)])))
        for face in sphere.faces
        for index in range(len(face.cycle))
    }
    degrees = Counter(vertex for edge in edges for vertex in edge)
    return tuple(sorted(degrees[vertex.identifier] for vertex in sphere.vertices))


def _zero_six_vertex_sphere(
    faces: tuple[tuple[int, int, int], ...], name: str
) -> am.SemanticSphere:
    return am.SemanticSphere(
        tuple(am.SemanticVertex(index, am.AtomicLabel.zero()) for index in range(6)),
        tuple(am.SemanticFace(index, cycle) for index, cycle in enumerate(faces)),
        name,
    )


@dataclass(frozen=True)
class BoundaryDetectorStrictnessWitness:
    octahedral: CertifiedGBallObject
    stacked: CertifiedGBallObject
    octahedral_degree_sequence: tuple[int, ...]
    stacked_degree_sequence: tuple[int, ...]
    common_occurrences: tuple[tuple[int, tuple[int, ...]], ...]
    common_profile: IndependentBoundaryProfile
    common_phi_srepr: str
    witness_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-boundary-detector-strictness-v1",
            self.octahedral.object_digest,
            self.stacked.object_digest,
            self.octahedral_degree_sequence,
            self.stacked_degree_sequence,
            self.common_occurrences,
            self.common_profile.canonical_payload,
            self.common_phi_srepr,
        )

    def verifies(self) -> bool:
        octa_faces = (
            (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 2),
            (1, 3, 2), (1, 4, 3), (1, 5, 4), (1, 2, 5),
        )
        stacked_faces = (
            (0, 1, 3), (0, 2, 1), (1, 2, 4), (2, 3, 4),
            (3, 1, 4), (0, 3, 5), (3, 2, 5), (2, 0, 5),
        )
        try:
            octa = _zero_six_vertex_sphere(octa_faces, "work87-zero-octahedron")
            stacked = _zero_six_vertex_sphere(
                stacked_faces, "work87-zero-stacked-sphere"
            )
        except (TypeError, ValueError, AssertionError):
            return False
        return (
            self.octahedral.verifies()
            and self.stacked.verifies()
            and self.octahedral.semantic_macroball.rebuild().semantic == octa
            and self.stacked.semantic_macroball.rebuild().semantic == stacked
            and octa.canonical_digest()
            == "eda5b636afe46d33e6fe5f82a2657a925486b8e1630d4762ff863cfd9f0d0900"
            and stacked.canonical_digest()
            == "09560e0f974a6fb56a37b6c576821ec8d20ac3aec605599ca117b1e4326a75a2"
            and self.octahedral_degree_sequence
            == _semantic_degree_sequence(octa) == (4, 4, 4, 4, 4, 4)
            and self.stacked_degree_sequence
            == _semantic_degree_sequence(stacked) == (3, 3, 4, 4, 5, 5)
            and self.octahedral_degree_sequence != self.stacked_degree_sequence
            and self.common_occurrences
            == independent_occurrences(octa) == independent_occurrences(stacked) == ()
            and self.common_profile
            == independent_boundary_profile(octa)
            == independent_boundary_profile(stacked)
            and self.common_phi_srepr
            == sp.srepr(independent_phi(octa))
            == sp.srepr(independent_phi(stacked))
            == sp.srepr(sp.Integer(0))
            and self.witness_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def boundary_detector_strictness_witness() -> BoundaryDetectorStrictnessWitness:
    octa = _zero_six_vertex_sphere((
        (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 2),
        (1, 3, 2), (1, 4, 3), (1, 5, 4), (1, 2, 5),
    ), "work87-zero-octahedron")
    stacked = _zero_six_vertex_sphere((
        (0, 1, 3), (0, 2, 1), (1, 2, 4), (2, 3, 4),
        (3, 1, 4), (0, 3, 5), (3, 2, 5), (2, 0, 5),
    ), "work87-zero-stacked-sphere")
    octa_object = _certified_gball_object(bf.canonical_fibre_carrier(octa))
    stacked_object = _certified_gball_object(bf.canonical_fibre_carrier(stacked))
    provisional = BoundaryDetectorStrictnessWitness(
        octa_object,
        stacked_object,
        _semantic_degree_sequence(octa),
        _semantic_degree_sequence(stacked),
        independent_occurrences(octa),
        independent_boundary_profile(octa),
        sp.srepr(independent_phi(octa)),
        "",
    )
    result = BoundaryDetectorStrictnessWitness(
        provisional.octahedral,
        provisional.stacked,
        provisional.octahedral_degree_sequence,
        provisional.stacked_degree_sequence,
        provisional.common_occurrences,
        provisional.common_profile,
        provisional.common_phi_srepr,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("boundary-to-detector strictness witness failed replay")
    return result


@dataclass(frozen=True)
class FactorizationPropertyAudit:
    arrow: FactorizationArrowKind
    injectivity: ArrowPropertyStatus
    surjectivity: ArrowPropertyStatus
    witness_digests: tuple[str, ...]

    def verifies(
        self,
        k0_g0_digest: str,
        cancellation_family_digest: str,
        boundary_detector_digest: str,
    ) -> bool:
        expected = {
            FactorizationArrowKind.PATH_TO_BOUNDARY: (
                ArrowPropertyStatus.OPEN,
                ArrowPropertyStatus.NOT_CLAIMED,
                (),
            ),
            FactorizationArrowKind.BOUNDARY_TO_DETECTOR: (
                ArrowPropertyStatus.REFUTED,
                ArrowPropertyStatus.NOT_CLAIMED,
                (boundary_detector_digest,),
            ),
            FactorizationArrowKind.DETECTOR_TO_PHI: (
                ArrowPropertyStatus.REFUTED,
                ArrowPropertyStatus.NOT_CLAIMED,
                (k0_g0_digest, cancellation_family_digest),
            ),
        }.get(self.arrow)
        return expected is not None and (
            self.injectivity, self.surjectivity, self.witness_digests
        ) == expected


@dataclass(frozen=True)
class FactorizationArrowCertificate:
    kind: FactorizationArrowKind
    source: FactorizationStage
    target: FactorizationStage
    proof_basis: str
    proof_digest: str

    def verifies(self, invariant: FixedPresentationInvariantCertificate) -> bool:
        expected = {
            FactorizationArrowKind.PATH_TO_BOUNDARY: (
                FactorizationStage.PATH_COMPONENT,
                FactorizationStage.SEMANTIC_BOUNDARY_MOD_EGEOM,
                "typed 4/0/2 final-step coverage with canonical-rooted certification lift and supplied arbitrary-root reindexes",
                invariant.step_coverage.coverage_digest,
            ),
            FactorizationArrowKind.BOUNDARY_TO_DETECTOR: (
                FactorizationStage.SEMANTIC_BOUNDARY_MOD_EGEOM,
                FactorizationStage.U_AND_PROFILE,
                "derived total label/orientation cellular transport preserves independent U and profile",
                invariant.certificate_digest,
            ),
            FactorizationArrowKind.DETECTOR_TO_PHI: (
                FactorizationStage.U_AND_PROFILE,
                FactorizationStage.PHI,
                "Phi is the signed monomial sum of the independently extracted U bag",
                FROZEN_U_TO_PHI_AST_DIGEST,
            ),
        }.get(self.kind)
        evaluator_bound = (
            self.kind is not FactorizationArrowKind.DETECTOR_TO_PHI
            or _constructor_ast_digest(_phi_from_occurrence_tokens)
            == FROZEN_U_TO_PHI_AST_DIGEST
        )
        return expected is not None and evaluator_bound and (
            self.source, self.target, self.proof_basis, self.proof_digest
        ) == expected


def _phi_from_occurrence_tokens(
    occurrences: tuple[tuple[int, tuple[int, ...]], ...],
) -> sp.Expr:
    if type(occurrences) is not tuple:
        raise TypeError("occurrence polynomial needs one exact immutable bag")
    result: sp.Expr = sp.Integer(0)
    for sign, atoms in occurrences:
        if type(sign) is not int or sign not in (-1, 1) \
                or type(atoms) is not tuple \
                or any(type(atom) is not int or atom < 0 for atom in atoms):
            raise TypeError("malformed independent occurrence token")
        term: sp.Expr = sp.Integer(sign)
        for atom in atoms:
            term *= sp.Symbol(f"x_{atom + 1}", integer=True)
        result += term
    return sp.expand(result)


@dataclass(frozen=True)
class FibreFactorizationCertificate:
    invariant: FixedPresentationInvariantCertificate
    stages: tuple[FactorizationStage, ...]
    arrows: tuple[FactorizationArrowCertificate, ...]
    property_audits: tuple[FactorizationPropertyAudit, ...]
    boundary_detector_witness_digest: str
    k0_g0_witness_digest: str
    cancellation_family_digest: str
    cancellation_witness_degree: int
    factorization_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-fibre-factorization-v1",
            self.invariant.certificate_digest,
            tuple(stage.value for stage in self.stages),
            self.arrows,
            self.property_audits,
            self.boundary_detector_witness_digest,
            self.k0_g0_witness_digest,
            self.cancellation_family_digest,
            self.cancellation_witness_degree,
        )

    def detector_value(
        self, value: CertifiedGBallObject
    ) -> tuple[
        tuple[tuple[int, tuple[int, ...]], ...],
        IndependentBoundaryProfile,
    ]:
        if type(value) is not CertifiedGBallObject or not value.verifies():
            raise TypeError("factorization detector needs one certified G-ball object")
        return value.occurrence_tokens, value.profile

    def factors_object(self, value: CertifiedGBallObject) -> bool:
        if type(value) is not CertifiedGBallObject or not value.verifies():
            return False
        sphere = value.semantic_macroball.rebuild().semantic
        return (
            self.detector_value(value)
            == (independent_occurrences(sphere), independent_boundary_profile(sphere))
            and sp.srepr(_phi_from_occurrence_tokens(value.occurrence_tokens))
            == value.phi_srepr
            == sp.srepr(independent_phi(sphere))
        )

    def verifies(self) -> bool:
        if (
            type(self.invariant) is not FixedPresentationInvariantCertificate
            or not self.invariant.verifies()
            or self.stages != tuple(FactorizationStage)
            or type(self.arrows) is not tuple
            or tuple(row.kind for row in self.arrows) != tuple(FactorizationArrowKind)
            or any(type(row) is not FactorizationArrowCertificate
                   or not row.verifies(self.invariant) for row in self.arrows)
            or tuple((row.source, row.target) for row in self.arrows) != tuple(
                zip(self.stages, self.stages[1:])
            )
            or type(self.property_audits) is not tuple
            or tuple(row.arrow for row in self.property_audits)
            != tuple(FactorizationArrowKind)
            or any(type(row) is not FactorizationPropertyAudit
                   or not row.verifies(
                       self.k0_g0_witness_digest,
                       self.cancellation_family_digest,
                       self.boundary_detector_witness_digest,
                   ) for row in self.property_audits)
            or self.factorization_digest != _sha256(self.canonical_payload)
        ):
            return False
        witness = k0_g0_separation()
        family = parametric_cancellation_certificate()
        boundary_witness = boundary_detector_strictness_witness()
        if (
            boundary_witness.witness_digest
            != self.boundary_detector_witness_digest
            or not boundary_witness.verifies()
            or family.certificate_digest != self.cancellation_family_digest
            or type(self.cancellation_witness_degree) is not int
            or self.cancellation_witness_degree != 1
            or family.infinite_zero_phi_components is not True
            or not family.constructor_recurrence.source_binding.verifies()
        ):
            return False
        cancellation = family.instantiate(self.cancellation_witness_degree)
        return (
            witness.certificate_digest == self.k0_g0_witness_digest
            and self.factors_object(witness.source.gball)
            and self.factors_object(witness.target.gball)
            and self.factors_object(boundary_witness.octahedral)
            and self.factors_object(boundary_witness.stacked)
            and boundary_witness.octahedral.semantic_macroball.digest
            != boundary_witness.stacked.semantic_macroball.digest
            and self.detector_value(boundary_witness.octahedral)
            == self.detector_value(boundary_witness.stacked)
            and witness.source.gball.phi_srepr == witness.target.gball.phi_srepr
            and self.detector_value(witness.source.gball)
            != self.detector_value(witness.target.gball)
            and cancellation.source_u != cancellation.target_u
            and cancellation.source.gball.phi_srepr
            == cancellation.target.gball.phi_srepr
            and self.factors_object(cancellation.source.gball)
            and self.factors_object(cancellation.target.gball)
        )


@lru_cache(maxsize=1)
def fibre_factorization_certificate() -> FibreFactorizationCertificate:
    invariant = fixed_presentation_invariant()
    witness = k0_g0_separation()
    family = parametric_cancellation_certificate()
    boundary_witness = boundary_detector_strictness_witness()
    arrows = tuple(
        FactorizationArrowCertificate(kind, *{
            FactorizationArrowKind.PATH_TO_BOUNDARY: (
                FactorizationStage.PATH_COMPONENT,
                FactorizationStage.SEMANTIC_BOUNDARY_MOD_EGEOM,
                "typed 4/0/2 final-step coverage with canonical-rooted certification lift and supplied arbitrary-root reindexes",
                invariant.step_coverage.coverage_digest,
            ),
            FactorizationArrowKind.BOUNDARY_TO_DETECTOR: (
                FactorizationStage.SEMANTIC_BOUNDARY_MOD_EGEOM,
                FactorizationStage.U_AND_PROFILE,
                "derived total label/orientation cellular transport preserves independent U and profile",
                invariant.certificate_digest,
            ),
            FactorizationArrowKind.DETECTOR_TO_PHI: (
                FactorizationStage.U_AND_PROFILE,
                FactorizationStage.PHI,
                "Phi is the signed monomial sum of the independently extracted U bag",
                FROZEN_U_TO_PHI_AST_DIGEST,
            ),
        }[kind])
        for kind in FactorizationArrowKind
    )
    provisional = FibreFactorizationCertificate(
        invariant,
        tuple(FactorizationStage),
        arrows,
        tuple(
            FactorizationPropertyAudit(kind, *{
                FactorizationArrowKind.PATH_TO_BOUNDARY: (
                    ArrowPropertyStatus.OPEN,
                    ArrowPropertyStatus.NOT_CLAIMED,
                    (),
                ),
                FactorizationArrowKind.BOUNDARY_TO_DETECTOR: (
                    ArrowPropertyStatus.REFUTED,
                    ArrowPropertyStatus.NOT_CLAIMED,
                    (boundary_witness.witness_digest,),
                ),
                FactorizationArrowKind.DETECTOR_TO_PHI: (
                    ArrowPropertyStatus.REFUTED,
                    ArrowPropertyStatus.NOT_CLAIMED,
                    (witness.certificate_digest, family.certificate_digest),
                ),
            }[kind])
            for kind in FactorizationArrowKind
        ),
        boundary_witness.witness_digest,
        witness.certificate_digest,
        family.certificate_digest,
        1,
        "",
    )
    result = FibreFactorizationCertificate(
        provisional.invariant,
        provisional.stages,
        provisional.arrows,
        provisional.property_audits,
        provisional.boundary_detector_witness_digest,
        provisional.k0_g0_witness_digest,
        provisional.cancellation_family_digest,
        provisional.cancellation_witness_degree,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("frozen fibre factorization failed exact replay")
    return result


@dataclass(frozen=True)
class Work87Probe:
    guard: FrozenPresentationGuard
    universes: tuple[FiniteUniverseCertificate, ...]
    searches: tuple[FiniteSearchCertificate, ...]
    invariant: FixedPresentationInvariantCertificate
    k0_g0: K0G0SeparationCertificate
    cancellation_family: ParametricCancellationCertificate
    final_gap_tower: FinalGapTowerCertificate
    detectors: tuple[DetectorAttempt, ...]
    factorization: FibreFactorizationCertificate
    work88_handoff_only: bool
    classification_verdict_issued: bool
    probe_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work87-kernel-falsifier-probe-v1",
            self.guard.accepted_digest,
            tuple(row.certificate_digest for row in self.universes),
            tuple(row.certificate_digest for row in self.searches),
            self.invariant.certificate_digest,
            self.k0_g0.certificate_digest,
            self.cancellation_family.certificate_digest,
            self.final_gap_tower.certificate_digest,
            tuple(row.attempt_digest for row in self.detectors),
            self.factorization.factorization_digest,
            self.work88_handoff_only,
            self.classification_verdict_issued,
        )

    def verifies(self) -> bool:
        return (
            type(self.guard) is FrozenPresentationGuard
            and self.guard.verifies()
            and type(self.universes) is tuple
            and tuple(row.bound.stage for row in self.universes)
            == tuple(UniverseStage)
            and tuple((len(row.states), len(row.edges)) for row in self.universes)
            == ((36, 0), (468, 432), (828, 792))
            and all(row.verifies() for row in self.universes)
            and type(self.searches) is tuple
            and tuple(row.bound.stage for row in self.searches)
            == tuple(UniverseStage)
            and all(row.verifies() for row in self.searches)
            and all(row.global_verdict is GlobalVerdict.UNKNOWN for row in self.searches)
            and type(self.invariant) is FixedPresentationInvariantCertificate
            and self.invariant.verifies()
            and type(self.k0_g0) is K0G0SeparationCertificate
            and self.k0_g0.verifies()
            and type(self.cancellation_family) is ParametricCancellationCertificate
            and self.cancellation_family.verifies()
            and type(self.final_gap_tower) is FinalGapTowerCertificate
            and self.final_gap_tower.verifies()
            and self.detectors == detector_campaign()
            and type(self.factorization) is FibreFactorizationCertificate
            and self.factorization.verifies()
            and type(self.work88_handoff_only) is bool
            and self.work88_handoff_only is True
            and type(self.classification_verdict_issued) is bool
            and self.classification_verdict_issued is False
            and self.probe_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_work87_probe() -> Work87Probe:
    guard = require_frozen_presentation(FROZEN_WORK85_TOTAL_DIGEST)
    universes = tuple(build_finite_universe(stage) for stage in UniverseStage)
    searches = tuple(run_finite_search(stage) for stage in UniverseStage)
    invariant = fixed_presentation_invariant()
    k0_g0 = k0_g0_separation()
    family = parametric_cancellation_certificate()
    gap = recompute_final_gap_tower()
    detectors = detector_campaign()
    factorization = fibre_factorization_certificate()
    provisional = Work87Probe(
        guard,
        universes,
        searches,
        invariant,
        k0_g0,
        family,
        gap,
        detectors,
        factorization,
        True,
        False,
        "",
    )
    result = Work87Probe(
        provisional.guard,
        provisional.universes,
        provisional.searches,
        provisional.invariant,
        provisional.k0_g0,
        provisional.cancellation_family,
        provisional.final_gap_tower,
        provisional.detectors,
        provisional.factorization,
        provisional.work88_handoff_only,
        provisional.classification_verdict_issued,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("aggregate Work-87 falsifier probe failed replay")
    return result
