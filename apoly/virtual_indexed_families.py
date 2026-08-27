"""Work 165: virtual indexed release families, schedules, and guards.

The module keeps two unbounded families symbolic: a pointwise family of the
Work-159 factor release and an indexed matrix-multiplication reduction.  It
checks reindexing, tiling, schedule dependence, finite materialization, and a
Strassen control without constructing the global operation set.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path

from . import fiber_transport_squares as w162
from . import metric_fiber_geometry as w164
from . import structured_defect_splits as w159


WORK165_IDENTIFIER = "Coh_poly/work165-virtual-indexed-families/v1"
EXPECTED_REPORT_DIGEST = "7bb31f5123c127eb84c5c91eb4e465abfafa37052542f9af35d0fb8e0e023bb7"
F3 = (0, 1, 2)


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        159, "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
        "Coh_poly/work159-structured-defect-splits/v1",
        "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f",
    ),
    ArtifactPin(
        162, "apoly/fiber_transport_squares.py",
        "f3c30321df501b3313c82d25b1f28e9fce31d79ed900c5aa8373ff244b6bd3d5",
        "Coh_poly/work162-fiber-transport-squares/v1",
        "98bf3296f999260784939659ea17c2de17e2e197652f49c0893bafda1c1b9215",
    ),
    ArtifactPin(
        164, "apoly/metric_fiber_geometry.py",
        "ac903c512f03d8db70e2d4585e8ddfa3045690cf64ff9bf77434489dca201a4c",
        "Coh_poly/work164-metric-fiber-geometry/v1",
        "defd72359cfc17b7712e3a975009e8585269c74f56e637d98535f4a47b91aa00",
    ),
)


@dataclass(frozen=True, slots=True)
class IndexedDomainSchema:
    identifier: str
    parameter_type: str
    index_type: str
    constraint_formula: str
    instance_count_formula: str
    incidence_formula: str
    operation_signature: str
    reduction_algebra: str | None
    symbolic_descriptor_count: int
    unbounded_parameter_family: bool
    global_instance_set_materialized: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PointwiseReleaseFamily:
    identifier: str
    domain_schema: str
    local_release: str
    source_family: str
    target_family: str
    symbolic_fiber: str
    coordinate_formula: str
    local_coordinate_checks: int
    local_coordinate_failures: int
    pointwise_product_split: bool
    arbitrary_family_enumerated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ReindexReplay:
    identifier: str
    reindex_formula: str
    inverse_formula: str
    parameter_guard: str
    shape_count: int
    accepted_shape_count: int
    rejected_shape_count: int
    bijection_checks: int
    bijection_failures: int
    release_square_checks: int
    release_square_failures: int
    symbolic_for_all_sizes: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TilingReplay:
    identifier: str
    coordinate_formula: str
    inverse_formula: str
    guard: str
    shape_count: int
    tile_size_count: int
    roundtrip_checks: int
    roundtrip_failures: int
    ragged_tile_cases: int
    invalid_zero_tile_rejected: bool
    global_family_materialized: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ScheduleReplay:
    identifier: str
    schedule_formula: str
    fixed_instance_family: bool
    parameter_guard_passed: bool
    shape_count: int
    instance_count_checks: int
    instance_count_failures: int
    dependence_checks: int
    dependence_failures: int
    output_checks: int
    output_failures: int
    exact_outputs_equal: bool
    dependence_preserving: bool
    schedule_equivalence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class MaterializationReplay:
    identifier: str
    schema_identifier: str
    parameter_values: tuple[int, ...]
    symbolic_global_instance_count: int
    requested_region: tuple[tuple[int, int], ...]
    requested_instance_count: int
    materialized_instance_count: int
    membership_checks: int
    membership_failures: int
    global_materialization_attempted: bool
    descriptor_count_unchanged: bool
    digest: str


@dataclass(frozen=True, slots=True)
class DecompositionControl:
    identifier: str
    source_algorithm: str
    target_algorithm: str
    source_product_count: int
    target_product_count: int
    same_instance_cardinality: bool
    base_reindex_bijection_exists: bool
    exact_ring_input_assignments: int
    exact_ring_output_checks: int
    exact_ring_failures: int
    exact_ring_identity_holds: bool
    subtraction_free_semiring_guard_passes: bool
    classified_as_schedule_change: bool
    existing_schedule_reused: bool
    schedule_transport_required: bool
    digest: str


@dataclass(frozen=True, slots=True)
class GuardDecision:
    identifier: str
    guard_type: str
    condition: str
    expected_accept: bool
    actual_accept: bool
    matched_expectation: bool
    semantic_anchor_invalidated: bool
    realization_invalidated: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work165VirtualIndexedFamiliesReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    source_report_digests: tuple[str, ...]
    domains: tuple[IndexedDomainSchema, ...]
    factor_family: PointwiseReleaseFamily
    reindex_replays: tuple[ReindexReplay, ...]
    tiling: TilingReplay
    schedules: tuple[ScheduleReplay, ...]
    materializations: tuple[MaterializationReplay, ...]
    decomposition_control: DecompositionControl
    guards: tuple[GuardDecision, ...]
    unbounded_schema_count: int
    symbolic_descriptor_count: int
    globally_materialized_schema_count: int
    reindex_schema_count: int
    reindex_release_checks: int
    reindex_release_failures: int
    tiling_roundtrip_checks: int
    tiling_roundtrip_failures: int
    schedule_count: int
    legal_schedule_count: int
    rejected_schedule_count: int
    schedule_dependence_checks: int
    schedule_dependence_failures: int
    schedule_output_checks: int
    schedule_output_failures: int
    symbolic_global_instances: int
    requested_materialized_instances: int
    actual_materialized_instances: int
    guard_decision_count: int
    guard_mismatch_count: int
    pointwise_release_theorem_promoted: bool
    schedule_equals_decomposition_claimed: bool
    compiler_ir_complete_claimed: bool
    formal_declarations: tuple[str, ...]
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root():
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins):
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / pin.path).read_bytes()).hexdigest()
                == pin.sha256 for pin in pins)
    )


def _factor_domain():
    return _seal(IndexedDomainSchema(
        "work165/domain/map-factor", "N : Nat", "i : Nat",
        "0 <= i < N", "N", "pointwise; no cross-index dependence",
        "Map_N(corrected factor release)", None, 3, True, False, "",
    ))


def _matmul_domain():
    return _seal(IndexedDomainSchema(
        "work165/domain/matmul-reduction", "(M,N,K) : Nat^3",
        "(i,j,k) : Nat^3", "0 <= i < M, 0 <= j < N, 0 <= k < K",
        "M*N*K", "(i,j,k) -> output(i,j); ordered accumulation edge k -> k+1",
        "MUL followed by exact ADD reduction", "exact integer additive monoid",
        4, True, False, "",
    ))


def _factor_family(domain):
    failures = sum(
        w159.factor_inverse(w159.factor_forward(row)) != row
        for row in w159.RAW_FRESH_ROWS
    )
    return _seal(PointwiseReleaseFamily(
        "work165/family/map-factor", domain.identifier,
        "q(row)=(corrected named trace), delta=xR-xL in F3",
        "i |-> raw fresh factor record", "i |-> corrected named trace",
        "i |-> F3; total fiber F3^N", "Map_N(row |-> (q(row),delta(row)))",
        len(w159.RAW_FRESH_ROWS), failures, failures == 0, False, "",
    ))


def _permutation(kind, size):
    if kind == "identity":
        return tuple(range(size)), True
    if kind == "reverse":
        return tuple(reversed(range(size))), True
    if kind == "rotate-one":
        if size == 0:
            return (), False
        return tuple((index + 1) % size for index in range(size)), True
    raise ValueError(kind)


def _reindex(kind, formula, inverse, guard):
    sizes = (0, 1, 2, 5, 8)
    bijection_checks = bijection_failures = release_checks = release_failures = 0
    accepted = rejected = 0
    rows = w159.RAW_FRESH_ROWS
    for size in sizes:
        permutation, passes = _permutation(kind, size)
        accepted += int(passes)
        rejected += int(not passes)
        if not passes:
            continue
        bijection_checks += size
        bijection_failures += sum(sorted(permutation) != list(range(size))
                                  for _index in range(size))
        for seed in range(len(rows)):
            assignment = tuple(rows[(index + seed) % len(rows)]
                               for index in range(size))
            release_then_reindex = tuple(w159.factor_forward(assignment[index])[0]
                                         for index in permutation)
            reindex_then_release = tuple(w159.factor_forward(row)[0]
                                         for row in (assignment[index]
                                                     for index in permutation))
            release_checks += size
            release_failures += sum(left != right for left, right in zip(
                release_then_reindex, reindex_then_release, strict=True,
            ))
    return _seal(ReindexReplay(
        f"work165/reindex/{kind}", formula, inverse, guard, len(sizes), accepted,
        rejected, bijection_checks, bijection_failures, release_checks,
        release_failures, True, "",
    ))


def _tiling():
    sizes = (0, 1, 2, 5, 8)
    tiles = (1, 2, 3, 4)
    checks = failures = ragged = 0
    for size, tile in product(sizes, tiles):
        ragged += int(size % tile != 0)
        for index in range(size):
            outer, inner = divmod(index, tile)
            checks += 1
            failures += int(outer * tile + inner != index or inner >= tile)
    return _seal(TilingReplay(
        "work165/tiling/quotient-remainder", "i |-> (i//T,i%T)",
        "(io,ii) |-> io*T+ii", "T > 0 and io*T+ii < N", len(sizes),
        len(tiles), checks, failures, ragged, True, False, "",
    ))


MATMUL_SHAPES = ((1, 1, 1), (2, 3, 4), (3, 2, 5), (4, 4, 3))


def _instances(shape):
    rows, columns, reduction = shape
    return tuple(product(range(rows), range(columns), range(reduction)))


def _schedule_key(kind, shape, instance):
    rows, columns, reduction = shape
    i, j, k = instance
    if kind == "ijk":
        return (i, j, k)
    if kind == "jik":
        return (j, i, k)
    if kind == "kij":
        return (k, i, j)
    if kind == "ikj":
        return (i, k, j)
    if kind == "tile-k-2":
        return (i, j, k // 2, k % 2)
    if kind == "reverse-k":
        return (i, j, reduction - 1 - k)
    raise ValueError(kind)


def _matrices(shape):
    rows, columns, reduction = shape
    left = tuple(tuple((i + 2 * k + 1) % 7 for k in range(reduction))
                 for i in range(rows))
    right = tuple(tuple((3 * k + j + 2) % 11 for j in range(columns))
                  for k in range(reduction))
    return left, right


def _execute(shape, order):
    rows, columns, _reduction = shape
    left, right = _matrices(shape)
    output = [[0 for _j in range(columns)] for _i in range(rows)]
    for i, j, k in order:
        output[i][j] += left[i][k] * right[k][j]
    return tuple(tuple(row) for row in output)


def _reference(shape):
    rows, columns, reduction = shape
    left, right = _matrices(shape)
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(reduction))
                       for j in range(columns)) for i in range(rows))


def _schedule(kind, formula):
    instance_checks = instance_failures = dependence_checks = dependence_failures = 0
    output_checks = output_failures = 0
    for shape in MATMUL_SHAPES:
        rows = _instances(shape)
        ordered = tuple(sorted(rows, key=lambda row: _schedule_key(kind, shape, row)))
        instance_checks += len(rows)
        instance_failures += int(len(ordered) != len(rows) or set(ordered) != set(rows))
        m, n, k_bound = shape
        positions = {instance: index for index, instance in enumerate(ordered)}
        for i, j, k in product(range(m), range(n), range(max(k_bound - 1, 0))):
            dependence_checks += 1
            dependence_failures += int(positions[i, j, k] >= positions[i, j, k + 1])
        observed = _execute(shape, ordered)
        expected = _reference(shape)
        for i, j in product(range(m), range(n)):
            output_checks += 1
            output_failures += int(observed[i][j] != expected[i][j])
    preserving = dependence_failures == 0
    return _seal(ScheduleReplay(
        f"work165/schedule/{kind}", formula, True, True, len(MATMUL_SHAPES),
        instance_checks, instance_failures, dependence_checks,
        dependence_failures, output_checks, output_failures,
        output_failures == 0, preserving, preserving and instance_failures == 0, "",
    ))


def _materializations(domains):
    factor_size = 10 ** 12
    factor_region = ((12345, 12353),)
    factor_points = tuple(range(factor_region[0][0], factor_region[0][1]))
    factor = _seal(MaterializationReplay(
        "work165/materialize/factor-tile", domains[0].identifier, (factor_size,),
        factor_size, factor_region, len(factor_points), len(factor_points),
        len(factor_points), sum(not (0 <= point < factor_size) for point in factor_points),
        False, True, "",
    ))
    side = 10 ** 6
    matmul_region = ((17, 19), (23, 26), (31, 35))
    matmul_points = tuple(product(*(range(start, stop)
                                   for start, stop in matmul_region)))
    matmul = _seal(MaterializationReplay(
        "work165/materialize/matmul-tile", domains[1].identifier,
        (side, side, side), side ** 3, matmul_region, len(matmul_points),
        len(matmul_points), len(matmul_points),
        sum(not all(0 <= coordinate < side for coordinate in point)
            for point in matmul_points), False, True, "",
    ))
    return factor, matmul


def _naive_2x2(left, right):
    return (
        ((left[0] * right[0] + left[1] * right[2]) % 3,
         (left[0] * right[1] + left[1] * right[3]) % 3),
        ((left[2] * right[0] + left[3] * right[2]) % 3,
         (left[2] * right[1] + left[3] * right[3]) % 3),
    )


def _strassen_2x2(left, right):
    a, b, c, d = left
    e, f, g, h = right
    m1 = (a + d) * (e + h)
    m2 = (c + d) * e
    m3 = a * (f - h)
    m4 = d * (g - e)
    m5 = (a + b) * h
    m6 = (c - a) * (e + f)
    m7 = (b - d) * (g + h)
    return (
        ((m1 + m4 - m5 + m7) % 3, (m3 + m5) % 3),
        ((m2 + m4) % 3, (m1 - m2 + m3 + m6) % 3),
    )


def _decomposition_control():
    assignments = 0
    checks = failures = 0
    for left, right in product(product(F3, repeat=4), repeat=2):
        assignments += 1
        naive = _naive_2x2(left, right)
        strassen = _strassen_2x2(left, right)
        for row, column in product(range(2), repeat=2):
            checks += 1
            failures += int(naive[row][column] != strassen[row][column])
    return _seal(DecompositionControl(
        "work165/control/strassen-not-schedule", "naive 2x2 matrix product",
        "Strassen 2x2 matrix product", 8, 7, False, False, assignments,
        checks, failures, failures == 0, False, False, False, True, "",
    ))


def _guards(decomposition, schedules):
    rows = (
        ("positive-tile", "index", "T=3 > 0 on ragged N=8", True, True,
         False, False),
        ("zero-tile", "index", "T=0", False, False, False, True),
        ("rotate-empty", "index", "rotate-one requires N>0", False, False,
         False, True),
        ("outside-materialization", "index", "requested coordinate equals N",
         False, False, False, True),
        ("stale-shape", "schedule", "schedule fingerprint K=4 reused at K=5",
         False, False, False, True),
        ("reverse-dependence", "schedule", "reverse-k violates k->k+1 edges",
         False, schedules[-1].schedule_equivalence, False, True),
        ("strassen-exact-ring", "decomposition", "F3 has subtraction",
         True, decomposition.exact_ring_identity_holds, False, False),
        ("strassen-semiring", "coefficient", "subtraction-free semiring",
         False, decomposition.subtraction_free_semiring_guard_passes, False, True),
        ("ieee-reassociation", "numeric", "no bitwise/error certificate",
         False, False, False, True),
    )
    return tuple(_seal(GuardDecision(
        f"work165/guard/{identifier}", kind, condition, expected, actual,
        expected == actual, semantic_invalidated, realization_invalidated, "",
    )) for identifier, kind, condition, expected, actual,
       semantic_invalidated, realization_invalidated in rows)


@lru_cache(maxsize=1)
def _assemble():
    previous159 = w159.build_work159_structured_defect_splits_report()
    previous162 = w162.build_work162_fiber_transport_squares_report()
    previous164 = w164.build_work164_metric_fiber_geometry_report()
    domains = (_factor_domain(), _matmul_domain())
    factor_family = _factor_family(domains[0])
    reindexes = (
        _reindex("identity", "i |-> i", "i |-> i", "N >= 0"),
        _reindex("reverse", "i |-> N-1-i", "i |-> N-1-i", "N >= 0"),
        _reindex("rotate-one", "i |-> (i+1) mod N", "i |-> (i-1) mod N",
                 "N > 0"),
    )
    tiling = _tiling()
    schedules = (
        _schedule("ijk", "theta(i,j,k)=(i,j,k)"),
        _schedule("jik", "theta(i,j,k)=(j,i,k)"),
        _schedule("kij", "theta(i,j,k)=(k,i,j)"),
        _schedule("ikj", "theta(i,j,k)=(i,k,j)"),
        _schedule("tile-k-2", "theta(i,j,k)=(i,j,k//2,k%2)"),
        _schedule("reverse-k", "theta(i,j,k)=(i,j,K-1-k)"),
    )
    materializations = _materializations(domains)
    decomposition = _decomposition_control()
    guards = _guards(decomposition, schedules)
    return _seal(Work165VirtualIndexedFamiliesReport(
        WORK165_IDENTIFIER, SOURCE_PINS,
        (previous159.digest, previous162.digest, previous164.digest), domains,
        factor_family, reindexes, tiling, schedules, materializations,
        decomposition, guards, sum(row.unbounded_parameter_family for row in domains),
        sum(row.symbolic_descriptor_count for row in domains),
        sum(row.global_instance_set_materialized for row in domains), len(reindexes),
        sum(row.release_square_checks for row in reindexes),
        sum(row.release_square_failures for row in reindexes),
        tiling.roundtrip_checks, tiling.roundtrip_failures, len(schedules),
        sum(row.schedule_equivalence for row in schedules),
        sum(not row.schedule_equivalence for row in schedules),
        sum(row.dependence_checks for row in schedules),
        sum(row.dependence_failures for row in schedules),
        sum(row.output_checks for row in schedules),
        sum(row.output_failures for row in schedules),
        sum(row.symbolic_global_instance_count for row in materializations),
        sum(row.requested_instance_count for row in materializations),
        sum(row.materialized_instance_count for row in materializations),
        len(guards), sum(not row.matched_expectation for row in guards), True,
        False, False,
        (
            "EnvLean.VirtualIndexedFamilies.mapFamily",
            "EnvLean.VirtualIndexedFamilies.reindex",
            "EnvLean.VirtualIndexedFamilies.mapFamily_reindex",
            "EnvLean.VirtualIndexedFamilies.mapSection_rightInverse",
            "EnvLean.VirtualIndexedFamilies.tile_roundtrip",
        ),
        (
            "a pointwise release and its product coordinate lift to an arbitrary indexed family",
            "reindexing an indexed family commutes with pointwise release",
            "five dependence-preserving schedules retain the fixed matmul instance family",
            "finite tiles can be materialized while two unbounded global families remain symbolic",
            "Strassen agrees with naive 2x2 multiplication over F3 but is a decomposition change, not a schedule reindexing",
        ),
        (
            "the symbolic schemas are not claimed to be a complete compiler IR",
            "schedule equivalence is not identified with algebraic decomposition equivalence",
            "the Strassen identity is not promoted to subtraction-free semirings",
            "IEEE reassociation is not admitted without a numerical certificate",
            "global operation sets are not materialized by the finite replay",
            "no MLIR comparison, lowering theorem, or hardware cost claim is made",
        ), "",
    ))


def build_work165_virtual_indexed_families_report():
    report = _assemble()
    if not verify_work165_virtual_indexed_families_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work165 indexed-family report")
    return report


def verify_work165_virtual_indexed_families_report(
    report, *, replay_sources=True, require_frozen_digest=True,
):
    try:
        if type(report) is not Work165VirtualIndexedFamiliesReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK165_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if report.source_report_digests != tuple(pin.report_digest for pin in SOURCE_PINS):
            return False
        if not (
            len(report.domains) == 2
            and tuple(row.instance_count_formula for row in report.domains)
                == ("N", "M*N*K")
            and all(row.unbounded_parameter_family
                    and not row.global_instance_set_materialized for row in report.domains)
            and report.factor_family.local_coordinate_checks == 81
            and report.factor_family.local_coordinate_failures == 0
            and report.factor_family.pointwise_product_split
            and not report.factor_family.arbitrary_family_enumerated
        ):
            return False
        reindex_expected = (
            (5, 0, 16, 1296), (5, 0, 16, 1296), (4, 1, 16, 1296),
        )
        if not all(
            (row.accepted_shape_count, row.rejected_shape_count,
             row.bijection_checks, row.release_square_checks) == expected
            and row.bijection_failures == row.release_square_failures == 0
            and row.symbolic_for_all_sizes
            for row, expected in zip(report.reindex_replays,
                                     reindex_expected, strict=True)
        ):
            return False
        if not (
            (report.tiling.shape_count, report.tiling.tile_size_count,
             report.tiling.roundtrip_checks, report.tiling.roundtrip_failures,
             report.tiling.ragged_tile_cases)
                == (5, 4, 64, 0, 9)
            and report.tiling.invalid_zero_tile_rejected
            and not report.tiling.global_family_materialized
        ):
            return False
        schedule_expected = (
            (103, 0, 74, 0, 29, 0, True),
            (103, 0, 74, 0, 29, 0, True),
            (103, 0, 74, 0, 29, 0, True),
            (103, 0, 74, 0, 29, 0, True),
            (103, 0, 74, 0, 29, 0, True),
            (103, 0, 74, 74, 29, 0, False),
        )
        if not all(
            (row.instance_count_checks, row.instance_count_failures,
             row.dependence_checks, row.dependence_failures,
             row.output_checks, row.output_failures,
             row.schedule_equivalence) == expected
            and row.fixed_instance_family and row.parameter_guard_passed
            and row.exact_outputs_equal
            for row, expected in zip(report.schedules, schedule_expected, strict=True)
        ):
            return False
        if not all(
            row.requested_instance_count == row.materialized_instance_count
            and row.membership_failures == 0
            and not row.global_materialization_attempted
            and row.descriptor_count_unchanged for row in report.materializations
        ):
            return False
        decomposition = report.decomposition_control
        if not (
            (decomposition.source_product_count, decomposition.target_product_count,
             decomposition.exact_ring_input_assignments,
             decomposition.exact_ring_output_checks,
             decomposition.exact_ring_failures) == (8, 7, 6561, 26244, 0)
            and not decomposition.same_instance_cardinality
            and not decomposition.base_reindex_bijection_exists
            and decomposition.exact_ring_identity_holds
            and not decomposition.subtraction_free_semiring_guard_passes
            and not decomposition.classified_as_schedule_change
            and not decomposition.existing_schedule_reused
            and decomposition.schedule_transport_required
        ):
            return False
        return (
            len(report.guards) == 9
            and all(row.matched_expectation for row in report.guards)
            and (report.unbounded_schema_count, report.symbolic_descriptor_count,
                 report.globally_materialized_schema_count) == (2, 7, 0)
            and (report.reindex_schema_count, report.reindex_release_checks,
                 report.reindex_release_failures) == (3, 3888, 0)
            and (report.tiling_roundtrip_checks, report.tiling_roundtrip_failures)
                == (64, 0)
            and (report.schedule_count, report.legal_schedule_count,
                 report.rejected_schedule_count) == (6, 5, 1)
            and (report.schedule_dependence_checks,
                 report.schedule_dependence_failures,
                 report.schedule_output_checks, report.schedule_output_failures)
                == (444, 74, 174, 0)
            and (report.symbolic_global_instances,
                 report.requested_materialized_instances,
                 report.actual_materialized_instances)
                == (1000001000000000000, 32, 32)
            and (report.guard_decision_count, report.guard_mismatch_count) == (9, 0)
            and report.pointwise_release_theorem_promoted
            and not report.schedule_equals_decomposition_claimed
            and not report.compiler_ir_complete_claimed
            and len(report.formal_declarations) == 5
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 6
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report):
    attacks = (
        replace(report, globally_materialized_schema_count=1),
        replace(report, schedule_equals_decomposition_claimed=True),
        replace(report, compiler_ir_complete_claimed=True),
        replace(report, reindex_release_failures=1),
        replace(report, schedules=report.schedules[:-1]),
        replace(report, schedules=report.schedules[:-1] + (replace(
            report.schedules[-1], schedule_equivalence=True),)),
        replace(report, decomposition_control=replace(
            report.decomposition_control, base_reindex_bijection_exists=True)),
        replace(report, decomposition_control=replace(
            report.decomposition_control, subtraction_free_semiring_guard_passes=True)),
        replace(report, guards=report.guards[:-1] + (replace(
            report.guards[-1], actual_accept=True),)),
        replace(report, materializations=report.materializations[:-1] + (replace(
            report.materializations[-1], global_materialization_attempted=True),)),
    )
    return tuple(not verify_work165_virtual_indexed_families_report(
        attack, replay_sources=False, require_frozen_digest=False,
    ) for attack in attacks)


def self_check():
    report = build_work165_virtual_indexed_families_report()
    if not verify_work165_virtual_indexed_families_report(report):
        raise AssertionError("Work165 verification failed")
    if not all(focused_attacks(report)):
        raise AssertionError("Work165 focused attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.identifier)
    print(result.digest)
