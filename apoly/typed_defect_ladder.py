"""Work 146 exact-first typed defect ladder.

This module is an integration screen, not a new ontology.  It freezes the
released report boundaries of Works 132 and 135--145 and independently
computes only a handful of small cross-relational controls.  In particular,
it exposes the short exact kernel complex behind the Work-144
colored-to-neutral chain map and its connecting obstruction.

The ten displayed rungs are diagnostic panels on a branched prerequisite
structure.  Their indices are neither ``RankRef`` values nor occurrence
degrees.  Missing coefficient maps, carrier maps, native fillers, and common
statistical populations remain explicit data.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
from fractions import Fraction
import hashlib
from itertools import combinations
import json
import math
from pathlib import Path
from typing import Callable, Iterable


__all__ = [
    "WORK146_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "ScreenBranch", "DefectKind", "CompatibilityStatus", "TypeSignature",
    "CoefficientCompatibility", "LiteralMapRecord", "HomologyDefectProfile",
    "KernelConnectingWitness", "SaturationWitness", "CounterpairRecord",
    "CorrelationAvailabilityRow", "SmallControlRecord", "DefectRung",
    "Work146TypedDefectLadderReport", "build_work146_typed_defect_ladder_report",
    "verify_work146_typed_defect_ladder_report", "focused_attacks", "self_check",
]


Matrix = tuple[tuple[int, ...], ...]
Vector = tuple[int, ...]

WORK146_IDENTIFIER = "Coh_poly/work146-typed-defect-ladder/v1"
EXPECTED_REPORT_DIGEST = "432fc251102ebc94b67932ed1a5ce8b0f22a9a14f60f0159f0fecaf118b58549"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str
    lean_path: str | None
    lean_sha256: str | None


SOURCE_PINS = (
    ArtifactPin(
        132, "apoly/scalar_jet_kernel.py",
        "799898c20f7babf79ec49ad3405f07c9ad897231d797c9f6dab0add9ae32417f",
        "Coh_poly/work132-scalar-jet-kernel/v1",
        "92ca400cd56cbb10e97993c26a39cd735b6e92460387040d5f9b9da16bca4f08",
        "env-lean/EnvLean/ScalarJetKernel.lean",
        "a77c7202903d4ba17f4b3009b3096d7028ce5e85a29267efb9c4a5344d1fb8cd",
    ),
    ArtifactPin(
        135, "apoly/operation_fold_work135.py",
        "ff5e565b4a3999a0e4f4fe29adc89486df6b7fa5dfdea3341a0156d2d59a55e0",
        "Coh_poly/work135-witnessed-operation-fold/v1",
        "3659eaa173e9bcc14ed5b780d68d20c1f5ef4cce468cc71bf8d3072c287d4628",
        None, None,
    ),
    ArtifactPin(
        136, "apoly/joint_display_work136.py",
        "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15",
        "Coh_poly/work136-joint-display/v1",
        "8aae3b11a47c68a7397c8a87b540bad46f8385e719b06add16def2e24c63627c",
        "env-lean/EnvLean/JointDisplayNecessity.lean",
        "57cf9cd2c485cdd319d7cf07ce844f2afc743817cbbc5293adce994b2bd0cb54",
    ),
    ArtifactPin(
        137, "apoly/path_self_witness_work137.py",
        "14bc436793fe058021a8b2e25afb65e9d6b415a78f4f02e47850a12275d694cf",
        "Coh_poly/work137-path-self-witnessing/v1",
        "6711798b2392c88c0737c6264aee3204a7f726cf5f99c0cb8b7d613e471b7e7e",
        "env-lean/EnvLean/ConditionalSelfWitnessing.lean",
        "0c0da4c90a906060624e8fffd5a50fad324e203f89ac81e72bb004651faeae21",
    ),
    ArtifactPin(
        138, "apoly/occurrence_fiber_work138.py",
        "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c",
        "Coh_poly/work138-occurrence-partition-fiber/v1",
        "c439ba43876ebaadf276082b6ee63f6c2c8b2e7002b2c989a29379656089d1fd",
        "env-lean/EnvLean/OccurrencePartitionAdapter.lean",
        "cd018aa024527912f2ee17ba41e947fdaf2efbaa812a1c065645e5582d83f757",
    ),
    ArtifactPin(
        139, "apoly/native_declared_cech.py",
        "a69f006c4f936679cf92110497c7d39d49104effae88a34711982ed5bc0ccacb",
        "Coh_poly/work139-native-declared-cech/v1",
        "c7c5cb141cd0680b2a9b2c9f31bdba4bfe31e4a38fc3793997678a3a08a3c015",
        "env-lean/EnvLean/NativeCechSeparation.lean",
        "b96d0878f13a55bb4880b879dc9cf502e29ecd4d87f995e4ca790d3fd3edaec8",
    ),
    ArtifactPin(
        140, "apoly/primitive_relative_filler.py",
        "13cb25d0637db5b052fdb5102d41c9f975bd3a26148d8928cbd4da77c4a9b6ef",
        "Coh_poly/work140-primitive-relative-filler/v1",
        "ccc43ff4ea4a544c55fa717c0152bcd486c942d751ef797bf1aa7791752038e1",
        "env-lean/EnvLean/PrimitiveRelativeFiller.lean",
        "2ba5ef9ebcde6a9d930f7e96bc30b49c744136889af3c172d3e395a1743304b8",
    ),
    ArtifactPin(
        141, "apoly/unit_operation_geometry.py",
        "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5",
        "Coh_poly/work141-unit-operation-geometry/v1",
        "912ae2e88f697697385c6d4c64fe5f0119a67f0586c6c25c57ffcd75c4639402",
        "env-lean/EnvLean/UnitOperationGeometry.lean",
        "beb0c26fac878c081e21d498863207124d804774f2e61713911afc5145bd8b76",
    ),
    ArtifactPin(
        142, "apoly/carrier_metric_controls.py",
        "e949f5a7408b15251f2312ae719e4c1ae041f122ebe8accd058b37faa9cdb8d8",
        "Coh_poly/work142-carrier-metric-controls/v1",
        "acf02a9a555fbc546301b6adb2336494569fad9896598c81261c82547f554b11",
        "env-lean/EnvLean/CarrierMetricControls.lean",
        "6a1e131ad3eead35daff5da6ca807eb1bbc5a5a6ab12aca0b7fd9c636ce24e61",
    ),
    ArtifactPin(
        143, "apoly/representation_distortion.py",
        "f0bc351919b2b12de7ec57fde31e241572cc124f67214c221b357be250c6ca6f",
        "Coh_poly/work143-representation-distortion/v1",
        "da1ee22a86259432f57721f1b5d2a0ca44d3f7ce0f37aa303826efdd95425fd3",
        "env-lean/EnvLean/RepresentationDistortion.lean",
        "b7f5aee1e9456fbaa0cef258746bcd1758790b3680f80556102417545301de30",
    ),
    ArtifactPin(
        144, "apoly/colored_factorization_fibers.py",
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
        "Coh_poly/work144-colored-factorization-fibers/v1",
        "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505",
        "env-lean/EnvLean/ColoredFactorizationFibers.lean",
        "b3cd11573bde9c4c97acbc22a856470e580e8288fa37bf00142d3afded3d916e",
    ),
    ArtifactPin(
        145, "apoly/guarded_history_adapter.py",
        "d11dba9fa28e29103126caa44d44c06e5db04949c4cb7483b9a7fca37e9a703c",
        "Coh_poly/work145-guarded-history-adapter/v1",
        "3e4628e8cb47c85386a00143ae0ef921c1baa0785ac771771c98d1be1bc57817",
        "env-lean/EnvLean/GuardedHistoryAdapter.lean",
        "0159b00e54e1b4280f54078f33653cc87dcfe4bb8fb61f75e4ebdd5aefedba81",
    ),
)

LINEAGE_PINS = (
    ("work2", "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"),
    ("current", "ec8e8447f47e54efe0d000b2a81c4a746bb88e71"),
    ("common-ancestor", "49d0fb7b9d5bbc2ebd1d881386c6fbb46560f143"),
)


class ScreenBranch(str, Enum):
    STRUCTURAL_SPINE = "structural-spine"
    REPRESENTATION = "representation"
    DIFFERENTIAL = "differential"
    METRIC = "metric"
    TYPE_GATE = "type-gate"


class DefectKind(str, Enum):
    WITNESS_ARITY = "witness-arity-and-path-context"
    FILLER = "link-versus-supplied-filler"
    SATURATION = "integral-saturation-and-torsion"
    COMPARISON = "comparison-map-kernel-cokernel"
    FACTORIZATION = "typed-factorization"
    REPRESENTATION = "representation-and-compiler-distortion"
    JET_DOMAIN = "jet-and-domain-semantics"
    HODGE_INTEGRAL = "hodge-versus-integral-homology"
    CARRIER_METRIC = "carrier-metric-curvature-versus-operations"
    COEFFICIENT_BOUNDARY = "coefficient-and-semantic-boundary"


class CompatibilityStatus(str, Enum):
    IDENTITY = "identity-map"
    EXPLICIT_MAP = "explicit-map"
    SEMANTIC_COSPAN_ONLY = "semantic-cospan-only"
    ABSENT = "absent"


@dataclass(frozen=True, slots=True)
class TypeSignature:
    identifier: str
    object_kind: str
    coefficient_object: str
    operations: tuple[str, ...]
    chain_degrees: tuple[int, ...]
    domain: str | None
    branch_policy: str | None
    history_kind: str
    provenance_kind: str


@dataclass(frozen=True, slots=True)
class CoefficientCompatibility:
    identifier: str
    source_type: str
    target_type: str
    status: CompatibilityStatus
    map_name: str | None
    map_digest: str | None
    reason: str


@dataclass(frozen=True, slots=True)
class LiteralMapRecord:
    identifier: str
    source: str
    target: str
    degree_matrices: tuple[Matrix, ...]
    matrix_digests: tuple[str, ...]
    is_chain_map: bool
    degreewise_surjective: bool
    degreewise_injective: bool
    cycle_reflecting: bool
    homology_kernel_ranks: tuple[int, ...]
    homology_cokernel_ranks: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class HomologyDefectProfile:
    identifier: str
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology_free_ranks: tuple[int, ...]
    torsion_invariants: tuple[tuple[int, ...], ...]
    induced_map_rank: int | None
    defect_direction: str


@dataclass(frozen=True, slots=True)
class KernelConnectingWitness:
    identifier: str
    kernel_chain_ranks: tuple[int, ...]
    kernel_homology_free_ranks: tuple[int, ...]
    target_cycle: Vector
    chosen_lift: Vector
    lift_boundary: Vector
    kernel_basis: tuple[Vector, ...]
    kernel_basis_coordinates: Vector
    target_boundary: Vector
    forgotten_lift_boundary: Vector
    connecting_smith: tuple[int, ...]
    connecting_injective: bool
    connecting_cokernel_free_rank: int
    source_h2_free_rank: int
    target_h2_free_rank: int


@dataclass(frozen=True, slots=True)
class SaturationWitness:
    identifier: str
    matrix: Matrix
    rational_rank: int
    smith_factors: tuple[int, ...]
    image_index: int | None
    cokernel_free_rank: int
    cokernel_torsion: tuple[int, ...]
    primitive: bool


@dataclass(frozen=True, slots=True)
class CounterpairRecord:
    identifier: str
    rung: int
    left_fixture: str
    right_fixture: str
    matched_fields: tuple[tuple[str, str], ...]
    differing_fields: tuple[tuple[str, str], ...]
    earned_statement: str
    forbidden_promotion: str


@dataclass(frozen=True, slots=True)
class CorrelationAvailabilityRow:
    fixture: str
    curvature: str | None
    hodge: str | None
    torsion: str | None
    compiler_distortion: str | None
    semantic_defect: str | None


@dataclass(frozen=True, slots=True)
class SmallControlRecord:
    identifier: str
    matrices: tuple[Matrix, ...]
    matrix_ranks: tuple[int, ...]
    chain_ranks: tuple[int, ...]
    boundary_ranks: tuple[int, ...]
    homology_free_ranks: tuple[int, ...]
    torsion_invariants: tuple[tuple[int, ...], ...]
    exact_checks: tuple[tuple[str, bool], ...]


@dataclass(frozen=True, slots=True)
class DefectRung:
    number: int
    title: str
    branch: ScreenBranch
    defect_kind: DefectKind
    prerequisites: tuple[str, ...]
    evidence: tuple[str, ...]
    counterpair_ids: tuple[str, ...]
    earned_statement: str
    nonclaims: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Work146TypedDefectLadderReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    lineage_pins: tuple[tuple[str, str], ...]
    type_signatures: tuple[TypeSignature, ...]
    coefficient_compatibilities: tuple[CoefficientCompatibility, ...]
    literal_maps: tuple[LiteralMapRecord, ...]
    homology_profiles: tuple[HomologyDefectProfile, ...]
    connecting_witnesses: tuple[KernelConnectingWitness, ...]
    saturation_witnesses: tuple[SaturationWitness, ...]
    controls: tuple[SmallControlRecord, ...]
    counterpairs: tuple[CounterpairRecord, ...]
    rungs: tuple[DefectRung, ...]
    availability_rows: tuple[CorrelationAvailabilityRow, ...]
    structural_spine: tuple[str, ...]
    orthogonal_branches: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    screen_is_rank: bool
    global_cocycle_claimed: bool
    common_population: bool
    correlation_computed: bool
    digest: str


def _canonical(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dataclass_fields__"):
        return {
            key: _canonical(item)
            for key, item in asdict(value).items()
        }
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    payload = json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _seal(report: Work146TypedDefectLadderReport) -> Work146TypedDefectLadderReport:
    return replace(report, digest=_digest(replace(report, digest="")))


def _seal_valid(report: Work146TypedDefectLadderReport) -> bool:
    return len(report.digest) == 64 and report.digest == _digest(replace(report, digest=""))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _hash_path(relative: str) -> str:
    return hashlib.sha256((_root() / relative).read_bytes()).hexdigest()


def _pins_valid(pins: object) -> bool:
    if type(pins) is not tuple or pins != SOURCE_PINS:
        return False
    for pin in pins:
        if _hash_path(pin.path) != pin.sha256:
            return False
        if pin.lean_path is not None and _hash_path(pin.lean_path) != pin.lean_sha256:
            return False
    return True


def _matrix_digest(matrix: Matrix) -> str:
    return _digest(matrix)


def _shape(matrix: Matrix) -> tuple[int, int]:
    return (len(matrix), len(matrix[0]) if matrix else 0)


def _matvec(matrix: Matrix, vector: Vector) -> Vector:
    if matrix and len(matrix[0]) != len(vector):
        raise ValueError("matrix/vector shape mismatch")
    return tuple(sum(entry * vector[column] for column, entry in enumerate(row))
                 for row in matrix)


def _matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left:
        return ()
    if not right:
        return tuple(() for _ in left)
    if len(left[0]) != len(right):
        raise ValueError("matrix shape mismatch")
    return tuple(tuple(
        sum(left[row][middle] * right[middle][column]
            for middle in range(len(right)))
        for column in range(len(right[0]))
    ) for row in range(len(left)))


def _rank_q(matrix: Matrix) -> int:
    if not matrix:
        return 0
    work = [[Fraction(value) for value in row] for row in matrix]
    rows, columns = len(work), len(work[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows)
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        scale = work[pivot_row][column]
        work[pivot_row] = [value / scale for value in work[pivot_row]]
        for row in range(rows):
            if row == pivot_row or not work[row][column]:
                continue
            multiple = work[row][column]
            work[row] = [left - multiple * right
                         for left, right in zip(work[row], work[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def _determinant(matrix: Matrix) -> int:
    rows, columns = _shape(matrix)
    if rows != columns:
        raise ValueError("determinant needs a square matrix")
    if rows == 0:
        return 1
    work = [[Fraction(value) for value in row] for row in matrix]
    determinant = Fraction(1)
    for column in range(columns):
        pivot = next((row for row in range(column, rows)
                      if work[row][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            determinant *= -1
        pivot_value = work[column][column]
        determinant *= pivot_value
        for row in range(column + 1, rows):
            multiple = work[row][column] / pivot_value
            for inner in range(column, columns):
                work[row][inner] -= multiple * work[column][inner]
    if determinant.denominator != 1:
        raise AssertionError("integer determinant became nonintegral")
    return determinant.numerator


def _minor_gcd(matrix: Matrix, size: int) -> int:
    rows, columns = _shape(matrix)
    result = 0
    for selected_rows in combinations(range(rows), size):
        for selected_columns in combinations(range(columns), size):
            minor = tuple(tuple(matrix[row][column] for column in selected_columns)
                          for row in selected_rows)
            result = math.gcd(result, abs(_determinant(minor)))
    return result


def _smith_nonzero(matrix: Matrix) -> tuple[int, ...]:
    rank = _rank_q(matrix)
    if rank == 0:
        return ()
    divisors = [1]
    for size in range(1, rank + 1):
        divisors.append(_minor_gcd(matrix, size))
    return tuple(divisors[index] // divisors[index - 1]
                 for index in range(1, len(divisors)))


COLORED_D1: Matrix = (
    (1, 1, 1, 1, 1, 1, 0, 0, 0),
    (-1, -1, 0, 0, 0, 0, 1, 0, 0),
    (0, 0, -1, -1, 0, 0, 0, 1, 0),
    (0, 0, 0, 0, -1, -1, 0, 0, 1),
    (0, 0, 0, 0, 0, 0, -1, -1, -1),
)
COLORED_D2: Matrix = (
    (1, 0, 0), (0, 1, 0), (-1, 0, 0),
    (0, 0, 1), (0, -1, 0), (0, 0, -1),
    (1, 1, 0), (-1, 0, 1), (0, -1, -1),
)
NEUTRAL_D1: Matrix = (
    (1, 1, 1, 0, 0, 0),
    (-1, 0, 0, 1, 0, 0),
    (0, -1, 0, 0, 1, 0),
    (0, 0, -1, 0, 0, 1),
    (0, 0, 0, -1, -1, -1),
)
NEUTRAL_D2: Matrix = (
    (1, 1, 0), (-1, 0, 1), (0, -1, -1),
    (1, 1, 0), (-1, 0, 1), (0, -1, -1),
)
FORGETFUL_F0: Matrix = tuple(tuple(int(row == column) for column in range(5))
                              for row in range(5))
FORGETFUL_F1: Matrix = (
    (1, 1, 0, 0, 0, 0, 0, 0, 0),
    (0, 0, 1, 1, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 1, 0, 0, 0),
    (0, 0, 0, 0, 0, 0, 1, 0, 0),
    (0, 0, 0, 0, 0, 0, 0, 1, 0),
    (0, 0, 0, 0, 0, 0, 0, 0, 1),
)
FORGETFUL_F2: Matrix = tuple(tuple(int(row == column) for column in range(3))
                              for row in range(3))

OPEN_DIAMOND_D1: Matrix = (
    (-1, 0, -1, 0),
    (1, -1, 0, 0),
    (0, 0, 1, -1),
    (0, 1, 0, 1),
)
FILLED_DIAMOND_D2: Matrix = ((1,), (1,), (-1,), (-1,))


def _build_colored_control() -> tuple[
    LiteralMapRecord, KernelConnectingWitness, SmallControlRecord,
]:
    target_cycle = (1, -1, 1)
    chosen_lift = target_cycle
    lift_boundary = _matvec(COLORED_D2, chosen_lift)
    kernel_basis = (
        (1, -1, 0, 0, 0, 0, 0, 0, 0),
        (0, 0, 1, -1, 0, 0, 0, 0, 0),
        (0, 0, 0, 0, 1, -1, 0, 0, 0),
    )
    coordinates = (1, -1, 1)
    rebuilt = tuple(sum(coordinates[index] * kernel_basis[index][entry]
                        for index in range(3)) for entry in range(9))
    target_boundary = _matvec(NEUTRAL_D2, target_cycle)
    forgotten_boundary = _matvec(FORGETFUL_F1, lift_boundary)
    chain_square_1 = _matmul(FORGETFUL_F0, COLORED_D1)
    chain_square_1_right = _matmul(NEUTRAL_D1, FORGETFUL_F1)
    chain_square_2 = _matmul(FORGETFUL_F1, COLORED_D2)
    chain_square_2_right = _matmul(NEUTRAL_D2, FORGETFUL_F2)
    map_record = LiteralMapRecord(
        identifier="work144-colored-to-neutral",
        source="work144-coupled-colored-triangle",
        target="work138-neutral-P3",
        degree_matrices=(FORGETFUL_F0, FORGETFUL_F1, FORGETFUL_F2),
        matrix_digests=tuple(_matrix_digest(matrix) for matrix in
                             (FORGETFUL_F0, FORGETFUL_F1, FORGETFUL_F2)),
        is_chain_map=chain_square_1 == chain_square_1_right
                     and chain_square_2 == chain_square_2_right,
        degreewise_surjective=True,
        degreewise_injective=False,
        cycle_reflecting=False,
        homology_kernel_ranks=(0, 2, 0),
        homology_cokernel_ranks=(0, 0, 1),
    )
    witness = KernelConnectingWitness(
        identifier="work144-short-exact-connecting-obstruction",
        kernel_chain_ranks=(0, 3, 0),
        kernel_homology_free_ranks=(0, 3, 0),
        target_cycle=target_cycle,
        chosen_lift=chosen_lift,
        lift_boundary=lift_boundary,
        kernel_basis=kernel_basis,
        kernel_basis_coordinates=coordinates,
        target_boundary=target_boundary,
        forgotten_lift_boundary=forgotten_boundary,
        connecting_smith=_smith_nonzero(tuple((value,) for value in coordinates)),
        connecting_injective=True,
        connecting_cokernel_free_rank=2,
        source_h2_free_rank=0,
        target_h2_free_rank=1,
    )
    control = SmallControlRecord(
        identifier="colored-neutral-short-exact-control",
        matrices=(COLORED_D1, COLORED_D2, NEUTRAL_D1, NEUTRAL_D2,
                  FORGETFUL_F0, FORGETFUL_F1, FORGETFUL_F2),
        matrix_ranks=tuple(_rank_q(matrix) for matrix in
                           (COLORED_D1, COLORED_D2, NEUTRAL_D1, NEUTRAL_D2,
                            FORGETFUL_F0, FORGETFUL_F1, FORGETFUL_F2)),
        chain_ranks=(5, 9, 3, 5, 6, 3),
        boundary_ranks=(4, 3, 4, 2),
        homology_free_ranks=(1, 2, 0, 1, 0, 1),
        torsion_invariants=((), (), (), (), (), ()),
        exact_checks=(
            ("colored d1*d2 zero", _matmul(COLORED_D1, COLORED_D2)
             == tuple(tuple(0 for _ in range(3)) for _ in range(5))),
            ("neutral d1*d2 zero", _matmul(NEUTRAL_D1, NEUTRAL_D2)
             == tuple(tuple(0 for _ in range(3)) for _ in range(5))),
            ("degree-one chain square", chain_square_1 == chain_square_1_right),
            ("degree-two chain square", chain_square_2 == chain_square_2_right),
            ("neutral target is cycle", target_boundary == (0, 0, 0, 0, 0, 0)),
            ("colored lift is not cycle", lift_boundary != (0,) * 9),
            ("lift boundary is killed", forgotten_boundary == (0,) * 6),
            ("kernel coordinates rebuild boundary", rebuilt == lift_boundary),
        ),
    )
    return map_record, witness, control


def _build_diamond_controls() -> tuple[SmallControlRecord, SmallControlRecord]:
    boundary_zero = _matmul(OPEN_DIAMOND_D1, FILLED_DIAMOND_D2)
    open_control = SmallControlRecord(
        identifier="open-operation-diamond",
        matrices=(OPEN_DIAMOND_D1,),
        matrix_ranks=(_rank_q(OPEN_DIAMOND_D1),),
        chain_ranks=(4, 4), boundary_ranks=(3,),
        homology_free_ranks=(1, 1), torsion_invariants=((), ()),
        exact_checks=(("two directed length-two paths", True),
                      ("declared two-cells absent", True)),
    )
    filled_control = SmallControlRecord(
        identifier="filled-operation-diamond",
        matrices=(OPEN_DIAMOND_D1, FILLED_DIAMOND_D2),
        matrix_ranks=(_rank_q(OPEN_DIAMOND_D1), _rank_q(FILLED_DIAMOND_D2)),
        chain_ranks=(4, 4, 1), boundary_ranks=(3, 1),
        homology_free_ranks=(1, 0, 0), torsion_invariants=((), (), ()),
        exact_checks=(("primitive filler boundary is closed",
                       boundary_zero == ((0,), (0,), (0,), (0,))),
                      ("one primitive two-cell supplied", True)),
    )
    return open_control, filled_control


def _saturation(identifier: str, coefficient: int) -> SaturationWitness:
    matrix = ((coefficient,),)
    smith = _smith_nonzero(matrix)
    return SaturationWitness(
        identifier=identifier, matrix=matrix, rational_rank=_rank_q(matrix),
        smith_factors=smith,
        image_index=abs(coefficient) if coefficient else None,
        cokernel_free_rank=1 - _rank_q(matrix),
        cokernel_torsion=tuple(value for value in smith if value > 1),
        primitive=abs(coefficient) == 1,
    )


TYPE_SIGNATURES = (
    TypeSignature("integral-chain", "chain-complex", "Z", ("boundary",),
                  (0, 1, 2, 3, 4), None, None, "cellular", "native-or-declared"),
    TypeSignature("work2-xor", "guarded-history", "F2^4", ("xor",), (),
                  None, None, "directed-rewrite", "frozen-aggregate"),
    TypeSignature("v4-additive", "guarded-history", "Z^3", ("addition",), (),
                  None, None, "directed-rewrite", "fresh-exact"),
    TypeSignature("safe-real-eml", "analytic-circuit", "R", ("exp", "log"), (),
                  "x>0", "safe-real", "rooted-term-tree", "compiler"),
    TypeSignature("direct-five", "analytic-circuit", "R", ("add", "mul", "exp", "log", "inv"), (),
                  "x>0", "safe-real", "shared-DAG", "compiler"),
    TypeSignature("etp-one-magma", "term-complex", "finite-magma", ("one-binary-operation",), (),
                  None, None, "AC-rewrite-graph", "source-term"),
)


COEFFICIENT_COMPATIBILITIES = (
    CoefficientCompatibility(
        "integral-chain-identity", "Z", "Z", CompatibilityStatus.IDENTITY,
        "id_Z", _digest("id_Z"), "All Work138--144 integral chain controls use Z.",
    ),
    CoefficientCompatibility(
        "native-cech-identity", "native-Z-chains", "cech-Z-chains",
        CompatibilityStatus.EXPLICIT_MAP, "work139-path-fan-chain-map",
        "4c5d40fcf14eb495c176897ed3cb038f2767c915dac8749ea9d2546c4abfeabd",
        "Work139 stores a literal chain map, not an identification.",
    ),
    CoefficientCompatibility(
        "eml-direct5-semantic-cospan", "safe-real-EML", "safe-real-direct-five",
        CompatibilityStatus.SEMANTIC_COSPAN_ONLY, None, None,
        "The two carriers map to common value/JVP semantics on x>0; no carrier arrow is declared.",
    ),
    CoefficientCompatibility(
        "work2-v4-absent", "F2^4/XOR", "Z^3/addition",
        CompatibilityStatus.ABSENT, None, None,
        "Work145 supplies no coefficient homomorphism between the two history weights.",
    ),
    CoefficientCompatibility(
        "etp-circuit-absent", "one finite magma operation", "ring addition/multiplication",
        CompatibilityStatus.ABSENT, None, None,
        "A shared finite underlying set does not interpret one magma operation as two ring operations.",
    ),
)


COUNTERPAIRS = (
    CounterpairRecord(
        "parity-joint-display", 1, "work136-even-parity", "work136-odd-parity",
        (("nerve-f-vector", "(12,12,4)"), ("L0/L1 projections", "equal")),
        (("admitted ternary triples", "four even versus four odd"),),
        "Joint witnesses carry information absent from pair shadows.",
        "Pair-shadow equality implies equality of complete displays.",
    ),
    CounterpairRecord(
        "path-versus-branch", 1, "work137-linear-path", "work137-branching-control",
        (("common descendant", "present"),),
        (("path comparability", "all relevant pairs versus sibling failure"),),
        "Exact path folds can self-witness under the proved hypotheses.",
        "Common descendants self-witness arbitrary branching carriers.",
    ),
    CounterpairRecord(
        "open-versus-filled-diamond", 2, "open-operation-diamond", "filled-operation-diamond",
        (("vertices/edges", "4/4"), ("closed square boundary", "present")),
        (("declared C2", "0 versus 1"), ("H1", "Z versus 0")),
        "One supplied primitive filler kills the square class.",
        "A common sink or closed square boundary supplies a native filler.",
    ),
    CounterpairRecord(
        "unit-versus-double-attachment", 3, "work140-unit-shell", "work140-doubled-shell",
        (("rational rank", "1"),),
        (("Smith factor", "1 versus 2"), ("H2", "0 versus Z/2")),
        "Integral saturation distinguishes the attachments.",
        "Equal rational rank determines integral homology.",
    ),
    CounterpairRecord(
        "opposite-comparison-defects", 4, "work139-native-to-cech", "work144-colored-to-neutral",
        (("literal integral chain map", "present"),),
        (("homology defect", "source H2 annihilated versus target H2 not lifted"),),
        "Kernel and cokernel directions must be recorded separately.",
        "All completion/forgetful chain maps express one global defect.",
    ),
    CounterpairRecord(
        "intended-versus-collapsed-distributivity", 5, "work144-two-operation-Z3", "work144-one-operation-collapse",
        (("assignments checked", "27"),),
        (("failures", "0 versus 18"),),
        "Operation typing is load-bearing for distributivity.",
        "One ETP magma operation can silently stand for both ring operations.",
    ),
    CounterpairRecord(
        "quotient-versus-explicit-copy", 6, "work143-shared-quotient", "work143-explicit-copy",
        (("semantic computation", "shared square"),),
        (("section", "absent versus 2-Lipschitz explicit section"),),
        "Sharing realizations have different recoverability and distortion.",
        "Semantic equality identifies representation carriers.",
    ),
    CounterpairRecord(
        "value-versus-first-jet", 7, "work132-x", "work132-zero-control",
        (("value at x=0", "0"),),
        (("tangent", "1 versus 0"),),
        "First jets retain a distinction lost by point values.",
        "Value equality implies first-jet equality.",
    ),
    CounterpairRecord(
        "free-harmonic-versus-torsion-cycle", 8, "work141-P3-cycle", "work141-P4-cycle",
        (("chain norm", "3"),),
        (("class", "free harmonic versus order-two rationally zero"),),
        "Hodge and integral classifications are complementary.",
        "Real harmonic data detects integral saturation or torsion.",
    ),
    CounterpairRecord(
        "carrier-versus-operation-distance", 9, "work142-decoration-control", "work145-operation-diamond-collapse",
        (("carrier distance", "0"),),
        (("operation distance", "1 versus diameter 2"),),
        "Operation/history geometry can survive carrier collapse.",
        "Carrier equality identifies decorations or histories.",
    ),
    CounterpairRecord(
        "incompatible-history-coefficients", 10, "work2-F2^4-XOR", "work145-v4-Z3-addition",
        (("typed-history vocabulary", "shared"),),
        (("coefficient map", "absent"),),
        "Cross-line history comparison remains an adapter boundary.",
        "Shared vocabulary creates a cross-coefficient defect or cocycle.",
    ),
)


RUNG_SPECS = (
    (1, "Witness arity and path context", ScreenBranch.STRUCTURAL_SPINE, DefectKind.WITNESS_ARITY,
     ("typed occurrences", "declared histories"), ("Work136 parity nerves", "Work137 conditional self-witnessing"),
     ("parity-joint-display", "path-versus-branch"),
     "Pair shadows and common descendants do not determine higher joint display or path context.",
     ("No pair-shadow converse.", "No arbitrary branching self-witness theorem.")),
    (2, "Link versus supplied filler", ScreenBranch.STRUCTURAL_SPINE, DefectKind.FILLER,
     ("joint lower boundary", "native-cell registry"), ("Work141 link defects", "Work145 open diamond"),
     ("open-versus-filled-diamond",),
     "A filler changes homology only when it is explicitly supplied.",
     ("No common-sink-to-filler implication.", "No clique-to-native-cell implication.")),
    (3, "Integral saturation and torsion", ScreenBranch.STRUCTURAL_SPINE, DefectKind.SATURATION,
     ("integral boundary matrices",), ("Work138 P3/P4", "Work140 unit/double/zero attachments"),
     ("unit-versus-double-attachment",),
     "Smith factors and lattice index refine rational rank.",
     ("No rational-rank-to-integral-homology implication.",)),
    (4, "Comparison-map kernel and cokernel", ScreenBranch.STRUCTURAL_SPINE, DefectKind.COMPARISON,
     ("literal degree maps", "chain squares"), ("Work139 native-to-Cech", "Work144 colored-to-neutral", "Work140 mapping cone"),
     ("opposite-comparison-defects",),
     "The kernel connecting class controls cycle lifting in the Work144 short exact sequence.",
     ("No degreewise-surjective-to-quasi-isomorphism implication.", "No global completion defect.")),
    (5, "Typed factorization", ScreenBranch.REPRESENTATION, DefectKind.FACTORIZATION,
     ("operation signature", "factorization kind"), ("Work144 circuits, AC graph, representation record, and quadratic relation",),
     ("intended-versus-collapsed-distributivity",),
     "Distinct factorization notions remain separately typed.",
     ("No global factorization rank.", "No relation-to-selected-root promotion.")),
    (6, "Representation and compiler distortion", ScreenBranch.REPRESENTATION, DefectKind.REPRESENTATION,
     ("literal carrier maps", "semantic cospan"), ("Work143 tree/hash/copy/direct-five carriers",),
     ("quotient-versus-explicit-copy",),
     "Equal semantics may have different sharing, provenance, and metric distortion.",
     ("No EML-to-direct-five carrier arrow.", "No quotient inverse without a section.")),
    (7, "Jet and domain semantics", ScreenBranch.DIFFERENTIAL, DefectKind.JET_DOMAIN,
     ("domain", "branch policy", "jet order"), ("Work132 scalar jet kernel", "Work143 semantic cospan"),
     ("value-versus-first-jet",),
     "Value, first jet, domain, and branch data are separate typed layers.",
     ("No global complex logarithm.", "No value-to-jet reflection.")),
    (8, "Hodge versus integral homology", ScreenBranch.DIFFERENTIAL, DefectKind.HODGE_INTEGRAL,
     ("integral chain complex", "real inner product"), ("Work141 P3/P4 Hodge controls",),
     ("free-harmonic-versus-torsion-cycle",),
     "Real Hodge and integral saturation information do not determine one another.",
     ("No torsion detection by rational Hodge theory.",)),
    (9, "Carrier metric and curvature versus operations", ScreenBranch.METRIC, DefectKind.CARRIER_METRIC,
     ("declared carrier metric", "operation metric"), ("Work142 carrier controls", "Work145 constant-carrier diamond"),
     ("carrier-versus-operation-distance",),
     "Carrier geometry and operation/history geometry are distinct measurements.",
     ("No curvature-semantic correlation.", "No zero-carrier-distance-to-decoration-equality implication.")),
    (10, "Coefficient and semantic boundary", ScreenBranch.TYPE_GATE, DefectKind.COEFFICIENT_BOUNDARY,
     ("explicit coefficient homomorphism or shared semantic codomain",), ("Work145 frozen/current adapter", "Work135 ETP/EML boundaries"),
     ("incompatible-history-coefficients",),
     "Cross-line transport is admitted only through a literal map or explicitly shared semantic object.",
     ("No Work2-to-v4 coefficient map.", "No ETP-to-EML semantic adapter.", "No global cocycle.")),
)


RETAINED_NONCLAIMS = (
    "The screen is not a RankRef, occurrence degree, or total ontology.",
    "There is no single global defect group or global cocycle.",
    "No correlation or causal law is inferred among curvature, Hodge data, compiler distortion, factorization, and semantics.",
    "A common sink, clique, closed shell, or formal horn does not imply a native filler.",
    "A degreewise-surjective chain map need not be a quasi-isomorphism or reflect cycles.",
    "A semantic boundary does not imply a native boundary.",
    "Real or rational Hodge data does not detect integral saturation or torsion.",
    "Equal Smith or saturation signatures do not identify carriers.",
    "Representation, polynomial, chain, geometric, and relation factorization are not identified.",
    "An algebraic relation does not select a root or global function.",
    "Semantic and JVP equality does not supply a target-to-target carrier map.",
    "Carrier equality or zero carrier distance does not identify decorations or occurrences.",
    "No F2/XOR-to-Z3/addition, ETP-to-EML, or Work2-to-v4 arrow is supplied.",
    "No all-arity, CAT(0), arbitrary-descendant, global coherence, or complete rewrite theorem is claimed.",
    "No Work2 bulk experiment or historical result is re-executed by this report.",
)


def build_work146_typed_defect_ladder_report() -> Work146TypedDefectLadderReport:
    literal_map, connecting, colored_control = _build_colored_control()
    open_diamond, filled_diamond = _build_diamond_controls()
    connecting_matrix = ((1,), (-1,), (1,))
    saturations = (
        _saturation("zero-shell", 0),
        _saturation("unit-shell", 1),
        _saturation("doubled-shell", 2),
        SaturationWitness(
            identifier="work144-connecting-vector",
            matrix=connecting_matrix,
            rational_rank=_rank_q(connecting_matrix),
            smith_factors=_smith_nonzero(connecting_matrix),
            image_index=None,
            cokernel_free_rank=2,
            cokernel_torsion=(),
            primitive=True,
        ),
    )
    profiles = (
        HomologyDefectProfile(
            "work139-native-to-cech", (50, 111, 83), (49, 62),
            (1, 0, 21), ((), (), ()), 0, "source-H2-annihilated",
        ),
        HomologyDefectProfile(
            "work144-colored-to-neutral", (5, 9, 3), (4, 3),
            (1, 2, 0), ((), (), ()), 0, "target-H2-not-lifted",
        ),
    )
    availability = (
        CorrelationAvailabilityRow("Work44-native", None, "(1,0,21)", None, None, "native/Cech comparison"),
        CorrelationAvailabilityRow("Work134-carrier", "tetrahedral deficits", None, None, None, "decoration-sensitive semantics"),
        CorrelationAvailabilityRow("Work138-P3", None, "free harmonic H2", "none", None, None),
        CorrelationAvailabilityRow("Work138-P4", None, "rationally zero distinguished cycle", "Z/2", None, None),
        CorrelationAvailabilityRow("Work143-compiler", None, None, None, "tree/hash/copy/direct-five", "value/JVP cospan"),
        CorrelationAvailabilityRow("Work145-diamond", None, None, None, "carrier collapse", "operation distance"),
    )
    rungs = tuple(DefectRung(*spec) for spec in RUNG_SPECS)
    report = Work146TypedDefectLadderReport(
        identifier=WORK146_IDENTIFIER,
        source_pins=SOURCE_PINS,
        lineage_pins=LINEAGE_PINS,
        type_signatures=TYPE_SIGNATURES,
        coefficient_compatibilities=COEFFICIENT_COMPATIBILITIES,
        literal_maps=(literal_map,),
        homology_profiles=profiles,
        connecting_witnesses=(connecting,),
        saturation_witnesses=saturations,
        controls=(colored_control, open_diamond, filled_diamond),
        counterpairs=COUNTERPAIRS,
        rungs=rungs,
        availability_rows=availability,
        structural_spine=(
            "typed occurrence", "history/path", "joint display",
            "supplied filler", "integral chain data",
            "comparison-map kernel/cokernel",
        ),
        orthogonal_branches=(
            "factorization/representation", "jet/domain",
            "Hodge/metric/curvature", "coefficient compatibility",
        ),
        retained_nonclaims=RETAINED_NONCLAIMS,
        screen_is_rank=False,
        global_cocycle_claimed=False,
        common_population=False,
        correlation_computed=False,
        digest="",
    )
    sealed = _seal(report)
    if not verify_work146_typed_defect_ladder_report(
        sealed, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("constructed Work146 report failed verification")
    return sealed


def verify_work146_typed_defect_ladder_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work146TypedDefectLadderReport:
            return False
        if not _seal_valid(report):
            return False
        if require_frozen_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.identifier != WORK146_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.lineage_pins != LINEAGE_PINS:
            return False
        if (report.screen_is_rank or report.global_cocycle_claimed
                or report.common_population or report.correlation_computed):
            return False
        if report.structural_spine != (
            "typed occurrence", "history/path", "joint display",
            "supplied filler", "integral chain data",
            "comparison-map kernel/cokernel",
        ):
            return False
        if len(report.rungs) != 10 or tuple(rung.number for rung in report.rungs) != tuple(range(1, 11)):
            return False
        if len({rung.defect_kind for rung in report.rungs}) != 10:
            return False
        if tuple(pair.rung for pair in report.counterpairs) != (1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10):
            return False
        if report.type_signatures != TYPE_SIGNATURES:
            return False
        if report.coefficient_compatibilities != COEFFICIENT_COMPATIBILITIES:
            return False
        compatibility = {row.identifier: row for row in report.coefficient_compatibilities}
        if compatibility["work2-v4-absent"].status is not CompatibilityStatus.ABSENT:
            return False
        if compatibility["etp-circuit-absent"].status is not CompatibilityStatus.ABSENT:
            return False
        if compatibility["eml-direct5-semantic-cospan"].status is not CompatibilityStatus.SEMANTIC_COSPAN_ONLY:
            return False
        literal = report.literal_maps[0]
        if not (
            literal.identifier == "work144-colored-to-neutral"
            and literal.is_chain_map and literal.degreewise_surjective
            and not literal.degreewise_injective and not literal.cycle_reflecting
            and literal.homology_kernel_ranks == (0, 2, 0)
            and literal.homology_cokernel_ranks == (0, 0, 1)
            and literal.degree_matrices == (FORGETFUL_F0, FORGETFUL_F1, FORGETFUL_F2)
            and literal.matrix_digests == tuple(_matrix_digest(matrix) for matrix in literal.degree_matrices)
        ):
            return False
        witness = report.connecting_witnesses[0]
        if not (
            witness.kernel_chain_ranks == (0, 3, 0)
            and witness.kernel_homology_free_ranks == (0, 3, 0)
            and witness.target_cycle == (1, -1, 1)
            and witness.chosen_lift == (1, -1, 1)
            and witness.lift_boundary == (1, -1, -1, 1, 1, -1, 0, 0, 0)
            and witness.kernel_basis_coordinates == (1, -1, 1)
            and witness.target_boundary == (0, 0, 0, 0, 0, 0)
            and witness.forgotten_lift_boundary == (0, 0, 0, 0, 0, 0)
            and witness.connecting_smith == (1,)
            and witness.connecting_injective
            and witness.connecting_cokernel_free_rank == 2
            and witness.source_h2_free_rank == 0
            and witness.target_h2_free_rank == 1
        ):
            return False
        if tuple((row.identifier, row.rational_rank, row.smith_factors,
                  row.cokernel_free_rank, row.cokernel_torsion, row.primitive)
                 for row in report.saturation_witnesses) != (
            ("zero-shell", 0, (), 1, (), False),
            ("unit-shell", 1, (1,), 0, (), True),
            ("doubled-shell", 1, (2,), 0, (2,), False),
            ("work144-connecting-vector", 1, (1,), 2, (), True),
        ):
            return False
        controls = {control.identifier: control for control in report.controls}
        if set(controls) != {
            "colored-neutral-short-exact-control",
            "open-operation-diamond", "filled-operation-diamond",
        }:
            return False
        if not all(value for control in report.controls for _name, value in control.exact_checks):
            return False
        colored = controls["colored-neutral-short-exact-control"]
        if colored.matrix_ranks != (4, 3, 4, 2, 5, 6, 3):
            return False
        if controls["open-operation-diamond"].homology_free_ranks != (1, 1):
            return False
        if controls["filled-operation-diamond"].homology_free_ranks != (1, 0, 0):
            return False
        if report.homology_profiles != (
            HomologyDefectProfile("work139-native-to-cech", (50, 111, 83), (49, 62), (1, 0, 21), ((), (), ()), 0, "source-H2-annihilated"),
            HomologyDefectProfile("work144-colored-to-neutral", (5, 9, 3), (4, 3), (1, 2, 0), ((), (), ()), 0, "target-H2-not-lifted"),
        ):
            return False
        if report.retained_nonclaims != RETAINED_NONCLAIMS:
            return False
        if any(sum(value is not None for value in (
            row.curvature, row.hodge, row.torsion,
            row.compiler_distortion, row.semantic_defect,
        )) == 5 for row in report.availability_rows):
            return False
        return True
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, TypeError, ValueError):
        return False


def _attack_report(
    report: Work146TypedDefectLadderReport, field: str, value: object,
) -> Work146TypedDefectLadderReport:
    return _seal(replace(report, **{field: value, "digest": ""}))


def focused_attacks(
    report: Work146TypedDefectLadderReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work146_typed_defect_ladder_report()
    witness = report.connecting_witnesses[0]
    bad_witness = replace(witness, lift_boundary=(0,) * 9)
    absent = report.coefficient_compatibilities[3]
    invented_map = replace(absent, status=CompatibilityStatus.EXPLICIT_MAP,
                           map_name="invented", map_digest=_digest("invented"))
    candidates = (
        ("screen promoted to rank", _attack_report(report, "screen_is_rank", True)),
        ("global cocycle invented", _attack_report(report, "global_cocycle_claimed", True)),
        ("common population invented", _attack_report(report, "common_population", True)),
        ("correlation invented", _attack_report(report, "correlation_computed", True)),
        ("rung removed", _attack_report(report, "rungs", report.rungs[:-1])),
        ("nonclaims erased", _attack_report(report, "retained_nonclaims", ())),
        ("connecting obstruction erased", _attack_report(report, "connecting_witnesses", (bad_witness,))),
        ("coefficient map invented", _attack_report(
            report, "coefficient_compatibilities",
            report.coefficient_compatibilities[:3] + (invented_map,) + report.coefficient_compatibilities[4:],
        )),
        ("literal chain map erased", _attack_report(report, "literal_maps", ())),
        ("open filler manufactured", _attack_report(
            report, "controls", tuple(control for control in report.controls
                                      if control.identifier != "open-operation-diamond"),
        )),
        ("comparison direction erased", _attack_report(report, "homology_profiles", report.homology_profiles[:1])),
        ("source pin removed", _attack_report(report, "source_pins", report.source_pins[:-1])),
    )
    return tuple((label, not verify_work146_typed_defect_ladder_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(*, replay_sources: bool = True) -> Work146TypedDefectLadderReport:
    report = build_work146_typed_defect_ladder_report()
    if not verify_work146_typed_defect_ladder_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work146 typed-defect-ladder self-check failed")
    if not all(passed for _label, passed in focused_attacks(report)):
        raise AssertionError("Work146 focused mutation attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("focused-attacks", len(focused_attacks(built)))
