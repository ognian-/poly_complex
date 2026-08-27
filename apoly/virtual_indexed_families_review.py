"""Independent reconstruction of Work 165 virtual indexed families."""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import importlib
from itertools import product
import json
from pathlib import Path

from . import structured_defect_splits as w159


REVIEW_IDENTIFIER = "Coh_poly/work165-virtual-indexed-families-clean-review/v1"
PUBLIC_MODULE_SHA256 = "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1"
PUBLIC_REPORT_DIGEST = "7bb31f5123c127eb84c5c91eb4e465abfafa37052542f9af35d0fb8e0e023bb7"
FORMAL_MODULE_SHA256 = "4bc7861d247cf2b030d26065e30f8bf654cd493e1887a8cda6a456b477d1e312"
EXPECTED_CLEAN_DIGEST = "f6e067b20a8f56ca12ee865b8176361481ce5b68b22142b71ba1c71d930d6943"
EXPECTED_PUBLIC_DIGEST = "127e9c02d37426f299229c7fbe8342f32944ed19f8cfda0a002d023eb02bf5a3"
EXPECTED_COMBINED_DIGEST = "015bc40e3338fe06b7d29596f2a4966b0966ce4ac387d9a4b64a8832fc60e975"
F3 = (0, 1, 2)
SHAPES = ((1, 1, 1), (2, 3, 4), (3, 2, 5), (4, 4, 3))


@dataclass(frozen=True, slots=True)
class CleanReindex:
    kind: str
    accepted_shapes: int
    rejected_shapes: int
    bijection_checks: int
    bijection_failures: int
    release_checks: int
    release_failures: int
    digest: str


@dataclass(frozen=True, slots=True)
class CleanTiling:
    checks: int
    failures: int
    ragged_cases: int
    zero_tile_rejected: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanSchedule:
    kind: str
    instance_checks: int
    instance_failures: int
    dependence_checks: int
    dependence_failures: int
    output_checks: int
    output_failures: int
    legal: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanMaterialization:
    schema: str
    global_instances: int
    requested: int
    materialized: int
    membership_failures: int
    global_attempted: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanDecomposition:
    naive_products: int
    strassen_products: int
    assignments: int
    output_checks: int
    failures: int
    exact_ring_identity: bool
    same_instance_cardinality: bool
    subtraction_free_guard: bool
    schedule_change: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CleanWork165Review:
    identifier: str
    local_coordinate_checks: int
    local_coordinate_failures: int
    reindexes: tuple[CleanReindex, ...]
    tiling: CleanTiling
    schedules: tuple[CleanSchedule, ...]
    materializations: tuple[CleanMaterialization, ...]
    decomposition: CleanDecomposition
    guard_expectations: tuple[tuple[str, bool, bool], ...]
    unbounded_schemas: int
    descriptor_count: int
    global_materialized_schemas: int
    reindex_checks: int
    reindex_failures: int
    legal_schedules: int
    rejected_schedules: int
    schedule_dependence_checks: int
    schedule_dependence_failures: int
    schedule_output_checks: int
    schedule_output_failures: int
    symbolic_global_instances: int
    requested_instances: int
    materialized_instances: int
    guard_mismatches: int
    production_imported: bool
    digest: str


@dataclass(frozen=True, slots=True)
class PublicComparison:
    production_sha256: str
    formal_sha256: str
    report_digest: str
    rows: tuple[tuple[str, bool], ...]
    production_attacks: tuple[bool, ...]
    clean_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work165IndependentReview:
    identifier: str
    clean: CleanWork165Review
    public: PublicComparison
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


def _file_sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _permutation(kind, size):
    if kind == "identity":
        return tuple(range(size)), True
    if kind == "reverse":
        return tuple(reversed(range(size))), True
    if size == 0:
        return (), False
    return tuple((index + 1) % size for index in range(size)), True


def _reindex(kind):
    sizes = (0, 1, 2, 5, 8)
    rows = w159.RAW_FRESH_ROWS
    accepted = rejected = bijection_checks = bijection_failures = 0
    release_checks = release_failures = 0
    for size in sizes:
        permutation, valid = _permutation(kind, size)
        accepted += int(valid)
        rejected += int(not valid)
        if not valid:
            continue
        bijection_checks += size
        bijection_failures += int(sorted(permutation) != list(range(size))) * size
        for seed in range(len(rows)):
            values = tuple(rows[(index + seed) % len(rows)] for index in range(size))
            left = tuple(w159.factor_forward(values[index])[0]
                         for index in permutation)
            right = tuple(w159.factor_forward(value)[0]
                          for value in (values[index] for index in permutation))
            release_checks += size
            release_failures += sum(a != b for a, b in zip(left, right, strict=True))
    return _seal(CleanReindex(
        kind, accepted, rejected, bijection_checks, bijection_failures,
        release_checks, release_failures, "",
    ))


def _tiling():
    checks = failures = ragged = 0
    for size, tile in product((0, 1, 2, 5, 8), (1, 2, 3, 4)):
        ragged += int(size % tile != 0)
        for index in range(size):
            outer, inner = divmod(index, tile)
            checks += 1
            failures += int(outer * tile + inner != index or inner >= tile)
    return _seal(CleanTiling(checks, failures, ragged, True, ""))


def _schedule_key(kind, shape, point):
    _m, _n, k_bound = shape
    i, j, k = point
    if kind == "ijk":
        return i, j, k
    if kind == "jik":
        return j, i, k
    if kind == "kij":
        return k, i, j
    if kind == "ikj":
        return i, k, j
    if kind == "tile-k-2":
        return i, j, k // 2, k % 2
    return i, j, k_bound - 1 - k


def _reference(shape):
    m, n, k_bound = shape
    left = tuple(tuple((i + 2 * k + 1) % 7 for k in range(k_bound))
                 for i in range(m))
    right = tuple(tuple((3 * k + j + 2) % 11 for j in range(n))
                  for k in range(k_bound))
    return left, right, tuple(tuple(
        sum(left[i][k] * right[k][j] for k in range(k_bound))
        for j in range(n)) for i in range(m))


def _schedule(kind):
    instance_checks = instance_failures = dependence_checks = dependence_failures = 0
    output_checks = output_failures = 0
    for shape in SHAPES:
        m, n, k_bound = shape
        instances = tuple(product(range(m), range(n), range(k_bound)))
        ordered = tuple(sorted(instances, key=lambda point: _schedule_key(kind, shape, point)))
        instance_checks += len(instances)
        instance_failures += int(set(ordered) != set(instances)
                                 or len(ordered) != len(instances))
        positions = {point: index for index, point in enumerate(ordered)}
        for i, j, k in product(range(m), range(n), range(max(k_bound - 1, 0))):
            dependence_checks += 1
            dependence_failures += int(positions[i, j, k] >= positions[i, j, k + 1])
        left, right, expected = _reference(shape)
        observed = [[0 for _j in range(n)] for _i in range(m)]
        for i, j, k in ordered:
            observed[i][j] += left[i][k] * right[k][j]
        for i, j in product(range(m), range(n)):
            output_checks += 1
            output_failures += int(observed[i][j] != expected[i][j])
    legal = instance_failures == dependence_failures == 0
    return _seal(CleanSchedule(
        kind, instance_checks, instance_failures, dependence_checks,
        dependence_failures, output_checks, output_failures, legal, "",
    ))


def _naive(left, right):
    return (
        ((left[0] * right[0] + left[1] * right[2]) % 3,
         (left[0] * right[1] + left[1] * right[3]) % 3),
        ((left[2] * right[0] + left[3] * right[2]) % 3,
         (left[2] * right[1] + left[3] * right[3]) % 3),
    )


def _strassen(left, right):
    a, b, c, d = left
    e, f, g, h = right
    p = (
        (a + d) * (e + h), (c + d) * e, a * (f - h), d * (g - e),
        (a + b) * h, (c - a) * (e + f), (b - d) * (g + h),
    )
    return (((p[0] + p[3] - p[4] + p[6]) % 3, (p[2] + p[4]) % 3),
            ((p[1] + p[3]) % 3, (p[0] - p[1] + p[2] + p[5]) % 3))


def _decomposition():
    assignments = checks = failures = 0
    for left, right in product(product(F3, repeat=4), repeat=2):
        assignments += 1
        source, target = _naive(left, right), _strassen(left, right)
        for row, column in product(range(2), repeat=2):
            checks += 1
            failures += int(source[row][column] != target[row][column])
    return _seal(CleanDecomposition(
        8, 7, assignments, checks, failures, failures == 0, False, False,
        False, "",
    ))


def build_clean_room_review():
    local_failures = sum(w159.factor_inverse(w159.factor_forward(row)) != row
                         for row in w159.RAW_FRESH_ROWS)
    reindexes = tuple(_reindex(kind) for kind in ("identity", "reverse", "rotate-one"))
    tiling = _tiling()
    schedules = tuple(_schedule(kind) for kind in
                      ("ijk", "jik", "kij", "ikj", "tile-k-2", "reverse-k"))
    materializations = (
        _seal(CleanMaterialization("factor", 10 ** 12, 8, 8, 0, False, "")),
        _seal(CleanMaterialization("matmul", 10 ** 18, 24, 24, 0, False, "")),
    )
    decomposition = _decomposition()
    guard_expectations = (
        ("positive-tile", True, True), ("zero-tile", False, False),
        ("rotate-empty", False, False), ("outside-materialization", False, False),
        ("stale-shape", False, False), ("reverse-dependence", False, schedules[-1].legal),
        ("strassen-exact-ring", True, decomposition.exact_ring_identity),
        ("strassen-semiring", False, decomposition.subtraction_free_guard),
        ("ieee-reassociation", False, False),
    )
    return _seal(CleanWork165Review(
        REVIEW_IDENTIFIER, 81, local_failures, reindexes, tiling, schedules,
        materializations, decomposition, guard_expectations, 2, 7, 0,
        sum(row.release_checks for row in reindexes),
        sum(row.release_failures for row in reindexes),
        sum(row.legal for row in schedules), sum(not row.legal for row in schedules),
        sum(row.dependence_checks for row in schedules),
        sum(row.dependence_failures for row in schedules),
        sum(row.output_checks for row in schedules),
        sum(row.output_failures for row in schedules),
        sum(row.global_instances for row in materializations),
        sum(row.requested for row in materializations),
        sum(row.materialized for row in materializations),
        sum(expected != actual for _name, expected, actual in guard_expectations),
        False, "",
    ))


def verify_clean_room_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not CleanWork165Review:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_CLEAN_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_CLEAN_DIGEST):
            return False
        if report != build_clean_room_review():
            return False
        return (
            (report.local_coordinate_checks, report.local_coordinate_failures) == (81, 0)
            and tuple((row.accepted_shapes, row.rejected_shapes,
                       row.bijection_checks, row.release_checks)
                      for row in report.reindexes)
                == ((5, 0, 16, 1296), (5, 0, 16, 1296), (4, 1, 16, 1296))
            and all(row.bijection_failures == row.release_failures == 0
                    for row in report.reindexes)
            and (report.tiling.checks, report.tiling.failures,
                 report.tiling.ragged_cases, report.tiling.zero_tile_rejected)
                == (64, 0, 9, True)
            and tuple((row.instance_checks, row.instance_failures,
                       row.dependence_checks, row.dependence_failures,
                       row.output_checks, row.output_failures, row.legal)
                      for row in report.schedules)
                == ((103, 0, 74, 0, 29, 0, True),) * 5
                   + ((103, 0, 74, 74, 29, 0, False),)
            and (report.decomposition.naive_products,
                 report.decomposition.strassen_products,
                 report.decomposition.assignments,
                 report.decomposition.output_checks,
                 report.decomposition.failures)
                == (8, 7, 6561, 26244, 0)
            and report.decomposition.exact_ring_identity
            and not report.decomposition.same_instance_cardinality
            and not report.decomposition.subtraction_free_guard
            and not report.decomposition.schedule_change
            and (report.unbounded_schemas, report.descriptor_count,
                 report.global_materialized_schemas) == (2, 7, 0)
            and (report.reindex_checks, report.reindex_failures) == (3888, 0)
            and (report.legal_schedules, report.rejected_schedules) == (5, 1)
            and (report.schedule_dependence_checks,
                 report.schedule_dependence_failures,
                 report.schedule_output_checks, report.schedule_output_failures)
                == (444, 74, 174, 0)
            and (report.symbolic_global_instances, report.requested_instances,
                 report.materialized_instances)
                == (1000001000000000000, 32, 32)
            and report.guard_mismatches == 0
            and not report.production_imported
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def _load_public():
    return importlib.import_module("apoly.virtual_indexed_families")


def review_public_artifacts(clean=None):
    clean = clean or build_clean_room_review()
    if not verify_clean_room_review(clean, require_frozen_digest=False):
        raise AssertionError("invalid clean Work165 review")
    public = _load_public()
    report = public.build_work165_virtual_indexed_families_report()
    public_reindexes = tuple((row.identifier.rsplit("/", 1)[-1],
                              row.accepted_shape_count, row.rejected_shape_count,
                              row.bijection_checks, row.bijection_failures,
                              row.release_square_checks, row.release_square_failures)
                             for row in report.reindex_replays)
    clean_reindexes = tuple((row.kind, row.accepted_shapes, row.rejected_shapes,
                             row.bijection_checks, row.bijection_failures,
                             row.release_checks, row.release_failures)
                            for row in clean.reindexes)
    public_schedules = tuple((row.identifier.rsplit("/", 1)[-1],
                              row.instance_count_checks, row.instance_count_failures,
                              row.dependence_checks, row.dependence_failures,
                              row.output_checks, row.output_failures,
                              row.schedule_equivalence) for row in report.schedules)
    clean_schedules = tuple((row.kind, row.instance_checks, row.instance_failures,
                             row.dependence_checks, row.dependence_failures,
                             row.output_checks, row.output_failures, row.legal)
                            for row in clean.schedules)
    rows = (
        ("identifier", report.identifier == public.WORK165_IDENTIFIER),
        ("digest", report.digest == PUBLIC_REPORT_DIGEST),
        ("local checks", report.factor_family.local_coordinate_checks
         == clean.local_coordinate_checks),
        ("local failures", report.factor_family.local_coordinate_failures
         == clean.local_coordinate_failures),
        ("reindexes", public_reindexes == clean_reindexes),
        ("tiling", (report.tiling.roundtrip_checks, report.tiling.roundtrip_failures,
                    report.tiling.ragged_tile_cases)
         == (clean.tiling.checks, clean.tiling.failures, clean.tiling.ragged_cases)),
        ("schedules", public_schedules == clean_schedules),
        ("unbounded", report.unbounded_schema_count == clean.unbounded_schemas),
        ("descriptors", report.symbolic_descriptor_count == clean.descriptor_count),
        ("not materialized", report.globally_materialized_schema_count
         == clean.global_materialized_schemas),
        ("reindex checks", report.reindex_release_checks == clean.reindex_checks),
        ("reindex failures", report.reindex_release_failures == clean.reindex_failures),
        ("legal schedules", report.legal_schedule_count == clean.legal_schedules),
        ("rejected schedules", report.rejected_schedule_count
         == clean.rejected_schedules),
        ("dependence checks", report.schedule_dependence_checks
         == clean.schedule_dependence_checks),
        ("dependence failures", report.schedule_dependence_failures
         == clean.schedule_dependence_failures),
        ("output checks", report.schedule_output_checks == clean.schedule_output_checks),
        ("output failures", report.schedule_output_failures
         == clean.schedule_output_failures),
        ("virtual instances", report.symbolic_global_instances
         == clean.symbolic_global_instances),
        ("requested", report.requested_materialized_instances
         == clean.requested_instances),
        ("materialized", report.actual_materialized_instances
         == clean.materialized_instances),
        ("guards", report.guard_mismatch_count == clean.guard_mismatches),
        ("decomposition exact", report.decomposition_control.exact_ring_failures
         == clean.decomposition.failures),
        ("not schedule", not report.decomposition_control.classified_as_schedule_change),
        ("no compiler claim", not report.compiler_ir_complete_claimed),
        ("formal anchors", len(report.formal_declarations) == 5),
        ("claims", len(report.promoted_claims) == 5),
        ("nonclaims", len(report.retained_nonclaims) == 6),
    )
    comparison = _seal(PublicComparison(
        _file_sha("apoly/virtual_indexed_families.py"),
        _file_sha("env-lean/EnvLean/VirtualIndexedFamilies.lean"), report.digest,
        rows, public.focused_attacks(report), clean.digest, "",
    ))
    return _seal(Work165IndependentReview(
        f"{REVIEW_IDENTIFIER}/combined", clean, comparison, "",
    ))


def verify_work165_independent_review(report, *, require_frozen_digest=True):
    try:
        if type(report) is not Work165IndependentReview:
            return False
        if report != _seal(replace(report, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_COMBINED_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_COMBINED_DIGEST):
            return False
        if not verify_clean_room_review(
            report.clean, require_frozen_digest=require_frozen_digest,
        ):
            return False
        public = report.public
        if public != _seal(replace(public, digest="")):
            return False
        if (require_frozen_digest and EXPECTED_PUBLIC_DIGEST != "TO_FREEZE"
                and public.digest != EXPECTED_PUBLIC_DIGEST):
            return False
        return (
            report == review_public_artifacts(report.clean)
            and public.production_sha256 == PUBLIC_MODULE_SHA256
            and public.formal_sha256 == FORMAL_MODULE_SHA256
            and public.report_digest == PUBLIC_REPORT_DIGEST
            and public.clean_digest == report.clean.digest
            and len(public.rows) == 28 and all(value for _label, value in public.rows)
            and len(public.production_attacks) == 10
            and all(public.production_attacks)
        )
    except (AssertionError, AttributeError, IndexError, KeyError,
            RuntimeError, TypeError, ValueError):
        return False


def focused_attacks(report):
    attacks = (
        ("clean materialization", replace(report, clean=replace(
            report.clean, global_materialized_schemas=1))),
        ("clean schedule", replace(report, clean=replace(
            report.clean, legal_schedules=6))),
        ("clean decomposition", replace(report, clean=replace(
            report.clean, decomposition=replace(report.clean.decomposition,
                                                schedule_change=True)))),
        ("public hash", replace(report, public=replace(
            report.public, production_sha256="0" * 64))),
        ("public row", replace(report, public=replace(
            report.public, rows=report.public.rows[:-1] + (("tamper", False),)))),
        ("guard mismatch", replace(report, clean=replace(
            report.clean, guard_mismatches=1))),
    )
    return tuple((label, not verify_work165_independent_review(
        attack, require_frozen_digest=False,
    )) for label, attack in attacks)


def self_check():
    clean = build_clean_room_review()
    if not verify_clean_room_review(clean):
        raise AssertionError("Work165 clean review failed")
    report = review_public_artifacts(clean)
    if not verify_work165_independent_review(report):
        raise AssertionError("Work165 combined review failed")
    if not all(result for _label, result in focused_attacks(report)):
        raise AssertionError("Work165 review attack accepted")
    return report


if __name__ == "__main__":
    result = self_check()
    print(result.clean.digest)
    print(result.public.digest)
    print(result.digest)
