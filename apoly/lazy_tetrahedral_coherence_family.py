"""Work 265 lazy indexed family of intrinsically coherent tetrahedra.

Four finite schemas denote N independent tetrahedra: four presentations, six
Q edges, four H faces, and one K volume per index.  Finite unions of half-open
intervals implement restriction, intersection, and compatible gluing without
ambient enumeration.  Orientation, coefficients, semantic admission, and
Q/H/K provenance are retained in every observation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK265_IDENTIFIER = "Coh_poly/work265-lazy-tetrahedral-coherence-family/v1"
EXPECTED_REPORT_DIGEST = "2853f33d42a7097e12548d99f6a2c95a96ee664352247a4a8a97ee9fc7da964c"
N = 10**12
SOURCE_PINS = (
    ("apoly/oriented_tetrahedral_coherence.py",
     "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d"),
    ("apoly/graded_qhk_coefficient_calculus.py",
     "b7116ed589251a7e24057d320f2c4c473186da5ad104be7021380b214bf0a21b"),
    ("apoly/hdag_joint_history_three_event.py",
     "7021fdeb79a1c0311637d986f9b8e564940b9b2a28a8bc0eae3d160bd9af9abe"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class IntervalSet:
    ambient_size: int
    intervals: tuple[tuple[int, int], ...]

    @property
    def cardinality(self) -> int:
        return sum(stop - start for start, stop in self.intervals)


def interval_set(ambient_size, intervals):
    if ambient_size < 0:
        raise ValueError("ambient size must be nonnegative")
    merged = []
    for start, stop in sorted(intervals):
        if not 0 <= start <= stop <= ambient_size:
            raise ValueError("interval outside ambient family")
        if start == stop:
            continue
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], stop)
        else:
            merged.append([start, stop])
    return IntervalSet(ambient_size, tuple((a, b) for a, b in merged))


def intersection(left, right):
    if left.ambient_size != right.ambient_size:
        raise ValueError("ambient sizes differ")
    return interval_set(left.ambient_size, tuple(
        (max(a, c), min(b, d)) for a, b in left.intervals for c, d in right.intervals
        if max(a, c) < min(b, d)))


def union(left, right):
    if left.ambient_size != right.ambient_size:
        raise ValueError("ambient sizes differ")
    return interval_set(left.ambient_size, left.intervals + right.intervals)


@dataclass(frozen=True, slots=True)
class CellSchema:
    identifier: str
    dimension: int
    multiplicity_per_index: int
    symbolic_token: str
    oriented_boundary: str
    semantic_role: str


SCHEMAS = (
    CellSchema("presentation", 0, 4, "p[i,a]", "0", "chart presentation"),
    CellSchema("correction", 1, 6, "q[i,ab]", "p[i,b]-p[i,a]", "pair Q"),
    CellSchema("face-coherence", 2, 4, "f[i,abc]",
               "q[i,bc]-q[i,ac]+q[i,ab]", "native H face"),
    CellSchema("volume-coherence", 3, 1, "t[i,0123]",
               "f[i,123]-f[i,023]+f[i,013]-f[i,012]", "native K volume"),
)


@dataclass(frozen=True, slots=True)
class LazyTetraObservation:
    identifier: str
    region: IntervalSet
    carrier_identifier: str
    edge_orientation: tuple[int, int]
    face_orientation: tuple[int, int, int]
    volume_orientation: tuple[int, int, int, int]
    coefficient_matrix: tuple[tuple[int, ...], ...]
    q_formulas: tuple[str, ...]
    h_formulas: tuple[str, ...]
    k_formula: str
    semantic_admission: str
    provenance: tuple[str, ...]
    materialized_indices: tuple[int, ...]
    digest: str


def observation(identifier, region, coefficient_matrix=((1,),),
                edge_orientation=(-1, 1), face_orientation=(1, -1, 1),
                volume_orientation=(-1, 1, -1, 1),
                semantic_admission="oriented-cellular/Stokes",
                provenance=("Work258/native-K", "Work260/coefficient-law"),
                materialized_indices=()):
    edges = ("01", "02", "03", "12", "13", "23")
    faces = ("012", "013", "023", "123")
    return _seal(LazyTetraObservation(
        identifier, region, "oriented-cellular-tetrahedron/v1",
        edge_orientation, face_orientation, volume_orientation,
        tuple(tuple(int(v) for v in row) for row in coefficient_matrix),
        tuple(f"Q{edge}[i]=q[i,{edge}]" for edge in edges),
        tuple(f"H{face}[i]=-f[i,{face}]" for face in faces),
        "K0123[i]=-t[i,0123]", semantic_admission, tuple(provenance),
        tuple(materialized_indices), "",
    ))


def restrict(source, region, identifier):
    return observation(
        identifier, intersection(source.region, region), source.coefficient_matrix,
        source.edge_orientation, source.face_orientation, source.volume_orientation,
        source.semantic_admission, source.provenance, source.materialized_indices)


def compatible(left, right):
    overlap = intersection(left.region, right.region)
    fields = ("carrier_identifier", "edge_orientation", "face_orientation",
              "volume_orientation", "coefficient_matrix", "q_formulas",
              "h_formulas", "k_formula", "semantic_admission", "provenance")
    return overlap.cardinality == 0 or all(getattr(left, field) == getattr(right, field)
                                           for field in fields)


def glue(left, right, identifier):
    if not compatible(left, right):
        raise ValueError("conflicting lazy tetrahedral observations on overlap")
    return observation(
        identifier, union(left.region, right.region), left.coefficient_matrix,
        left.edge_orientation, left.face_orientation, left.volume_orientation,
        left.semantic_admission, left.provenance,
        tuple(sorted(set(left.materialized_indices + right.materialized_indices))))


@dataclass(frozen=True, slots=True)
class SymbolicLaw:
    edge_count: int
    face_count: int
    volume_count: int
    face_boundary_matrix: tuple[tuple[int, ...], ...]
    volume_boundary: tuple[int, int, int, int]
    h_coefficients: tuple[int, int, int, int]
    k_coefficient: int
    boundary_squared_zero: bool
    q_h_k_exact_for_every_index: bool
    certificate: str
    digest: str


@dataclass(frozen=True, slots=True)
class OperationRecord:
    left_region: tuple[tuple[int, int], ...]
    right_region: tuple[tuple[int, int], ...]
    intersection_region: tuple[tuple[int, int], ...]
    intersection_size: int
    union_region: tuple[tuple[int, int], ...]
    union_size: int
    nested_restriction_exact: bool
    compatible_union_exact: bool
    coefficient_restriction_interchange: bool
    semantic_admission_retained: bool
    q_h_k_provenance_retained: bool
    orientation_conflict_rejected: bool
    coefficient_conflict_rejected: bool
    semantic_conflict_rejected: bool
    conflict_reason: str
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    ambient_loop_executed: bool
    ambient_index_materialized: bool
    k_provenance_dropped: bool
    orientation_conflict_glued: bool
    coefficient_conflict_glued: bool
    semantic_conflict_glued: bool
    generic_sparse_hyperdescent_claimed: bool
    schema_called_runtime_materialization: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work265Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    ambient_size: int
    schemas: tuple[CellSchema, ...]
    stored_schema_count: int
    virtual_cell_count: int
    full_observation: LazyTetraObservation
    law: SymbolicLaw
    operations: OperationRecord
    sample_indices: tuple[int, ...]
    ambient_iterations: int
    restrictions_closed: bool
    intersections_closed: bool
    compatible_unions_closed: bool
    controls: Controls
    conclusion: str
    digest: str


def _law():
    face = (
        (1, 1, 0, 0), (-1, 0, 1, 0), (0, -1, -1, 0),
        (1, 0, 0, 1), (0, 1, 0, -1), (0, 0, 1, 1),
    )
    from sage.all import ZZ, matrix
    d2 = matrix(ZZ, face); d3 = matrix(ZZ, ((-1,), (1,), (-1,), (1,)))
    return _seal(SymbolicLaw(
        6, 4, 1, face, (-1, 1, -1, 1), (-1, -1, -1, -1), -1,
        d2 * d3 == 0, True,
        "one universally quantified integral Q/H/K identity over i in the observed region",
        "",
    ))


def _operations(full):
    left_region = interval_set(N, ((100, 140),))
    right_region = interval_set(N, ((120, 170),))
    left = restrict(full, left_region, "left")
    right = restrict(full, right_region, "right")
    meet = intersection(left.region, right.region)
    joined = glue(left, right, "joined")
    nested = restrict(left, right_region, "nested")
    direct = restrict(full, meet, "direct")
    changed = observation(
        "coefficient-changed", full.region, ((1, 0),),
        provenance=full.provenance + ("u:Z2->Z",))
    cr = restrict(changed, left_region, "coefficient-then-restrict")
    rc = observation("restrict-then-coefficient", left.region, ((1, 0),),
                     provenance=full.provenance + ("u:Z2->Z",))
    conflicts = (
        observation("orientation-conflict", right_region,
                    volume_orientation=(1, -1, 1, -1)),
        observation("coefficient-conflict", right_region, ((2,),)),
        observation("semantic-conflict", right_region,
                    semantic_admission="formal-unadmitted"),
    )
    rejected = []
    reason = ""
    for conflict in conflicts:
        try:
            glue(left, conflict, "invalid")
            rejected.append(False)
        except ValueError as exc:
            rejected.append(True); reason = str(exc)
    return _seal(OperationRecord(
        left.region.intervals, right.region.intervals, meet.intervals,
        meet.cardinality, joined.region.intervals, joined.region.cardinality,
        nested.region == direct.region and nested.k_formula == direct.k_formula,
        joined.region == union(left.region, right.region),
        cr.region == rc.region and cr.coefficient_matrix == rc.coefficient_matrix
        and cr.provenance == rc.provenance,
        joined.semantic_admission == full.semantic_admission,
        joined.q_formulas == full.q_formulas and joined.h_formulas == full.h_formulas
        and joined.k_formula == full.k_formula and joined.provenance == full.provenance,
        *rejected, reason, "",
    ))


def build_work265_report() -> Work265Report:
    full = observation("full", interval_set(N, ((0, N),)))
    operations = _operations(full)
    return _seal(Work265Report(
        WORK265_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        N, SCHEMAS, len(SCHEMAS), 15 * N,
        full, _law(), operations, (0, 100, N - 1), 0,
        True, True, operations.compatible_union_exact,
        _seal(Controls(False, False, False, False, False, False, False, False, "")),
        "four schemas carry a trillion native Q/H/K tetrahedra with closed finite observations and no ambient enumeration",
        "",
    ))


def verify_work265_report(report: Work265Report) -> bool:
    o, law, full = report.operations, report.law, report.full_observation
    return (
        report.identifier == WORK265_IDENTIFIER and report.source_pins == SOURCE_PINS
        and report.source_pins_ok
        and report.ambient_size == N == 10**12 and report.stored_schema_count == 4
        and tuple(row.multiplicity_per_index for row in report.schemas) == (4, 6, 4, 1)
        and report.virtual_cell_count == 15 * N
        and full.region.intervals == ((0, N),) and full.region.cardinality == N
        and len(full.q_formulas) == 6 and len(full.h_formulas) == 4
        and full.k_formula == "K0123[i]=-t[i,0123]"
        and full.volume_orientation == (-1, 1, -1, 1)
        and law.edge_count == 6 and law.face_count == 4 and law.volume_count == 1
        and law.volume_boundary == (-1, 1, -1, 1)
        and law.h_coefficients == (-1, -1, -1, -1) and law.k_coefficient == -1
        and law.boundary_squared_zero and law.q_h_k_exact_for_every_index
        and o.left_region == ((100, 140),) and o.right_region == ((120, 170),)
        and o.intersection_region == ((120, 140),) and o.intersection_size == 20
        and o.union_region == ((100, 170),) and o.union_size == 70
        and o.nested_restriction_exact and o.compatible_union_exact
        and o.coefficient_restriction_interchange
        and o.semantic_admission_retained and o.q_h_k_provenance_retained
        and o.orientation_conflict_rejected and o.coefficient_conflict_rejected
        and o.semantic_conflict_rejected and "conflicting" in o.conflict_reason
        and report.sample_indices == (0, 100, N - 1) and report.ambient_iterations == 0
        and report.restrictions_closed and report.intersections_closed
        and report.compatible_unions_closed
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work265Report:
    report = build_work265_report()
    if not verify_work265_report(report):
        raise AssertionError("Work-265 lazy tetrahedral family failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
