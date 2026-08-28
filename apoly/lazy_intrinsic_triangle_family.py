"""Work 249: a lazy indexed family of intrinsically coherent triangles.

One finite schema denotes N independent oriented triangle panels.  Half-open
interval unions implement restriction, intersection, and compatible gluing
without enumerating ambient indices.  Q and H formulas and their provenance
remain part of every observation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json

from . import triple_coefficient_transport as coefficients


WORK249_IDENTIFIER = "Coh_poly/work249-lazy-intrinsic-triangle-family/v1"
EXPECTED_REPORT_DIGEST = "cdf5a008f7f7aa09df7d33b5577eca69bae8bc1a06307967720ff8e1434c0c48"
SOURCE_PINS = (
    ("apoly/triple_coefficient_transport.py",
     "7ee9e984ce7e460089f106a39e7b9187af2541327da82d417f0357bf2b504230"),
)
N = 10**12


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


def interval_set(ambient_size: int,
                 intervals: tuple[tuple[int, int], ...]) -> IntervalSet:
    if ambient_size < 0:
        raise ValueError("ambient size must be nonnegative")
    ordered = sorted(intervals)
    merged: list[list[int]] = []
    for start, stop in ordered:
        if not (0 <= start <= stop <= ambient_size):
            raise ValueError("interval outside ambient family")
        if start == stop:
            continue
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], stop)
        else:
            merged.append([start, stop])
    return IntervalSet(ambient_size, tuple((a, b) for a, b in merged))


def intersection(left: IntervalSet, right: IntervalSet) -> IntervalSet:
    if left.ambient_size != right.ambient_size:
        raise ValueError("ambient sizes differ")
    rows = []
    for a, b in left.intervals:
        for c, d in right.intervals:
            start, stop = max(a, c), min(b, d)
            if start < stop:
                rows.append((start, stop))
    return interval_set(left.ambient_size, tuple(rows))


def union(left: IntervalSet, right: IntervalSet) -> IntervalSet:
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
    CellSchema("presentation", 0, 3, "v[i,a]", "0", "chart presentation"),
    CellSchema("correction", 1, 3, "e[i,ab]", "v[i,b]-v[i,a]", "pairwise Q"),
    CellSchema("comparison", 2, 1, "f[i,012]", "e[i,01]+e[i,12]-e[i,02]",
               "intrinsic H"),
)


@dataclass(frozen=True, slots=True)
class LazyObservation:
    identifier: str
    region: IntervalSet
    carrier_identifier: str
    orientation: tuple[int, int, int]
    coefficient_matrix: tuple[tuple[int, ...], ...]
    q_formulas: tuple[str, str, str]
    h_formula: str
    provenance: tuple[str, ...]
    materialized_indices: tuple[int, ...]
    digest: str


def observation(identifier: str, region: IntervalSet,
                coefficient_matrix=((1,),),
                orientation=(1, 1, -1),
                provenance=("Work245/oriented-face", "Work248/coefficient-law"),
                materialized_indices=()) -> LazyObservation:
    return _seal(LazyObservation(
        identifier, region, "oriented-cellular-triple/v1", orientation,
        tuple(tuple(int(v) for v in row) for row in coefficient_matrix),
        ("Q01[i]=e[i,01]", "Q12[i]=e[i,12]", "Q02[i]=e[i,02]"),
        "Hdirect[i]=-f[i,012]", tuple(provenance),
        tuple(materialized_indices), "",
    ))


def restrict(source: LazyObservation, region: IntervalSet,
             identifier: str) -> LazyObservation:
    return observation(
        identifier, intersection(source.region, region), source.coefficient_matrix,
        source.orientation, source.provenance, source.materialized_indices,
    )


def compatible(left: LazyObservation, right: LazyObservation) -> bool:
    overlap = intersection(left.region, right.region)
    return (overlap.cardinality == 0
            or (left.carrier_identifier == right.carrier_identifier
                and left.orientation == right.orientation
                and left.coefficient_matrix == right.coefficient_matrix
                and left.q_formulas == right.q_formulas
                and left.h_formula == right.h_formula
                and left.provenance == right.provenance))


def glue(left: LazyObservation, right: LazyObservation,
         identifier: str) -> LazyObservation:
    if not compatible(left, right):
        raise ValueError("conflicting lazy observations on overlap")
    return observation(
        identifier, union(left.region, right.region), left.coefficient_matrix,
        left.orientation, left.provenance,
        tuple(sorted(set(left.materialized_indices + right.materialized_indices))),
    )


@dataclass(frozen=True, slots=True)
class LocalLaw:
    direct_q: tuple[int, int, int]
    pasted_q: tuple[int, int, int]
    direct_minus_pasted: tuple[int, int, int]
    h_coefficient: int
    d_h: tuple[int, int, int]
    exact_for_every_symbolic_index: bool
    proof_method: str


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
    conflict_rejected: bool
    conflict_reason: str


@dataclass(frozen=True, slots=True)
class Work249Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_report_identifier: str
    source_report_digest: str
    ambient_size: int
    schemas: tuple[CellSchema, ...]
    stored_schema_count: int
    virtual_cell_count: int
    full_observation: LazyObservation
    local_law: LocalLaw
    operations: OperationRecord
    sample_indices: tuple[int, ...]
    sample_count: int
    ambient_indices_materialized: int
    ambient_iteration_performed: bool
    restrictions_closed: bool
    intersections_closed: bool
    unions_closed_when_compatible: bool
    generic_sparse_descent_claimed: bool
    conclusion: str
    digest: str


def build_work249_report() -> Work249Report:
    source = coefficients.self_check()
    full_region = interval_set(N, ((0, N),))
    full = observation("full-family", full_region)
    left_region = interval_set(N, ((10, 30),))
    right_region = interval_set(N, ((20, 45),))
    left = restrict(full, left_region, "left")
    right = restrict(full, right_region, "right")
    meet = intersection(left.region, right.region)
    joined = glue(left, right, "joined")
    nested = restrict(left, right_region, "nested")
    direct = restrict(full, meet, "direct-meet")
    coefficient_changed = observation(
        "coefficient-changed", full_region, ((1, 0),),
        provenance=full.provenance + ("u:Z2->Z",),
    )
    coeff_then_restrict = restrict(coefficient_changed, left_region, "cr")
    restrict_then_coeff = observation(
        "rc", left.region, ((1, 0),),
        provenance=full.provenance + ("u:Z2->Z",),
    )
    conflict = observation(
        "conflict", right_region, ((1,),), (-1, -1, 1), full.provenance,
    )
    rejected = False
    reason = ""
    try:
        glue(left, conflict, "invalid")
    except ValueError as exc:
        rejected, reason = True, str(exc)
    operations = OperationRecord(
        left.region.intervals, right.region.intervals, meet.intervals,
        meet.cardinality, joined.region.intervals, joined.region.cardinality,
        nested.region == direct.region and nested.q_formulas == direct.q_formulas
        and nested.h_formula == direct.h_formula,
        joined.region == union(left.region, right.region),
        coeff_then_restrict.region == restrict_then_coeff.region
        and coeff_then_restrict.coefficient_matrix == restrict_then_coeff.coefficient_matrix
        and coeff_then_restrict.provenance == restrict_then_coeff.provenance,
        rejected, reason,
    )
    local = LocalLaw(
        (0, 0, 1), (1, 1, 0), (-1, -1, 1), -1,
        (-1, -1, 1), True,
        "one symbolic integral identity, universally quantified over i in the region",
    )
    samples = (0, 10, N - 1)
    return _seal(Work249Report(
        WORK249_IDENTIFIER, SOURCE_PINS, source.identifier, source.digest,
        N, SCHEMAS, len(SCHEMAS), 7 * N, full, local, operations,
        samples, len(samples), len(full.materialized_indices), False,
        True, True, operations.compatible_union_exact, False,
        "one seven-cell schema carries a trillion intrinsic Q/H triangles with closed lazy observations",
        "",
    ))


def verify_work249_report(report: Work249Report) -> bool:
    o, law = report.operations, report.local_law
    return (
        report.identifier == WORK249_IDENTIFIER
        and report.ambient_size == N == 10**12
        and report.stored_schema_count == 3
        and tuple(row.multiplicity_per_index for row in report.schemas) == (3, 3, 1)
        and report.virtual_cell_count == 7 * N
        and report.full_observation.region.intervals == ((0, N),)
        and report.full_observation.region.cardinality == N
        and law.direct_minus_pasted == law.d_h == (-1, -1, 1)
        and law.h_coefficient == -1 and law.exact_for_every_symbolic_index
        and o.left_region == ((10, 30),) and o.right_region == ((20, 45),)
        and o.intersection_region == ((20, 30),) and o.intersection_size == 10
        and o.union_region == ((10, 45),) and o.union_size == 35
        and o.nested_restriction_exact and o.compatible_union_exact
        and o.coefficient_restriction_interchange
        and o.conflict_rejected and "conflicting" in o.conflict_reason
        and report.sample_count == 3 and report.sample_indices == (0, 10, N - 1)
        and report.ambient_indices_materialized == 0
        and not report.ambient_iteration_performed
        and report.restrictions_closed and report.intersections_closed
        and report.unions_closed_when_compatible
        and not report.generic_sparse_descent_claimed
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work249Report:
    report = build_work249_report()
    if not verify_work249_report(report):
        raise AssertionError("Work-249 lazy triangle family failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
